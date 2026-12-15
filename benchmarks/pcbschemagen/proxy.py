"""OpenAI-compatible relay between the sandboxed PCBSchemaGen runner and the real model endpoint.

The runner never sees the API key: it runs without network, and its only way out is this relay,
reached over a Unix socket. The relay:

- accepts POST /v1/chat/completions only, and rewrites "model" to the one configured, so the runner
  cannot choose a different (or pricier) model;
- leaves the benchmark's decoding settings (temperature, max_tokens, messages) untouched;
- on OpenRouter, pins the provider order and asks for exact cost (techniques from ripple-agent);
- retries transient upstream failures itself, because the runner turns any API error into an empty
  answer that would be scored as a model failure;
- logs every call (status, provider, tokens, exact cost, finish_reason) to a JSONL file;
- refuses further calls once a spending cap is reached.

Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import socket
import socketserver
import sys
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler

OPENROUTER_URL = "https://openrouter.ai/api/v1"
# ripple-agent measured (2026-11-14): PrimeIntellect sometimes truncates streamed tool calls and
# Together returned 404 with tools. Neither streams nor tools are used here, but keep the same
# order so provider behaviour matches the rest of the project; record who served every call.
PROVIDER_ORDER = ["GMICloud", "PrimeIntellect"]
RETRYABLE = {408, 409, 425, 429, 500, 502, 503, 504, 520, 522, 524, 529}


def build_upstream_body(body: dict, *, model: str, openrouter: bool, providers: list[str] | None,
                        fallbacks: bool = True) -> dict:
    """Return the body to send upstream: same decoding settings, model and routing fixed by us."""
    out = dict(body)
    out["model"] = model
    out.pop("stream", None)  # the runner does not stream; never let it switch that on
    if openrouter:
        out["usage"] = {"include": True}
        if providers:
            out["provider"] = {"order": list(providers), "allow_fallbacks": fallbacks}
        else:
            out.pop("provider", None)
    return out


def call_record(status: int, resp: dict | None, latency: float, attempts: int, error: str = "") -> dict:
    """Summarize one relayed call for the log."""
    rec = {"t": round(time.time(), 3), "status": status, "latency_s": round(latency, 3),
           "attempts": attempts}
    if error:
        rec["error"] = error[:500]
    if resp:
        usage = resp.get("usage") or {}
        choice = (resp.get("choices") or [{}])[0]
        msg = choice.get("message") or {}
        rec.update({
            "provider": resp.get("provider"),
            "prompt_tokens": usage.get("prompt_tokens"),
            "completion_tokens": usage.get("completion_tokens"),
            "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens"),
            "cost": usage.get("cost"),
            "finish_reason": choice.get("finish_reason"),
            "content_chars": len(msg.get("content") or ""),
        })
    return rec


class Relay:
    def __init__(self, *, base_url: str, key: str, model: str, openrouter: bool, providers: list[str] | None,
                 log_path: str, budget_usd: float, timeout: float = 600.0, retries: int = 6,
                 fallbacks: bool = True, abort_consecutive: int = 8, abort_window: int = 50,
                 abort_rate: float = 0.5):
        self.base_url = base_url.rstrip("/")
        self.key = key
        self.model = model
        self.openrouter = openrouter
        self.providers = providers
        self.log_path = log_path
        self.budget_usd = budget_usd
        self.timeout = timeout
        self.retries = retries
        self.fallbacks = fallbacks
        self.spent = 0.0
        self.lock = threading.Lock()
        # A dead endpoint must stop the run, not be scored: the runner turns every failed call into an
        # empty answer, which grades as a failed design. After `abort_consecutive` calls in a row fail
        # (each already retried), or more than `abort_rate` of the last `abort_window` calls fail, the
        # relay writes <log>.abort and refuses every later call; run.py watches for that file.
        self.abort_consecutive = abort_consecutive
        self.abort_window = abort_window
        self.abort_rate = abort_rate
        self.abort_path = log_path + ".abort"
        self.aborted = ""
        self.consecutive_failures = 0
        self.recent: list[bool] = []  # True = the call failed, newest last

    def over_budget(self) -> bool:
        with self.lock:
            return self.budget_usd > 0 and self.spent >= self.budget_usd

    def note_outcome(self, failed: bool, error: str = "") -> None:
        with self.lock:
            if self.aborted:
                return
            self.consecutive_failures = self.consecutive_failures + 1 if failed else 0
            self.recent = (self.recent + [failed])[-self.abort_window:] if self.abort_window > 0 else []
            reason = ""
            if self.abort_consecutive > 0 and self.consecutive_failures >= self.abort_consecutive:
                reason = f"{self.consecutive_failures} consecutive failed calls"
            elif (self.abort_window > 0 and len(self.recent) >= self.abort_window
                  and sum(self.recent) / len(self.recent) > self.abort_rate):
                reason = f"{sum(self.recent)} of the last {len(self.recent)} calls failed"
            if not reason:
                return
            self.aborted = f"{reason}; last error: {error[:300]}"
            with open(self.abort_path, "w", encoding="utf-8") as f:
                json.dump({"t": round(time.time(), 3), "reason": self.aborted}, f)

    def log(self, rec: dict) -> None:
        with self.lock:
            if isinstance(rec.get("cost"), (int, float)):
                self.spent += rec["cost"]
            rec["spent_total"] = round(self.spent, 6)
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")

    def forward(self, body: dict) -> tuple[int, bytes]:
        data = json.dumps(build_upstream_body(body, model=self.model, openrouter=self.openrouter,
                                              providers=self.providers, fallbacks=self.fallbacks)).encode()
        t0 = time.monotonic()
        last_err, status = "", 502
        for attempt in range(1, self.retries + 1):
            req = urllib.request.Request(self.base_url + "/chat/completions", data=data, method="POST",
                                         headers={"Authorization": f"Bearer {self.key}",
                                                  "Content-Type": "application/json"})
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as r:
                    raw = r.read()
                resp = json.loads(raw)
                if "choices" not in resp:  # OpenRouter can return 200 with an error object
                    raise ValueError(f"no choices in response: {raw[:300]!r}")
                self.log(call_record(200, resp, time.monotonic() - t0, attempt))
                self.note_outcome(False)
                return 200, raw
            except urllib.error.HTTPError as e:
                status, last_err = e.code, f"HTTP {e.code}: {e.read()[:300]!r}"
                if e.code not in RETRYABLE:
                    break
            except (urllib.error.URLError, TimeoutError, socket.timeout, ValueError, ConnectionError) as e:
                status, last_err = 502, f"{type(e).__name__}: {e}"
            time.sleep(min(60, 2 ** attempt))
        self.log(call_record(status, None, time.monotonic() - t0, attempt, last_err))
        self.note_outcome(True, last_err)
        return status, json.dumps({"error": {"message": last_err, "type": "relay_upstream_error"}}).encode()


def make_handler(relay: Relay):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *args):  # keep stderr quiet; the JSONL log is the record
            pass

        def _send(self, status: int, payload: bytes) -> None:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def do_GET(self):
            self._send(404, b'{"error":{"message":"not found"}}')

        def do_POST(self):
            if self.path.rstrip("/") not in ("/v1/chat/completions", "/chat/completions"):
                return self._send(404, b'{"error":{"message":"only /v1/chat/completions is relayed"}}')
            n = int(self.headers.get("Content-Length") or 0)
            if n <= 0 or n > 8 * 1024 * 1024:
                return self._send(400, b'{"error":{"message":"bad request size"}}')
            try:
                body = json.loads(self.rfile.read(n))
                assert isinstance(body, dict) and isinstance(body.get("messages"), list)
            except Exception:
                return self._send(400, b'{"error":{"message":"invalid JSON body"}}')
            if relay.aborted:
                relay.log({"t": round(time.time(), 3), "status": 503, "error": "relay aborted: " + relay.aborted})
                return self._send(503, b'{"error":{"message":"relay aborted: the endpoint is failing"}}')
            if relay.over_budget():
                relay.log({"t": round(time.time(), 3), "status": 402, "error": "budget exhausted"})
                return self._send(402, b'{"error":{"message":"relay budget exhausted"}}')
            self._send(*relay.forward(body))

        # BaseHTTPRequestHandler expects a (host, port) client address; a Unix socket gives ''.
        def address_string(self):
            return "unix"

    return Handler


class UnixHTTPServer(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
    daemon_threads = True


def read_key(path: str | None, env_var: str) -> str:
    if os.environ.get(env_var):
        return os.environ[env_var]
    if path and os.path.exists(os.path.expanduser(path)):
        return open(os.path.expanduser(path), encoding="utf-8").read().strip()
    sys.exit(f"no API key: set {env_var} or pass --key-file")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--socket", required=True)
    ap.add_argument("--log", required=True)
    ap.add_argument("--model", required=True, help="upstream model id, e.g. ricursiveai/ripple-65b-preview")
    ap.add_argument("--base-url", default=OPENROUTER_URL)
    ap.add_argument("--key-file", default="~/.openrouter_key")
    ap.add_argument("--key-env", default="OPENROUTER_API_KEY")
    ap.add_argument("--provider", action="append", help="OpenRouter provider order (repeatable)")
    ap.add_argument("--any-provider", action="store_true", help="let OpenRouter route freely")
    ap.add_argument("--no-fallbacks", action="store_true",
                    help="serve only from the listed providers (fail and retry rather than fall back)")
    ap.add_argument("--budget-usd", type=float, default=5.0, help="refuse calls after this spend (0 = no cap)")
    ap.add_argument("--abort-consecutive", type=int, default=8,
                    help="abort after this many failed calls in a row, each already retried (0 = never)")
    ap.add_argument("--abort-window", type=int, default=50, help="calls in the failure-rate window (0 = off)")
    ap.add_argument("--abort-rate", type=float, default=0.5,
                    help="abort when more than this share of the window's calls failed")
    a = ap.parse_args(argv)

    openrouter = "openrouter.ai" in a.base_url
    providers = None if a.any_provider else (a.provider or PROVIDER_ORDER)
    relay = Relay(base_url=a.base_url, key=read_key(a.key_file, a.key_env), model=a.model,
                  openrouter=openrouter, providers=providers if openrouter else None,
                  log_path=a.log, budget_usd=a.budget_usd, fallbacks=not a.no_fallbacks,
                  abort_consecutive=a.abort_consecutive, abort_window=a.abort_window, abort_rate=a.abort_rate)
    if os.path.exists(a.socket):
        os.unlink(a.socket)
    srv = UnixHTTPServer(a.socket, make_handler(relay))
    os.chmod(a.socket, 0o600)
    print(f"relay ready on {a.socket} -> {a.base_url} model={a.model}", flush=True)
    try:
        srv.serve_forever()
    finally:
        srv.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

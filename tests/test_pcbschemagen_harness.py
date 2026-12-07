"""Offline tests for the PCBSchemaGen harness: scoring math, relay behaviour, sandbox isolation.

No network and no API key. The sandbox test needs bwrap, prlimit and the venv from setup.sh, and is
skipped without them.
"""
import json
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

HARNESS = pathlib.Path(__file__).resolve().parents[1] / "benchmarks" / "pcbschemagen"
sys.path.insert(0, str(HARNESS))

import proxy  # noqa: E402
import run  # noqa: E402
import summarize  # noqa: E402


class TestScoring(unittest.TestCase):
    def test_pass_at_k_matches_unbiased_estimator(self):
        self.assertEqual(summarize.pass_at_k(15, 0, 5), 0.0)
        self.assertEqual(summarize.pass_at_k(15, 15, 5), 1.0)
        self.assertEqual(summarize.pass_at_k(15, 11, 5), 1.0)  # n - c < k
        self.assertAlmostEqual(summarize.pass_at_k(15, 1, 5), 5 / 15)
        self.assertAlmostEqual(summarize.pass_at_k(15, 1, 1), 1 / 15)

    def test_runner_failures_are_not_trials(self):
        rows = [{"task": "1", "status": "PASS"}, {"task": "1", "status": "FAIL"},
                {"task": "1", "status": "MISSING"}, {"task": "2", "status": "FAIL"}]
        t = summarize.per_task(rows)
        self.assertEqual((t[1]["n"], t[1]["c"]), (2, 1))
        self.assertEqual(t[1]["status"]["MISSING"], 1)
        self.assertEqual((t[2]["n"], t[2]["c"]), (1, 0))

    def test_tier_table_averages_over_tasks(self):
        tasks = {1: {"n": 15, "c": 15}, 2: {"n": 15, "c": 0}, 3: {"n": 15, "c": 3}}
        table = summarize.tier_table(tasks, {"1": "Easy", "2": "Easy", "3": "Hard"})
        self.assertAlmostEqual(table["Easy"]["pass@1"], 50.0)
        self.assertAlmostEqual(table["Hard"]["pass@1"], 20.0)
        self.assertAlmostEqual(table["All"]["pass@1"], 100 * (1 + 0 + 0.2) / 3)
        self.assertEqual(table["All"]["tasks"], 3)


class TestResumeChain(unittest.TestCase):
    def _run(self, root, name, rows, resumes=None):
        d = pathlib.Path(root) / name
        (d / "ws" / "task" / "feedback_runs" / "x").mkdir(parents=True)
        (d / "meta.json").write_text(json.dumps({"resumes": str(d.parent / resumes) if resumes else None}))
        with open(d / "ws" / "task" / "feedback_runs" / "x" / "summary.csv", "w") as f:
            f.write("task,status\n" + "".join(f"{t},{s}\n" for t, s in rows))
        return d

    def test_later_run_replaces_its_tasks_and_keeps_the_rest(self):
        with tempfile.TemporaryDirectory() as root:
            self._run(root, "a", [(1, "PASS"), (1, "PASS"), (2, "PASS"), (2, "MISSING")])
            b = self._run(root, "b", [(2, "FAIL"), (2, "FAIL")], resumes="a")
            chain = summarize.run_chain(b)
            self.assertEqual([d.name for d in chain], ["a", "b"])
            t = summarize.merged_tasks(chain)
            self.assertEqual((t[1]["n"], t[1]["c"]), (2, 2))   # untouched task kept from run a
            self.assertEqual((t[2]["n"], t[2]["c"]), (2, 0))   # task 2 comes only from run b
            self.assertNotIn("MISSING", t[2]["status"])


class TestUpstreamBody(unittest.TestCase):
    def test_decoding_kept_model_and_routing_fixed(self):
        body = {"model": "something-else", "messages": [{"role": "user", "content": "x"}],
                "temperature": 0.5, "max_tokens": 8192, "stream": True, "provider": {"order": ["Evil"]}}
        out = proxy.build_upstream_body(body, model="ricursiveai/ripple-65b-preview", openrouter=True,
                                        providers=["GMICloud", "PrimeIntellect"])
        self.assertEqual(out["model"], "ricursiveai/ripple-65b-preview")
        self.assertEqual((out["temperature"], out["max_tokens"]), (0.5, 8192))
        self.assertNotIn("stream", out)
        self.assertEqual(out["provider"], {"order": ["GMICloud", "PrimeIntellect"], "allow_fallbacks": True})
        self.assertEqual(out["usage"], {"include": True})

    def test_no_fallbacks_is_passed_through(self):
        out = proxy.build_upstream_body({"model": "m", "messages": []}, model="g", openrouter=True,
                                        providers=["OpenInference"], fallbacks=False)
        self.assertEqual(out["provider"], {"order": ["OpenInference"], "allow_fallbacks": False})

    def test_non_openrouter_gets_no_routing_fields(self):
        out = proxy.build_upstream_body({"model": "m", "messages": []}, model="ripple-lora", openrouter=False,
                                        providers=None)
        self.assertNotIn("provider", out)
        self.assertNotIn("usage", out)


class _Upstream(BaseHTTPRequestHandler):
    fail_first = 0
    seen = []

    def log_message(self, *a):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        type(self).seen.append((body, self.headers.get("Authorization")))
        if type(self).fail_first > 0:
            type(self).fail_first -= 1
            self.send_response(503)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        out = json.dumps({"choices": [{"message": {"content": "ok"}, "finish_reason": "stop"}],
                          "usage": {"prompt_tokens": 1, "completion_tokens": 1, "cost": 0.6},
                          "provider": "Fake"}).encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)


def _unix_post(sock_path, path, payload):
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect(sock_path)
    data = json.dumps(payload).encode()
    s.sendall(f"POST {path} HTTP/1.1\r\nHost: x\r\nContent-Type: application/json\r\n"
              f"Content-Length: {len(data)}\r\nConnection: close\r\n\r\n".encode() + data)
    raw = b""
    while chunk := s.recv(65536):
        raw += chunk
    s.close()
    head, _, body = raw.partition(b"\r\n\r\n")
    return int(head.split()[1]), body


class TestRelay(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.up = HTTPServer(("127.0.0.1", 0), _Upstream)
        threading.Thread(target=self.up.serve_forever, daemon=True).start()
        _Upstream.seen, _Upstream.fail_first = [], 0
        self.log = os.path.join(self.tmp, "calls.jsonl")
        self.relay = proxy.Relay(base_url=f"http://127.0.0.1:{self.up.server_port}/v1", key="sk-real",
                                 model="up/model", openrouter=False, providers=None, log_path=self.log,
                                 budget_usd=1.0, retries=3)
        self.sock = os.path.join(self.tmp, "r.sock")
        self.srv = proxy.UnixHTTPServer(self.sock, proxy.make_handler(self.relay))
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self._sleep = proxy.time.sleep
        proxy.time.sleep = lambda s: None  # no real backoff in tests

    def tearDown(self):
        proxy.time.sleep = self._sleep
        self.srv.shutdown()
        self.up.shutdown()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def body(self):
        return {"model": "chosen-by-runner", "messages": [{"role": "user", "content": "hi"}]}

    def test_retries_transient_errors_and_uses_real_key(self):
        _Upstream.fail_first = 2
        status, _ = _unix_post(self.sock, "/v1/chat/completions", self.body())
        self.assertEqual(status, 200)
        self.assertEqual(len(_Upstream.seen), 3)
        self.assertTrue(all(b["model"] == "up/model" and auth == "Bearer sk-real" for b, auth in _Upstream.seen))
        rec = json.loads(open(self.log).read().splitlines()[-1])
        self.assertEqual((rec["status"], rec["attempts"], rec["provider"]), (200, 3, "Fake"))

    def test_budget_cap_refuses_further_calls(self):
        self.assertEqual(_unix_post(self.sock, "/v1/chat/completions", self.body())[0], 200)
        self.assertEqual(_unix_post(self.sock, "/v1/chat/completions", self.body())[0], 200)  # spent 1.2 now
        self.assertEqual(_unix_post(self.sock, "/v1/chat/completions", self.body())[0], 402)
        self.assertEqual(len(_Upstream.seen), 2)

    def test_only_chat_completions_is_relayed(self):
        self.assertEqual(_unix_post(self.sock, "/v1/embeddings", self.body())[0], 404)
        self.assertEqual(_Upstream.seen, [])


WORK = HARNESS / ".work"


@unittest.skipUnless(shutil.which("bwrap") and shutil.which("prlimit") and (WORK / "venv" / "bin" / "python").exists(),
                     "needs bwrap, prlimit and the setup.sh venv")
class TestSandbox(unittest.TestCase):
    def test_no_network_no_home_only_the_bridge(self):
        tmp = pathlib.Path(tempfile.mkdtemp(dir=WORK))
        try:
            (tmp / "ws" / "task").mkdir(parents=True)
            (tmp / "relay").mkdir()
            (tmp / "ws" / "task" / "probe.py").write_text(
                "import os, socket, json\n"
                "r = {'env': sorted(os.environ), 'home': os.listdir(os.path.expanduser('~'))}\n"
                "r['real_home'] = os.listdir(%r)\n"
                "try:\n    socket.create_connection(('1.1.1.1', 443), timeout=3); r['net'] = 'open'\n"
                "except OSError:\n    r['net'] = 'blocked'\n"
                "s = socket.create_connection(('127.0.0.1', 18080), timeout=3); s.close(); r['bridge'] = 'up'\n"
                "print(json.dumps(r))\n" % str(pathlib.Path.home()))
            # A Unix listener stands in for the relay; the probe only needs the bridge to accept.
            sock = tmp / "relay" / "relay.sock"
            lst = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            lst.bind(str(sock))
            lst.listen(4)
            py = str(WORK / "venv" / "bin" / "python")
            cmd = run.bwrap_cmd(run_dir=tmp, venv=WORK / "venv", harness=HARNESS, sock_dir=tmp / "relay",
                                cpu_s=60, mem_gb=2,
                                inner=[py, "-I", str(HARNESS / "sandbox_entry.py"), "--socket", str(sock),
                                       "--", py, "probe.py"])
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            lst.close()
            self.assertEqual(out.returncode, 0, out.stderr)
            r = json.loads(out.stdout.strip().splitlines()[-1])
            self.assertEqual(r["net"], "blocked")
            self.assertEqual(r["bridge"], "up")
            self.assertNotIn("OPENROUTER_API_KEY", r["env"])
            self.assertFalse(any(n.startswith(".openrouter") or n == ".ssh" for n in r["real_home"]))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()

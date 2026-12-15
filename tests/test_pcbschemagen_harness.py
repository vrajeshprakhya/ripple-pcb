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


class TestDeadEndpointAbort(unittest.TestCase):
    """A dead endpoint stops the run (relay abort file -> run.py) instead of being scored."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.log = os.path.join(self.tmp, "calls.jsonl")
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def relay(self, **kw):
        return proxy.Relay(base_url="http://127.0.0.1:9/v1", key="k", model="m", openrouter=False,
                           providers=None, log_path=self.log, budget_usd=0, **kw)

    def test_consecutive_failures_trip_and_success_resets(self):
        r = self.relay(abort_consecutive=3, abort_window=0)
        for failed in (True, True, False, True, True):
            r.note_outcome(failed, "HTTP 404: workspace disabled")
        self.assertEqual(r.aborted, "")
        r.note_outcome(True, "HTTP 404: workspace disabled")
        self.assertIn("3 consecutive failed calls", r.aborted)
        self.assertIn("workspace disabled", json.loads(open(self.log + ".abort").read())["reason"])

    def test_failure_rate_over_window_trips(self):
        r = self.relay(abort_consecutive=0, abort_window=10, abort_rate=0.5)
        for i in range(10):
            r.note_outcome(i % 2 == 0)  # exactly 50%: not above the rate
        self.assertEqual(r.aborted, "")
        r.note_outcome(True)  # the oldest (failed) call leaves the window: still 5 of 10
        self.assertEqual(r.aborted, "")
        r.note_outcome(True)  # now 6 of 10 failed
        self.assertIn("6 of the last 10 calls failed", r.aborted)

    def test_aborted_relay_refuses_without_forwarding(self):
        up = HTTPServer(("127.0.0.1", 0), _Upstream)
        threading.Thread(target=up.serve_forever, daemon=True).start()
        self.addCleanup(up.shutdown)
        _Upstream.seen, _Upstream.fail_first = [], 100
        r = proxy.Relay(base_url=f"http://127.0.0.1:{up.server_port}/v1", key="k", model="m",
                        openrouter=False, providers=None, log_path=self.log, budget_usd=0, retries=1,
                        abort_consecutive=2, abort_window=0)
        sock = os.path.join(self.tmp, "r.sock")
        srv = proxy.UnixHTTPServer(sock, proxy.make_handler(r))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.shutdown)
        sleep, proxy.time.sleep = proxy.time.sleep, (lambda s: None)
        self.addCleanup(setattr, proxy.time, "sleep", sleep)
        body = {"model": "x", "messages": [{"role": "user", "content": "hi"}]}
        self.assertEqual(_unix_post(sock, "/v1/chat/completions", body)[0], 503)
        self.assertEqual(_unix_post(sock, "/v1/chat/completions", body)[0], 503)
        self.assertTrue(os.path.exists(self.log + ".abort"))
        n = len(_Upstream.seen)
        self.assertEqual(_unix_post(sock, "/v1/chat/completions", body)[0], 503)
        self.assertEqual(len(_Upstream.seen), n)  # refused at the relay, never forwarded
        self.assertIn("relay aborted", open(self.log).read().splitlines()[-1])

    def test_run_watched_stops_the_runner_on_abort(self):
        abort = pathlib.Path(self.tmp) / "calls.jsonl.abort"
        threading.Timer(0.5, lambda: abort.write_text(json.dumps({"reason": "8 consecutive failed calls"}))).start()
        t0 = time.time()
        rc, reason = run.run_watched([sys.executable, "-c", "import time; time.sleep(60)"],
                                     pathlib.Path(self.tmp) / "runner.log", abort, 120, poll_s=0.1)
        self.assertLess(time.time() - t0, 20)
        self.assertNotEqual(rc, 0)
        self.assertEqual(reason, "8 consecutive failed calls")

    def test_run_watched_healthy_run(self):
        rc, reason = run.run_watched([sys.executable, "-c", "print('ok')"], pathlib.Path(self.tmp) / "runner.log",
                                     pathlib.Path(self.tmp) / "none.abort", 60, poll_s=0.1)
        self.assertEqual((rc, reason), (0, ""))

    def test_run_watched_aborts_on_api_error_burst(self):
        logs = pathlib.Path(self.tmp) / "fb" / "run" / "full" / "p1" / "trial_1"
        logs.mkdir(parents=True)
        (logs / "run.log").write_text("ok\n")

        def burst():
            (logs / "run.log").write_text("API Error: Request timed out.\n" * 9)
        threading.Timer(0.5, burst).start()
        t0 = time.time()
        rc, reason = run.run_watched([sys.executable, "-c", "import time; time.sleep(60)"],
                                     pathlib.Path(self.tmp) / "runner.log", pathlib.Path(self.tmp) / "none.abort",
                                     120, poll_s=0.1, trial_logs=str(pathlib.Path(self.tmp) / "fb/*/*/p*/trial_*/run.log"),
                                     error_burst=8, scan_every_s=0.2)
        self.assertLess(time.time() - t0, 20)
        self.assertIn("9 'API Error' lines", reason)

    def test_bridge_failure_writes_abort_file_and_stops_command(self):
        import sandbox_entry
        abort = pathlib.Path(self.tmp) / "bridge.abort"

        def broken(*a):
            raise RuntimeError("can't start new thread")
        real, sandbox_entry._accept = sandbox_entry._accept, broken
        self.addCleanup(setattr, sandbox_entry, "_accept", real)
        lst = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        lst.bind(("127.0.0.1", 0))
        lst.listen(8)
        p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
        t = threading.Thread(target=sandbox_entry._serve, args=(lst, "/nonexistent.sock", str(abort), [p]))
        t.start()
        socket.create_connection(lst.getsockname(), timeout=5).close()
        t.join(timeout=10)
        self.assertIsNotNone(p.wait(timeout=10))
        self.assertIn("can't start new thread", json.loads(abort.read_text())["reason"])

    def test_bridge_carries_many_connections_and_closes_them(self):
        import sandbox_entry
        path = os.path.join(self.tmp, "up.sock")
        up = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        up.bind(path)
        up.listen(256)

        def echo():
            while True:
                try:
                    c, _ = up.accept()
                except OSError:
                    return
                def one(c=c):
                    data = b""
                    while not data.endswith(b"\n"):
                        data += c.recv(65536)
                    time.sleep(0.2)
                    c.sendall(b"pong:" + data)
                    c.close()
                threading.Thread(target=one, daemon=True).start()
        threading.Thread(target=echo, daemon=True).start()
        self.addCleanup(up.close)
        lst = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        lst.bind(("127.0.0.1", 0))
        lst.listen(256)
        port = lst.getsockname()[1]
        threading.Thread(target=sandbox_entry._serve, args=(lst, path, None, []), daemon=True).start()
        fds_before = len(os.listdir("/dev/fd"))
        big = b"x" * 300000 + b"\n"   # larger than one recv, so buffering is exercised
        results = []

        def client(i):
            c = socket.create_connection(("127.0.0.1", port), timeout=20)
            c.sendall(big if i % 10 == 0 else b"req%d\n" % i)
            c.shutdown(socket.SHUT_WR)
            data = b""
            while True:
                chunk = c.recv(65536)
                if not chunk:
                    break
                data += chunk
            c.close()
            results.append(data == b"pong:" + (big if i % 10 == 0 else b"req%d\n" % i))
        ts = [threading.Thread(target=client, args=(i,)) for i in range(100)]
        for t in ts:
            t.start()
        for t in ts:
            t.join(timeout=30)
        self.assertEqual((len(results), all(results)), (100, True))
        time.sleep(0.5)
        self.assertLessEqual(len(os.listdir("/dev/fd")), fds_before + 2)  # bridged sockets were closed
        self.assertEqual(threading.active_count() < 50, True)  # no thread per connection left behind

    def test_summarize_refuses_aborted_run(self):
        d = pathlib.Path(self.tmp) / "run"
        d.mkdir()
        (d / "meta.json").write_text(json.dumps({"aborted": "8 consecutive failed calls"}))
        self.assertEqual(summarize.main([str(d)]), 3)
        self.assertFalse((d / "scores.json").exists())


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

"""Run PCBSchemaGen's own refinement loop on one model, sandboxed, through the relay.

    python benchmarks/pcbschemagen/run.py --suite pcbbench --label ripple65b \\
        --model ricursiveai/ripple-65b-preview --task-ids 1,5 --trials 2 --budget-usd 1

What it does:
1. Copies the suite workspace made by setup.sh into a fresh run directory, so nothing a model's code
   writes can carry over between runs, and records hashes of the verifier and runner files.
2. Starts the relay (proxy.py) on a Unix socket; it alone holds the API key.
3. Runs framework/run_feedback_trials.py under bwrap: no network (only a loopback bridge to the
   relay), home directory hidden, environment cleared, CPU-time and memory limits per process.
4. Re-hashes the verifier files to catch tampering, then writes the scores with summarize.py.

Protocol defaults are the paper's (arXiv:2602.00510v2, Table 3): n=15 trials, T=4 calls (1 + 3
refinements), Thompson-sampling scheduler, UCA context, v2 verifier, full feedback. The base
temperature is the runner's default (0.5 in run_rex.py); the paper does not state it, so it is
recorded rather than chosen.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import glob
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import signal
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
WORK = pathlib.Path(os.environ.get("PCBSG_WORK", HERE / ".work"))
PORT = 18080
SUITE_DEFAULT_RANGE = {"pcbbench": "1-65", "ose": "101-265"}
HASHED = ("run_rex.py", "rex_domain.py", "rex_scheduler.py", "run_feedback_trials.py", "score_design.py",
          "context_assembler.py", "rule_trigger.py")
HASHED_DIRS = ("verification_v2", "topo")


def tree_hashes(task_dir: pathlib.Path) -> dict[str, str]:
    files = [task_dir / f for f in HASHED]
    for d in HASHED_DIRS:
        files += sorted((task_dir / d).glob("*.py"))
    files += [task_dir.parent / f for f in ("benchmark.tsv", "component.json", "kg_component.json", "kg.json")]
    return {str(p.relative_to(task_dir.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in files if p.exists()}


def python_prefix(venv_python: pathlib.Path) -> pathlib.Path:
    """The real interpreter behind a uv venv lives outside the venv; it must be visible in the sandbox."""
    real = venv_python.resolve()
    return real.parent.parent


def interpreter_links(venv: pathlib.Path) -> list[tuple[str, str]]:
    """Symlinked directories on the way from the venv to its interpreter, as (target, link) pairs.

    uv points the venv at a minor-version alias (cpython-3.12-...) that is itself a symlink to the
    patch-version install. Hiding the home directory hides the alias too, so it is recreated.
    """
    links = []
    p = pathlib.Path(os.readlink(venv / "bin" / "python"))
    for parent in p.parents:
        if parent.is_symlink():
            links.append((os.readlink(parent), str(parent)))
    return links


def bwrap_cmd(*, run_dir: pathlib.Path, venv: pathlib.Path, harness: pathlib.Path, sock_dir: pathlib.Path,
              cpu_s: int, mem_gb: int, inner: list[str]) -> list[str]:
    home = pathlib.Path.home()
    ro = [venv, python_prefix(venv / "bin" / "python"), harness]
    cmd = ["bwrap", "--die-with-parent", "--unshare-all", "--new-session",
           "--ro-bind", "/", "/",
           "--tmpfs", str(home),            # hides keys, ssh, other projects
           "--tmpfs", "/tmp", "--dev", "/dev", "--proc", "/proc"]
    for p in ro:
        cmd += ["--ro-bind", str(p), str(p)]
    for target, link in interpreter_links(venv):
        cmd += ["--symlink", target, link]
    cmd += ["--bind", str(run_dir), str(run_dir),
            "--bind", str(sock_dir), str(sock_dir),
            "--chdir", str(run_dir / "ws" / "task"),
            "--clearenv",
            "--setenv", "HOME", "/tmp",
            "--setenv", "PATH", f"{venv}/bin:/usr/bin:/bin",
            "--setenv", "LANG", "C.UTF-8",
            "--setenv", "PYTHONDONTWRITEBYTECODE", "1",
            "--setenv", "OPENAI_API_KEY", "sk-relay-placeholder",  # the relay ignores it
            "--setenv", "KICAD_SYMBOL_DIR", "/usr/share/kicad/symbols",
            "--setenv", "PCBSCHEMAGEN_BASE_DIR", str(run_dir / "ws")]
    # prlimit applies per process and is inherited, so it also binds the code each model writes.
    cmd += ["prlimit", f"--cpu={cpu_s}", f"--as={mem_gb * 1024 ** 3}", f"--fsize={2 * 1024 ** 3}", "--"]
    return cmd + inner


def api_errors(trial_logs: str) -> int:
    """'API Error' lines the runner has written across all trial logs so far."""
    n = 0
    for f in glob.glob(trial_logs):
        try:
            n += pathlib.Path(f).read_text(errors="replace").count("API Error")
        except OSError:
            pass
    return n


def run_watched(cmd: list[str], log_path: pathlib.Path, abort_file: pathlib.Path, timeout_s: float,
                poll_s: float = 5.0, trial_logs: str | None = None, error_burst: int = 8,
                burst_window_s: float = 600.0, scan_every_s: float = 30.0) -> tuple[int, str]:
    """Run the sandbox; stop it early if the relay or the sandbox bridge writes the abort file, or if
    the trial logs gain `error_burst` 'API Error' lines within `burst_window_s` -- a failure the relay
    never sees (the request did not reach it) still stops the run. Returns (exit code, abort reason)."""
    with open(log_path, "w") as log:
        p = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
        deadline = time.time() + timeout_s
        reason = ""
        seen: list[tuple[float, int]] = []  # (time, cumulative API Error count)
        next_scan = time.time() + scan_every_s
        while p.poll() is None:
            if trial_logs and error_burst > 0 and time.time() >= next_scan:
                now, n = time.time(), api_errors(trial_logs)
                seen = [(t, c) for t, c in seen if now - t <= burst_window_s] + [(now, n)]
                if n - seen[0][1] >= error_burst:
                    reason = (f"{n - seen[0][1]} 'API Error' lines in the trial logs within "
                              f"{now - seen[0][0]:.0f}s: calls are failing before or after the relay")
                next_scan = now + scan_every_s
            if reason:
                pass
            elif abort_file.exists():
                try:
                    reason = json.loads(abort_file.read_text()).get("reason") or "relay aborted"
                except (OSError, ValueError):
                    reason = "relay aborted"
            elif time.time() > deadline:
                reason = f"timeout after {timeout_s:.0f}s"
            if reason:
                p.send_signal(signal.SIGTERM)  # bwrap --die-with-parent takes the sandbox down with it
                try:
                    p.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    p.kill()
                    p.wait()
                break
            time.sleep(poll_s)
        if not reason and abort_file.exists():  # tripped on the last calls of a run that then ended
            reason = json.loads(abort_file.read_text()).get("reason") or "relay aborted"
        return p.returncode, reason


def resume_tasks(a, ws: pathlib.Path) -> list[int]:
    """Tasks of the earlier run (chain) that do not yet have a.trials finished trials."""
    import summarize
    old = json.loads((a.resume / "meta.json").read_text())
    if old.get("aborted"):
        sys.exit(f"{a.resume.name} was aborted ({old['aborted']}); its trials after the endpoint failed are "
                 "not real results, so it cannot be resumed. Start a fresh run.")
    mismatch = {k: (old.get(k), v) for k, v in
                {"label": a.label, "suite": a.suite, "upstream_model": a.model, "base_url": a.base_url}.items()
                if old.get(k) != v}
    ra = old["runner_args"]
    if int(ra[ra.index("--trials") + 1]) != a.trials:
        mismatch["trials"] = (ra[ra.index("--trials") + 1], a.trials)
    if mismatch:
        sys.exit(f"--resume must repeat the original arm's settings; differs: {mismatch}")
    done = {t: d for t, d in summarize.merged_tasks(summarize.run_chain(a.resume)).items() if d["n"] >= a.trials}
    return [t for t in summarize.expected_tasks(ra[1], ws / "benchmark.tsv") if t not in done]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--suite", choices=sorted(SUITE_DEFAULT_RANGE), required=True)
    ap.add_argument("--label", required=True, help="short name for this arm, e.g. ripple65b-frozen")
    ap.add_argument("--model", required=True, help="upstream model id")
    ap.add_argument("--base-url", default="https://openrouter.ai/api/v1")
    ap.add_argument("--key-file", default="~/.openrouter_key")
    ap.add_argument("--key-env", default="OPENROUTER_API_KEY")
    ap.add_argument("--provider", action="append", help="OpenRouter provider order (default GMICloud, PrimeIntellect)")
    ap.add_argument("--any-provider", action="store_true")
    ap.add_argument("--no-fallbacks", action="store_true", help="only the listed providers may serve")
    ap.add_argument("--task-range")
    ap.add_argument("--task-ids")
    ap.add_argument("--trials", type=int, default=15, help="paper: 15")
    ap.add_argument("--num-of-retry", type=int, default=3, help="paper: 3 (T=4 calls)")
    ap.add_argument("--temperature", type=float, default=None, help="default: runner's own (0.5)")
    ap.add_argument("--parallel-threads", type=int, default=4)
    ap.add_argument("--budget-usd", type=float, required=True, help="relay refuses calls past this spend")
    ap.add_argument("--cpu-seconds", type=int, default=1800, help="CPU-time limit per process")
    ap.add_argument("--mem-gb", type=int, default=4, help="address-space limit per process")
    ap.add_argument("--timeout-hours", type=float, default=24)
    ap.add_argument("--abort-consecutive", type=int, default=8,
                    help="relay aborts the run after this many failed calls in a row (0 = never)")
    ap.add_argument("--abort-window", type=int, default=50)
    ap.add_argument("--abort-api-errors", type=int, default=8,
                    help="abort when the trial logs gain this many 'API Error' lines within 10 min (0 = never)")
    ap.add_argument("--abort-rate", type=float, default=0.5,
                    help="relay aborts when more than this share of the last --abort-window calls failed")
    ap.add_argument("--resume", type=pathlib.Path,
                    help="earlier run dir of the same arm: rerun only its tasks with fewer than --trials "
                         "finished trials; summarize.py then merges the chain")
    a = ap.parse_args(argv)

    venv = WORK / "venv"
    ws_src = WORK / f"ws_{a.suite}"
    if not (venv / "bin" / "python").exists() or not ws_src.is_dir():
        sys.exit("run benchmarks/pcbschemagen/setup.sh first")
    if shutil.which("bwrap") is None or shutil.which("prlimit") is None:
        sys.exit("bwrap and prlimit are required for isolation")

    if a.resume:
        todo = resume_tasks(a, ws_src)
        if not todo:
            print(f"nothing to resume: every task in {a.resume} has {a.trials} finished trials")
            return subprocess.call([sys.executable, "-I", str(HERE / "summarize.py"), str(a.resume)])
        a.task_ids, a.task_range = ",".join(map(str, todo)), None
        print(f"resuming {a.resume.name}: rerunning {len(todo)} unfinished tasks from scratch: {a.task_ids}", flush=True)

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = WORK / "runs" / f"{a.label}_{a.suite}_{stamp}"
    shutil.copytree(ws_src, run_dir / "ws", symlinks=True)
    # AF_UNIX paths are capped at 108 bytes, so the socket lives in a short private temp dir (mode 700).
    sock_dir = pathlib.Path(tempfile.mkdtemp(prefix="pcbsg-"))
    sock = sock_dir / "relay.sock"
    task_dir = run_dir / "ws" / "task"
    before = tree_hashes(task_dir)

    src = WORK / "src"
    commit = subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    runner_args = ["--task-range" if not a.task_ids else "--task-ids", a.task_ids or a.task_range or SUITE_DEFAULT_RANGE[a.suite],
                   "--trials", str(a.trials), "--num-of-retry", str(a.num_of_retry),
                   "--model", a.label, "--base-url", f"http://127.0.0.1:{PORT}/v1",
                   "--scheduler", "rex", "--context-mode", "uca", "--verification", "v2",
                   "--component-info-mode", "kg+component", "--feedbacks", "full",
                   "--parallel-threads", str(a.parallel_threads), "--keep-trials"]
    if a.temperature is not None:
        runner_args += ["--temperature", str(a.temperature)]
    meta = {"label": a.label, "suite": a.suite, "upstream_model": a.model, "base_url": a.base_url,
            "providers": (None if a.any_provider or "openrouter.ai" not in a.base_url
                          else (a.provider or ["GMICloud", "PrimeIntellect"])),
            "pcbschemagen_commit": commit, "runner_args": runner_args,
            "temperature": a.temperature if a.temperature is not None else "runner default (0.5)",
            "provider_fallbacks": not a.no_fallbacks, "budget_usd": a.budget_usd, "started": stamp, "verifier_hashes": before,
            "resumes": str(a.resume.resolve()) if a.resume else None}
    (run_dir / "meta.json").write_text(json.dumps(meta, indent=2))

    relay_log = run_dir / "relay_calls.jsonl"
    relay_cmd = [sys.executable, "-I", str(HERE / "proxy.py"), "--socket", str(sock), "--log", str(relay_log),
                 "--model", a.model, "--base-url", a.base_url, "--key-file", a.key_file, "--key-env", a.key_env,
                 "--budget-usd", str(a.budget_usd), "--abort-consecutive", str(a.abort_consecutive),
                 "--abort-window", str(a.abort_window), "--abort-rate", str(a.abort_rate)]
    for p in a.provider or []:
        relay_cmd += ["--provider", p]
    if a.any_provider:
        relay_cmd.append("--any-provider")
    if a.no_fallbacks:
        relay_cmd.append("--no-fallbacks")
    relay = subprocess.Popen(relay_cmd, stdout=subprocess.PIPE, text=True)
    try:
        ready = relay.stdout.readline()
        if "relay ready" not in ready:
            sys.exit(f"relay failed to start: {ready!r}")

        abort_file = pathlib.Path(str(relay_log) + ".abort")
        inner = [str(venv / "bin" / "python"), "-I", str(HERE / "sandbox_entry.py"), "--socket", str(sock),
                 "--port", str(PORT), "--abort-file", str(abort_file), "--", str(venv / "bin" / "python"), "run_feedback_trials.py", *runner_args]
        cmd = bwrap_cmd(run_dir=run_dir, venv=venv, harness=HERE, sock_dir=sock_dir,
                        cpu_s=a.cpu_seconds, mem_gb=a.mem_gb, inner=inner)
        print(f"run dir: {run_dir}", flush=True)
        t0 = time.time()
        rc, aborted = run_watched(cmd, run_dir / "runner.log", abort_file, a.timeout_hours * 3600,
                                  trial_logs=str(task_dir / "feedback_runs" / "*" / "*" / "p*" / "trial_*" / "run.log"),
                                  error_burst=a.abort_api_errors)
        print(f"runner exit {rc} after {time.time() - t0:.0f}s", flush=True)
    finally:
        relay.terminate()
        relay.wait(timeout=10)
        shutil.rmtree(sock_dir, ignore_errors=True)

    after = tree_hashes(task_dir)
    changed = sorted(k for k in before if after.get(k) != before[k])
    meta.update({"runner_exit": rc, "verifier_files_changed": changed,
                 "finished": dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")})
    if aborted:
        meta["aborted"] = aborted
    (run_dir / "meta.json").write_text(json.dumps(meta, indent=2))
    if aborted:
        print(f"ABORTED, NOT SCORED: {aborted}. The run directory is kept for diagnosis; "
              "start a fresh run once the endpoint is healthy.", flush=True)
        return 3
    if changed:
        print(f"WARNING: verifier/runner files changed during the run: {changed}. Results are not trustworthy.")

    return subprocess.call([sys.executable, "-I", str(HERE / "summarize.py"), str(run_dir)]) or rc


if __name__ == "__main__":
    raise SystemExit(main())

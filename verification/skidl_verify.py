"""Verification gate for SKiDL designs: build, part resolution, ERC, structure, SPICE.

verify(code, tests) runs the code in a separate Python process (skidl_harness.py), then checks
the extracted netlist against the task's tests in this process. The result carries a pass flag, the
first failing stage, every check, and a plain-text feedback string in the style a refinement loop
gives the model.

Stages, in order; a design passes only if all pass:
  build      the code runs and every Part() resolves in the pinned KiCad 9 symbol libraries
  erc        SKiDL ERC reports no errors or warnings (net merges, undriven power pins, ...)
  structure  required parts and named nets exist, every non-NC pin is connected, no non-port net
             has a single pin, required pin-to-net connections hold, required components sit
             between the right nets with values in range
  spice      every testbench case simulates and every measurement is in range

Model-written code is untrusted: on Linux, pass sandbox=True to run the harness under bwrap with
no network and a hidden home directory. Without bwrap only a timeout and a temp cwd apply.
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

from verification import spice

HERE = pathlib.Path(__file__).resolve().parent
HARNESS = HERE / "skidl_harness.py"


def symbol_dir() -> str:
    d = os.environ.get("RIPPLE_KICAD_SYMBOLS") or os.environ.get("KICAD9_SYMBOL_DIR")
    if not d or not os.path.isdir(d):
        raise RuntimeError("set RIPPLE_KICAD_SYMBOLS to a KiCad 9 symbol library checkout "
                           "(see synthetic/skidl/README.md)")
    return d


def _python() -> str:
    return os.environ.get("RIPPLE_SKIDL_PYTHON", sys.executable)


def _cache_dir() -> str:
    # skidl imports matplotlib, which spends ~20 s building a font cache in a fresh HOME.
    d = os.environ.get("RIPPLE_SKIDL_CACHE") or os.path.join(pathlib.Path.home(), ".cache", "ripple-skidl")
    os.makedirs(d, exist_ok=True)
    return d


def _bwrap(cmd: list[str], work: str, cache: str) -> list[str]:
    home = str(pathlib.Path.home())
    return ["bwrap", "--die-with-parent", "--unshare-all", "--new-session", "--ro-bind", "/", "/",
            "--tmpfs", home, "--tmpfs", "/tmp", "--dev", "/dev", "--proc", "/proc",
            "--bind", work, work, "--bind", cache, cache, "--chdir", work, "--clearenv",
            "--setenv", "HOME", work, "--setenv", "MPLCONFIGDIR", cache, "--setenv", "PATH", "/usr/bin:/bin", *cmd]


def run_harness(code: str, timeout: int = 60, sandbox: bool = False, extra_libs: tuple = ()) -> dict:
    with tempfile.TemporaryDirectory(prefix="skv-") as work:
        src, out = os.path.join(work, "candidate.py"), os.path.join(work, "out.json")
        with open(src, "w") as f:
            f.write(code)
        cmd = [_python(), "-I", str(HARNESS), src, out, symbol_dir(), *map(os.path.abspath, extra_libs)]
        cache = _cache_dir()
        env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": work,
               "PYTHONDONTWRITEBYTECODE": "1", "MPLCONFIGDIR": cache}
        if sandbox:
            if shutil.which("bwrap") is None:
                raise RuntimeError("sandbox=True needs bwrap (Linux)")
            cmd = _bwrap(cmd, work, cache)
        try:
            subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=work, env=env)
        except subprocess.TimeoutExpired:
            return {"stage": "build", "error": {"type": "Timeout", "message": f"exceeded {timeout}s"}}
        if not os.path.exists(out):
            return {"stage": "build", "error": {"type": "Crash", "message": "harness wrote no result"}}
        with open(out) as f:
            return json.load(f)


_PORT_OK = re.compile(r"^(Only one pin \(.*\) attached to net|No drivers for net|"
                      r"Insufficient drive current on net) (\S+?)(\.| for |$)")


def _external(msg: str, ports: set) -> bool:
    """A port net connects off-board, so one pin and no on-board driver are expected there."""
    m = _PORT_OK.match(msg)
    return bool(m) and m.group(2) in ports


def _net_of(netlist, ref):
    return spice.resolve(netlist, ref)


def _parts_between(netlist, kind, a, b):
    hits = []
    for p in netlist["parts"]:
        if p["name"] != kind or len(p["pins"]) != 2:
            continue
        nets = {p["pins"][0]["net"], p["pins"][1]["net"]}
        if nets == {a, b}:
            hits.append(p)
    return hits


def check_structure(netlist: dict, tests: dict) -> list[dict]:
    checks = []

    def add(name, ok, detail=""):
        checks.append({"check": name, "pass": bool(ok), "detail": detail})

    ports = set(tests.get("ports", []))
    names = {n["name"] for n in netlist["nets"]}
    for port in sorted(ports):
        add(f"net {port} exists", port in names,
            "" if port in names else f"no net named {port}; it may have been merged into another net")

    for req in tests.get("parts", []):
        n = sum(1 for p in netlist["parts"] if p["name"] == req["name"]
                and (not req.get("lib") or p["lib"] == req["lib"]))
        want = req.get("min", 1)
        add(f"{req.get('lib', '')}:{req['name']} x{want}", n >= want, f"found {n}")

    floating = [f"{p['ref']} pin {pin['num']} ({pin['name']})" for p in netlist["parts"]
                for pin in p["pins"] if pin["net"] is None and pin["func"] != "NOCONNECT"]
    add("no unconnected pins", not floating, ", ".join(floating[:8]))

    singles = [n["name"] for n in netlist["nets"] if len(n["pins"]) == 1 and n["name"] not in ports]
    add("no single-pin internal nets", not singles, ", ".join(singles[:8]))

    for c in tests.get("connections", []):
        got, want = _net_of(netlist, c["pin"]), _net_of(netlist, c["net"]) or c["net"]
        add(f"{c['pin'][4:]} on {c['net']}", got is not None and got == want,
            f"it is on {got}" if got else "pin or part missing")

    for c in tests.get("between", []):
        a, b = _net_of(netlist, c["a"]), _net_of(netlist, c["b"])
        label = f"{c['kind']} between {c['a'].replace('pin:', '')} and {c['b'].replace('pin:', '')}"
        if a is None or b is None or a == b:
            add(label, False, "one of the nets is missing or they are shorted together")
            continue
        parts = _parts_between(netlist, c["kind"], a, b)
        vals = [spice.parse_value(p["value"]) or 0 for p in parts]
        total = sum(vals) if c["kind"] == "C" else (1 / sum(1 / v for v in vals if v) if any(vals) else 0)
        ok = bool(parts) and c.get("min", 0) <= total <= c.get("max", float("inf"))
        add(label, ok, f"found {len(parts)} part(s), effective value {total:.4g}"
            f" (want {c.get('min', 0):.4g} to {c.get('max', float('inf')):.4g})")
    return checks


def verify(code: str, tests: dict, sandbox: bool = False, timeout: int = 60) -> dict:
    res = run_harness(code, timeout=timeout, sandbox=sandbox)
    report = {"pass": False, "stage": None, "checks": [], "netlist": res.get("netlist")}
    if res.get("error"):
        err = res["error"]
        stage = "build"
        if any(k in err.get("message", "") for k in ("Unable to find part", "Can't open file")):
            stage = "part_resolution"
        report.update(stage=stage, checks=[{"check": stage, "pass": False,
                                            "detail": f"{err['type']}: {err['message']}"
                                                      + (f" (line {err['line']})" if err.get("line") else "")}])
        return _finish(report)
    erc = [r for r in res.get("erc", []) if not _external(r[1], set(tests.get("ports", [])))]
    report["checks"].append({"check": "ERC clean", "pass": not erc,
                             "detail": "; ".join(f"{lvl}: {msg}" for lvl, msg in erc[:6])})
    if erc:
        report["stage"] = "erc"
        return _finish(report)
    structure = check_structure(res["netlist"], tests)
    report["checks"] += structure
    if not all(c["pass"] for c in structure):
        report["stage"] = "structure"
        return _finish(report)
    for i, case in enumerate(tests.get("spice", [])):
        out = spice.run_case(res["netlist"], case)
        name = case.get("name", f"case {i + 1}")
        if out["error"]:
            report["checks"].append({"check": f"SPICE {name}", "pass": False, "detail": out["error"]})
        for r in out["results"]:
            v = "n/a" if r["value"] is None else f"{r['value']:.4g}"
            report["checks"].append({"check": f"SPICE {name}: {r['what']}", "pass": r["pass"],
                                     "detail": f"measured {v}, want {r['min']:.4g} to {r['max']:.4g}"})
        if not out["ok"]:
            report["stage"] = "spice"
            return _finish(report)
    report["pass"] = True
    return _finish(report)


def _finish(report: dict) -> dict:
    failed = [c for c in report["checks"] if not c["pass"]]
    if report["pass"]:
        report["feedback"] = "All checks passed."
    else:
        lines = [f"Verification failed at stage: {report['stage']}."]
        lines += [f"- {c['check']}: {c['detail']}".rstrip(": ") for c in failed]
        report["feedback"] = "\n".join(lines)
    return report

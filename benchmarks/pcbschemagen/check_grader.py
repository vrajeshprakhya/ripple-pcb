"""Check that this machine's verifier scores the hand-written fixtures as the reference machine did.

    python3 benchmarks/pcbschemagen/check_grader.py

The verifier depends on SKiDL, the KiCad symbol libraries and the pinned PCBSchemaGen code; a
different install could change rewards silently. These are our own fixtures (not model output), so
they are scored directly, outside the sandbox. Expected rewards were recorded on 2026-12-07 with
Ubuntu 26.04, kicad-symbols 9.0.7-1, skidl 2.2.0 and PCBSchemaGen a4bf0b6.
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE / ".work"
EXPECTED = {  # fixture -> (passed, reward) on PCBBench task 1
    "task1_divider_good.py": (True, 1.0),
    "task1_divider_shorted.py": (True, 1.0),     # the published verifier does not check divider function
    "task1_output_grounded.py": (True, 1.0),     # likewise
    "task1_syntax_error.py": (False, 0.1),
    "task1_unknown_part.py": (False, 0.3),
}


def main() -> int:
    py = WORK / "venv" / "bin" / "python"
    task_dir = WORK / "ws_pcbbench" / "task"
    if not py.exists() or not task_dir.is_dir():
        sys.exit("run benchmarks/pcbschemagen/setup.sh first")
    bad = 0
    for name, (want_pass, want_reward) in EXPECTED.items():
        out = subprocess.run([str(py), "score_design.py", "--task_id", "1", str(HERE / "fixtures" / name)],
                             cwd=task_dir, capture_output=True, text=True, timeout=600).stdout
        passed = re.search(r"^passed: (\w+)", out, re.M)
        reward = re.search(r"^reward: ([\d.]+)", out, re.M)
        got = (passed and passed.group(1) == "True", float(reward.group(1)) if reward else None)
        ok = got == (want_pass, want_reward)
        bad += not ok
        print(f"{'ok  ' if ok else 'DIFF'} {name}: got passed={got[0]} reward={got[1]}, expected {want_pass} {want_reward}")
    print("grader matches the reference machine" if not bad else f"{bad} fixture(s) differ: do not compare results across machines")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())

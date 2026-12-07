"""Independent RC filter pilot tasks; not a full PCB dataset."""
import argparse
import json
import math
import random

def generate(count, seed):
    rng = random.Random(seed)
    for i in range(count):
        r = rng.choice([1000, 2200, 4700, 10000])
        c = rng.choice([1e-9, 10e-9, 100e-9, 1e-6])
        fc = 1 / (2 * math.pi * r * c)
        yield {"id": f"rc-{seed}-{i}", "family": "rc_lowpass",
               "prompt": f"Design an unloaded passive RC low-pass filter with cutoff {fc:.6g} Hz and resistance {r} ohms.",
               "reference": {"r_ohm": r, "c_f": c},
               "tests": {"cutoff_hz": fc, "gain_at_cutoff_db": -3.0103},
               "provenance": "analytic independent template"}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--count", type=int, default=20)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--output", default="tasks.jsonl")
    a = p.parse_args()
    with open(a.output, "w") as f:
        for task in generate(a.count, a.seed):
            f.write(json.dumps(task) + "\n")

if __name__ == "__main__":
    main()

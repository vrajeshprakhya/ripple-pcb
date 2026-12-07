"""Analytic pilot verifier; SPICE integration is future work."""
import math

def score(task, candidate):
    try:
        r = float(candidate["r_ohm"])
        c = float(candidate["c_f"])
        if not all(math.isfinite(v) and v > 0 for v in (r, c)):
            return 0.0
        target = task["tests"]["cutoff_hz"]
        expected_r = task["reference"]["r_ohm"]
        cutoff = 1 / (2 * math.pi * r * c)
        return float(abs(cutoff / target - 1) <= 0.05 and abs(r / expected_r - 1) <= 0.01)
    except (KeyError, ValueError, TypeError, OverflowError, ZeroDivisionError):
        return 0.0

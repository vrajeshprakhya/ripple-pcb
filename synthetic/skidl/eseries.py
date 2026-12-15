"""IEC 60063 preferred values and SI formatting for part values."""
import math

E6 = [1.0, 1.5, 2.2, 3.3, 4.7, 6.8]
E12 = [1.0, 1.2, 1.5, 1.8, 2.2, 2.7, 3.3, 3.9, 4.7, 5.6, 6.8, 8.2]
E24 = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0,
       3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 6.8, 7.5, 8.2, 9.1]


def values(series, lo, hi):
    out = []
    for dec in range(math.floor(math.log10(lo)) - 1, math.ceil(math.log10(hi)) + 1):
        for m in series:
            v = _clean(m * 10 ** dec)
            if lo * (1 - 1e-9) <= v <= hi * (1 + 1e-9):
                out.append(v)
    return sorted(set(out))


def _clean(v):
    return float(f"{v:.6g}")


def nearest(x, series):
    dec = math.floor(math.log10(x))
    cands = [m * 10 ** d for d in (dec - 1, dec, dec + 1) for m in series]
    return _clean(min(cands, key=lambda v: abs(math.log(v / x))))


def ceil_to(x, series):
    dec = math.floor(math.log10(x))
    return _clean(min(m * 10 ** d for d in (dec, dec + 1) for m in series if m * 10 ** d >= x * (1 - 1e-9)))


PREFIX = [(1e6, "M"), (1e3, "k"), (1, ""), (1e-3, "m"), (1e-6, "u"), (1e-9, "n"), (1e-12, "p")]


def fmt(v, unit=""):
    """4700 -> '4.7k', 1e-7 + 'F' -> '100nF'."""
    for scale, p in PREFIX:
        if abs(v) >= scale * (1 - 1e-9):
            num = v / scale
            s = f"{num:.3g}"
            if "e" in s:
                s = f"{num:.0f}"
            return f"{s}{p}{unit}"
    return f"{v:.3g}{unit}"


def human(v, unit):
    """For prompts: 4700, 'Ω' -> '4.7 kΩ'; 3.3, 'V' -> '3.3 V'."""
    s = fmt(v)
    num = s.rstrip("MkmunpµG")
    pre = s[len(num):].replace("u", "µ")
    return f"{num} {pre}{unit}"

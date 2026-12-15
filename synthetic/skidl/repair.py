"""Repair trajectories (step 3): break a verified design on purpose, keep it only if the verifier
catches the break, and pair (broken code + verifier feedback) with the original fixed code.

Mutations act on the code in the fixed style families.Code writes (one Part per line, one
"net += part[pin]" per line), so each is one small edit of the kind models make:

  wrong_value     scale a part value (x10, /10, x2.2, /2.2)
  swap_pins       swap two pins of one part (reversed LED, regulator in/out swapped, D/S swapped)
  short_to_gnd    tie a non-ground net to GND
  drop_part       delete a part and its connections
  unknown_part    misspell the symbol name, so part resolution fails
  disconnect_pin  delete one connection, leaving a pin floating
"""
from __future__ import annotations

import re

from synthetic.skidl.eseries import fmt
from verification.spice import parse_value

PART_RE = re.compile(r'^(\w+) = Part\("([^"]+)", "([^"]+)"(.*)\)$')
CONN_RE = re.compile(r"^(\w+) \+= (\w+)\[(.+)\]$")
MUTATIONS = ("wrong_value", "swap_pins", "short_to_gnd", "drop_part", "unknown_part", "disconnect_pin")


def _parse(code):
    lines = code.split("\n")
    parts = {m.group(1): (i, m) for i, l in enumerate(lines) if (m := PART_RE.match(l))}
    conns = [(i, m) for i, l in enumerate(lines) if (m := CONN_RE.match(l))]
    nets = [m.group(1) for l in lines if (m := re.match(r'^(\w+) = Net\("([^"]+)"\)$', l))]
    return lines, parts, conns, nets


def mutate(code, kind, rng):
    """Returns (new_code, description) or None if this mutation does not apply."""
    lines, parts, conns, nets = _parse(code)
    if kind == "wrong_value":
        cands = [(v, i, m) for v, (i, m) in parts.items() if 'value="' in m.group(4) and m.group(3) in ("R", "C", "L")]
        if not cands:
            return None
        v, i, m = rng.choice(cands)
        old = re.search(r'value="([^"]+)"', m.group(4)).group(1)
        x = parse_value(old)
        unit = "" if m.group(3) == "R" else ("F" if m.group(3) == "C" else "H")
        f = rng.choice([10, 0.1, 2.2, 1 / 2.2])
        new = fmt(x * f, unit)
        lines[i] = lines[i].replace(f'value="{old}"', f'value="{new}"')
        return "\n".join(lines), f"{v} value {old} -> {new}"
    if kind == "swap_pins":
        by_part = {}
        for i, m in conns:
            by_part.setdefault(m.group(2), []).append((i, m))
        cands = [(p, cs) for p, cs in by_part.items() if len({m.group(3) for _, m in cs}) >= 2
                 and parts.get(p) and parts[p][1].group(3) not in ("R", "C", "L")]
        if not cands:
            return None
        p, cs = rng.choice(cands)
        pool = [c for c in cs if c[1].group(1) != "NC"]
        if len(pool) < 2:
            return None
        (i1, m1), (i2, m2) = rng.sample(pool, 2)
        if m1.group(3) == m2.group(3):
            return None
        lines[i1] = f"{m1.group(1)} += {p}[{m2.group(3)}]"
        lines[i2] = f"{m2.group(1)} += {p}[{m1.group(3)}]"
        return "\n".join(lines), f"swapped {p} pins {m1.group(3)} and {m2.group(3)}"
    if kind == "short_to_gnd":
        if "gnd" not in nets:
            return None
        cands = [n for n in nets if n != "gnd"]
        n = rng.choice(cands)
        last = max(i for i, _ in conns)
        lines.insert(last + 1, f"{n} += gnd")
        return "\n".join(lines), f"shorted {n} to gnd"
    if kind == "drop_part":
        if len(parts) < 2:
            return None
        v = rng.choice(sorted(parts))
        keep = [l for j, l in enumerate(lines) if j != parts[v][0] and not re.search(rf"\b{v}\[", l)]
        return "\n".join(keep), f"removed {v} ({parts[v][1].group(3)})"
    if kind == "unknown_part":
        v = rng.choice(sorted(parts))
        i, m = parts[v]
        name = m.group(3)
        bad = rng.choice([name.replace("-", ""), name.replace(".", ""), name + "X", name[:-1]]) \
            if len(name) > 2 else {"R": "Resistor", "C": "Capacitor", "L": "Inductor"}.get(name, name + "X")
        if bad == name:
            return None
        lines[i] = lines[i].replace(f'"{name}"', f'"{bad}"', 1)
        return "\n".join(lines), f"{v} symbol {name} -> {bad}"
    if kind == "disconnect_pin":
        cs = [(i, m) for i, m in conns if m.group(1) != "NC"]
        if not cs:
            return None
        i, m = rng.choice(cs)
        del lines[i]
        return "\n".join(lines), f"removed connection {m.group(0)}"
    raise ValueError(kind)


def repairs(design, prompt, verify, rng, n=2, max_tries=8):
    """Up to n repair records for one verified design. verify(code, tests) -> report."""
    out, seen = [], set()
    kinds = list(MUTATIONS)
    for _ in range(max_tries):
        if len(out) >= n:
            break
        kind = rng.choice(kinds)
        m = mutate(design["code"], kind, rng)
        if m is None or m[0] in seen:
            continue
        bad, what = m
        seen.add(bad)
        rep = verify(bad, design["tests"])
        if rep["pass"]:  # the break was harmless (e.g. swapped resistor pins): not a repair example
            continue
        out.append({"mutation": kind, "what": what, "bad_code": bad, "feedback": rep["feedback"],
                    "fail_stage": rep["stage"]})
    return out


def repair_messages(system, prompt, bad, feedback, fixed):
    return [{"role": "system", "content": system}, {"role": "user", "content": prompt},
            {"role": "assistant", "content": f"```python\n{bad}```"},
            {"role": "user", "content": f"{feedback}\n\nFix the design and return the full corrected code."},
            {"role": "assistant", "content": f"```python\n{fixed}```"}]

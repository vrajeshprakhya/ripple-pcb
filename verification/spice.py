"""ngspice testbenches for extracted SKiDL netlists.

The deck is built from the netlist the harness extracted plus a testbench spec written by the
task generator; the candidate's code never touches it. Parts are mapped to models by KiCad symbol
name. ICs use behavioural models: ideal-ish op-amp with one pole and rail clamps, LDOs as clamped
sources with dropout, and the buck controller as an averaged switch node with a high-gain error amp
on FB (tanh-smoothed so Newton converges; FB settles within ~0.1 % of Vref). These check that the circuit around the IC is right (feedback divider, enables, loads); they
are not vendor models and say nothing about switching behaviour or stability.

Net references in a testbench are either a port name (a named net) or "pin:SYMBOL.PIN" for the
net that pin is on, so a candidate may name internal nets however it likes.
"""
from __future__ import annotations

import math
import re
import shutil
import subprocess
import tempfile

SI = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "µ": 1e-6, "m": 1e-3, "k": 1e3, "K": 1e3,
      "M": 1e6, "G": 1e9, "R": 1.0, "r": 1.0}


def parse_value(text: str) -> float | None:
    """'4.7k', '4k7', '100nF', '2.2uH', '5.1 kΩ', '10' -> float; None if no number."""
    s = str(text).strip().replace("Ω", "").replace("ohm", "").replace(" ", "")
    m = re.match(r"^([0-9]*\.?[0-9]+)([fpnuµmkKMGRr]?)([0-9]*)", s)
    if not m or not m.group(1):
        return None
    num, pre, tail = m.groups()
    if tail and pre and "." not in num:  # 4k7 style
        num = f"{num}.{tail}"
    return float(num) * SI.get(pre, 1.0)


LED_VF = {"red": 2.0, "orange": 2.05, "yellow": 2.1, "green": 2.2, "blue": 3.0, "white": 3.0}


def _led_model(value: str) -> str:
    vf = next((v for k, v in LED_VF.items() if k in value.lower()), 2.0)
    n, vt = 2.0, 0.02585
    i_s = 0.01 / math.exp(vf / (n * vt))  # Vf at 10 mA
    return f"D(IS={i_s:.4g} N={n} RS=2)"


SUBCKTS = {
    "OPAMP": """.subckt OPAMP inp inn out vp vn
Rin inp inn 1e9
B1 g 0 V=1e5*(V(inp)-V(inn))
Rp g g2 1k
Cp g2 0 15.9u
B2 o 0 V=max(min(V(g2), V(vp)-0.025), V(vn)+0.025)
Ro o out 10
Iq vp vn 100u
.ends""",
}


def _ldo(name, vnom, vdrop, en_th=None):
    pins = "vi en gnd vo" if en_th else "vi gnd vo"
    gate = f"(V(en,gnd) > {en_th}) ? " if en_th else ""
    tail = " : 0" if en_th else ""
    return f""".subckt {name} {pins}
B1 o gnd V={gate}min({vnom}, max(V(vi,gnd)-{vdrop}, 0)){tail}
Ro o vo 0.01
Iq vi gnd 55u
.ends"""


def _buck(name, vref, en_th):
    return f""".subckt {name} vin en gnd boot sw fb
B1 s gnd V=0.98*V(vin,gnd)*(0.5+0.5*tanh(2000*({vref}-V(fb,gnd))))*(0.5+0.5*tanh(50*(V(en,gnd)-{en_th})))
Ro s sw 0.05
Rfb fb gnd 1e9
Rbt boot sw 1e9
Iq vin gnd 50u
.ends"""


SUBCKTS.update({
    "AMS1117_3V3": _ldo("AMS1117_3V3", 3.3, 1.1),
    "LM1117_3V3": _ldo("LM1117_3V3", 3.3, 1.2),
    "AP2112K_3V3": _ldo("AP2112K_3V3", 3.3, 0.25, en_th=1.5),
    "AP2112K_1V8": _ldo("AP2112K_1V8", 1.8, 0.25, en_th=1.5),
    "AP2112K_2V5": _ldo("AP2112K_2V5", 2.5, 0.25, en_th=1.5),
    "AP2112K_1V2": _ldo("AP2112K_1V2", 1.2, 0.25, en_th=1.5),
    "TPS54202": _buck("TPS54202", 0.596, 1.21),
})

# symbol name -> (kind, model/subckt, ordered pin names for the instance line)
MODELS = {
    "R": ("R", None, ["1", "2"]),
    "C": ("C", None, ["1", "2"]),
    "C_Polarized": ("C", None, ["1", "2"]),
    "L": ("L", None, ["1", "2"]),
    "LED": ("LED", None, ["A", "K"]),
    "D_Schottky": ("D", "D(IS=1e-6 N=1.05 RS=0.05)", ["A", "K"]),
    "D": ("D", "D(IS=1e-14 N=1.0 RS=0.1)", ["A", "K"]),
    "MCP6001-OT": ("X", "OPAMP", ["+", "-", "~", "V+", "V-"]),
    "MCP6001R": ("X", "OPAMP", ["+", "-", "~", "V+", "V-"]),
    "AMS1117-3.3": ("X", "AMS1117_3V3", ["VI", "GND", "VO"]),
    "LM1117DT-3.3": ("X", "LM1117_3V3", ["VI", "GND", "VO"]),
    "AP2112K-3.3": ("X", "AP2112K_3V3", ["VIN", "EN", "GND", "VOUT"]),
    "AP2112K-1.8": ("X", "AP2112K_1V8", ["VIN", "EN", "GND", "VOUT"]),
    "AP2112K-2.5": ("X", "AP2112K_2V5", ["VIN", "EN", "GND", "VOUT"]),
    "AP2112K-1.2": ("X", "AP2112K_1V2", ["VIN", "EN", "GND", "VOUT"]),
    "TPS54202DDC": ("X", "TPS54202", ["VIN", "EN", "GND", "BOOT", "SW", "FB"]),
    "BSS138": ("M", "NMOS(LEVEL=1 VTO=1.3 KP=0.3 LAMBDA=0.01)", ["D", "G", "S"]),
    "2N7002": ("M", "NMOS(LEVEL=1 VTO=2.0 KP=0.3 LAMBDA=0.01)", ["D", "G", "S"]),
}
NO_MODEL_LIBS = ("Connector", "Connector_Generic", "Mechanical", "Connector_Audio")


class SpiceError(Exception):
    pass


def _node(name: str | None, gnd: str = "GND") -> str:
    if name is None:
        raise SpiceError("unconnected pin reached the SPICE deck")
    if name == gnd:
        return "0"
    return "N_" + re.sub(r"[^A-Za-z0-9_]", "_", name)


def _pin_map(part):
    m = {}
    for p in part["pins"]:
        m.setdefault(p["name"], p["net"])
        m.setdefault(p["num"], p["net"])
    return m


def resolve(netlist: dict, ref: str) -> str | None:
    """Port name or 'pin:SYMBOL.PIN' (optionally 'pin:SYMBOL#2.PIN') -> net name."""
    if not ref.startswith("pin:"):
        return ref if any(n["name"] == ref for n in netlist["nets"]) else None
    sym, pin = ref[4:].rsplit(".", 1)
    sym, _, idx = sym.partition("#")
    matches = [p for p in netlist["parts"] if p["name"] == sym]
    k = int(idx or 1) - 1
    if k >= len(matches):
        return None
    return _pin_map(matches[k]).get(pin)


def build_deck(netlist: dict, case: dict, gnd: str = "GND") -> tuple[str, list[str]]:
    lines, models, subckts, measures = ["* ripple-pcb testbench", ".options rshunt=1e12"], {}, set(), []
    for part in netlist["parts"]:
        spec = MODELS.get(part["name"])
        if spec is None:
            if part["lib"] in NO_MODEL_LIBS:
                continue
            raise SpiceError(f"no SPICE model for {part['lib']}:{part['name']} ({part['ref']})")
        kind, model, order = spec
        pins = _pin_map(part)
        nodes = [_node(pins.get(o), gnd) for o in order]
        ref = re.sub(r"[^A-Za-z0-9_]", "_", part["ref"])
        if kind in ("R", "C", "L"):
            v = parse_value(part["value"])
            if v is None or v <= 0:
                raise SpiceError(f"{part['ref']} has no usable value ({part['value']!r})")
            lines.append(f"{kind}{ref} {nodes[0]} {nodes[1]} {v:.6g}")
        elif kind in ("D", "LED"):
            mname = f"DM_{ref}"
            models[mname] = _led_model(part["value"]) if kind == "LED" else model
            lines.append(f"D{ref} {nodes[0]} {nodes[1]} {mname}")
        elif kind == "M":
            mname = f"MM_{part['name'].replace('-', '_')}"
            models[mname] = model
            models["DBODY"] = "D(IS=1e-12 N=1)"
            d, g, s = nodes
            lines += [f"M{ref} {d} {g} {s} {s} {mname}", f"DB{ref} {s} {d} DBODY"]
        else:
            subckts.add(model)
            lines.append(f"X{ref} {' '.join(nodes)} {model}")

    for i, st in enumerate(case.get("stimuli", [])):
        net = resolve(netlist, st["net"])
        if net is None:
            raise SpiceError(f"testbench net {st['net']} not found in design")
        n = _node(net, gnd)
        if "v" in st:
            ac = " AC 1" if st.get("ac") else ""
            if st.get("r"):
                lines += [f"VS{i} S{i} 0 DC {st['v']}{ac}", f"RS{i} S{i} {n} {st['r']}"]
            else:
                lines.append(f"VS{i} {n} 0 DC {st['v']}{ac}")
        elif "load_r" in st:
            lines.append(f"RL{i} {n} 0 {st['load_r']}")
        elif "sink_i" in st:
            lines.append(f"IL{i} {n} 0 DC {st['sink_i']}")
        elif "rp" in st:
            r, v = st["rp"]
            lines += [f"VP{i} P{i} 0 DC {v}", f"RP{i} P{i} {n} {r}"]
    for name in sorted(subckts):
        lines.append(SUBCKTS[name])
    for name, m in sorted(models.items()):
        lines.append(f".model {name} {m}")

    ctl, ac = ["op"], []
    for j, ms in enumerate(case.get("measure", [])):
        if "v" in ms:
            net = resolve(netlist, ms["v"])
            if net is None:
                raise SpiceError(f"measured net {ms['v']} not found in design")
            ctl.append(f"print v({_node(net, gnd)})" if _node(net, gnd) != "0" else "echo GROUND")
            measures.append(f"v({_node(net, gnd)})".lower())
        elif "i_src" in ms:
            ctl.append(f"print i(vs{ms['i_src']})")
            measures.append(f"i(vs{ms['i_src']})")
        elif "ac_db" in ms:
            net = resolve(netlist, ms["ac_db"])
            if net is None:
                raise SpiceError(f"measured net {ms['ac_db']} not found in design")
            ac += [f"ac lin 1 {ms['f']:.6g} {ms['f']:.6g}", f"let g{j} = vdb({_node(net, gnd)})",
                   f"print g{j}[0]"]
            measures.append(f"g{j}[0]")
    lines += [".control", *ctl, *ac, ".endc", ".end"]
    return "\n".join(lines) + "\n", measures


def run_case(netlist: dict, case: dict, timeout: int = 20) -> dict:
    """Returns {"ok": bool, "results": [...], "error": str|None}."""
    if shutil.which("ngspice") is None:
        return {"ok": False, "results": [], "error": "ngspice not installed"}
    try:
        deck, keys = build_deck(netlist, case)
    except SpiceError as e:
        return {"ok": False, "results": [], "error": str(e)}
    with tempfile.TemporaryDirectory() as d:
        path = f"{d}/tb.cir"
        with open(path, "w") as f:
            f.write(deck)
        try:
            proc = subprocess.run(["ngspice", "-b", path], capture_output=True, text=True,
                                  timeout=timeout, cwd=d)
        except subprocess.TimeoutExpired:
            return {"ok": False, "results": [], "error": "ngspice timed out"}
    vals = {}
    for line in proc.stdout.splitlines():
        m = re.match(r"^\s*([a-z0-9_\[\]()#]+)\s*=\s*([-+0-9.eE]+)\s*$", line.strip().lower())
        if m:
            vals[m.group(1)] = float(m.group(2))
    results, ok = [], True
    for ms, key in zip(case.get("measure", []), keys):
        val = 0.0 if key == "v(0)" else vals.get(key)
        if val is not None and "i_src" in ms:
            val = -val  # ngspice reports current into the + terminal; we want current delivered
        passed = val is not None and ms.get("min", -math.inf) <= val <= ms.get("max", math.inf)
        ok &= passed
        results.append({"what": ms.get("label") or key, "value": val, "min": ms.get("min"),
                        "max": ms.get("max"), "pass": passed})
    if not results or any(r["value"] is None for r in results):
        err = next((l for l in (proc.stderr + proc.stdout).splitlines() if "rror" in l), "no result")
        return {"ok": False, "results": results, "error": f"simulation failed: {err.strip()[:200]}"}
    return {"ok": ok, "results": results, "error": None}

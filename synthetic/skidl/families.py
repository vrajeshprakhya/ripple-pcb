"""Parametric SKiDL topology templates, one function per family.

Each template draws values from E-series and parts from KiCad 9 standard symbols, and returns the
SKiDL code, the task spec (same fields as PCBSchemaGen tasks: task, input_nodes, output_nodes,
input_voltage, output_voltage, components), facts for prompt rendering, and the tests the verifier
runs: required parts, pin-to-net connections, components between nets, and SPICE cases. Tests name
port nets or "pin:SYMBOL.PIN", never refs, so any correct design passes, not only the template's.

Design equations and limits come from the part datasheets and interface standards cited inline.
A template returns None when the drawn parameters have no valid design; callers redraw.
"""
from __future__ import annotations

import math

from synthetic.skidl.eseries import E6, E12, E24, ceil_to, fmt, human, nearest, values

FP = {
    "R": "Resistor_SMD:R_0603_1608Metric",
    "C": "Capacitor_SMD:C_0603_1608Metric",
    "C_bulk": "Capacitor_SMD:C_1206_3216Metric",
    "L": "Inductor_SMD:L_Taiyo-Yuden_NR-50xx",
    "LED": "LED_SMD:LED_0603_1608Metric",
    "SOT-23": "Package_TO_SOT_SMD:SOT-23",
    "SOT-23-5": "Package_TO_SOT_SMD:SOT-23-5",
    "SOT-23-6": "Package_TO_SOT_SMD:SOT-23-6",
    "SOT-223": "Package_TO_SOT_SMD:SOT-223-3_TabPin2",
    "TO-252": "Package_TO_SOT_SMD:TO-252-2",
    "USB-C": "Connector_USB:USB_C_Receptacle_GCT_USB4125-xx-x_6P_TopMnt_Horizontal",
    "HDR4": "Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical",
}


def _var(name):
    s = "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")
    return s if s and not s[0].isdigit() else f"n_{s}"


class Code:
    """Writes SKiDL in one fixed style: nets, then parts, then one pin per connection line."""

    def __init__(self):
        self.nets, self.parts, self.conns, self.count = [], [], [], {}

    def net(self, name, drive=False):
        v = _var(name)
        self.nets.append((v, name, drive))
        return v

    def part(self, prefix, lib, name, value=None, fp=None):
        self.count[prefix] = self.count.get(prefix, 0) + 1
        v = f"{prefix}{self.count[prefix]}"
        self.parts.append((v, lib, name, value, fp))
        return v

    def conn(self, net, part, pin):
        self.conns.append((net, part, pin))

    def render(self):
        out = ["from skidl import *", ""]
        for v, name, drive in self.nets:
            out.append(f'{v} = Net("{name}")')
            if drive:
                out.append(f"{v}.drive = POWER")
        out.append("")
        for v, lib, name, value, fp in self.parts:
            args = [f'"{lib}"', f'"{name}"']
            if value is not None:
                args.append(f'value="{value}"')
            if fp:
                args.append(f'footprint="{fp}"')
            out.append(f"{v} = Part({', '.join(args)})")
        out.append("")
        for net, part, pin in self.conns:
            p = pin if isinstance(pin, int) else f'"{pin}"'
            out.append(f"{net} += {part}[{p}]")
        out += ["", "ERC()", ""]
        return "\n".join(out)


def _r(code, value):
    return code.part("r", "Device", "R", fmt(value), FP["R"])


def _c(code, value, bulk=False):
    return code.part("c", "Device", "C", fmt(value, "F"), FP["C_bulk" if bulk else "C"])


def _between(code, a, b, part):
    code.conn(a, part, 1)
    code.conn(b, part, 2)


def _result(family, code, spec, facts, goal, tests, params):
    ports = [p.strip() for p in spec["input_nodes"].split(",") + spec["output_nodes"].split(",")]
    tests.setdefault("ports", sorted(set(ports) | {"GND"}))
    return {"family": family, "spec": spec, "facts": facts, "goal": goal, "code": code.render(),
            "tests": tests, "params": params}


def _f(label, value, unit, kind="num"):
    return {"label": label, "value": value, "unit": unit, "kind": kind}


# --------------------------------------------------------------------------- passive

def divider(rng):
    vin = rng.choice([5, 9, 12, 15, 24, 36, 48])
    vout = rng.choice([v for v in (1.0, 1.2, 1.8, 2.5, 3.0, 3.3) if v < 0.8 * vin])
    out = rng.choice(["VOUT", "VSENSE", "ADC_IN", "VDIV"])
    best = []
    for r2 in values(E24, 1e3, 100e3):
        r1 = nearest(r2 * (vin / vout - 1), E24)
        actual = vin * r2 / (r1 + r2)
        i = vin / (r1 + r2)
        if 10e-6 <= i <= 0.9e-3:
            best.append((abs(actual / vout - 1), r1, r2))
    best = [b for b in sorted(best) if b[0] < 0.01][:6]
    if not best:
        return None
    _, r1v, r2v = rng.choice(best)
    c = Code()
    n_in, n_gnd, n_out = c.net("VIN", True), c.net("GND", True), c.net(out)
    r1, r2 = _r(c, r1v), _r(c, r2v)
    _between(c, n_in, n_out, r1)
    _between(c, n_out, n_gnd, r2)
    spec = {"task": f"Design a resistor divider that scales a {vin} V input on VIN down to {vout} V on {out} "
                    f"for an ADC input, drawing no more than 1 mA from VIN.",
            "input_nodes": "VIN, GND", "output_nodes": out, "input_voltage": str(vin),
            "output_voltage": str(vout), "components": "R"}
    facts = [_f("input voltage", vin, "V"), _f("output voltage", vout, "V"),
             _f("maximum divider current", 1, "mA"), _f("output accuracy", 2, "%")]
    tests = {"parts": [{"lib": "Device", "name": "R", "min": 2}],
             "spice": [{"name": "unloaded", "stimuli": [{"net": "VIN", "v": vin}],
                        "measure": [{"v": out, "min": vout * 0.98, "max": vout * 1.02, "label": f"V({out})"},
                                    {"i_src": 0, "min": 0, "max": 1e-3, "label": "divider current"}]}]}
    return _result("divider", c, spec, facts, "resistor divider for ADC sensing", tests,
                   {"r1": r1v, "r2": r2v})


def _rc(rng, high):
    r = rng.choice(values(E24, 1e3, 100e3))
    cv = rng.choice(values(E12, 1e-9, 1e-6))
    fc = 1 / (2 * math.pi * r * cv)
    if not 10 <= fc <= 200e3:
        return None
    fc_s = float(f"{fc:.3g}")
    c = Code()
    n_in, n_gnd, n_out = c.net("VIN"), c.net("GND", True), c.net("VOUT")
    if high:
        _between(c, n_in, n_out, _c(c, cv))
        _between(c, n_out, n_gnd, _r(c, r))
        far, far_db = fc / 10, -20.04
    else:
        _between(c, n_in, n_out, _r(c, r))
        _between(c, n_out, n_gnd, _c(c, cv))
        far, far_db = fc * 10, -20.04
    kind = "high-pass" if high else "low-pass"
    spec = {"task": f"Design a first-order passive RC {kind} filter from VIN to VOUT with a -3 dB "
                    f"cutoff of {human(fc_s, 'Hz')}. The output is unloaded.",
            "input_nodes": "VIN, GND", "output_nodes": "VOUT", "input_voltage": "1",
            "output_voltage": "1", "components": "R, C"}
    facts = [_f("cutoff frequency", fc_s, "Hz"), _f("filter order", 1, "", "int")]
    tests = {"parts": [{"lib": "Device", "name": "R"}, {"lib": "Device", "name": "C"}],
             "spice": [{"name": "AC response", "stimuli": [{"net": "VIN", "v": 0, "ac": 1}],
                        "measure": [{"ac_db": "VOUT", "f": fc_s, "min": -3.6, "max": -2.4, "label": "gain at fc (dB)"},
                                    {"ac_db": "VOUT", "f": far, "min": far_db - 1.5, "max": far_db + 1.5,
                                     "label": f"gain at {'fc/10' if high else '10 fc'} (dB)"}]}]}
    return _result("rc_highpass" if high else "rc_lowpass", c, spec, facts, f"RC {kind} filter",
                   tests, {"r": r, "c": cv, "fc": fc})


def rc_lowpass(rng):
    return _rc(rng, high=False)


def rc_highpass(rng):
    return _rc(rng, high=True)


# --------------------------------------------------------------------------- op-amp (MCP6001: 1.8-6 V, RRIO)

def _opamp_common(c, vdd_net, gnd_net):
    u = c.part("u", "Amplifier_Operational", "MCP6001-OT", None, FP["SOT-23-5"])
    c.conn(vdd_net, u, "V+")
    c.conn(gnd_net, u, "V-")
    _between(c, vdd_net, gnd_net, _c(c, 100e-9))
    return u


def opamp_noninverting(rng):
    vdd = rng.choice([3.3, 5.0])
    gain = rng.choice([2, 3, 4.7, 5, 10, 11, 20])
    rg = rng.choice(values(E24, 1e3, 47e3))
    rf = nearest(rg * (gain - 1), E24)
    if abs((1 + rf / rg) / gain - 1) > 0.02:
        return None
    vtest = round(0.4 * vdd / gain, 4)
    c = Code()
    n_vdd, n_gnd = c.net("VDD", True), c.net("GND", True)
    n_in, n_out, n_fb = c.net("VIN"), c.net("VOUT"), c.net("FB")
    u = _opamp_common(c, n_vdd, n_gnd)
    c.conn(n_in, u, "+")
    c.conn(n_fb, u, "-")
    c.conn(n_out, u, "~")
    _between(c, n_out, n_fb, _r(c, rf))
    _between(c, n_fb, n_gnd, _r(c, rg))
    spec = {"task": f"Design a single-supply non-inverting amplifier with a gain of {gain} V/V using an "
                    f"MCP6001 op-amp powered from {vdd} V on VDD. Include supply decoupling.",
            "input_nodes": "VIN, VDD, GND", "output_nodes": "VOUT", "input_voltage": str(vdd),
            "output_voltage": str(vdd), "components": "MCP6001-OT, R, C"}
    facts = [_f("gain", gain, "V/V"), _f("supply voltage", vdd, "V"), _f("op-amp", "MCP6001-OT", "", "part"),
             _f("supply decoupling", "required on VDD", "", "text")]
    tests = {"parts": [{"lib": "Amplifier_Operational", "name": "MCP6001-OT"}],
             "connections": [{"pin": "pin:MCP6001-OT.V+", "net": "VDD"}, {"pin": "pin:MCP6001-OT.V-", "net": "GND"},
                             {"pin": "pin:MCP6001-OT.+", "net": "VIN"}, {"pin": "pin:MCP6001-OT.~", "net": "VOUT"}],
             "between": [{"kind": "C", "a": "VDD", "b": "GND", "min": 47e-9, "max": 10e-6}],
             "spice": [{"name": "DC gain", "stimuli": [{"net": "VDD", "v": vdd}, {"net": "VIN", "v": vtest}],
                        "measure": [{"v": "VOUT", "min": gain * vtest * 0.97, "max": gain * vtest * 1.03,
                                     "label": f"V(VOUT) at VIN={vtest} V"}]}]}
    return _result("opamp_noninverting", c, spec, facts, "non-inverting op-amp stage", tests,
                   {"rf": rf, "rg": rg, "gain": gain})


def opamp_inverting(rng):
    vdd = rng.choice([3.3, 5.0])
    gain = rng.choice([1, 2, 4.7, 5, 10, 22])
    ri = rng.choice(values(E24, 1e3, 47e3))
    rf = nearest(ri * gain, E24)
    if abs(rf / ri / gain - 1) > 0.02:
        return None
    vref = vdd / 2
    dv = -round(0.3 * vdd / gain, 4)
    expect = vref - gain * dv
    c = Code()
    n_vdd, n_gnd = c.net("VDD", True), c.net("GND", True)
    n_in, n_ref, n_out, n_inv = c.net("VIN"), c.net("VREF"), c.net("VOUT"), c.net("INV")
    u = _opamp_common(c, n_vdd, n_gnd)
    c.conn(n_ref, u, "+")
    c.conn(n_inv, u, "-")
    c.conn(n_out, u, "~")
    _between(c, n_in, n_inv, _r(c, ri))
    _between(c, n_inv, n_out, _r(c, rf))
    spec = {"task": f"Design a single-supply inverting amplifier with a gain of -{gain} V/V around the "
                    f"mid-rail reference VREF ({vref:g} V), using an MCP6001 op-amp on a {vdd} V VDD rail. "
                    f"Include supply decoupling.",
            "input_nodes": "VIN, VREF, VDD, GND", "output_nodes": "VOUT", "input_voltage": str(vdd),
            "output_voltage": str(vdd), "components": "MCP6001-OT, R, C"}
    facts = [_f("gain", -gain, "V/V"), _f("supply voltage", vdd, "V"), _f("reference voltage", vref, "V"),
             _f("op-amp", "MCP6001-OT", "", "part"), _f("supply decoupling", "required on VDD", "", "text")]
    tests = {"parts": [{"lib": "Amplifier_Operational", "name": "MCP6001-OT"}],
             "connections": [{"pin": "pin:MCP6001-OT.V+", "net": "VDD"}, {"pin": "pin:MCP6001-OT.V-", "net": "GND"},
                             {"pin": "pin:MCP6001-OT.+", "net": "VREF"}, {"pin": "pin:MCP6001-OT.~", "net": "VOUT"}],
             "between": [{"kind": "C", "a": "VDD", "b": "GND", "min": 47e-9, "max": 10e-6}],
             "spice": [{"name": "DC gain", "stimuli": [{"net": "VDD", "v": vdd}, {"net": "VREF", "v": vref},
                                                       {"net": "VIN", "v": round(vref + dv, 4)}],
                        "measure": [{"v": "VOUT", "min": expect - 0.03 * abs(expect - vref) - 0.01,
                                     "max": expect + 0.03 * abs(expect - vref) + 0.01,
                                     "label": f"V(VOUT) at VIN=VREF{dv:+g} V"}]}]}
    return _result("opamp_inverting", c, spec, facts, "inverting op-amp stage", tests,
                   {"rf": rf, "ri": ri, "gain": gain})


# --------------------------------------------------------------------------- LDO

# symbol, vout, dropout(V), vin range, max load (A), Cin, Cout (datasheet minimums), has EN
LDOS = [
    ("AMS1117-3.3", 3.3, 1.1, (4.75, 15), 0.8, 10e-6, 22e-6, False, FP["SOT-223"]),   # AMS1117 DS: 22 uF tantalum out
    ("LM1117DT-3.3", 3.3, 1.2, (4.75, 15), 0.8, 10e-6, 10e-6, False, FP["TO-252"]),   # TI LM1117: 10 uF tantalum out
    ("AP2112K-3.3", 3.3, 0.25, (3.6, 6), 0.6, 1e-6, 1e-6, True, FP["SOT-23-5"]),     # Diodes AP2112: 1 uF in/out
    ("AP2112K-1.8", 1.8, 0.25, (2.5, 6), 0.6, 1e-6, 1e-6, True, FP["SOT-23-5"]),
    ("AP2112K-2.5", 2.5, 0.25, (3.0, 6), 0.6, 1e-6, 1e-6, True, FP["SOT-23-5"]),
    ("AP2112K-1.2", 1.2, 0.25, (2.5, 6), 0.6, 1e-6, 1e-6, True, FP["SOT-23-5"]),
]


def ldo(rng):
    sym, vo, drop, (lo, hi), imax, cin, cout, has_en, fp = rng.choice(LDOS)
    vin = rng.choice([v for v in (3.3, 3.6, 4.2, 5.0, 6.0, 7.5, 9.0, 12.0, 15.0) if lo <= v <= hi and v - vo > drop + 0.1])
    iload = rng.choice([i for i in (0.05, 0.1, 0.2, 0.3, 0.5) if i <= imax])
    out = rng.choice(["VOUT", f"V{str(vo).replace('.', 'P')}", f"VCC_{str(vo).replace('.', 'V')}"])
    c = Code()
    n_in, n_gnd, n_out = c.net("VIN", True), c.net("GND", True), c.net(out)
    u = c.part("u", "Regulator_Linear", sym, None, fp)
    if has_en:
        c.conn(n_in, u, "VIN")
        c.conn(n_in, u, "EN")
        c.conn(n_gnd, u, "GND")
        c.conn(n_out, u, "VOUT")
        c.conns.append(("NC", u, "NC"))
    else:
        c.conn(n_in, u, "VI")
        c.conn(n_gnd, u, "GND")
        c.conn(n_out, u, "VO")
    cin_v = rng.choice([v for v in (1e-6, 2.2e-6, 4.7e-6, 10e-6, 22e-6) if cin <= v <= 10 * cin])
    cout_v = rng.choice([v for v in (1e-6, 2.2e-6, 4.7e-6, 10e-6, 22e-6, 47e-6) if cout <= v <= 10 * cout])
    _between(c, n_in, n_gnd, _c(c, cin_v, bulk=cin_v >= 10e-6))
    _between(c, n_out, n_gnd, _c(c, cout_v, bulk=cout_v >= 10e-6))
    if rng.random() < 0.5:   # optional HF bypass next to the input pin
        _between(c, n_in, n_gnd, _c(c, 100e-9))
    pin_in, pin_out = ("VIN", "VOUT") if has_en else ("VI", "VO")
    spec = {"task": f"Design an LDO supply that regulates a {vin} V input on VIN to {vo} V on {out} for a "
                    f"{int(iload * 1000)} mA load, using the {sym}. Include the input and output capacitors "
                    f"the regulator needs.",
            "input_nodes": "VIN, GND", "output_nodes": out, "input_voltage": str(vin),
            "output_voltage": str(vo), "components": f"{sym}, C"}
    facts = [_f("input voltage", vin, "V"), _f("output voltage", vo, "V"), _f("load current", iload * 1000, "mA"),
             _f("regulator", sym, "", "part")]
    conns = [{"pin": f"pin:{sym}.{pin_in}", "net": "VIN"}, {"pin": f"pin:{sym}.GND", "net": "GND"},
             {"pin": f"pin:{sym}.{pin_out}", "net": out}]
    if has_en:
        conns.append({"pin": f"pin:{sym}.EN", "net": "VIN"})
    tests = {"parts": [{"lib": "Regulator_Linear", "name": sym}], "connections": conns,
             "between": [{"kind": "C", "a": "VIN", "b": "GND", "min": cin * 0.9, "max": 1e-3},
                         {"kind": "C", "a": out, "b": "GND", "min": cout * 0.9, "max": 1e-3}],
             "spice": [{"name": "full load", "stimuli": [{"net": "VIN", "v": vin}, {"net": out, "load_r": vo / iload}],
                        "measure": [{"v": out, "min": vo * 0.98, "max": vo * 1.02, "label": f"V({out})"}]}]}
    return _result("ldo", c, spec, facts, "LDO regulator", tests,
                   {"part": sym, "vin": vin, "iload": iload, "cin": cin_v, "cout": cout_v})


# --------------------------------------------------------------------------- buck (TI TPS54202: 4.5-28 V, 2 A, 500 kHz, Vref 0.596 V)

def buck(rng):
    vin = rng.choice([9, 12, 15, 19, 24])
    vout = rng.choice([v for v in (1.2, 1.8, 2.5, 3.3, 5.0) if v < 0.6 * vin])
    iout = rng.choice([0.5, 1.0, 1.5, 2.0])
    vref, fsw = 0.596, 500e3
    best = []
    for rb in values(E24, 10e3, 100e3):
        rt = nearest(rb * (vout / vref - 1), E24)
        err = abs(vref * (1 + rt / rb) / vout - 1)
        if err < 0.012:
            best.append((err, rt, rb))
    if not best:
        return None
    _, rt, rb = rng.choice(sorted(best)[:5])
    lval = ceil_to(vout * (vin - vout) / (vin * 0.3 * iout * fsw), E6)   # ripple 30 % of Iout (DS 8.2.2.4)
    ren_b = 10e3
    ren_t = nearest(ren_b * (0.8 * vin / 1.21 - 1), E24)                  # start at ~80 % of VIN
    out = rng.choice(["VOUT", f"V{str(vout).replace('.', 'P')}"])
    c = Code()
    n_in, n_gnd, n_out = c.net("VIN", True), c.net("GND", True), c.net(out)
    n_sw, n_bst, n_fb, n_en = c.net("SW"), c.net("BOOT"), c.net("FB"), c.net("EN")
    u = c.part("u", "Regulator_Switching", "TPS54202DDC", None, FP["SOT-23-6"])
    for net, pin in ((n_in, "VIN"), (n_gnd, "GND"), (n_en, "EN"), (n_bst, "BOOT"), (n_sw, "SW"), (n_fb, "FB")):
        c.conn(net, u, pin)
    _between(c, n_in, n_gnd, _c(c, 10e-6, bulk=True))
    _between(c, n_in, n_gnd, _c(c, 100e-9))
    _between(c, n_in, n_en, _r(c, ren_t))
    _between(c, n_en, n_gnd, _r(c, ren_b))
    _between(c, n_bst, n_sw, _c(c, 100e-9))
    _between(c, n_sw, n_out, c.part("l", "Device", "L", fmt(lval, "H"), FP["L"]))
    _between(c, n_out, n_fb, _r(c, rt))
    _between(c, n_fb, n_gnd, _r(c, rb))
    _between(c, n_out, n_gnd, _c(c, 22e-6, bulk=True))
    _between(c, n_out, n_gnd, _c(c, 22e-6, bulk=True))
    spec = {"task": f"Design a buck regulator using the TPS54202DDC that converts {vin} V on VIN to {vout} V on "
                    f"{out} at up to {iout} A. Set the output with a feedback divider, add the bootstrap "
                    f"capacitor, the inductor, input and output capacitors, and an EN divider for undervoltage "
                    f"lockout.",
            "input_nodes": "VIN, GND", "output_nodes": out, "input_voltage": str(vin),
            "output_voltage": str(vout), "components": "TPS54202DDC, L, R, C"}
    facts = [_f("input voltage", vin, "V"), _f("output voltage", vout, "V"), _f("load current", iout, "A"),
             _f("controller", "TPS54202DDC", "", "part"), _f("switching frequency", 500, "kHz"),
             _f("undervoltage lockout", "EN resistor divider", "", "text")]
    sym = "TPS54202DDC"
    tests = {"parts": [{"lib": "Regulator_Switching", "name": sym}, {"lib": "Device", "name": "L"}],
             "connections": [{"pin": f"pin:{sym}.VIN", "net": "VIN"}, {"pin": f"pin:{sym}.GND", "net": "GND"}],
             "between": [{"kind": "L", "a": f"pin:{sym}.SW", "b": out, "min": lval * 0.68, "max": lval * 3.3},
                         {"kind": "C", "a": f"pin:{sym}.BOOT", "b": f"pin:{sym}.SW", "min": 47e-9, "max": 220e-9},
                         {"kind": "C", "a": "VIN", "b": "GND", "min": 10e-6, "max": 1e-3},
                         {"kind": "C", "a": out, "b": "GND", "min": 20e-6, "max": 1e-3}],
             "spice": [{"name": "averaged full load",
                        "stimuli": [{"net": "VIN", "v": vin}, {"net": out, "load_r": vout / iout}],
                        "measure": [{"v": out, "min": vout * 0.98, "max": vout * 1.02, "label": f"V({out})"},
                                    {"v": f"pin:{sym}.EN", "min": 1.3, "max": 6.0, "label": "V(EN)"}]}]}
    return _result("buck", c, spec, facts, "buck converter", tests,
                   {"rt": rt, "rb": rb, "l": lval, "vin": vin, "iout": iout})


# --------------------------------------------------------------------------- LED driver

def led_driver(rng):
    vcc = rng.choice([3.3, 5.0, 12.0])
    color, vf = rng.choice([("Red", 2.0), ("Green", 2.2), ("Yellow", 2.1)] +
                           ([("Blue", 3.0), ("White", 3.0)] if vcc >= 5 else []))
    i = rng.choice([2e-3, 5e-3, 10e-3, 15e-3, 20e-3])
    switched = rng.random() < 0.5
    rv = nearest((vcc - vf) / i, E24)
    c = Code()
    n_vcc, n_gnd, n_a = c.net("VCC", True), c.net("GND", True), c.net("LED_A")
    d = c.part("d", "Device", "LED", color, FP["LED"])
    _between(c, n_vcc, n_a, _r(c, rv))
    c.conn(n_a, d, "A")
    stimuli = [{"net": "VCC", "v": vcc}]
    if switched:
        n_k, n_gpio, n_g = c.net("LED_K"), c.net("GPIO"), c.net("GATE")
        c.conn(n_k, d, "K")
        q = c.part("q", "Transistor_FET", "2N7002", None, FP["SOT-23"])
        c.conn(n_k, q, "D")
        c.conn(n_g, q, "G")
        c.conn(n_gnd, q, "S")
        _between(c, n_gpio, n_g, _r(c, 100))
        _between(c, n_g, n_gnd, _r(c, 100e3))
    else:
        c.conn(n_gnd, d, "K")
    lo, hi = i * 0.8, i * 1.2
    cases = [{"name": "LED on", "stimuli": stimuli + ([{"net": "GPIO", "v": 3.3}] if switched else []),
              "measure": [{"i_src": 0, "min": lo, "max": hi, "label": "LED current (A)"}]}]
    if switched:
        cases.append({"name": "LED off", "stimuli": stimuli + [{"net": "GPIO", "v": 0}],
                      "measure": [{"i_src": 0, "min": -1e-6, "max": 50e-6, "label": "off-state current (A)"}]})
    how = (" switched by a 2N7002 low-side MOSFET from a 3.3 V GPIO, with a gate resistor and gate pull-down"
           if switched else "")
    spec = {"task": f"Design a {color.lower()} indicator LED driven from {vcc} V on VCC at about "
                    f"{int(i * 1000)} mA{how}.",
            "input_nodes": "VCC, GND" + (", GPIO" if switched else ""), "output_nodes": "LED_A",
            "input_voltage": str(vcc), "output_voltage": str(vf), "components": "LED, R" + (", 2N7002" if switched else "")}
    facts = [_f("supply voltage", vcc, "V"), _f("LED current", int(i * 1000), "mA"), _f("LED color", color, "", "text")]
    if switched:
        facts.append(_f("GPIO high level", 3.3, "V"))
    tests = {"parts": [{"lib": "Device", "name": "LED"}] + ([{"lib": "Transistor_FET", "name": "2N7002"}] if switched else []),
             "ports": ["VCC", "GND"] + (["GPIO"] if switched else []), "spice": cases}
    return _result("led_driver", c, spec, facts, "indicator LED driver", tests,
                   {"r": rv, "color": color, "switched": switched})


# --------------------------------------------------------------------------- I2C pull-ups (NXP UM10204 rev 7, sec. 7.1)

def i2c_pullup(rng):
    vdd = rng.choice([1.8, 2.5, 3.3, 5.0])
    mode, tr = rng.choice([("Standard-mode (100 kHz)", 1000e-9), ("Fast-mode (400 kHz)", 300e-9)])
    cb = rng.choice([50e-12, 100e-12, 200e-12] + ([400e-12] if tr > 500e-9 else []))
    vol = 0.4 if vdd > 2 else 0.2 * vdd  # VOL at 3 mA: 0.4 V, or 0.2 VDD for VDD <= 2 V
    rmin = (vdd - vol) / 3e-3
    rmax = tr / (0.8473 * cb)            # rise time 30 % -> 70 %
    cands = values(E24, rmin * 1.02, rmax * 0.95)
    if not cands:
        return None
    rv = rng.choice(cands)
    c = Code()
    n_vdd, n_gnd, n_scl, n_sda = c.net("VDD", True), c.net("GND", True), c.net("SCL"), c.net("SDA")
    j = c.part("j", "Connector_Generic", "Conn_01x04", None, FP["HDR4"])
    for net, pin in ((n_vdd, 1), (n_gnd, 2), (n_scl, 3), (n_sda, 4)):
        c.conn(net, j, pin)
    _between(c, n_scl, n_vdd, _r(c, rv))
    _between(c, n_sda, n_vdd, _r(c, rv))
    _between(c, n_vdd, n_gnd, _c(c, rng.choice([100e-9, 1e-6])))
    spec = {"task": f"Design the I2C pull-ups for a {mode} bus at {vdd} V with about {int(cb * 1e12)} pF of bus "
                    f"capacitance, brought out on a 4-pin header (pin 1 VDD, pin 2 GND, pin 3 SCL, pin 4 SDA), "
                    f"with a decoupling capacitor on VDD.",
            "input_nodes": "VDD, GND", "output_nodes": "SCL, SDA", "input_voltage": str(vdd),
            "output_voltage": str(vdd), "components": "Conn_01x04, R, C"}
    facts = [_f("bus voltage", vdd, "V"), _f("bus capacitance", int(cb * 1e12), "pF"),
             _f("bus mode", mode, "", "text"), _f("header", "Conn_01x04", "", "part"),
             _f("header pinout", "pin 1 VDD, pin 2 GND, pin 3 SCL, pin 4 SDA", "", "text"),
             _f("VDD decoupling", "required", "", "text")]
    hdr = "Conn_01x04"
    tests = {"parts": [{"lib": "Connector_Generic", "name": hdr}],
             "connections": [{"pin": f"pin:{hdr}.Pin_1", "net": "VDD"}, {"pin": f"pin:{hdr}.Pin_2", "net": "GND"},
                             {"pin": f"pin:{hdr}.Pin_3", "net": "SCL"}, {"pin": f"pin:{hdr}.Pin_4", "net": "SDA"}],
             "between": [{"kind": "R", "a": "SDA", "b": "VDD", "min": rmin, "max": rmax},
                         {"kind": "R", "a": "SCL", "b": "VDD", "min": rmin, "max": rmax},
                         {"kind": "C", "a": "VDD", "b": "GND", "min": 47e-9, "max": 10e-6}],
             "spice": [{"name": "idle", "stimuli": [{"net": "VDD", "v": vdd}],
                        "measure": [{"v": "SDA", "min": 0.99 * vdd, "max": vdd, "label": "V(SDA) idle"},
                                    {"v": "SCL", "min": 0.99 * vdd, "max": vdd, "label": "V(SCL) idle"}]},
                       # a driver holding VOL may sink at most 3 mA, so each pull-up must pass <= 3 mA
                       {"name": "driver at VOL", "stimuli": [{"net": "VDD", "v": vdd}, {"net": "SDA", "v": round(vol, 3)},
                                                             {"net": "SCL", "v": round(vol, 3)}],
                        "measure": [{"i_src": 1, "min": -3e-3, "max": 0, "label": f"SDA sink current at {vol:.2g} V (A)"},
                                    {"i_src": 2, "min": -3e-3, "max": 0, "label": f"SCL sink current at {vol:.2g} V (A)"}]}]}
    return _result("i2c_pullup", c, spec, facts, "I2C pull-up network", tests, {"r": rv, "cb": cb})


# --------------------------------------------------------------------------- USB-C sink (USB Type-C spec R2.2, Table 4-36 vRd ranges)

def usbc_sink(rng):
    cap = rng.choice([1e-6, 2.2e-6, 4.7e-6, 10e-6])  # spec: VBUS sink bulk <= 10 uF
    hf = rng.random() < 0.5
    out = rng.choice(["VBUS", "VBUS_5V", "V5_USB"])
    c = Code()
    n_vbus, n_gnd, n_cc1, n_cc2 = c.net(out), c.net("GND", True), c.net("CC1"), c.net("CC2")
    sym = "USB_C_Receptacle_PowerOnly_6P"
    j = c.part("j", "Connector", sym, None, FP["USB-C"])
    c.conn(n_vbus, j, "VBUS")
    c.conn(n_gnd, j, "GND")
    c.conn(n_gnd, j, "SHIELD")
    c.conn(n_cc1, j, "CC1")
    c.conn(n_cc2, j, "CC2")
    _between(c, n_cc1, n_gnd, _r(c, 5.1e3))
    _between(c, n_cc2, n_gnd, _r(c, 5.1e3))
    _between(c, n_vbus, n_gnd, _c(c, cap, bulk=cap >= 10e-6))
    if hf and cap <= 4.7e-6:
        _between(c, n_vbus, n_gnd, _c(c, 100e-9))
    spec = {"task": f"Design a USB Type-C power-only sink input that takes 5 V from a {sym} receptacle onto "
                    f"{out}, with the CC pull-downs a sink needs on both CC pins, the shield tied to GND, and "
                    f"VBUS bulk capacitance within the USB limit.",
            "input_nodes": "GND", "output_nodes": out, "input_voltage": "5", "output_voltage": "5",
            "components": f"{sym}, R, C"}
    facts = [_f("VBUS voltage", 5, "V"), _f("connector", sym, "", "part"), _f("maximum VBUS capacitance", 10, "µF"),
             _f("role", "sink (device), both CC pins", "", "text")]
    tests = {"parts": [{"lib": "Connector", "name": sym}],
             "connections": [{"pin": f"pin:{sym}.VBUS", "net": out}, {"pin": f"pin:{sym}.SHIELD", "net": "GND"},
                             {"pin": f"pin:{sym}.GND", "net": "GND"}],
             "between": [{"kind": "C", "a": out, "b": "GND", "min": 0.9e-6, "max": 10e-6}],
             "spice": [{"name": f"source Rp {label}",
                        "stimuli": [{"net": f"pin:{sym}.CC1", "rp": [rp, 5.0]}, {"net": f"pin:{sym}.CC2", "rp": [rp, 5.0]}],
                        "measure": [{"v": f"pin:{sym}.CC1", "min": lo, "max": hi, "label": f"vRd CC1 ({label})"},
                                    {"v": f"pin:{sym}.CC2", "min": lo, "max": hi, "label": f"vRd CC2 ({label})"}]}
                       for label, rp, lo, hi in (("default USB", 56e3, 0.25, 0.61), ("1.5 A", 22e3, 0.70, 1.16),
                                                 ("3.0 A", 10e3, 1.31, 2.04))]}
    return _result("usbc_sink", c, spec, facts, "USB-C power sink", tests, {"cap": cap, "hf_cap": hf and cap <= 4.7e-6})


# --------------------------------------------------------------------------- BSS138 bidirectional level shifter (NXP AN10441)

def level_shifter(rng):
    lv, hv = rng.choice([(1.8, 3.3), (1.8, 5.0), (3.3, 5.0)])
    rp = rng.choice(values(E12, 1e3, 10e3))
    chans = rng.choice([["SDA", "SCL"], ["SIG"], ["TX", "RX"], ["MOSI", "MISO", "SCK"], ["DATA"]])
    c = Code()
    n_lv, n_hv = c.net("VDD_LV", True), c.net("VDD_HV", True)
    tests_conn, cases_low = [], []
    for k, ch in enumerate(chans, 1):
        a, b = c.net(f"{ch}_LV"), c.net(f"{ch}_HV")
        q = c.part("q", "Transistor_FET", "BSS138", None, FP["SOT-23"])
        c.conn(n_lv, q, "G")
        c.conn(a, q, "S")
        c.conn(b, q, "D")
        _between(c, a, n_lv, _r(c, rp))
        _between(c, b, n_hv, _r(c, rp))
        tests_conn += [{"pin": f"pin:BSS138#{k}.G", "net": "VDD_LV"}]
        cases_low += [
            {"name": f"{ch} low side pulls down", "stimuli": [{"net": "VDD_LV", "v": lv}, {"net": "VDD_HV", "v": hv},
                                                            {"net": f"{ch}_LV", "v": 0, "r": 50}],
             "measure": [{"v": f"{ch}_HV", "min": -0.01, "max": 0.4, "label": f"V({ch}_HV)"}]},
            {"name": f"{ch} high side pulls down", "stimuli": [{"net": "VDD_LV", "v": lv}, {"net": "VDD_HV", "v": hv},
                                                             {"net": f"{ch}_HV", "v": 0, "r": 50}],
             "measure": [{"v": f"{ch}_LV", "min": -0.01, "max": 0.4, "label": f"V({ch}_LV)"}]}]
    idle = {"name": "idle", "stimuli": [{"net": "VDD_LV", "v": lv}, {"net": "VDD_HV", "v": hv}],
            "measure": [m for ch in chans for m in (
                {"v": f"{ch}_LV", "min": 0.95 * lv, "max": lv + 0.01, "label": f"V({ch}_LV) idle"},
                {"v": f"{ch}_HV", "min": 0.95 * hv, "max": hv + 0.01, "label": f"V({ch}_HV) idle"})]}
    names = ", ".join(chans)
    spec = {"task": f"Design a bidirectional open-drain level shifter between a {lv} V side (VDD_LV) and a {hv} V "
                    f"side (VDD_HV) for {len(chans)} line(s) ({names}) using one BSS138 MOSFET per line and "
                    f"{human(rp, 'Ω')} pull-ups on both sides. Name the lines <line>_LV and <line>_HV.",
            "input_nodes": "VDD_LV, VDD_HV, " + ", ".join(f"{ch}_LV" for ch in chans),
            "output_nodes": ", ".join(f"{ch}_HV" for ch in chans), "input_voltage": str(lv),
            "output_voltage": str(hv), "components": "BSS138, R"}
    facts = [_f("low-side voltage", lv, "V"), _f("high-side voltage", hv, "V"), _f("pull-up value", rp, "Ω"),
             _f("signal lines", names, "", "text")]
    tests = {"parts": [{"lib": "Transistor_FET", "name": "BSS138", "min": len(chans)}],
             "ports": ["VDD_LV", "VDD_HV"] + [f"{ch}_{s}" for ch in chans for s in ("LV", "HV")],
             "connections": tests_conn, "spice": [idle] + cases_low}
    return _result("level_shifter", c, spec, facts, "bidirectional level shifter", tests,
                   {"lv": lv, "hv": hv, "rp": rp, "lines": chans})


FAMILIES = {
    "divider": divider,
    "rc_lowpass": rc_lowpass,
    "rc_highpass": rc_highpass,
    "opamp_noninverting": opamp_noninverting,
    "opamp_inverting": opamp_inverting,
    "ldo": ldo,
    "buck": buck,
    "led_driver": led_driver,
    "i2c_pullup": i2c_pullup,
    "usbc_sink": usbc_sink,
    "level_shifter": level_shifter,
}

# Whole families held out of training for model selection (step 6). Each one shares parts with a
# training family but has a topology the model never sees in training.
DEV_FAMILIES = {"rc_highpass", "opamp_inverting", "level_shifter"}


def generate(family, rng, tries=50):
    for _ in range(tries):
        d = FAMILIES[family](rng)
        if d is not None:
            return d
    raise RuntimeError(f"{family}: no valid parameters in {tries} draws")

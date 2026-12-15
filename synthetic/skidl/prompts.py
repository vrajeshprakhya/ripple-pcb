"""Prompt rendering in several spec styles (step 5), and the check that a paraphrase kept the facts.

Rule-based styles always run. An LLM paraphrase (paraphrase_llm) adds wording the rules can't, and
is kept only if every port name and every numeric fact survives, in any accepted unit spelling.
The "bench" style uses the PCBSchemaGen task fields so the model sees that layout in training,
but the circuits are our own; no benchmark task text is used.
"""
from __future__ import annotations

import re

from synthetic.skidl.eseries import fmt

SYSTEM = (
    "You design PCB schematics as SKiDL Python code. Use parts from the KiCad 9 standard symbol "
    "libraries (Device, Regulator_Linear, Regulator_Switching, Amplifier_Operational, Transistor_FET, "
    "Connector, Connector_Generic) with Part(\"Library\", \"Symbol\", value=..., footprint=...). Name "
    "each port net exactly as the task gives it, set .drive = POWER on supply input nets, connect every "
    "pin or tie it to NC, and answer with one ```python code block."
)

STYLES = ("bench", "spec_list", "narrative", "terse", "alt_units")

_PREFIX = {"G": 1e9, "M": 1e6, "k": 1e3, "": 1, "m": 1e-3, "µ": 1e-6, "u": 1e-6, "n": 1e-9, "p": 1e-12}


def _num(v):
    return f"{v:g}"


def _unit_variants(value, unit):
    """Spellings a paraphrase may use for one quantity: 3.3 V, 3300 mV, 3.3V, 3V3 ..."""
    out = {_num(value)}
    if unit in ("V", "A", "Hz", "Ω", "F", "H"):
        for p, scale in _PREFIX.items():
            x = value / scale
            if 0.001 <= abs(x) < 100000:
                out.add(_num(round(x, 6)))
    if unit == "mA":
        out |= {_num(value / 1000)}
    if unit == "µF":
        out |= {_num(value * 1000)}
    if unit == "kHz":
        out |= {_num(value * 1000), _num(value / 1000)}
    if unit == "V" and value != int(value):
        out.add(f"{int(value)}V{str(value).split('.')[1]}")
    return out


def required_tokens(design):
    ports = [p.strip() for p in (design["spec"]["input_nodes"] + "," + design["spec"]["output_nodes"]).split(",")]
    toks = {"ports": sorted({p for p in ports if p}), "numbers": [], "words": []}
    for f in design["facts"]:
        if f["kind"] in ("num", "int"):
            toks["numbers"].append(_unit_variants(abs(f["value"]), f["unit"]))
        elif f["kind"] == "part":
            toks["words"].append(f["value"])
    return toks


def _numbers_in(text):
    norm = text.replace(",", "").replace("\u2009", " ")
    nums = set(re.findall(r"(?<![A-Za-z0-9_])(\d+(?:\.\d+)?)", norm)) | set(re.findall(r"\d+V\d+", norm))
    return {_num(float(n)) if re.fullmatch(r"\d+(\.\d+)?", n) else n for n in nums}


def _missing(design, text):
    have = _numbers_in(text)
    return [f for f in design["facts"] if (f["kind"] in ("num", "int") and not (_unit_variants(abs(f["value"]), f["unit"]) & have))
            or (f["kind"] in ("part", "text") and str(f["value"]) not in text)]


def keeps_facts(design, text):
    """True if every port, part number and numeric fact of the design appears in text."""
    ports = required_tokens(design)["ports"]
    if any(not re.search(rf"(?<![A-Za-z0-9_]){re.escape(p)}(?![A-Za-z0-9_])", text) for p in ports):
        return False
    return not [f for f in _missing(design, text) if f["kind"] != "text"]


def _fact_text(f, alt=False):
    v, u = f["value"], f["unit"]
    if f["kind"] in ("text", "part"):
        return str(v)
    if alt:
        if u == "V" and abs(v) < 10:
            return f"{_num(v * 1000)} mV"
        if u == "mA":
            return f"{_num(v / 1000)} A"
        if u == "Hz" and v >= 1000:
            return f"{_num(v / 1000)} kHz"
        if u == "Ω":
            return fmt(v, "Ω").replace("k", " k").replace("M", " M") if v >= 1000 else f"{_num(v)} Ω"
    if u == "Ω" and v >= 1000:
        return fmt(v, "Ω").replace("k", " k").replace("M", " M")
    return f"{_num(v)} {u}".strip()


def render(design, style):
    s, facts = design["spec"], design["facts"]
    if style == "bench":
        text = (f"{s['task']}\n\nInput nodes: {s['input_nodes']}\nOutput nodes: {s['output_nodes']}\n"
                f"Input voltage: {s['input_voltage']} V\nOutput voltage: {s['output_voltage']} V\n"
                f"Components: {s['components']}")
        extra = [f for f in _missing(design, text) if f["kind"] != "text"]
        if extra:
            text += "\nAlso: " + "; ".join(f"{f['label']} {_fact_text(f)}" for f in extra)
        return text
    ports = f"Ports: inputs {s['input_nodes']}; outputs {s['output_nodes']}."
    if style == "spec_list":
        lines = [f"Circuit: {design['goal']}."] + [f"- {f['label'].capitalize()}: {_fact_text(f)}" for f in facts]
        return "\n".join(lines + [f"- Input nets: {s['input_nodes']}", f"- Output nets: {s['output_nodes']}",
                                  f"- Parts to use: {s['components']}"])
    if style == "narrative":
        bits = "; ".join(f"{f['label']} {_fact_text(f)}" for f in facts)
        art = "an" if design["goal"][0].lower() in "aeiou" or design["goal"].startswith(("LDO", "I2C", "RC", "LED")) else "a"
        return (f"I'm laying out a small board and need {art} {design['goal']}. Requirements: {bits}. "
                f"Please use {s['components']} and keep these net names: {s['input_nodes']} in, "
                f"{s['output_nodes']} out.")
    if style == "terse":
        bits = "; ".join(f"{f['label']} {_fact_text(f)}" for f in facts)
        return f"{design['goal']}: {bits}. Parts: {s['components']}. {ports}"
    if style == "alt_units":
        bits = "\n".join(f"{f['label']}: {_fact_text(f, alt=True)}" for f in facts)
        return f"{s['task']}\n\nRequirements:\n{bits}\n{ports}"
    raise ValueError(style)


PARAPHRASE_INSTRUCTION = (
    "Rewrite this circuit design request the way a different engineer might ask for it. Keep every "
    "net name exactly as written, keep every part number, and keep every number with its unit (you may "
    "change the unit prefix, e.g. 3.3 V to 3300 mV). Do not add requirements or hints about the "
    "solution. Reply with the rewritten request only.\n\n"
)


def paraphrase_llm(design, text, chat, temperature=0.9):
    """One LLM paraphrase, or None if it dropped a fact. chat(messages, temperature) -> str."""
    out = chat([{"role": "user", "content": PARAPHRASE_INSTRUCTION + text}], temperature).strip()
    return out if out and keeps_facts(design, out) else None


def messages(prompt, code):
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt},
            {"role": "assistant", "content": f"```python\n{code}```"}]

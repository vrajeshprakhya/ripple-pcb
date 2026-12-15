"""Runs one SKiDL design in its own process and writes what it built as JSON.

    python -I skidl_harness.py CODE.py OUT.json SYMBOL_DIR [EXTRA_LIB_DIR ...]

Only the pinned KiCad symbol directory is searched, so an unknown part fails here exactly as it
would at evaluation time. The candidate's own ERC() and generate_* calls are ignored; ERC is run
once afterwards and its messages are recorded. Nothing in this file judges the design: the checks
live in skidl_verify.py, outside the process that ran the candidate.
"""
import json
import logging
import os
import sys
import traceback


class _Collect(logging.Handler):
    def __init__(self):
        super().__init__(logging.DEBUG)
        self.records = []

    def emit(self, record):
        self.records.append((record.levelname, record.getMessage().strip()))


def _noop(*_args, **_kwargs):
    return None


def _lib_name(part):
    lib = getattr(part, "lib", None)
    name = getattr(lib, "filename", None) or getattr(lib, "name", None) or ""
    return os.path.splitext(os.path.basename(str(name)))[0]


def _dump(circuit):
    parts, nets = [], []
    for p in circuit.parts:
        pins = []
        for pin in p.pins:
            net = pin.net if pin.is_connected() else None
            func = getattr(pin.func, "name", str(pin.func))
            pins.append({"num": str(pin.num), "name": str(pin.name), "func": func,
                         "net": None if net is None else str(net.name)})
        parts.append({"ref": p.ref, "lib": _lib_name(p), "name": p.name,
                      "value": str(getattr(p, "value", "") or ""), "pins": pins})
    for n in circuit.get_nets():
        if n.name == "NC" or not n.pins:
            continue
        nets.append({"name": str(n.name), "drive": int(n.drive),
                     "pins": [f"{pin.part.ref}.{pin.num}" for pin in n.pins]})
    return {"parts": parts, "nets": nets}


def main():
    code_path, out_path, sym_dir, extra = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    out = {"stage": "import", "error": None, "erc": [], "netlist": None}
    try:
        import skidl
        from skidl import KICAD9, lib_search_paths, set_default_tool
        lib_search_paths[KICAD9][:] = [sym_dir, *extra]
        set_default_tool(KICAD9)
        erc = _Collect()
        skidl.erc_logger.addHandler(erc)

        out["stage"] = "build"
        ns = {"__name__": "__candidate__"}
        exec("from skidl import *", ns)
        for name in ("generate_netlist", "generate_svg", "generate_pcb", "generate_schematic",
                     "generate_xml", "generate_graph", "ERC"):
            ns[name] = _noop
        with open(code_path) as f:
            src = f.read()
        exec(compile(src, "candidate.py", "exec"), ns)

        out["stage"] = "erc"
        erc.records.clear()
        skidl.ERC()
        out["erc"] = [r for r in erc.records if r[0] in ("WARNING", "ERROR")]
        import builtins
        out["netlist"] = _dump(builtins.default_circuit)
        out["stage"] = "done"
    except Exception as e:  # report, never re-raise: the verifier turns this into feedback
        tb = traceback.extract_tb(e.__traceback__)
        line = next((fr.lineno for fr in reversed(tb) if fr.filename == "candidate.py"), None)
        out["error"] = {"type": type(e).__name__, "message": str(e).strip()[:500], "line": line}
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main()

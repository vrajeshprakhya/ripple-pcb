import json
import os
import random
import shutil
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer

from synthetic.skidl import prompts as P
from synthetic.skidl.eseries import E24, ceil_to, fmt, nearest, values
from synthetic.skidl.families import DEV_FAMILIES, FAMILIES, generate
from synthetic.skidl.repair import MUTATIONS, mutate
from synthetic.skidl.sample import extract_code, openai_chat, sample_one
from synthetic.skidl.splits import Contamination, graph_hash
from verification.spice import parse_value


def _have_toolchain():
    sym = os.environ.get("RIPPLE_KICAD_SYMBOLS")
    py = os.environ.get("RIPPLE_SKIDL_PYTHON")
    return bool(sym and os.path.isdir(sym) and py and shutil.which("ngspice"))


NETLIST = {"parts": [
    {"ref": "R1", "lib": "Device", "name": "R", "value": "10k",
     "pins": [{"num": "1", "name": "~", "func": "PASSIVE", "net": "VIN"}, {"num": "2", "name": "~", "func": "PASSIVE", "net": "VOUT"}]},
    {"ref": "R2", "lib": "Device", "name": "R", "value": "4.7k",
     "pins": [{"num": "1", "name": "~", "func": "PASSIVE", "net": "VOUT"}, {"num": "2", "name": "~", "func": "PASSIVE", "net": "GND"}]}],
    "nets": [{"name": "VIN", "pins": ["R1.1"]}, {"name": "VOUT", "pins": ["R1.2", "R2.1"]}, {"name": "GND", "pins": ["R2.2"]}]}


def _renamed(netlist):
    m = {"VIN": "A", "VOUT": "B", "GND": "C"}
    out = json.loads(json.dumps(netlist).replace('"R1"', '"RX9"'))
    for p in out["parts"]:
        for pin in p["pins"]:
            pin["net"] = m[pin["net"]]
    return out


class TestPure(unittest.TestCase):
    def test_eseries(self):
        self.assertEqual(nearest(4600, E24), 4700)
        self.assertAlmostEqual(ceil_to(5.1e-6, [1.0, 1.5, 2.2, 3.3, 4.7, 6.8]), 6.8e-6, places=15)
        self.assertIn(10e3, values(E24, 1e3, 100e3))
        self.assertEqual(fmt(4700), "4.7k")
        self.assertEqual(fmt(1e-7, "F"), "100nF")

    def test_parse_value(self):
        for s, v in [("4.7k", 4700), ("4k7", 4700), ("100nF", 1e-7), ("2.2uH", 2.2e-6), ("10", 10), ("5.1 kΩ", 5100)]:
            self.assertAlmostEqual(parse_value(s), v, places=12)
        self.assertIsNone(parse_value("Red"))

    def test_graph_hash_ignores_names(self):
        self.assertEqual(graph_hash(NETLIST), graph_hash(_renamed(NETLIST)))
        self.assertEqual(graph_hash(NETLIST, True), graph_hash(_renamed(NETLIST), True))
        changed = json.loads(json.dumps(NETLIST).replace('"4.7k"', '"47k"'))
        self.assertEqual(graph_hash(NETLIST), graph_hash(changed))
        self.assertNotEqual(graph_hash(NETLIST, True), graph_hash(changed, True))

    def test_contamination(self):
        bench = [{"id": "5", "task": "Design an LDO-based supply that converts a DC input into a regulated low-voltage rail.",
                  "input_nodes": "VIN", "output_nodes": "VOUT", "input_voltage": "12", "output_voltage": "3.3",
                  "components": "TLV1117-33"}]
        c = Contamination(bench)
        spec = {"input_nodes": "VIN, GND", "output_nodes": "VOUT", "input_voltage": "12", "output_voltage": "3.3",
                "components": "TLV1117-33, C"}
        self.assertTrue(any(h.startswith("spec:5") for h in c.check(spec, [], None)))
        other = dict(spec, components="AMS1117-3.3, C")
        self.assertEqual(c.check(other, ["an unrelated prompt"], None), [])
        self.assertEqual(c.spec_overlap(other), ["5"])
        copied = "please design an LDO-based supply that converts a DC input into a regulated rail"
        self.assertTrue(any(h.startswith("ngram") for h in c.check(other, [copied], None)))

    def test_templates_and_prompts(self):
        rng = random.Random(0)
        for fam in FAMILIES:
            for _ in range(5):
                d = generate(fam, rng)
                compile(d["code"], fam, "exec")
                for style in P.STYLES:
                    text = P.render(d, style)
                    self.assertTrue(P.keeps_facts(d, text), f"{fam}/{style} lost a fact:\n{text}")
        self.assertTrue(DEV_FAMILIES < set(FAMILIES))

    def test_keeps_facts_rejects_drift(self):
        d = generate("ldo", random.Random(3))
        text = P.render(d, "bench")
        vout = d["spec"]["output_nodes"]
        self.assertFalse(P.keeps_facts(d, text.replace(vout, "VOUT_RAIL")))
        self.assertFalse(P.keeps_facts(d, text.replace(d["spec"]["input_voltage"], "99")))

    def test_mutations_change_code(self):
        d = generate("buck", random.Random(1))
        for kind in MUTATIONS:
            m = mutate(d["code"], kind, random.Random(2))
            if m is not None:
                self.assertNotEqual(m[0], d["code"], kind)

    def test_extract_code(self):
        self.assertEqual(extract_code("x\n```python\nfrom skidl import *\nPart()\n```\n"), "from skidl import *\nPart()\n")
        self.assertIsNone(extract_code("no code here"))


class _Stub(BaseHTTPRequestHandler):
    reply = ""

    def do_POST(self):
        self.rfile.read(int(self.headers["Content-Length"]))
        body = json.dumps({"choices": [{"message": {"content": _Stub.reply}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


class TestTeacherLoop(unittest.TestCase):
    def test_refines_until_pass(self):
        d = generate("divider", random.Random(5))
        bad = mutate(d["code"], "disconnect_pin", random.Random(0))[0]
        replies = iter([f"```python\n{bad}```", f"```python\n{d['code']}```"])
        seen = []

        def chat(msgs, temperature):
            seen.append(msgs)
            return next(replies)

        def fake_verify(code, tests):
            ok = code == d["code"]
            return {"pass": ok, "stage": None if ok else "structure", "feedback": "ok" if ok else "pin floating",
                    "netlist": NETLIST}
        out = sample_one(d, "prompt", chat, fake_verify, refinements=3)
        self.assertTrue(out["passed"])
        self.assertEqual(out["calls"], 2)
        self.assertIn("pin floating", seen[1][-1]["content"])

    def test_openai_chat_http(self):
        srv = HTTPServer(("127.0.0.1", 0), _Stub)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            _Stub.reply = "```python\nx = 1\n```"
            chat = openai_chat(f"http://127.0.0.1:{srv.server_port}/v1", "stub")
            self.assertIn("x = 1", chat([{"role": "user", "content": "hi"}], 0.1))
        finally:
            srv.shutdown()
            srv.server_close()


@unittest.skipUnless(_have_toolchain(), "needs RIPPLE_KICAD_SYMBOLS, RIPPLE_SKIDL_PYTHON (skidl 2.2) and ngspice")
class TestVerifier(unittest.TestCase):
    def test_every_family_passes_and_breaks(self):
        from verification.skidl_verify import verify
        rng = random.Random(11)
        for fam in FAMILIES:
            d = generate(fam, rng)
            rep = verify(d["code"], d["tests"])
            self.assertTrue(rep["pass"], f"{fam}: {rep['feedback']}")
            broken = mutate(d["code"], "short_to_gnd", random.Random(0)) or mutate(d["code"], "drop_part", random.Random(0))
            self.assertFalse(verify(broken[0], d["tests"])["pass"], f"{fam}: {broken[1]} was not caught")

    def test_unknown_part_is_part_resolution(self):
        from verification.skidl_verify import verify
        d = generate("ldo", random.Random(2))
        bad = d["code"].replace('"Regulator_Linear", "', '"Regulator_Linear", "X', 1)
        rep = verify(bad, d["tests"])
        self.assertEqual(rep["stage"], "part_resolution")


if __name__ == "__main__":
    unittest.main()

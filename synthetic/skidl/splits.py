"""Netlist graph hashing, deduplication, benchmark contamination checks and splits (step 6).

Graph hash: Weisfeiler-Lehman refinement on the bipartite part-net graph. Part nodes are labelled
by symbol name (not library, so Device:R and a benchmark's test:R match), edges by pin name (pin
number when the name is "~"), net nodes start unlabelled. "topo" ignores values; "valued" adds each
part's value rounded to 3 significant figures. Both ignore refs and net names, so renaming
anything leaves the hash unchanged.

Contamination: PCBSchemaGen publishes task specs but no reference netlists, so specs are compared
three ways, and any hit drops the record:
  spec     same port set, same input/output voltages and the same specific part as a benchmark task
  part     a specific part number shared with a benchmark task at the same voltages
  ngram    any shared 8-word sequence with a benchmark task description
Passives, connectors, test points and similar commodity symbols are not "specific parts". A match
on ports and voltages alone is common for generic names (VIN, VOUT, 3.3 V), so it is reported in
spec_overlap() but does not drop the record.
If reference SKiDL designs are available (for example the grader fixtures), their graph hashes are
compared too (valued match drops the record, topology-only match is reported).
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter

from verification.spice import parse_value

GENERIC = {"R", "C", "L", "D", "LED", "CONNECTOR", "CRYSTAL", "NTC", "PMOS", "NMOS", "INDUCTOR_POWER"}
GENERIC_PREFIX = ("C_", "R_", "L_", "D_", "LED_", "CONN_", "USB_", "SCREW_TERMINAL", "MOUNTINGHOLE",
                  "TESTPOINT", "JUMPER", "SW_", "FERRITEBEAD")


def _h(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()[:16]


def graph_hash(netlist: dict, valued: bool = False, rounds: int = 3) -> str:
    labels, adj = {}, {}
    for p in netlist["parts"]:
        lab = p["name"]
        if valued:
            v = parse_value(p.get("value", "") or "")
            lab += f"|{v:.3g}" if v else f"|{(p.get('value') or '').lower()}"
        node = ("p", p["ref"])
        labels[node] = lab
        for pin in p["pins"]:
            if pin["net"] is None:
                continue
            pl = pin["num"] if pin["name"] in ("~", "") else pin["name"]
            net = ("n", pin["net"])
            labels.setdefault(net, "net")
            adj.setdefault(node, []).append((pl, net))
            adj.setdefault(net, []).append((pl, node))
    for _ in range(rounds):
        labels = {n: _h(l + "(" + ",".join(sorted(f"{e}:{labels[m]}" for e, m in adj.get(n, []))) + ")")
                  for n, l in labels.items()}
    return _h(json.dumps(sorted(Counter(labels.values()).items())))


def _volts(s: str) -> tuple:
    return tuple(sorted(round(float(x), 3) for x in re.findall(r"-?\d+(?:\.\d+)?", str(s))))


def _ports(spec: dict) -> frozenset:
    names = (spec.get("input_nodes", "") + "," + spec.get("output_nodes", "")).split(",")
    return frozenset(n.strip().upper() for n in names if n.strip() and n.strip().upper() != "GND")


def _parts(spec: dict) -> set:
    comps = spec.get("components", "")
    comps = ", ".join(comps) if isinstance(comps, dict) else str(comps)   # OSE stores {name: count}
    out = set()
    for tok in re.split(r"[,\s]+", comps):
        tok = re.sub(r"^\d+x", "", tok.strip()).upper()
        if tok and tok not in GENERIC and not tok.startswith(GENERIC_PREFIX) and len(tok) > 2:
            out.add(tok)
    return out


def _ngrams(text: str, n: int = 8) -> set:
    w = re.findall(r"[a-z0-9.]+", text.lower())
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


class Contamination:
    def __init__(self, bench_tasks: list[dict], ref_netlists: list[dict] | None = None):
        self.spec = {}
        for t in bench_tasks:
            self.spec.setdefault((_ports(t), _volts(t["input_voltage"]), _volts(t["output_voltage"])), []).append(t)
        self.part = {}
        for t in bench_tasks:
            for p in _parts(t):
                self.part.setdefault((p, _volts(t["input_voltage"]), _volts(t["output_voltage"])), t["id"])
        self.grams = {}
        for t in bench_tasks:
            for g in _ngrams(t["task"]):
                self.grams.setdefault(g, t["id"])
        self.valued = {graph_hash(n, True) for n in ref_netlists or []}
        self.topo = {graph_hash(n) for n in ref_netlists or []}

    @classmethod
    def from_files(cls, paths: list[str], ref_netlists=None):
        tasks = []
        for p in paths:
            with open(p) as f:
                tasks += [json.loads(l) for l in f if l.strip()]
        return cls(tasks, ref_netlists)

    def check(self, spec: dict, prompts: list[str], netlist: dict | None) -> list[str]:
        hits = []
        vi, vo = _volts(spec["input_voltage"]), _volts(spec["output_voltage"])
        for t in self.spec.get((_ports(spec), vi, vo), []):
            if _parts(spec) & _parts(t):
                hits.append(f"spec:{t['id']}")
        for p in _parts(spec):
            if (p, vi, vo) in self.part:
                hits.append(f"part:{self.part[(p, vi, vo)]}:{p}")
        for text in prompts:
            shared = _ngrams(text) & self.grams.keys()
            if shared:
                hits.append(f"ngram:{self.grams[next(iter(shared))]}")
                break
        if netlist is not None and self.valued and graph_hash(netlist, True) in self.valued:
            hits.append("graph:valued")
        return hits

    def spec_overlap(self, spec: dict) -> list[str]:
        """Benchmark ids with the same ports and voltages (reported, not dropped)."""
        k = (_ports(spec), _volts(spec["input_voltage"]), _volts(spec["output_voltage"]))
        return [t["id"] for t in self.spec.get(k, [])]

    def topo_overlap(self, netlist: dict) -> bool:
        return bool(self.topo) and graph_hash(netlist) in self.topo


def split_for(family: str, dev_families: set) -> str:
    return "dev" if family in dev_families else "train"

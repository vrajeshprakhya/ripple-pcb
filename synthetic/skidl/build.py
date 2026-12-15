"""Build one SKiDL training JSONL: templates -> verify -> dedupe/contamination -> prompts -> repairs
-> optional teacher sampling and LLM paraphrase -> splits.

    python -m synthetic.skidl.build --per-family 40 --out outputs/skidl_sft.jsonl \\
        --bench pcbbench.jsonl open_schematics.jsonl

Every record has chat `messages` (train on the last assistant turn only), the final `skidl` code,
the `tests` it passed, its netlist and graph hashes, a `split` (dev = held-out families), and
provenance. A stats file is written next to the output.
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures as cf
import glob
import json
import os
import random
import subprocess
import sys
import time

from synthetic.skidl import prompts as P
from synthetic.skidl.families import DEV_FAMILIES, FAMILIES, generate
from synthetic.skidl.repair import repair_messages, repairs
from synthetic.skidl.sample import openai_chat, sample_one, trajectory_messages
from synthetic.skidl.splits import Contamination, graph_hash, split_for
from verification.skidl_verify import run_harness, symbol_dir, verify


def _symbols_version():
    try:
        return subprocess.run(["git", "-C", symbol_dir(), "describe", "--tags", "--always"], capture_output=True,
                              text=True, timeout=10).stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def _summary(rep):
    return {"pass": rep["pass"], "n_checks": len(rep["checks"]),
            "n_spice_measurements": sum(c["check"].startswith("SPICE") for c in rep["checks"])}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--per-family", type=int, default=40)
    ap.add_argument("--families", default=",".join(FAMILIES))
    ap.add_argument("--dev-families", default=",".join(sorted(DEV_FAMILIES)))
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--styles-per-design", type=int, default=2)
    ap.add_argument("--repairs-per-design", type=int, default=2)
    ap.add_argument("--max-per-hash", type=int, default=2, help="keep at most this many designs per valued graph hash")
    ap.add_argument("--bench", nargs="*", default=[], help="benchmark task JSONL files to check contamination against")
    ap.add_argument("--bench-ref-dir", help="directory of reference SKiDL .py designs to hash against")
    ap.add_argument("--bench-ref-lib", action="append", default=[], help="extra symbol dir for the reference designs")
    ap.add_argument("--teacher-base-url")
    ap.add_argument("--teacher-model")
    ap.add_argument("--teacher-key-env")
    ap.add_argument("--teacher-specs", type=int, default=0, help="number of fresh train specs to give the teacher")
    ap.add_argument("--teacher-temperature", type=float, default=0.7)
    ap.add_argument("--refinements", type=int, default=3, help="feedback rounds after the first call (T-1)")
    ap.add_argument("--paraphrase-base-url")
    ap.add_argument("--paraphrase-model")
    ap.add_argument("--paraphrase-key-env")
    ap.add_argument("--sandbox", action="store_true", help="run model-written code under bwrap (Linux)")
    ap.add_argument("--allow-unsandboxed-teacher", action="store_true")
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--out", default="outputs/skidl_sft.jsonl")
    a = ap.parse_args(argv)

    t0 = time.time()
    stats = collections.defaultdict(collections.Counter)
    dev = set(filter(None, a.dev_families.split(",")))
    fams = [f for f in a.families.split(",") if f]
    pool = cf.ThreadPoolExecutor(a.jobs)
    vfy = lambda code, tests: verify(code, tests, sandbox=a.sandbox)  # noqa: E731

    # 1. templates
    designs = []
    for fam in fams:
        rng = random.Random(f"{a.seed}:{fam}")
        for k in range(a.per_family):
            d = generate(fam, rng)
            d["id"] = f"{fam}-s{a.seed}-{k:04d}"
            designs.append(d)
            stats[fam]["generated"] += 1
    print(f"[1] generated {len(designs)} designs over {len(fams)} families", flush=True)

    # 2. verification gate
    reports = list(pool.map(lambda d: vfy(d["code"], d["tests"]), designs))
    kept = []
    for d, rep in zip(designs, reports):
        if rep["pass"]:
            d["report"], d["netlist"] = rep, rep["netlist"]
            kept.append(d)
            stats[d["family"]]["verified"] += 1
        else:
            stats[d["family"]]["dropped_verify"] += 1
            print(f"    drop {d['id']}: {rep['feedback'].splitlines()[1] if len(rep['feedback'].splitlines()) > 1 else rep['feedback']}")
    print(f"[2] {len(kept)}/{len(designs)} passed verification", flush=True)

    # 6a. dedupe and contamination (before spending calls on repairs and teachers)
    refs = []
    if a.bench_ref_dir:
        for path in sorted(glob.glob(os.path.join(a.bench_ref_dir, "*.py"))):
            res = run_harness(open(path).read(), extra_libs=tuple(a.bench_ref_lib))
            if res.get("netlist"):
                refs.append(res["netlist"])
        print(f"    hashed {len(refs)} benchmark reference designs from {a.bench_ref_dir}")
    contam = Contamination.from_files(a.bench, refs) if (a.bench or refs) else None
    per_hash, clean = collections.Counter(), []
    for d in kept:
        d["hash"] = {"topo": graph_hash(d["netlist"]), "valued": graph_hash(d["netlist"], valued=True)}
        rng = random.Random(f"{a.seed}:prompt:{d['id']}")
        styles = rng.sample(P.STYLES, min(a.styles_per_design, len(P.STYLES)))
        d["prompts"] = [(s, P.render(d, s)) for s in styles]
        if per_hash[(d["family"], d["hash"]["valued"])] >= a.max_per_hash:
            stats[d["family"]]["dropped_duplicate"] += 1
            continue
        hits = contam.check(d["spec"], [t for _, t in d["prompts"]], d["netlist"]) if contam else []
        if hits:
            stats[d["family"]]["dropped_contamination"] += 1
            stats["_contamination_hits"].update(h.split(":")[0] for h in hits)
            print(f"    drop {d['id']}: benchmark overlap {hits}")
            continue
        per_hash[(d["family"], d["hash"]["valued"])] += 1
        d["topo_overlap"] = bool(contam and contam.topo_overlap(d["netlist"]))
        d["spec_overlap"] = contam.spec_overlap(d["spec"]) if contam else []
        clean.append(d)
    print(f"[6] {len(clean)} designs after dedupe and contamination checks", flush=True)

    # 5. optional LLM paraphrases (rule-based styles were rendered above)
    if a.paraphrase_base_url:
        chat = openai_chat(a.paraphrase_base_url, a.paraphrase_model, a.paraphrase_key_env)

        def para(d):
            text = P.paraphrase_llm(d, d["prompts"][0][1], chat)
            return ("llm_paraphrase", text) if text else None
        for d, extra in zip(clean, pool.map(para, clean)):
            stats[d["family"]]["paraphrase_kept" if extra else "paraphrase_rejected"] += 1
            if extra:
                d["prompts"].append(extra)

    base = {"generator": "synthetic.skidl", "symbols": f"kicad-symbols {_symbols_version()}",
            "bench_checked": [os.path.basename(b) for b in a.bench]}
    records = []

    def rec(d, kind, style, messages, code, extra=None):
        r = {"id": f"{d['id']}-{kind}-{len([x for x in records if x['id'].startswith(d['id'])])}",
             "kind": kind, "family": d["family"], "split": split_for(d["family"], dev),
             "spec": d["spec"], "prompt_style": style, "messages": messages, "train_on": "last_assistant",
             "skidl": code, "tests": d["tests"], "verify": _summary(d["report"]), "netlist": d["netlist"],
             "graph_hash": d["hash"], "benchmark_overlap": {"topology": d.get("topo_overlap", False),
                                                       "ports_and_voltages": d.get("spec_overlap", [])},
             "provenance": {**base, "template": d["family"], "params": d["params"], "seed": a.seed}}
        if extra:
            r.update(extra)
        records.append(r)
        stats[d["family"]][kind] += 1

    for d in clean:
        for style, text in d["prompts"]:
            rec(d, "generate", style, P.messages(text, d["code"]), d["code"])

    # 3. repair trajectories
    def rep_for(d):
        rng = random.Random(f"{a.seed}:repair:{d['id']}")
        return repairs(d, d["prompts"][0][1], vfy, rng, n=a.repairs_per_design)
    for d, reps in zip(clean, pool.map(rep_for, clean)):
        style, text = d["prompts"][0]
        for r in reps:
            stats["_mutations"][r["mutation"]] += 1
            rec(d, "repair", style, repair_messages(P.SYSTEM, text, r["bad_code"], r["feedback"], d["code"]),
                d["code"], {"repair": r})
    print(f"[3] {sum(1 for r in records if r['kind'] == 'repair')} repair trajectories", flush=True)

    # 4. teacher rejection sampling on fresh train specs (not the template code: the teacher writes its own)
    if a.teacher_base_url and a.teacher_specs:
        if not a.sandbox and not a.allow_unsandboxed_teacher:
            sys.exit("teacher code is untrusted: pass --sandbox (bwrap) or --allow-unsandboxed-teacher")
        chat = openai_chat(a.teacher_base_url, a.teacher_model, a.teacher_key_env)
        train_fams = [f for f in fams if f not in dev]
        rng = random.Random(f"{a.seed}:teacher")
        specs = []
        for k in range(a.teacher_specs):
            d = generate(train_fams[k % len(train_fams)], rng)
            d["id"] = f"{d['family']}-s{a.seed}-t{k:04d}"
            style = rng.choice(P.STYLES)
            specs.append((d, style, P.render(d, style)))

        def teach(item):
            d, style, text = item
            if contam and contam.check(d["spec"], [text], None):
                return d, style, text, None
            return d, style, text, sample_one(d, text, chat, vfy, a.teacher_temperature, a.refinements)
        for d, style, text, out in pool.map(teach, specs):
            if out is None:
                stats["teacher"]["dropped_contamination"] += 1
                continue
            stats["teacher"]["passed" if out["passed"] else "rejected"] += 1
            if not out["passed"]:
                last = out["history"][-1] if out["history"] else {}
                stats["_teacher_rejected_at"][out.get("error") and "endpoint_error" or last.get("stage")] += 1
                print(f"    teacher rejected {d['id']}: {out.get('error') or last.get('feedback', '').splitlines()[-1]}")
                continue
            d["netlist"] = out["netlist"]
            d["report"] = vfy(out["code"], d["tests"])
            d["hash"] = {"topo": graph_hash(d["netlist"]), "valued": graph_hash(d["netlist"], valued=True)}
            kind = "teacher" if out["calls"] == 1 else "teacher_repair"
            msgs = trajectory_messages(text, out["history"], out["code"])
            rec(d, kind, style, msgs, out["code"],
                {"teacher": {"model": a.teacher_model, "temperature": a.teacher_temperature, "calls": out["calls"],
                             "failed_stages": [h["stage"] for h in out["history"][:-1]]}})
        print(f"[4] teacher: {dict(stats['teacher'])}", flush=True)

    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    rng = random.Random(a.seed)
    rng.shuffle(records)
    with open(a.out, "w") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    summary = {"records": len(records), "by_kind": collections.Counter(r["kind"] for r in records),
               "by_split": collections.Counter(r["split"] for r in records),
               "by_family": {k: dict(v) for k, v in stats.items()}, "seconds": round(time.time() - t0, 1),
               "args": vars(a)}
    with open(os.path.splitext(a.out)[0] + ".stats.json", "w") as f:
        json.dump(summary, f, indent=2, default=dict)
    print(f"wrote {len(records)} records to {a.out} ({dict(summary['by_kind'])}, {dict(summary['by_split'])}) "
          f"in {summary['seconds']} s")


if __name__ == "__main__":
    main()

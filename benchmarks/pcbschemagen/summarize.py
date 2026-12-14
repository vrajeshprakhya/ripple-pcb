"""Score a run made by run.py: Pass@1 and Pass@5 per tier, as in the paper, plus an infrastructure audit.

    python benchmarks/pcbschemagen/summarize.py <run_dir>

Pass@1 is the trajectory pass rate (a trial passes if any of its candidates is accepted), averaged over
tasks; Pass@5 is the unbiased estimator of Chen et al. (2021), 1 - C(n-c,5)/C(n,5), averaged over
tasks. Tiers come from the suite's tiers.json at the pinned commit. Intervals are a task-level
bootstrap (95%), which treats tasks, not trials, as the unit of sampling.

The audit separates model failures from infrastructure failures: relay calls that never got an
answer, trials the runner could not complete, and answers cut off by the token limit.
"""
from __future__ import annotations

import collections
import csv
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
TIER_FILES = {"pcbbench": "benchmarks/pcbbench/tiers.json", "ose": "benchmarks/open_schematics/tiers.json"}
TIER_ORDER = ("Easy", "Medium", "Hard", "All")


def pass_at_k(n: int, c: int, k: int) -> float:
    if n <= 0:
        return float("nan")
    if k > n:
        k = n  # fewer trials than k: best available estimate is pass@n
    if n - c < k:
        return 1.0
    return 1.0 - math.comb(n - c, k) / math.comb(n, k)


def per_task(rows: list[dict]) -> dict[int, dict]:
    """(n trials, c passes, statuses) per task, from the runner's summary.csv rows."""
    out: dict[int, dict] = {}
    for r in rows:
        t = int(r["task"])
        d = out.setdefault(t, {"n": 0, "c": 0, "status": collections.Counter()})
        d["status"][r["status"]] += 1
        if r["status"] in ("PASS", "FAIL"):
            d["n"] += 1
            d["c"] += r["status"] == "PASS"
    return out


def bootstrap_ci(values: list[float], reps: int = 10000, seed: int = 0) -> tuple[float, float]:
    if not values:
        return (float("nan"), float("nan"))
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(values, k=len(values))) / len(values) for _ in range(reps))
    return means[int(0.025 * reps)], means[int(0.975 * reps) - 1]


def tier_table(tasks: dict[int, dict], tiers: dict[str, str]) -> dict[str, dict]:
    groups: dict[str, list[int]] = collections.defaultdict(list)
    for t, d in tasks.items():
        if d["n"] == 0:
            continue
        groups[tiers.get(str(t), "Unknown")].append(t)
        groups["All"].append(t)
    table = {}
    for tier, ids in groups.items():
        p1 = [tasks[t]["c"] / tasks[t]["n"] for t in ids]
        p5 = [pass_at_k(tasks[t]["n"], tasks[t]["c"], 5) for t in ids]
        table[tier] = {"tasks": len(ids), "trials": sum(tasks[t]["n"] for t in ids),
                       "pass@1": 100 * sum(p1) / len(p1), "pass@1_ci95": [100 * x for x in bootstrap_ci(p1)],
                       "pass@5": 100 * sum(p5) / len(p5), "pass@5_ci95": [100 * x for x in bootstrap_ci(p5)]}
    return table


def relay_audit(chain: list[pathlib.Path]) -> dict:
    calls = []
    for d in chain:  # every call of every run in the chain, including those of discarded partial tasks
        path = d / "relay_calls.jsonl"
        if path.exists():
            calls += [json.loads(l) for l in path.read_text().splitlines() if l.strip()]
    ok = [c for c in calls if c.get("status") == 200]
    return {
        "calls": len(calls),
        "ok": len(ok),
        "failed": len(calls) - len(ok),
        "retried": sum(1 for c in ok if c.get("attempts", 1) > 1),
        "cost_usd": round(sum(c.get("cost") or 0 for c in ok), 6),
        "uncosted_calls": sum(1 for c in ok if c.get("cost") is None),
        "providers": dict(collections.Counter(c.get("provider") for c in ok)),
        "finish_length": sum(1 for c in ok if c.get("finish_reason") == "length"),
        "empty_content": sum(1 for c in ok if not c.get("content_chars")),
        "prompt_tokens": sum(c.get("prompt_tokens") or 0 for c in ok),
        "completion_tokens": sum(c.get("completion_tokens") or 0 for c in ok),
    }


def expected_tasks(spec: str, benchmark_tsv: pathlib.Path) -> list[int]:
    """Task ids a run selected (--task-range or --task-ids), restricted to the suite, as the runner does."""
    with open(benchmark_tsv, newline="") as f:
        available = {int(r["Id"]) for r in csv.DictReader(f, delimiter="\t") if (r.get("Id") or "").strip().isdigit()}
    if "," in spec or spec.strip().isdigit():
        wanted = {int(x) for x in spec.split(",") if x.strip()}
    else:
        lo, hi = sorted(int(x) for x in spec.replace(":", "-").split("-", 1))
        wanted = set(range(lo, hi + 1))
    return sorted(wanted & available)


def find_summary(run_dir: pathlib.Path) -> pathlib.Path | None:
    hits = sorted((run_dir / "ws" / "task" / "feedback_runs").glob("*/summary.csv"))
    return hits[-1] if hits else None


def run_chain(run_dir: pathlib.Path) -> list[pathlib.Path]:
    """The run and the runs it resumes (run.py --resume), oldest first."""
    chain, seen = [], set()
    d: pathlib.Path | None = pathlib.Path(run_dir).resolve()
    while d is not None and d not in seen:
        seen.add(d)
        chain.append(d)
        prev = json.loads((d / "meta.json").read_text()).get("resumes")
        d = pathlib.Path(prev) if prev else None
    return chain[::-1]


def merged_rows(chain: list[pathlib.Path]) -> list[dict]:
    """summary.csv rows across a resume chain; a later run's rows replace an earlier run's for its tasks."""
    by_task: dict[str, list[dict]] = {}
    for d in chain:
        csv_path = find_summary(d)
        rows = list(csv.DictReader(open(csv_path))) if csv_path else []
        fresh: dict[str, list[dict]] = collections.defaultdict(list)
        for r in rows:
            fresh[r["task"]].append(r)
        by_task.update(fresh)
    return [r for rows in by_task.values() for r in rows]


def merged_tasks(chain: list[pathlib.Path]) -> dict[int, dict]:
    return per_task(merged_rows(chain))


def summarize(run_dir: pathlib.Path) -> dict:
    chain = run_chain(run_dir)
    meta = json.loads((chain[-1] / "meta.json").read_text())
    src = pathlib.Path(meta.get("src_dir") or HERE / ".work" / "src")
    tiers = json.loads((src / TIER_FILES[meta["suite"]]).read_text())["tiers"]
    summary_csv = find_summary(chain[-1])
    tasks = merged_tasks(chain)
    statuses = collections.Counter(s for d in tasks.values() for s in d["status"].elements())
    audit = relay_audit(chain)
    problems = []
    if audit["failed"]:
        problems.append(f"{audit['failed']} relay calls got no answer; affected trials are scored as failures")
    if set(statuses) - {"PASS", "FAIL"}:
        problems.append(f"trials not completed by the runner: {dict((k, v) for k, v in statuses.items() if k not in ('PASS', 'FAIL'))}")
    changed = sorted({f for d in chain for f in json.loads((d / "meta.json").read_text()).get("verifier_files_changed") or []})
    if changed:
        problems.append(f"verifier files changed during run: {changed}")
    first = json.loads((chain[0] / "meta.json").read_text())["runner_args"]
    want = int(first[first.index("--trials") + 1])
    expected = expected_tasks(first[1], chain[0] / "ws" / "benchmark.tsv")
    short = sorted(t for t in expected if tasks.get(t, {"n": 0})["n"] < want)
    if short:
        problems.append(f"{len(short)} of {len(expected)} tasks have fewer than {want} finished trials "
                        f"(run.py --resume {chain[-1]} to finish them): {short}")
    wanted = meta.get("providers")
    if wanted:
        stray = {p: n for p, n in audit["providers"].items() if p not in wanted}
        if stray:
            problems.append(f"calls served by providers outside the requested order {wanted}: {stray} "
                            "(OpenRouter fell back; precision and context may differ)")
    if audit["finish_length"]:
        problems.append(f"{audit['finish_length']} answers hit max_tokens (benchmark sets 8192)")
    return {"label": meta["label"], "suite": meta["suite"], "upstream_model": meta["upstream_model"],
            "pcbschemagen_commit": meta.get("pcbschemagen_commit"), "temperature": meta.get("temperature"),
            "summary_csv": str(summary_csv) if summary_csv else None, "runs": [str(d) for d in chain],
            "tiers": tier_table(tasks, tiers), "trial_status": dict(statuses), "relay": audit,
            "infra_clean": not problems, "problems": problems,
            "per_task": {t: {"n": d["n"], "c": d["c"], "tier": tiers.get(str(t))} for t, d in sorted(tasks.items())}}


def render(s: dict) -> str:
    lines = [f"{s['label']} on {s['suite']} ({s['upstream_model']}, PCBSchemaGen {str(s['pcbschemagen_commit'])[:7]}, "
             f"temperature {s['temperature']})", "",
             "| Tier | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) |", "|---|---|---|---|---|"]
    for tier in TIER_ORDER:
        r = s["tiers"].get(tier)
        if r:
            lines.append(f"| {tier} | {r['tasks']} | {r['trials']} | {r['pass@1']:.1f} ({r['pass@1_ci95'][0]:.1f}-{r['pass@1_ci95'][1]:.1f}) "
                         f"| {r['pass@5']:.1f} ({r['pass@5_ci95'][0]:.1f}-{r['pass@5_ci95'][1]:.1f}) |")
    a = s["relay"]
    lines += ["", f"Relay: {a['calls']} calls, {a['failed']} failed, {a['retried']} retried, ${a['cost_usd']:.4f} "
                  f"({a['uncosted_calls']} uncosted), providers {a['providers']}, {a['finish_length']} hit max_tokens, "
                  f"{a['empty_content']} empty answers.",
              *(["Pass@5 needs at least 5 trials per task; with fewer, the column is Pass@n "
                 f"(min trials per task here: {min(d['n'] for d in s['per_task'].values())})."]
                if s["per_task"] and min(d["n"] for d in s["per_task"].values()) < 5 else []),
              "Infrastructure clean." if s["infra_clean"] else "NOT infrastructure clean:\n- " + "\n- ".join(s["problems"])]
    return "\n".join(lines)


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        sys.exit(__doc__)
    run_dir = pathlib.Path(argv[0])
    aborted = json.loads((run_dir / "meta.json").read_text()).get("aborted")
    if aborted:
        print(f"{run_dir.name}: ABORTED, NOT SCORED ({aborted})")
        return 3
    s = summarize(run_dir)
    (run_dir / "scores.json").write_text(json.dumps(s, indent=2))
    text = render(s)
    (run_dir / "scores.md").write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Evaluation protocol

## P0: PCBSchemaGen

- Repository: https://github.com/HZou9/PCBSchemaGen_v2
- Dataset: https://huggingface.co/datasets/Hzou9/PCBSchemaGen-Benchmarks
- Paper: https://arxiv.org/abs/2602.00510
- PCBBench (62 reported tasks): first quantitative baseline.
- Open-Schematics-Eval (165 reported tasks): generalization evaluation; audit overlap with PCBBench and training data.

Harness: [pcbschemagen/](pcbschemagen/README.md) runs the paper's own refinement loop and verifier at a pinned commit, sandboxed, with call-level cost and provider logging. Acceptance gate: reproduce Gemma-4-31B on PCBBench before reporting Ripple.

Before running: verify dataset completeness, licenses, pinned revisions, official grader availability, task format and inference rules. Reproduce reference grading before measuring Ripple. Counts are reported, not independently validated here.

## P1: board-level HWE-Bench

- Repository: https://github.com/EDI-Systems/HWE-Bench
- Paper: https://arxiv.org/abs/2603.18102
- Do not confuse with the unrelated hardware bug-repair HWE-Bench (arXiv:2604.14709).

Full evaluation is blocked: project investigation found only one public task, Dataset/Consumer/Bathroom_Fan_XXXXX, out of 300 reported tasks. The other task specifications, datasheets, expert-written graders and LTspice libraries are not available to us. Do not reconstruct missing tasks and label them HWE-Bench.

Request from authors: full tasks, datasheets, static/dynamic graders, LTspice models/testbenches, system-to-module conversion utilities, license terms and/or author-run held-out evaluation. Outreach pending; no email sent.

Public example harness: implement four stages (module partitioning, component assignment, module schematic generation, system integration), Ripple client, dataset tree discovery, and grader validation against Correct/ and DeepSeek-V3 artifacts if available. Validate ngspice port against original LTspice grader; otherwise label results non-comparable. One task is a smoke test, not a benchmark score.

If full access is granted, match official single-pass settings (reported temperature 0.1, top_p 0.95; verify against paper/code), and correct overall design rate requiring static and dynamic checks. Report repeated-run results separately. Prefer author-held test evaluation.

## P2: PCBBench.org

https://pcbbench.org/ — distinct from PCBSchemaGen PCBBench. Assess native KiCad tasks and official availability before integration.

## Published results

Reference scores from other models, with each benchmark's protocol: [published_results.md](published_results.md).

## Common evaluation rules

Pin benchmark versions and record model revision, tool access, inference budget, sampling settings, seeds, and task-level outcomes. Keep official test cases and reference answers outside training and development. Use independent family-disjoint development tasks. Compare frozen baseline, tools-only, SFT, RL-only, and SFT+RL with matched budgets. Separate standalone model and agent-assisted results. Report failures, official single-pass metrics, and task-level bootstrap confidence intervals where sample size permits. Measure actual token costs before scaling.

Only the PCBSchemaGen harness is implemented so far; the other adapters are not.

# Ripple-PCB

Research objective: develop a state-of-the-art open-weight foundation model for PCB schematic generation through electrically verified synthetic data, supervised fine-tuning (SFT), and reinforcement learning with verifiable rewards (RLVR).

## Benchmark strategy

| Priority | Benchmark | Role |
|---|---|---|
| P0 | PCBSchemaGen PCBBench | First quantitative baseline; verify full dataset and grader access |
| P0 | Open-Schematics-Eval | Independent generalization evaluation; verify access and overlap |
| P0 | Independent development circuits | Training development and ablations |
| P1 | Board-level HWE-Bench public example | Harness smoke test only |
| P1 | Full board-level HWE-Bench | Flagship evaluation, blocked on author access |
| P2 | PCBBench.org | Practical native KiCad evaluation, subject to availability |

See [evaluation protocol](benchmarks/README.md) for links and acceptance gates.

## Parallel workstreams

- Evaluation: pin PCBSchemaGen releases, reproduce graders, establish frozen Ripple baselines, then implement the HWE-Bench public-example harness.
- Post-training: generate independent circuit tasks and repair trajectories, build electrical verifiers, run LoRA SFT on Modal, then RLVR. Optional mid-training only if justified by observed knowledge gaps.
- Output: start with SKiDL-compatible circuit generation; use a validated circuit representation and adapters for KiCad, SPICE and benchmark-specific formats. Native schematic rendering and model resolution require separate engineering.

Compare frozen, tools-only, SFT, RL-only and SFT+RL under matched inference budgets. Measure generalization to unseen component families and board architectures. Target best comparable published open-weight results, not a guaranteed leaderboard position.

## Status

Initial research scaffold; no benchmark scores or trained checkpoints are claimed. The RC generator and analytic verifier are pilots. The SKiDL data pipeline ([synthetic/skidl/](synthetic/skidl/README.md)) builds verified training records for 11 circuit families with build, ERC, structural and ngspice checks; it is not full PCB verification. Benchmark adapters and model-specific training integration require implementation and validation.

## Layout

- `synthetic/`: independent circuit task generation; `synthetic/skidl/` builds the verified SKiDL SFT/RLVR JSONL; [DATASETS.md](synthetic/DATASETS.md) surveys external circuit datasets
- `verification/`: electrical verification (SKiDL harness, structural checks, ngspice testbenches)
- `training/`: SFT and RLVR plans
- `benchmarks/`: evaluation protocol
- `modal/`: cloud execution scaffold
- `tests/`: generator and verifier tests
- `paper/`: research plan

## Quick start

Python 3.10+. Run `python -m synthetic.generate --count 20 --output tasks.jsonl` and `python -m unittest discover -s tests`. ngspice will be needed for future simulation integration.

## Evaluation integrity

Do not train on official benchmark test specifications, reference designs, or derived variants. Use independent development sets for model selection; report official evaluation separately. Audit overlap and provenance. Check licenses for component models, datasheets, datasets, and upstream code before redistribution.

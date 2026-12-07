# Ripple-PCB

Research project: post-train Ripple 65B for board-level electrical engineering and PCB schematic generation using verified synthetic data, supervised fine-tuning (SFT), and reinforcement learning with verifiable rewards (RLVR).

## Research goals

- Establish an unmodified Ripple baseline on board-level HWE-Bench and other compatible PCB schematic benchmarks.
- Generate independent, electrically verified circuit tasks and repair trajectories.
- Compare tool-only, SFT, RL-only, and SFT+RL approaches under matched inference budgets.
- Measure generalization to unseen component families and board architectures.

## Status

Initial research scaffold; no benchmark scores or trained checkpoints are claimed. Benchmark adapters and model-specific training integration require implementation and validation.

## Layout

- `synthetic/`: independent circuit task generation
- `verification/`: electrical verification
- `training/`: SFT and RLVR plans
- `benchmarks/`: evaluation protocol
- `modal/`: cloud execution scaffold
- `tests/`: generator and verifier tests
- `paper/`: research plan

## Quick start

Python 3.10+ and ngspice on PATH. Run `python -m synthetic.generate --count 20 --output tasks.jsonl` and `python -m unittest discover -s tests` after the scaffold is installed.

## Evaluation integrity

Do not train on official benchmark test specifications, reference designs, or derived variants. Use independent development sets for model selection; report official evaluation separately. Check licenses for component models, datasheets, datasets, and upstream code before redistribution.

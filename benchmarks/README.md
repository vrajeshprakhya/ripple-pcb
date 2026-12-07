# Evaluation protocol

Primary target: board-level HWE-Bench (https://github.com/EDI-Systems/HWE-Bench). Secondary target: PCBBench, subject to confirming task format and official rules.

Pin benchmark versions and record model revision, tool access, inference budget, seeds, and task-level outcomes. Keep official test cases and reference answers outside training and development. Use independent family-disjoint development tasks. Compare frozen baseline, tools-only, SFT, RL-only, and SFT+RL. Report failures and confidence intervals. Official adapters are not implemented yet.

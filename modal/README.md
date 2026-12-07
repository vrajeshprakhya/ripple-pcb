# Modal execution plan

Use GPU workers for Ripple training and rollouts; CPU workers for circuit generation and isolated ngspice/KiCad verification. Persist datasets and checkpoints in versioned Modal Volumes. Begin with a memory and throughput probe; choose GPU count based on measured memory. Set explicit run budgets and timeouts. Do not execute arbitrary model-generated code without isolation.

First benchmark integration: PCBSchemaGen PCBBench and Open-Schematics-Eval, subject to access and grader validation. Keep official test artifacts separate from training volumes. HWE-Bench public task is a separate smoke-test harness; full run is blocked on author access. Validate LTspice/ngspice parity before claiming comparable results. Parallelize CPU grading with bounded concurrency. Measure actual token usage, provider pricing, CPU runtime and GPU hours before launching large runs.

Modal deployment code is not implemented yet.

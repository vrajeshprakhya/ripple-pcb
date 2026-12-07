# Modal execution plan

Use GPU workers for Ripple training and rollouts; CPU workers for circuit generation and isolated ngspice/KiCad verification. Persist datasets and checkpoints in versioned Modal Volumes. Begin with a memory and throughput probe; choose GPU count based on measured memory. Set explicit run budgets and timeouts. Do not execute arbitrary model-generated code without isolation.

Modal deployment code is not implemented yet.

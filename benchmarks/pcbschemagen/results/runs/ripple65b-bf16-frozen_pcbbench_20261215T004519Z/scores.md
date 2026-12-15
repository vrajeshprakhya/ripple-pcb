ripple65b-bf16-frozen on pcbbench (ripple-base, PCBSchemaGen a4bf0b6, temperature runner default (0.5))

| Tier | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) |
|---|---|---|---|---|
| Easy | 4 | 60 | 60.0 (40.0-86.7) | 97.4 (93.7-99.9) |
| All | 4 | 60 | 60.0 (40.0-86.7) | 97.4 (93.7-99.9) |

Relay: 231 calls, 0 failed, 0 retried, $0.0000 (231 uncosted), providers {None: 231}, 154 hit max_tokens, 148 empty answers.
NOT infrastructure clean:
- 58 of 62 tasks have fewer than 15 finished trials (run.py --resume ~/ripple-pcb/benchmarks/pcbschemagen/.work/runs/ripple65b-bf16-frozen_pcbbench_20261215T004519Z to finish them): [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 49, 50, 51, 52, 54, 55, 56, 57, 58, 59, 60, 61, 62, 64, 65]
- 154 answers hit max_tokens (benchmark sets 8192)

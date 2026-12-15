ripple65b-bf16-frozen-smoke1call on pcbbench (ripple-base, PCBSchemaGen a4bf0b6, temperature runner default (0.5))

| Tier | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) |
|---|---|---|---|---|
| Easy | 2 | 6 | 50.0 (0.0-100.0) | 50.0 (0.0-100.0) |
| Medium | 2 | 6 | 16.7 (0.0-33.3) | 50.0 (0.0-100.0) |
| Hard | 1 | 3 | 0.0 (0.0-0.0) | 0.0 (0.0-0.0) |
| All | 5 | 15 | 26.7 (0.0-66.7) | 40.0 (0.0-80.0) |

Relay: 30 calls, 0 failed, 0 retried, $0.0000 (30 uncosted), providers {None: 30}, 19 hit max_tokens, 18 empty answers.
Pass@5 needs at least 5 trials per task; with fewer, the column is Pass@n (min trials per task here: 3).
NOT infrastructure clean:
- 19 answers hit max_tokens (benchmark sets 8192)

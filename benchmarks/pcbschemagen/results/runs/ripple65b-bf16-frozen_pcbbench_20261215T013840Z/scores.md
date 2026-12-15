ripple65b-bf16-frozen on pcbbench (ripple-base, PCBSchemaGen a4bf0b6, temperature runner default (0.5))

| Tier | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) |
|---|---|---|---|---|
| Easy | 17 | 255 | 83.9 (72.5-94.5) | 99.3 (98.2-100.0) |
| Medium | 28 | 420 | 81.2 (68.6-92.1) | 90.0 (78.6-99.6) |
| Hard | 17 | 255 | 12.2 (2.0-24.7) | 23.4 (5.9-42.9) |
| All | 62 | 930 | 63.0 (52.6-73.5) | 74.3 (63.7-84.4) |

Relay: 3351 calls, 0 failed, 0 retried, $0.0000 (3351 uncosted), providers {None: 3351}, 2132 hit max_tokens, 2008 empty answers.
NOT infrastructure clean:
- 2132 answers hit max_tokens (benchmark sets 8192)

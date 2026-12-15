ripple65b-bf16-frozen on pcbbench (ripple-base, PCBSchemaGen a4bf0b6, temperature runner default (0.5))

| Tier | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) |
|---|---|---|---|---|
| Easy | 17 | 255 | 21.6 (5.9-41.6) | 26.8 (9.2-47.8) |
| Medium | 28 | 420 | 30.2 (14.5-46.9) | 33.3 (16.7-51.1) |
| Hard | 17 | 255 | 0.0 (0.0-0.0) | 0.0 (0.0-0.0) |
| All | 62 | 930 | 19.6 (10.8-29.5) | 22.4 (12.7-32.8) |

Relay: 4245 calls, 3232 failed, 0 retried, $0.0000 (1013 uncosted), providers {None: 1013}, 666 hit max_tokens, 632 empty answers.
NOT infrastructure clean:
- 3232 relay calls got no answer; affected trials are scored as failures
- 666 answers hit max_tokens (benchmark sets 8192)

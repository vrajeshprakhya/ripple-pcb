gemma4-31b-bf16-full on pcbbench (google/gemma-4-31b-it, PCBSchemaGen a4bf0b6, temperature runner default (0.5))

| Tier | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) |
|---|---|---|---|---|
| Easy | 17 | 255 | 98.4 (95.3-100.0) | 100.0 (100.0-100.0) |
| Medium | 28 | 420 | 94.0 (87.4-98.6) | 99.4 (98.3-100.0) |
| Hard | 17 | 255 | 44.7 (28.2-61.2) | 72.2 (53.3-88.7) |
| All | 62 | 930 | 81.7 (73.7-89.2) | 92.1 (85.7-97.3) |

Relay: 2786 calls, 10 failed, 264 retried, $2.2147 (0 uncosted), providers {'OpenInference': 2776}, 0 hit max_tokens, 0 empty answers.
NOT infrastructure clean:
- 10 relay calls got no answer; affected trials are scored as failures

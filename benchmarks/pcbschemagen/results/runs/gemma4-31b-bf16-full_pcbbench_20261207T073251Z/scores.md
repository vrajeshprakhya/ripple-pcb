gemma4-31b-bf16-full on pcbbench (google/gemma-4-31b-it, PCBSchemaGen a4bf0b6, temperature runner default (0.5))

| Tier | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) |
|---|---|---|---|---|
| Easy | 17 | 255 | 98.4 (95.3-100.0) | 100.0 (100.0-100.0) |
| Medium | 23 | 345 | 94.5 (87.0-99.1) | 99.3 (98.0-100.0) |
| Hard | 7 | 105 | 38.1 (18.1-61.9) | 77.2 (59.2-92.8) |
| All | 47 | 705 | 87.5 (79.1-94.5) | 96.3 (92.4-99.2) |

Relay: 1955 calls, 0 failed, 9 retried, $1.3179 (0 uncosted), providers {'OpenInference': 1955}, 0 hit max_tokens, 0 empty answers.
NOT infrastructure clean:
- 15 of 62 tasks have fewer than 15 finished trials (run.py --resume /home/vraje/ripple-pcb/benchmarks/pcbschemagen/.work/runs/gemma4-31b-bf16-full_pcbbench_20261207T073251Z to finish them): [49, 50, 51, 52, 54, 55, 56, 57, 58, 59, 60, 61, 62, 64, 65]

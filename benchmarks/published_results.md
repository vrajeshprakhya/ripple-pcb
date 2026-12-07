# Published results on target benchmarks

Reference numbers reported by others, collected 2026-12-06. None were reproduced here. Settings differ between benchmarks, so compare only within a table, and only under the stated protocol. No Ripple result exists yet on any of them.

## P0: PCBSchemaGen (PCBBench, Open-Schematics-Eval)

Source: arXiv:2602.00510v2 (17 Jun 2026), Table 3, "Main results at T=4 refinement, n=15 trials/task". Transcribed from the arXiv HTML; PCBBench All Pass@1 cross-checked against Table 11.

Protocol: per (model, task), n=15 trajectories, each with T=4 LLM calls (1 generation + up to 3 verifier-driven refinements); a trajectory passes if any candidate is accepted. Pass@1 = trajectory pass rate; Pass@5 = Chen et al. unbiased estimator. Base temperature τ_base is not stated numerically in the parts read; refinement temperature is τ_base scaled per failure type, clamped to [0.1, 1.0]. Model access dates 2026-05-05/06.

These are framework results, not single-shot model scores: averaged over models, PCBBench Pass@1 is 39.2% at T=1 versus 65.6% at T=4. A Ripple number is comparable only under the same n, T and refinement loop. The README example (`--trials 5`) differs from the paper's n=15; pin the paper's settings.

Cells are Pass@1 / Pass@5 (%). "–" = not run (API cost, per the paper). Open/closed grouping as given in the paper.

### PCBBench (62 tasks: 17 easy, 28 medium, 17 hard)

| Model | Weights | Easy | Medium | Hard | All |
|---|---|---|---|---|---|
| Gemini 3.1 Pro | closed | 96.9 / 100 | 98.8 / 100 | 84.3 / 97.5 | 94.3 / 99.3 |
| GPT-5.4 | closed | 95.3 / 98.4 | 98.6 / 100 | 85.1 / 99.0 | 94.0 / 99.3 |
| DeepSeek V3.2 | open | 97.6 / 100 | 88.8 / 98.4 | 53.7 / 90.1 | 81.6 / 96.6 |
| Gemma-4-31B | open | 98.0 / 100 | 91.9 / 97.6 | 47.1 / 80.0 | 81.3 / 93.4 |
| MiniMax M2.5 | closed | 94.9 / 100 | 88.3 / 99.4 | 36.9 / 72.8 | 76.0 / 92.3 |
| Gemini 3.1 Flash-Lite | closed | 94.5 / 96.1 | 89.0 / 97.4 | 35.7 / 67.5 | 75.9 / 88.9 |
| Devstral-24B | open | 93.3 / 99.1 | 78.3 / 95.4 | 16.9 / 44.2 | 65.6 / 82.4 |
| Llama-4 Scout | open | 81.2 / 93.9 | 61.4 / 87.0 | 2.0 / 8.6 | 50.5 / 67.4 |
| Qwen3-Coder-30B | open | 83.1 / 99.6 | 54.0 / 84.7 | 5.9 / 18.0 | 48.8 / 70.5 |
| Circuitron (Gemma-4 backbone, agentic baseline) | open | 53.3 / 99.3 | 54.2 / 99.3 | 10.2 / 57.1 | 41.9 / 95.8 |
| Qwen3.5-27B | open | 54.5 / 94.0 | 44.9 / 88.3 | 21.2 / 58.6 | 40.2 / 81.7 |
| InternLM3-8B | open | 27.1 / 66.0 | 11.7 / 32.6 | 0.0 / 0.0 | 12.7 / 32.8 |

### Open-Schematics-Eval (165 tasks: 40 easy, 48 medium, 77 hard)

| Model | Weights | Easy | Medium | Hard | All |
|---|---|---|---|---|---|
| GPT-5.4 | closed | 87.8 / 96.3 | 86.0 / 97.7 | 70.7 / 86.0 | 79.3 / 91.9 |
| Gemma-4-31B | open | 86.8 / 94.5 | 66.1 / 82.7 | 63.4 / 83.9 | 69.8 / 86.1 |
| Gemini 3.1 Flash-Lite | closed | 72.5 / 89.6 | 61.4 / 83.2 | 37.5 / 65.0 | 52.9 / 76.3 |
| DeepSeek V3.2 | open | 76.2 / 94.2 | 43.5 / 70.4 | 30.3 / 58.9 | 45.3 / 70.8 |
| Qwen3.5-27B | open | 69.3 / 87.2 | 44.4 / 76.4 | 31.1 / 57.4 | 44.2 / 70.1 |
| Devstral-24B | open | 51.0 / 74.3 | 24.2 / 51.1 | 12.2 / 31.5 | 25.1 / 47.6 |
| Circuitron (Gemma-4 backbone, agentic baseline) | open | 48.2 / 98.1 | 26.0 / 84.6 | 3.2 / 8.3 | 20.7 / 48.4 |
| Qwen3-Coder-30B | open | 46.0 / 64.8 | 15.1 / 34.4 | 5.9 / 19.1 | 18.3 / 34.7 |
| Llama-4 Scout | open | 29.7 / 58.2 | 9.0 / 25.8 | 2.6 / 8.6 | 11.0 / 25.6 |
| InternLM3-8B | open | 8.3 / 23.0 | 0.8 / 4.0 | 0.1 / 0.4 | 2.3 / 6.9 |
| Gemini 3.1 Pro | closed | – | – | – | – |
| MiniMax M2.5 | closed | – | – | – | – |

## P1: board-level HWE-Bench (300 tasks; full set not public)

Source: arXiv:2603.18102, Table V. Metric: correct overall design rate (static and dynamic checks both pass). Four-stage prompted pipeline, no tools, temperature 0.1, top_p 0.95; number of samples not stated.

| Model | Correct overall design rate |
|---|---|
| Claude Sonnet 4.5 | 8.15% |
| GPT-5.2 | 6.58% |
| Gemini 3.1 Pro | 5.16% |
| DeepSeek-v3 | 5.12% |
| Qwen3-Max | 5.03% |
| Grok-4 | 4.4% |

Averages across models: static pass rate 71.84% (best: Claude Sonnet 4.5, 77.73%), dynamic 58.65% (best: Claude Sonnet 4.5, 67.92%).

## P2: PCBBench.org (120 tasks, provisional pilot)

Source: https://pcbbench.org/, records refreshed 2026-11-17. One attempt per public task, no held-out set, graders provisional, no overall ranking published. Every model runs as an agent inside a vendor CLI (Claude Code, Codex CLI, Antigravity), so these are agent-plus-model results, not bare-model scores. No entry is marked open-weight; GPT-OSS 120B has 3 tasks only.

Models with all 120 tasks completed:

| Model | Agent harness | Passed | Pass rate |
|---|---|---|---|
| Claude Opus 5.5 | Claude Code, max | 107/120 | 89.2% |
| GPT-6 Astra | Codex CLI, max | 104/120 | 86.7% |
| GPT-6.1 Sol | Codex CLI, max | 103/120 | 85.8% |
| Claude Sonnet 5.5 | Claude Code, max | 98/120 | 81.7% |
| GPT-6 Sol | Codex CLI, max | 97/120 | 80.8% |
| GPT-5.6 Sol | Codex CLI, max | 95/120 | 79.2% |
| GPT-6.1 Terra | Codex CLI, max | 91/120 | 75.8% |
| GPT-6 Luna | Codex CLI, max | 87/120 | 72.5% |

Partial runs (not comparable to full passes) include Gemini 3.8 Flash via Antigravity: high 83/118 (70.3%), medium 84/116 (72.4%).

## Implications for Ripple 65B

- No open-weight model above ~65B appears on any of these benchmarks.
- The strongest open-weight reference with full results on both PCBSchemaGen suites is Gemma-4-31B (PCBBench 81.3, OSE 69.8 Pass@1); DeepSeek V3.2 is higher on PCBBench (81.6) but much lower on OSE (45.3).
- Hard tiers separate models; report them, not only All.

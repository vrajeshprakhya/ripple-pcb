# PCBSchemaGen results: every run

All runs of this harness on PCBBench, December 2026. Each directory under `runs/` is one launch of
`run.py`, copied from `.work/runs/` with home-directory paths rewritten to `~`. Which runs count
toward a reported score is in the table below; the others are kept because their failures are part
of the record.

## What each run directory holds

| File | What it is |
|---|---|
| `meta.json` | Arm settings, runner arguments, PCBSchemaGen commit, verifier/runner file hashes, and `aborted` with the reason when a run was stopped |
| `scores.md`, `scores.json` | Pass@1 / Pass@5 per tier with task-level bootstrap 95% intervals, and the audit (`summarize.py`); absent for aborted runs |
| `relay_calls.jsonl` | One line per model call: status, latency, retries, tokens, `finish_reason`, `content_chars`, cost. No prompt or answer text |
| `relay_calls.jsonl.abort` | Present when the relay or sandbox bridge aborted the run: the reason and last error |
| `runner.log` | The runner's own progress output |
| `summary.csv` | The runner's per-trial summary |
| `trials/full/p<task>/trial_<n>/task_<id>_stats.json` | Per trial: tier, status, best reward, and per attempt the tokens, latency, whether a code block came back, reward and the verifier layer that failed |
| `trials/full/p<task>/trial_<n>/p<task>_results/attempt_<k>_skidl.py` | The design the model wrote on attempt k (SKiDL Python), exactly as the verifier scored it. Attempts whose answer had no code block have no file |
| `trials/full/p<task>/trial_<n>/run.log` | The trial's own progress log: Stage-1 component selection, each attempt's verifier output and feedback |
| `unfinished_trials/full/p<task>/trial_<n>/…` | Designs from trials that were still running when the run ended or was stopped; not scored |

`driver_logs/` holds the shell logs of the unattended launches (warm-up, run directory, exit).

Not included: the benchmark workspace copied into each run (PCBSchemaGen code, prompt templates,
task configs and component libraries, PolyForm Noncommercial). Full prompts and answer text,
including hidden reasoning, were never recorded.

## Runs

| Run | Model | Trials | Counts? | What happened |
|---|---|---|---|---|
| `gemma4-31b-bf16-full_pcbbench_20261207T073251Z` | Gemma-4-31B, OpenRouter (provider OpenInference) | 705 | yes, part 1 of 2 | Ended with 47 of 62 tasks finished; resumed below |
| `gemma4-31b-bf16-full_pcbbench_20261214T011015Z` | Gemma-4-31B | 225 | **yes: final Gemma score** (merges with the run above) | Finished the remaining 15 tasks. 10 relay calls failed (upstream HTTP 429) |
| `ripple65b-bf16-frozen_pcbbench_20261214T024442Z` | Ripple 65B, bf16 on Modal (2×H200, sglang) | 930 | **no: invalid** | Modal disabled the workspace at 04:19:54Z (spend limit); 3,232 later calls got HTTP 404 and were scored as failures. Its 19.6 is meaningless |
| `ripple65b-bf16-frozen-smoke1call_pcbbench_20261214T211224Z` | Ripple 65B | 15 | no: smoke test | 5 tasks × 3 trials, first design call only (`--num-of-retry 0`), to measure the cut-off rate and cost |
| `ripple65b-bf16-frozen_pcbbench_20261214T215350Z` | Ripple 65B | 56 | no: aborted | Stopped by the operator's cost guard: 16 parallel trials kept Modal on one container, too slow for the budget |
| `ripple65b-bf16-frozen_pcbbench_20261215T000504Z` | Ripple 65B | 56 | no: aborted | The sandbox bridge died at 64 parallel trials ("can't start new thread"); 27 trials after it timed out without reaching the model. Fixed by the selector bridge |
| `ripple65b-bf16-frozen_pcbbench_20261215T004519Z` | Ripple 65B | 60 | **yes, part 1 of 2** (tasks 1–4) | The runner could not start 64 threads under the 4 GB per-process limit; only tasks 1–4 were queued, and they completed normally |
| `ripple65b-bf16-frozen_pcbbench_20261215T010759Z` | Ripple 65B | 8 | no: aborted | Resume of the run above; Modal disabled the workspace again at 01:12:03Z (spend limit), and the relay aborted after 8 consecutive HTTP 404s |
| `ripple65b-bf16-frozen_pcbbench_20261215T013529Z` | Ripple 65B | 0 | no: killed | Resume killed after 3 minutes by a false trip of the operator's cost guard (its projection mixed in earlier launches' cost). Not marked aborted in `meta.json`; no trials finished |
| `ripple65b-bf16-frozen_pcbbench_20261215T013840Z` | Ripple 65B | 870 | **yes: final Ripple score** (merges with `…T004519Z`) | Tasks 5–65, 64 parallel trials, `--mem-gb 8`. 3,120 calls in this launch (3,351 with tasks 1–4), none failed |

`reasoning_probe_20261215/` holds raw Ripple responses with the reasoning parser bypassed: the `<think>` …
`</think>` delimiters, and a cut-off call whose reasoning never closed. See its README.

## Final scores (n = 15 trials per task, 62 tasks)

| Tier | Tasks | Gemma-4-31B Pass@1 | Pass@5 | Ripple 65B Pass@1 | Pass@5 |
|---|---|---|---|---|---|
| Easy | 17 | 98.4 (95.3–100.0) | 100.0 (100.0–100.0) | 83.9 (72.5–94.5) | 99.3 (98.2–100.0) |
| Medium | 28 | 94.0 (87.4–98.6) | 99.4 (98.3–100.0) | 81.2 (68.6–92.1) | 90.0 (78.6–99.6) |
| Hard | 17 | 44.7 (28.2–61.2) | 72.2 (53.3–88.7) | 12.2 (2.0–24.7) | 23.4 (5.9–42.9) |
| **All** | 62 | **81.7** (73.7–89.2) | **92.1** (85.7–97.3) | **63.0** (52.6–73.5) | **74.3** (63.7–84.4) |

Read the Ripple row with the cut-off rates in `../README.md`: most of its failures are answers that
never arrived because its hidden reasoning used the whole 8,192-token budget.

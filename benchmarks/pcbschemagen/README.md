# PCBSchemaGen baseline harness

Runs PCBSchemaGen's own refinement loop and verifier (arXiv:2602.00510v2) on a model of ours, so
results are comparable with the paper's Table 3 (see [published_results.md](../published_results.md)).
Their code is not copied here: it is PolyForm Noncommercial 1.0.0, so `setup.sh` fetches it at a
pinned commit into `.work/` (git-ignored). The benchmark data and KG are MIT.

## Setup

Needs `git`, `uv`, `bwrap` (bubblewrap), `prlimit`, and KiCad symbol libraries in
`/usr/share/kicad/symbols` (checked with KiCad 10.0.8; the paper used KiCad 9).

```bash
benchmarks/pcbschemagen/setup.sh
python3 -m unittest discover -s tests
```

`setup.sh` clones `HZou9/PCBSchemaGen_v2` at `a4bf0b6` (tag v3 plus a README-only change), builds a
Python 3.12 venv from their `requirements.txt` (`skidl==2.2.0`), and makes one workspace per suite.

## Running

```bash
python3 benchmarks/pcbschemagen/run.py --suite pcbbench --label ripple65b-frozen \
    --model ricursiveai/ripple-65b-preview --budget-usd 5
```

Defaults follow the paper: all tasks of the suite, n=15 trials per task, T=4 calls per trial
(`--num-of-retry 3`), Thompson-sampling scheduler, UCA context, v2 verifier, full feedback. Base
temperature is the runner's default, 0.5; the paper does not state it, so it is recorded, not chosen.
Use `--task-ids` or `--task-range`, and `--trials`, for small runs. `--suite ose` runs
Open-Schematics-Eval (tasks 101-265).

Any OpenAI-compatible endpoint works. The frozen Ripple baseline uses our Modal deployment
(`~/ripple_lora/ripple_serve.py`: SGLang, bf16 weights and KV cache, 2x H200, 32k context, scales to
zero after 5 idle minutes), because OpenRouter's only current Ripple provider does not disclose its
quantization:

```bash
(cd ~/ripple_lora && .venv/bin/modal deploy ripple_serve.py)   # bills only while containers are up
python3 benchmarks/pcbschemagen/run.py --suite pcbbench --label ripple65b-frozen-bf16 \
    --model ripple-base \
    --base-url https://vrajeshprakhya--ripple-serve-serve-base-h200.us-east.modal.run/v1 \
    --key-file ~/.ripple_modal_key --key-env RIPPLE_MODAL_KEY_UNSET --budget-usd 0
```

`--key-env` names an environment variable that is read before the key file; point it at an unset
name so an exported `OPENROUTER_API_KEY` is never sent to Modal. Modal calls report no cost, so the
relay's budget cap does not apply (`--budget-usd 0`); GPU time is the cost, and the first call waits
for a cold start of up to 40 minutes.

Each run writes `.work/runs/<label>_<suite>_<utc>/` with:

| File | Contents |
|---|---|
| `meta.json` | model, endpoint, provider order, pinned commit, runner arguments, verifier file hashes |
| `relay_calls.jsonl` | every model call: status, provider, tokens, reasoning tokens, exact cost, finish reason |
| `runner.log` | the runner's output |
| `ws/task/feedback_runs/*/summary.csv` | one row per trial, from their runner |
| `ws/task/feedback_runs/*/full/p<id>/trial_<n>/` | per-trial stats and every generated SKiDL file |
| `scores.md`, `scores.json` | Pass@1 and Pass@5 per tier with task-level bootstrap 95% intervals, and the audit |

### Stopping and resuming

A run can be stopped at any time (Ctrl-C, or the machine sleeping). To finish it, repeat the original
command with `--resume <run dir>`. Only tasks with fewer than `--trials` finished trials are rerun,
each from scratch, into a new run dir that points back at the old one; `summarize.py` follows the
chain and takes each task from the latest run that has it. The relay audit covers every call in the
chain. `--resume` refuses if label, suite, model, endpoint or trial count differ from the original.

The machine must stay awake while a run is going: a sleep kills in-flight connections, and a Modal
container mid-request keeps billing. For long runs, use an always-on machine:
[remote/README.md](remote/README.md) sets one up (`remote/bootstrap.sh`) and runs the pending arms
unattended (`remote/run_pending.sh`). `check_grader.py` confirms a new machine's verifier scores the
fixtures as the reference machine did.

### Gemma-4-31B reproduction (acceptance gate): passed

Completed 2026-12-14 (UTC). The run was split in two: 47 tasks on 2026-12-07 on the laptop, and the
other 15 resumed on 2026-12-14 in the Lima VM on the Mac Studio (Ubuntu 26.04, aarch64, 10 vCPU, 32 GiB).
Same settings in both parts: `google/gemma-4-31b-it` via OpenRouter, provider OpenInference only (no
fallbacks), temperature 0.5 (runner default), 15 trials per task, `--parallel-threads 6`,
PCBSchemaGen a4bf0b6. All 36 verifier files hash the same in both parts.

| PCBBench | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) | Paper Pass@1 / Pass@5 |
|---|---|---|---|---|---|
| Easy | 17 | 255 | 98.4 (95.3-100.0) | 100.0 (100.0-100.0) | 98.0 / 100 |
| Medium | 28 | 420 | 94.0 (87.4-98.6) | 99.4 (98.3-100.0) | 91.9 / 97.6 |
| Hard | 17 | 255 | 44.7 (28.2-61.2) | 72.2 (53.3-88.7) | 47.1 / 80.0 |
| All | 62 | 930 | 81.7 (73.7-89.2) | 92.1 (85.7-97.3) | 81.3 / 93.4 |

The paper's All row (Pass@1 81.3, Pass@5 93.4) lies inside this run's 95% intervals, as do seven of
its eight tier figures, so the harness reproduces the published row and Ripple results from it are
comparable to the paper's table. The exception is Medium Pass@5: the paper's 97.6 is just below this
run's interval (98.3-100.0). The run scored higher there (99.4), with 22 of 28 medium tasks at 15/15;
near the ceiling, a task-level bootstrap gives a very narrow interval.

- Relay: 2,786 calls, $2.21 in total (both parts), all answered calls served by OpenInference,
  none cut off at max_tokens, no empty answers.
- **Not infrastructure clean:** 10 calls (all in the resumed part, 2026-12-14 01:31-02:40 UTC) got
  HTTP 429 "temporarily rate-limited upstream" from OpenInference after 6 attempts each. Their trials
  are scored as failures. The relay log does not record which trials they were, so the scores above
  are a lower bound: at most 10 more passes, which is at most +1.1 points on All Pass@1.
- Hardest tasks: 49, 55 and 62 passed 0 of 15; 18, 19, 20 and 21 passed at most 4 of 15.

### Frozen Ripple 65B: completed 2026-12-15, uncapped

bf16 on Modal (plain endpoint, no speculative decoding): 2x H200, tensor parallel 2, sglang,
`--reasoning-parser ripple`, 32k context, no thinking budget. The harness and the paper's protocol are
unchanged, including `max_tokens` 8192 for design calls and 4096 for Stage-1.

| PCBBench | Tasks | Trials | Pass@1 (95% CI) | Pass@5 (95% CI) | Gemma-4-31B Pass@1 / Pass@5 |
|---|---|---|---|---|---|
| Easy | 17 | 255 | 83.9 (72.5-94.5) | 99.3 (98.2-100.0) | 98.4 / 100.0 |
| Medium | 28 | 420 | 81.2 (68.6-92.1) | 90.0 (78.6-99.6) | 94.0 / 99.4 |
| Hard | 17 | 255 | 12.2 (2.0-24.7) | 23.4 (5.9-42.9) | 44.7 / 72.2 |
| All | 62 | 930 | 63.0 (52.6-73.5) | 74.3 (63.7-84.4) | 81.7 / 92.1 |

**Most of Ripple's failures are cut-offs, not wrong designs.** With the reasoning parser, its hidden
reasoning goes to `reasoning_content`, and the runner reads only `content`. When the reasoning uses
the whole budget, the call ends with `finish_reason=length` and an empty answer, which the verifier
scores as "no code block". These are design attempts that hit 8,192 tokens with no code:

| Tier | Design attempts | Cut off, no code |
|---|---|---|
| Easy | 495 | 216 (44%) |
| Medium | 939 | 460 (49%) |
| Hard | 987 | 913 (93%) |

Stage-1 component selection (4,096 tokens) is cut off too. An empty Stage-1 answer falls back to the
full catalog. So this row measures Ripple under the paper's token budget, not its design ability
with room to finish. A server-side thinking budget would measure that instead, as a disclosed
deviation.

- Relay: 3,351 calls, none failed or retried. 2,132 hit max_tokens and 2,008 were empty, so the audit
  says "not infrastructure clean" for that reason alone. All verifier files hash the same before and
  after.
- Two launches, merged by `summarize.py`: tasks 1-4 from `...20261215T004519Z`, tasks 5-65 from
  `...20261215T013840Z`, on the same server and settings. Every other Ripple run in
  [`results/`](results/README.md) is invalid or aborted, and that index says why.
- **The first full run is void.** `...20261214T024442Z` scored Pass@1 19.6, but at 04:19:54 UTC the
  Modal workspace was disabled and 3,232 later calls got HTTP 404. The runner scored them as failed
  designs; it now aborts instead. The cause was a $20 workspace spend limit. Raise it before a long
  run: this run cost about $137 at about $11.6/h per container.
- Run conditions to disclose:
  - 64 parallel trials on up to 4 containers. Each trial runs as the paper specifies; only the
    scheduling differs.
  - `--mem-gb 8`, because 64 runner threads need more than the default 4 GB address space.
  - Harness fixes that change no trial: the relay and `run.py` abort on a dead endpoint, and the
    sandbox bridge is a single selector thread.

The command, from the Lima VM (10 vCPU, 32 GiB). Use 16 parallel requests on a 7.7 GB machine; 32
risks running out of memory there.

```bash
(cd ~/ripple_lora && .venv/bin/modal deploy ripple_serve.py)
python3 benchmarks/pcbschemagen/run.py --suite pcbbench --label ripple65b-bf16-frozen \
    --model ripple-base \
    --base-url https://vrajeshprakhya--ripple-serve-serve-base-h200.us-east.modal.run/v1 \
    --key-file ~/.ripple_modal_key --key-env RIPPLE_MODAL_KEY_UNSET \
    --trials 15 --parallel-threads 64 --mem-gb 8 --budget-usd 0 --timeout-hours 24
```

The app scales to zero by itself (`scaledown_window` 300 s); `modal app stop ripple-serve`
undeploys it. The first call waits for a cold start (2.5-3.5 minutes observed). The runner gives up
on a call after about 30 minutes, so a slower cold start would score as model failures: warm the
endpoint first with one request to `/v1/models`.

### Ripple findings so far

- Smoke on Modal bf16 (tasks 1, 5, 17, one trial each): 1 and 5 passed first time; 17 (hard) failed
  all four attempts without writing any code, each spending the whole 8,192-token output limit on
  hidden reasoning. The limit is the benchmark's own and applies to every model, so the frozen
  baseline keeps it; a separately labelled diagnostic arm with a higher limit would show how many
  hard-task failures are truncation rather than wrong designs.
- Plain Modal endpoint decodes at about 36 tokens/s per request (2x H200, fa3, no speculation).
- DFlash2 speculative decoding (`serve_base_dflash_h200` in `~/ripple_lora/ripple_serve.py`, draft
  pinned at `35609b3`) runs about 2.85x faster per request (2.2 to 3.8x over six prompts). Each
  endpoint is deterministic against itself at temperature 0 (6 of 6), but plain and DFlash2 agreed
  on only 3 of 6: a different numerical path, not noise. The frozen baseline therefore uses the
  plain endpoint; DFlash2 suits runs where speed matters more, labelled as such.

## How it is isolated

Their runner executes the model's Python (SKiDL) with a plain `subprocess.run`, no timeout, and the
full environment, API key included. Here:

- `proxy.py` (the relay) holds the key and is the only way out. It accepts
  `/v1/chat/completions` only, forces the configured model, leaves decoding settings alone, pins
  OpenRouter providers and asks for exact cost (both from ripple-agent), retries transient upstream
  errors, logs every call, and refuses calls past `--budget-usd`.
- The runner runs under `bwrap` with its own network namespace (loopback only, bridged to the relay's
  Unix socket by `sandbox_entry.py`), the home directory replaced by an empty tmpfs, a cleared
  environment holding a placeholder key, and per-process CPU, memory and file-size limits via
  `prlimit`.
- Each run gets a fresh copy of the workspace, and the verifier and runner files are hashed before
  and after; a change is reported.

Limits: model code can still write inside the run directory, including the per-trial workspaces
(hard-linked copies the hash check does not cover), and can call the relay. It cannot reach the
network or read the key. This is not a VM.

## Reading the results

`scores.md` ends with an audit, and a run is reportable only if it says "Infrastructure clean". It
flags:

- relay calls that never got an answer: their runner turns an API error into an empty answer, which
  would be scored as a model failure;
- trials the runner did not complete;
- answers cut off at the benchmark's `max_tokens=8192` (Ripple reasons in hidden tokens);
- calls OpenRouter served from a provider outside the requested order;
- verifier files that changed during the run.

A run stopped because the endpoint or the sandbox bridge failed is marked `aborted` in `meta.json`
and is not scored: the relay aborts after 8 consecutive failed calls or more than half of the last
50, and `run.py` aborts on a bridge failure or 8 "API Error" lines in the trial logs within 10
minutes (thresholds are flags on `run.py`). An aborted run cannot be resumed; start a fresh one.

## Acceptance gate

Before any Ripple number is reported, reproduce a published row with this harness. Gemma-4-31B on
PCBBench (paper: Pass@1 81.3, Pass@5 93.4 at n=15) is the reference: it is open-weight, on OpenRouter,
and the paper's runner was built around it. A result outside the bootstrap interval means the
harness, endpoint or settings differ from the paper's, and must be explained first. Passed on
2026-12-14: see [Gemma-4-31B reproduction](#gemma-4-31b-reproduction-acceptance-gate-passed).

## Findings so far

- **The verifier does not check what a simple passive circuit does.** On PCBBench task 1 (60 V to
  3.3 V divider) it gives 1.0 to a correct divider, to one with the top resistor shorted, and to one
  with the output tied to ground (fixtures in `fixtures/`). It does catch syntax errors (0.1) and
  unknown parts (0.3). This is the published grader's behaviour, reproduced faithfully; it means easy
  passive tasks can pass without a working circuit.
- **OpenRouter currently serves Ripple 65B only through Together** (quantization not disclosed,
  131k context), checked 2026-12-07. GMICloud and PrimeIntellect are not listed, so the requested
  order falls back. The audit flags this. A reportable frozen baseline should use a known-precision
  endpoint, e.g. our bf16 Modal deployment.
- Smoke run (2026-12-07, tasks 1 and 5, one trial each, Together): both passed on the first attempt,
  4 calls, $0.0054, 450 to 1,700 hidden reasoning tokens per call, none cut off. Two tasks, one
  trial: a wiring check, not a score.

- Gemma-4-31B pilot (2026-12-07, tasks 2, 24, 30 / 9, 38, 57 / 17, 21, 51, three trials each,
  OpenRouter default routing): Pass@1 Easy 100, Medium 88.9, Hard 44.4, against the paper's 98.0,
  91.9, 47.1. 83 calls, none failed, $0.062 ($0.0023 per trial). Calls went to ten providers
  quoting fp4 to bf16, so the full reproduction pins one bf16 provider. Three tasks per tier: a
  sanity check, not the acceptance gate.

## All runs

Every run of this harness, including invalid and aborted ones, is in
[`results/`](results/README.md), with its scores, relay call log and per-trial verifier outcomes.

Do not train on PCBBench or Open-Schematics-Eval tasks, their reference boards, generated designs
from these runs, or the fixtures here.

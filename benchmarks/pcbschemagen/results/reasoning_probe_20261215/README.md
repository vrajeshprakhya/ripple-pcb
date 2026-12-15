# Ripple 65B raw output, reasoning parser bypassed (2026-12-15)

The Modal deployment (`serve_base_h200`, sglang 0.5.19) runs with `--reasoning-parser ripple`, which moves the
model's reasoning into `reasoning_content` and returns only the answer as `content`. These responses were
requested with `separate_reasoning: false` and `skip_special_tokens: false`, so `content` holds exactly what the
model generated, delimiters included. Server settings were otherwise unchanged.

## What they show

- **Delimiters are plain-text `<think>` … `</think>`.** The model writes `<think>\n` itself as the first thing it
  generates (the chat template does not add it), and closes with `</think>\n` followed by the answer.
- **The model decides per prompt whether to think.** Short prompts get a direct answer with no `<think>` block,
  and the raw and parsed responses are identical.
- **An unclosed block is all reasoning.** When generation hits `max_tokens` before `</think>`, the parser returns
  everything as reasoning and `content` is empty: the empty answers counted as cut off in the PCBSchemaGen run.
- `usage.reasoning_tokens` is 0 in every response, so the token counts do not separate reasoning from answer.

## Files

| File | Prompt | Settings | Result |
|---|---|---|---|
| `short_arith_raw.json` / `short_arith_parsed.json` | "What is 17 * 23? Answer briefly." | max_tokens 4096, temperature 0 | 9 tokens, no `<think>`; raw = parsed |
| `sallen_key_raw.json` / `sallen_key_parsed.json` | Unity-gain Sallen-Key Butterworth low-pass, 10 kHz, E24 resistors and E6 capacitors | max_tokens 6144, temperature 0 | 299 tokens, no `<think>`; raw = parsed |
| `bench_task2_call1_component_selection.json` | PCBBench task 2, Stage 1 (component selection): one user message | max_tokens 4096, temperature 0.2 (the harness's own settings) | `finish_reason: length` at 4,096 tokens; `<think>` never closed; the reasoning ends in a repeating loop |
| `bench_task2_call2_design.json` | PCBBench task 2, design call: system + user message | max_tokens 8192, temperature 0.5 (the harness's own settings) | 7,307 tokens; `</think>` at character 19,192 of 22,174, so about 85% of the output is reasoning |

The two `*_parsed.json` files are the same request with `separate_reasoning: true` (the server default), for comparison.

The PCBBench responses come from one trial of task 2 (an isolated 400 V sensing front end with an AMC1350),
captured by a local forwarder that added the two request fields; that trial's score was discarded. The benchmark's
prompts are not included (PCBSchemaGen is PolyForm Noncommercial).

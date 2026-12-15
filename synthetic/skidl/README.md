# Verified SKiDL training data

Builds one JSONL file of SKiDL schematic designs, each checked by build, part resolution, ERC,
structural rules and ngspice before it is kept. SKiDL is the target because PCBSchemaGen grades
SKiDL code; KiCad `.kicad_sch` output is a rendering step for later.

```bash
# once: SKiDL 2.2 (the version PCBSchemaGen pins), ngspice, KiCad 9 symbols
python3 -m venv .venv-skidl && .venv-skidl/bin/pip install skidl==2.2.0
brew install ngspice            # or: apt install ngspice
git clone --depth 1 --branch 9.0.0 https://gitlab.com/kicad/libraries/kicad-symbols.git ~/kicad-symbols
export RIPPLE_KICAD_SYMBOLS=~/kicad-symbols RIPPLE_SKIDL_PYTHON=$PWD/.venv-skidl/bin/python

# benchmark task specs, for the contamination check only
huggingface-cli download Hzou9/PCBSchemaGen-Benchmarks --repo-type dataset --local-dir .bench

PYTHONPATH=. .venv-skidl/bin/python -m synthetic.skidl.build --per-family 60 \
    --out outputs/skidl_sft.jsonl \
    --bench .bench/pcbbench/pcbbench.jsonl .bench/open_schematics/open_schematics.jsonl \
    --bench-ref-dir benchmarks/pcbschemagen/fixtures --bench-ref-lib benchmarks/pcbschemagen/.work/src/library
```

`--bench-ref-lib` points at PCBSchemaGen's own symbol library, which `benchmarks/pcbschemagen/setup.sh`
fetches; it lets the grader fixtures build so their graphs can be hashed.

Writes `outputs/skidl_sft.jsonl` and `outputs/skidl_sft.stats.json` (counts per family and stage,
drops and why, mutation mix). `*.jsonl` is git-ignored: the file is rebuilt from the seed, not
committed. Tests: `python -m unittest discover -s tests` (the verifier tests run when the
environment variables above are set and ngspice is installed).

## Pipeline

| Step | Module | What happens |
|---|---|---|
| 1. Templates | `families.py` | 11 parametric families: divider, RC low-pass, RC high-pass, non-inverting and inverting op-amp (MCP6001), LDO (AMS1117, LM1117, AP2112K), buck (TPS54202 with FB and EN dividers, bootstrap, inductor sized for 30 % ripple), LED driver (direct or 2N7002-switched), I2C pull-ups (sized from UM10204 rise time and 3 mA VOL), USB-C sink (Rd = 5.1 kΩ, checked against the Type-C vRd windows), BSS138 level shifter. Values come from E-series and parts from KiCad 9 symbols. Each design carries its own tests. |
| 2. Verification gate | `verification/skidl_verify.py`, `skidl_harness.py`, `spice.py` | The code runs in its own process against the pinned symbol libraries only. The harness checks, in order: build, part resolution, ERC (merged nets, undriven power pins), structure (required parts and ports, no floating pins, pin-to-net rules, components between nets with values in range), then ngspice cases built from the extracted netlist. Any failure drops the design. |
| 3. Repairs | `repair.py` | Six mutations (wrong value, swapped pins, net shorted to GND, dropped part, misspelled symbol, removed connection). A mutation is kept only if the verifier catches it. The record is a five-turn chat: task, broken code, verifier feedback, fixed code. |
| 4. Teacher sampling | `sample.py` | Optional. Fresh train specs go to an OpenAI-compatible endpoint; failures get feedback for up to 3 more calls (T = 4, as in PCBSchemaGen). A pass on call 1 becomes `teacher`; a later pass becomes `teacher_repair`, a trajectory built from the model's own mistakes. Outputs that never pass are dropped. |
| 5. Prompt variety | `prompts.py` | Five rule-based styles: `bench` (PCBSchemaGen field layout), `spec_list`, `narrative`, `terse`, `alt_units` (mV, kΩ, kHz). Optional LLM paraphrases are kept only if every port name, part number and numeric fact survives. |
| 6. Splits, dedupe, contamination | `splits.py` | Whole families are held out as `dev`: `rc_highpass`, `opamp_inverting` and `level_shifter`, each sharing parts with a train family but not its topology. Designs are deduplicated by valued Weisfeiler-Lehman graph hash (refs and net names ignored). Benchmark checks: same ports, voltages and specific part as a PCBBench or OSE task; a specific part shared at the same voltages; any shared 8-word sequence; a valued graph match with reference designs. Any hit drops the record. Matches on ports and voltages alone, and topology-only graph matches, are recorded in `benchmark_overlap`. |

## Record format

```jsonc
{
  "id": "ldo-s7-0012-generate-0",
  "kind": "generate",            // generate | repair | teacher | teacher_repair
  "family": "ldo", "split": "train",
  "spec": {"task": "...", "input_nodes": "VIN, GND", "output_nodes": "VOUT", "input_voltage": "5.0",
           "output_voltage": "3.3", "components": "AP2112K-3.3, C"},
  "prompt_style": "narrative",
  "messages": [{"role": "system", ...}, {"role": "user", ...}, {"role": "assistant", "content": "```python\n...```"}],
  "train_on": "last_assistant",  // mask the loss on everything before the final assistant turn
  "skidl": "from skidl import *\n...",
  "tests": {"ports": [...], "parts": [...], "connections": [...], "between": [...], "spice": [...]},
  "verify": {"pass": true, "n_checks": 12, "n_spice_measurements": 1},
  "netlist": {"parts": [...], "nets": [...]},
  "graph_hash": {"topo": "...", "valued": "..."},
  "benchmark_overlap": {"topology": false, "ports_and_voltages": []},
  "provenance": {"generator": "synthetic.skidl", "symbols": "kicad-symbols 9.0.0", "template": "ldo",
                 "params": {...}, "seed": 7, "bench_checked": ["pcbbench.jsonl", "open_schematics.jsonl"]},
  "repair": {"mutation": "swap_pins", "what": "...", "bad_code": "...", "feedback": "..."},  // repair only
  "teacher": {"model": "...", "temperature": 0.7, "calls": 2, "failed_stages": ["erc"]}         // teacher only
}
```

`tests` are written against port names and `pin:SYMBOL.PIN` references, never refs, so they work
as RLVR rewards for any design the policy writes, not only for the template's code.

## Running steps 4 and 5 against a model

```bash
python -m synthetic.skidl.build ... --teacher-specs 500 --sandbox \
    --teacher-base-url https://<modal-ripple>/v1 --teacher-model ripple-base --teacher-key-env RIPPLE_MODAL_KEY \
    --paraphrase-base-url https://<endpoint>/v1 --paraphrase-model <model> --paraphrase-key-env <ENV>
```

`--sandbox` runs model-written code under bwrap (Linux). Without it the build refuses teacher
sampling unless `--allow-unsandboxed-teacher` is passed. Frozen Ripple as teacher gives
self-distillation data; a stronger teacher needs terms that allow training on its outputs.

## Limits

- The IC models are behavioural: an op-amp with one pole and rail clamps, LDOs as clamped sources
  with dropout, and the buck as an averaged switch node. They check the circuit around the IC
  (dividers, enables, loads, orientation), not switching, stability or transients.
- SKiDL's KiCad 9 loader is used for every symbol; footprints are strings and are not checked.
- Eleven families cover passives, analog, power and simple interfaces. MCU minimum systems, gate
  drivers, isolation and half-bridges (much of PCBBench's hard tier) need more templates, or
  converted real designs (see [../DATASETS.md](../DATASETS.md)).
- The template prompts share sentence frames within a style. LLM paraphrasing (step 5) and
  teacher sampling (step 4) add the variety, but neither was run for this commit: no model
  endpoint was available. Both paths are covered by tests with a stub endpoint.

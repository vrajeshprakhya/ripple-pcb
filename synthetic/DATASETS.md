# External circuit datasets

Survey of public data that could feed SKiDL post-training, collected 2026-12-13. Sizes and
formats were checked against the files where noted; licenses are as stated by the publisher and
need a second look before redistribution. None of these is SKiDL. Each one needs a converter into
the record format of [skidl/README.md](skidl/README.md), and the converted designs then go through
the same verification gate and contamination checks before use.

## Schematic and PCB level

| Dataset | What it holds | Format, size | License | Use here |
|---|---|---|---|---|
| [SchGen](https://huggingface.co/datasets/microsoft/SchGen_dataset) ([arXiv:2605.30345](https://arxiv.org/abs/2605.30345)) | Natural-language requests paired with Python that drives the KiCad API to draw a schematic, plus reasoning traces. Sources are SparkFun boards. | `SchGen_dataset.jsonl`, 8,420 rows, 132 MB, chat `messages` + `meta` (checked); also `.kicad_sch` per block | MIT | Best prompt source for board-level requests. The code is KiCad-API editing, not SKiDL. Convert by parsing the bundled `.kicad_sch` files into netlists, emitting SKiDL and verifying. Drafts were written by GPT-5 from CC BY-SA SparkFun references, so check both before training on it. |
| [Open Schematics](https://huggingface.co/datasets/bshada/open-schematics) | KiCad projects from GitHub open hardware: raw `.kicad_sch`/`.kicad_pcb`, JSON and YAML renderings, rendered images, part lists, descriptions | Parquet, 87,931 rows, about 317 GB (checked) | CC BY 4.0 (card); the source projects have their own licenses | Largest source of real designs. Stream the `schematic_json` column, map nets to SKiDL and use only what passes the gate. Open-Schematics-Eval is drawn from this collection, so dedupe against its 165 tasks by graph hash. |
| [PCBSchemaGen-Benchmarks](https://huggingface.co/datasets/Hzou9/PCBSchemaGen-Benchmarks) ([arXiv:2602.00510](https://arxiv.org/abs/2602.00510)) | PCBBench (62 tasks) and Open-Schematics-Eval (165 tasks): task text, ports, voltages, components | `pcbbench.jsonl`, `open_schematics.jsonl` (checked) | MIT (data); code is PolyForm Noncommercial | **Evaluation only.** Never train on these. The build uses them as the contamination reference (`--bench`). |
| [PCB-QA](https://arxiv.org/abs/2606.23704) | 480 question-answer pairs about early-stage KiCad designs, with KiCad-to-JSON netlist scripts | JSON; released at an anonymous review link only | not stated | Their KiCad-to-JSON scripts are a possible starting point for the Open Schematics converter. Too small to train on. |
| [HWE-Bench (board level)](https://arxiv.org/abs/2603.18102) | 300 board-design tasks with static and dynamic graders | 1 public task | see repo | Evaluation only (see `benchmarks/README.md`). |
| [atopile packages](https://github.com/atopile/packages) | First-party reusable circuit modules (regulators, MCUs, sensors) in the `ato` language, with part constraints and assertions | Git repo | MIT | Reviewed, real modules with parameter assertions. A translator from `ato` to SKiDL would add industrial parts and pinouts the templates lack. |

## Analog and netlist level (SPICE, transistor level)

These target IC-level analog design rather than boards. They help most for the op-amp and filter
families and for general netlist fluency; translating them to SKiDL is mostly a matter of mapping
primitives onto KiCad `Device` and `Simulation_SPICE` symbols.

| Dataset | What it holds | Format, size | License |
|---|---|---|---|
| [Masala-CHAI](https://github.com/jitendra-bhandari/Masala-CHAI) ([arXiv:2411.14299](https://arxiv.org/abs/2411.14299)) | About 7,500 textbook schematics with extracted SPICE netlists and captions; the repo also ships `analoggenie.jsonl`, 2,950 chat pairs of circuit description to netlist (checked) | JSONL + images | MIT (repo). A later audit ([arXiv:2604.23195](https://arxiv.org/abs/2604.23195)) found only about 6,000 complete triplets, so verify before use. |
| [AnalogGenie](https://github.com/xz-group/AnalogGenie) ([ICLR 2025](https://arxiv.org/abs/2503.00205)) | Analog IC topologies across 11 circuit types, as SPICE netlists and pin-level graph sequences | SPICE + scripts | MIT |
| [LaMAGIC dataset](https://huggingface.co/datasets/turtleben/LaMAGIC-dataset) ([ICML 2024](https://proceedings.mlr.press/v235/chang24c.html)) | Power-converter topologies with 3 to 6 components (120k training points for 3 to 5) with simulated efficiency and voltage conversion ratio | JSON | not tagged |
| [AnalogCoder](https://github.com/laiyao1/AnalogCoder) ([AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/32016)) | 24 analog design tasks with PySpice testbenches | Python | MIT |
| [AMSNet](https://ams-net.github.io/) ([arXiv:2405.09045](https://arxiv.org/abs/2405.09045)) | Transistor-level schematic images paired with netlists | images + netlists | GPL-3.0 (site repo) |

## What the literature says about building this kind of data

- **Verify before training, and give feedback.** PCBSchemaGen runs a frozen model in a loop with
  layered verification and verifier feedback, reaching 65.6% Pass@1 at four calls against 39.2% at
  one call (averaged over models, Table 3). That loop is why the repair records here pair broken
  code with verifier feedback rather than with a bare error.
- **Real designs are scarce, so synthesise.** SchGen reports that PCB schematics are not available
  at training scale and builds 8,420 examples from 1,390 designs by LLM drafting plus human
  correction. CircuitSynth ([arXiv:2407.10977](https://arxiv.org/abs/2407.10977)) and LaMAGIC
  generate topologies by random search checked in ngspice. AutoCircuit-RL
  ([arXiv:2506.03122](https://arxiv.org/abs/2506.03122)) instruction-tunes on such data and then
  refines with RL on simulator rewards, the same SFT-then-RLVR order as `training/README.md`.
- **SPICE alone is not enough.** PCBSchemaGen notes that simulation does not check schematic-level
  correctness (pin roles, power pins, connector pinouts), so the gate here runs ERC and structural
  checks before SPICE. Masala-CHAI and its later audit show that unverified extraction leaves many
  bad netlists.
- **Contamination.** Open-Schematics-Eval comes from the Open Schematics collection, so anything
  converted from that collection must be graph-hash deduplicated against the eval designs, not
  only text-matched.
- **Industry.** Flux reports training its Copilot on designs made in its own tool
  ([Flux blog](https://flux.ai/p/blog/design-circuits-with-natural-language-copilot-upgrade)).
  atopile publishes its module library under MIT. Neither releases training data.

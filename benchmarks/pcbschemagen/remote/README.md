# Running the harness on an always-on machine

The PCBSchemaGen runs take hours and stall if the machine running them sleeps (2026-12-07: a
six-hour sleep froze the Gemma run at 706 of 930 trials). Run them on a machine that stays up, in a
persistent session, and check in from anywhere. The model still runs elsewhere (Ripple on Modal GPUs,
Gemma on OpenRouter); this machine only runs the harness and the verifier on CPU.

[Rex](https://codely.com/en/cafe/rex-terminal-t02c) (Superlogical) fits: its server keeps sessions
alive after the client disconnects and reaches remote hosts over Tailscale. Note that a Rex server
on a laptop still stops when the laptop sleeps; the server has to live on the always-on machine.
`tmux` on the same machine works equally well.

## The machine

- Ubuntu 26.04 (the reference machine), a regular VM rather than a container service: the sandbox
  needs `bwrap` and unprivileged user namespaces.
- 4+ vCPUs and 16 GB RAM for 16 to 32 parallel trials (each trial process holds about 180 MB, plus
  short spikes while a design is checked). The reference machine had 7.7 GB, which capped Ripple at 16.
- 20 GB disk.

## Steps

1. Create the VM, install Tailscale and the Rex server (or tmux), and connect from your machine.
2. Copy the keys, from your machine:

   ```bash
   scp ~/.openrouter_key ~/.ripple_modal_key ~/.modal.toml VM:~/
   ssh VM 'chmod 600 ~/.openrouter_key ~/.ripple_modal_key ~/.modal.toml'
   ```

   `.modal.toml` lets `run_pending.sh` stop the Modal app when the Ripple run ends.
3. On the VM: `curl -fsSL https://raw.githubusercontent.com/vrajeshprakhya/ripple-pcb/main/benchmarks/pcbschemagen/remote/bootstrap.sh | bash`.
   It installs packages, clones this repo to `~/ripple-pcb`, runs `setup.sh`, the offline tests and
   `check_grader.py`, and lists any missing keys. If it reports that `bwrap` cannot create user
   namespaces, it prints the AppArmor profile that allows it.
4. To resume the stopped Gemma run instead of redoing its 47 finished tasks, copy it across (70 MB):

   ```bash
   rsync -a ~/ripple-pcb/benchmarks/pcbschemagen/.work/runs/gemma4-31b-bf16-full_pcbbench_20261207T073251Z \
       VM:~/ripple-pcb/benchmarks/pcbschemagen/.work/runs/
   ```

5. Deploy the Ripple endpoint from the machine that has `~/ripple_lora` (takes seconds, no cost until
   the first request): `cd ~/ripple_lora && .venv/bin/modal deploy ripple_serve.py`.
6. In a Rex session (or `tmux new -s bench`) on the VM:

   ```bash
   cd ~/ripple-pcb && benchmarks/pcbschemagen/remote/run_pending.sh
   ```

   It checks the grader, finishes Gemma (about 40 minutes), warms the Modal endpoint, runs the frozen
   Ripple baseline (4 to 5 hours at 16 parallel; `PCBSG_THREADS=32` on a 16 GB machine), and stops
   the Modal app when Ripple ends or fails. Run one arm with `run_pending.sh gemma` or
   `run_pending.sh ripple`. Close the client; reattach later to read the scores.
7. If the VM itself restarts mid-run, rerun the same arm with `--resume` on its run dir (see the
   harness README); `run_pending.sh` resumes Gemma automatically and starts Ripple afresh.

## Cost while it runs

- Modal: 2x H200 for the Ripple run's duration (one container at 16 parallel), billed per second;
  the app is stopped at the end. If anything goes wrong, `modal app stop ripple-serve --yes`.
- OpenRouter: Gemma, capped by the relay at $10 (about $1 left to spend).
- The VM itself.

## Results across machines

`check_grader.py` scores five hand-written fixtures and compares the rewards with the reference
machine's; `run_pending.sh` refuses to start if they differ. A run's `meta.json` records the pinned
PCBSchemaGen commit and the verifier file hashes, so results from the VM and the reference machine
can be compared or merged (`--resume` chains work across machines once the run dir is copied).

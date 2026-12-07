#!/usr/bin/env bash
# Prepare a fresh Ubuntu 26.04 VM to run the PCBSchemaGen harness unattended.
#
#   curl -fsSL https://raw.githubusercontent.com/vrajeshprakhya/ripple-pcb/main/benchmarks/pcbschemagen/remote/bootstrap.sh | bash
#   (or, from a clone: benchmarks/pcbschemagen/remote/bootstrap.sh)
#
# Installs system packages (sudo), uv and the Modal CLI, clones ripple-pcb, runs setup.sh, then checks
# that the sandbox works and the verifier scores the fixtures as the reference machine did. It never
# touches API keys: copy those yourself (see remote/README.md).
set -euo pipefail

REPO_URL="${RIPPLE_PCB_REPO:-https://github.com/vrajeshprakhya/ripple-pcb}"
DEST="${RIPPLE_PCB_DIR:-$HOME/ripple-pcb}"

say() { printf '\n== %s\n' "$*"; }

. /etc/os-release
if [ "${VERSION_ID:-}" != "26.04" ]; then
  echo "warning: tested on Ubuntu 26.04; this is ${PRETTY_NAME:-unknown}. The grader check below decides." >&2
fi

say "system packages"
sudo apt-get update -qq
# kicad-symbols: the verifier reads KiCad's symbol libraries; SKiDL does ERC itself, so the KiCad
# application is not needed. bubblewrap + util-linux (prlimit): the sandbox.
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
  git curl ca-certificates rsync tmux python3 bubblewrap util-linux kicad-symbols >/dev/null
dpkg-query -W -f='  ${Package} ${Version}\n' kicad-symbols bubblewrap

say "uv and the Modal CLI"
if ! command -v uv >/dev/null && [ ! -x "$HOME/.local/bin/uv" ]; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi
export PATH="$HOME/.local/bin:$PATH"
uv tool install -q modal >/dev/null 2>&1 || uv tool upgrade -q modal >/dev/null 2>&1 || true
modal --version || echo "modal CLI not available; run_pending.sh cannot stop the app for you" >&2

say "ripple-pcb"
if [ -d "$DEST/.git" ]; then
  git -C "$DEST" pull -q --ff-only
else
  git clone -q "$REPO_URL" "$DEST"
fi
cd "$DEST"
git log -1 --format='  %h %s'

say "PCBSchemaGen workspace"
benchmarks/pcbschemagen/setup.sh

say "sandbox"
if ! bwrap --unshare-all --die-with-parent --ro-bind / / true 2>/dev/null; then
  cat >&2 <<'EOF'
bwrap cannot create user namespaces here. On Ubuntu this is usually AppArmor's restriction on
unprivileged user namespaces. Allow it for bwrap only (needs sudo), then rerun this script:

  sudo tee /etc/apparmor.d/bwrap >/dev/null <<'PROFILE'
abi <abi/4.0>,
include <tunables/global>
profile bwrap /usr/bin/bwrap flags=(unconfined) {
  userns,
  include if exists <local/bwrap>
}
PROFILE
  sudo apparmor_parser -r /etc/apparmor.d/bwrap
EOF
  exit 1
fi
echo "  bwrap ok"

say "tests (offline, include the sandbox isolation test)"
python3 -W ignore -m unittest discover -s tests 2>&1 | tail -3

say "grader consistency"
python3 benchmarks/pcbschemagen/check_grader.py

say "keys"
for f in "$HOME/.openrouter_key" "$HOME/.ripple_modal_key" "$HOME/.modal.toml"; do
  if [ -s "$f" ]; then echo "  present: $f"; else echo "  MISSING: $f (copy it from your machine, chmod 600)"; fi
done

say "done"
echo "Next: start a persistent session (Rex, or tmux new -s bench) and run"
echo "  benchmarks/pcbschemagen/remote/run_pending.sh"

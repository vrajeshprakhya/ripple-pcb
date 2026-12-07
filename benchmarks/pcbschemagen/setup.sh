#!/usr/bin/env bash
# Fetch PCBSchemaGen at a pinned commit, build its Python environment, and build one workspace per
# suite. Everything lands in benchmarks/pcbschemagen/.work/ (git-ignored).
#
# Their code is PolyForm Noncommercial 1.0.0, so it is fetched, never copied into this repo.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${PCBSG_WORK:-$HERE/.work}"
REPO_URL="https://github.com/HZou9/PCBSchemaGen_v2"
PIN="a4bf0b6925479c9ebe3b6e334315e7fc5dc38809"   # main as of 2026-11-05: tag v3 (447ab02) + README-only change
PY="${PCBSG_PYTHON:-3.12}"

mkdir -p "$WORK"
SRC="$WORK/src"
if [ ! -d "$SRC/.git" ]; then
  git clone -q "$REPO_URL" "$SRC"
fi
git -C "$SRC" fetch -q origin
git -C "$SRC" -c advice.detachedHead=false checkout -q "$PIN"
test -z "$(git -C "$SRC" status --porcelain)" || { echo "checkout at $SRC has local changes; refusing" >&2; exit 1; }
echo "pcbschemagen at $(git -C "$SRC" rev-parse --short HEAD)"

if [ ! -x "$WORK/venv/bin/python" ]; then
  uv venv -q --python "$PY" "$WORK/venv"
fi
uv pip install -q --python "$WORK/venv/bin/python" -r "$SRC/requirements.txt"

for suite in pcbbench ose; do
  # make_workspace.py only copies files; run it with -I so it cannot import from its own directory.
  "$WORK/venv/bin/python" -I "$SRC/scripts/make_workspace.py" --suite "$suite" --out "$WORK/ws_$suite" --force >/dev/null
  echo "workspace: $WORK/ws_$suite"
done

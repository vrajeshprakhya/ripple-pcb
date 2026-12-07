#!/usr/bin/env bash
# Run the pending PCBSchemaGen arms unattended, inside a persistent session (Rex or tmux).
#
#   benchmarks/pcbschemagen/remote/run_pending.sh [gemma] [ripple]     (default: both, in that order)
#
# gemma:  finishes the Gemma-4-31B reproduction gate with --resume if its earlier run dir has been
#         copied here (see remote/README.md), otherwise starts it from scratch (~$2.20).
# ripple: the frozen Ripple 65B baseline on the plain bf16 Modal endpoint. The ripple-serve app must
#         already be deployed (modal deploy ripple_serve.py, from the machine that has ~/ripple_lora).
#         The endpoint is warmed first, and the app is stopped when the run ends or fails, so GPUs
#         do not bill after the run.
#
# Everything is logged to .work/pending_<utc>.log as well as the terminal.
set -uo pipefail

cd "$(dirname "$0")/../../.."
export PATH="$HOME/.local/bin:$PATH"
unset OPENROUTER_API_KEY   # keys come from files; never let one leak to the other endpoint
H=benchmarks/pcbschemagen
RUNS=$H/.work/runs
LOG=$H/.work/pending_$(date -u +%Y%m%dT%H%M%SZ).log
URL=https://vrajeshprakhya--ripple-serve-serve-base-h200.us-east.modal.run/v1
ARMS=("$@"); [ ${#ARMS[@]} -eq 0 ] && ARMS=(gemma ripple)
THREADS=${PCBSG_THREADS:-16}
exec > >(tee -a "$LOG") 2>&1
echo "pending arms: ${ARMS[*]}  log: $LOG  threads: $THREADS"

python3 $H/check_grader.py || { echo "grader differs from the reference machine; stopping"; exit 1; }

run_gemma() {
  local prev
  prev=$(ls -d $RUNS/gemma4-31b-bf16-full_pcbbench_* 2>/dev/null | sort | tail -1)
  local args=(--suite pcbbench --label gemma4-31b-bf16-full --model google/gemma-4-31b-it
              --provider OpenInference --no-fallbacks --trials 15 --parallel-threads 6
              --budget-usd 10 --timeout-hours 12)
  if [ -n "$prev" ]; then
    echo "== gemma: resuming $prev"
    python3 $H/run.py "${args[@]}" --resume "$prev"
  else
    echo "== gemma: no earlier run here, starting fresh"
    python3 $H/run.py "${args[@]}"
  fi
}

stop_app() { modal app stop ripple-serve --yes >/dev/null 2>&1 && echo "ripple-serve stopped" || echo "WARNING: could not stop ripple-serve; stop it yourself"; }

run_ripple() {
  local key code i
  key=$(cat "$HOME/.ripple_modal_key")
  trap stop_app EXIT
  echo "== ripple: warming $URL"
  for i in 1 2 3 4 5 6; do
    code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 2700 -H "Authorization: Bearer $key" "$URL/models")
    echo "  attempt $i: HTTP $code"
    [ "$code" = 200 ] && break
    sleep 30
  done
  [ "$code" = 200 ] || { echo "endpoint never became ready (is ripple-serve deployed?)"; return 1; }
  python3 $H/run.py --suite pcbbench --label ripple65b-bf16-frozen --model ripple-base --base-url "$URL" \
      --key-file ~/.ripple_modal_key --key-env RIPPLE_MODAL_KEY_UNSET \
      --trials 15 --parallel-threads "$THREADS" --budget-usd 0 --timeout-hours 14
}

rc=0
for arm in "${ARMS[@]}"; do
  case "$arm" in
    gemma) run_gemma || rc=1 ;;
    ripple) run_ripple || rc=1 ;;
    *) echo "unknown arm: $arm"; rc=1 ;;
  esac
done
echo "pending arms finished with status $rc; scores are in each run dir's scores.md"
exit $rc

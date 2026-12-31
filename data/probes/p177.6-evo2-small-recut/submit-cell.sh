#!/usr/bin/env bash
# usage: submit-cell.sh <dry|submit> <cell> <vendor> <threads> <label> <partition> <time> [dependency] [extra...]
set -euo pipefail
MODE=${1:?}; CELL=${2:?}; VENDOR=${3:?}; THREADS=${4:?}; LABEL=${5:?}; PART=${6:?}; TLIM=${7:?}; DEP=${8:-}
shift 8 || true
WORK=/home/shinaoka/work/p177.6
SLOT=/home/shinaoka/projects/workers/evo-w12/p177.6
CO="$SLOT/checkouts/small-$VENDOR"
BIN="$CO/target/faer-rev/ab8af9df84e7-$VENDOR/release/fbench"
args=(
  --local
)
if [[ "$MODE" == "submit" ]]; then args+=(--submit); elif [[ "$MODE" != "dry" ]]; then echo "ERROR: mode must be dry or submit" >&2; exit 2; fi
args+=(
  --workdir "$CO"
  --toolkit-root "$SLOT/toolkits/pinned"
  --python /usr/bin/python3
  --binary "$BIN"
  --profile evo2-zen5-16c-smt-off
  --record-dir "$CO/data/results"
  --link-preflight-config "$CO/benchmarks/link-preflight.yaml"
  --time "$TLIM" --partition "$PART"
  --nodes 1 --ntasks 1 --cpus-per-task 16 --mem 29000M --exclusive --parsable --json
  --job-name "$LABEL"
  --output "$WORK/logs/$LABEL-%j.out"
  --error "$WORK/logs/$LABEL-%j.err"
)
if [[ -n "$DEP" ]]; then args+=(--dependency "$DEP"); fi
args+=(--script "$WORK/scripts/cell.sbatch" -- "$CELL" "$VENDOR" "$THREADS" "$LABEL" "$@")
PYTHONPATH="$SLOT/toolkits/submit" exec /usr/bin/python3 "$SLOT/toolkits/submit/scripts/submit.py" "${args[@]}"

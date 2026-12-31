#!/usr/bin/env bash
# Submit/dry-run the remaining p177.6 evo2 small cells as one afterany chain.
set -euo pipefail
MODE=${1:?usage: submit-chain.sh dry|submit [previous-job-id]}
WORK=/home/shinaoka/work/p177.6
PREV=${2:-9717}
if [[ "$MODE" != "dry" && "$MODE" != "submit" ]]; then echo "ERROR: mode must be dry or submit" >&2; exit 2; fi
CELLS=(
  "openblas 4"
  "openblas 8"
  "openblas 16"
  "mkl 1"
  "mkl 4"
  "mkl 8"
  "mkl 16"
  "aocl 1"
  "aocl 4"
  "aocl 8"
  "aocl 16"
)
OUTDIR="$WORK/logs/chain-$MODE"
mkdir -p "$OUTDIR"
for spec in "${CELLS[@]}"; do
  read -r vendor threads <<< "$spec"
  label="p177.6-small-${vendor}-t${threads}"
  out="$OUTDIR/$label.json"
  dep="afterany:$PREV"
  "$WORK/scripts/submit-cell.sh" "$MODE" small "$vendor" "$threads" "$label" perf 00:40:00 "$dep" > "$out"
  if [[ "$MODE" == "dry" ]]; then
    python3 - "$out" "$label" <<'PY'
import json, sys
p, label = sys.argv[1], sys.argv[2]
d = json.load(open(p))
line = [l for l in d.get("text", "").splitlines() if l.startswith("[would submit]") or l.startswith("[dry run]")]
print("DRY " + label + " | " + " | ".join(line))
PY
  else
    jid=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["job_id"])' "$out")
    echo "SUBMIT $label job_id=$jid dep=$dep"
    PREV="$jid"
  fi
done

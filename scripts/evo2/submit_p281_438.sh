#!/usr/bin/env bash
# Submit p281.2 colmat-rs#438 x86-64 kernel-timing cells on evo2.
# Usage (on evo2, inside the prepared work directory):
#   bash scripts/evo2/submit_p281_438.sh --mode pilot --work-dir "$HOME/work/p281-438" \
#        --harness-dir "$HOME/work/p281-438/harness" --pin <40-hex>
#   bash scripts/evo2/submit_p281_438.sh --mode chain --after <pilot_job_id> ...
# Every cell is one sbatch --exclusive perf job; chain links use afterany, never afterok.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/submit_guard_common.sh"

MODE=""
AFTER=""
WORK_DIR=""
HARNESS_DIR=""
PIN=""
while [[ $# -gt 0 ]]; do
    case "$1" in
        --mode) MODE="$2"; shift 2 ;;
        --after) AFTER="$2"; shift 2 ;;
        --work-dir) WORK_DIR="$2"; shift 2 ;;
        --harness-dir) HARNESS_DIR="$2"; shift 2 ;;
        --pin) PIN="$2"; shift 2 ;;
        *) echo "ERROR: unknown option $1" >&2; exit 2 ;;
    esac
done
[[ "$MODE" == "pilot" || "$MODE" == "chain" ]] || { echo "ERROR: --mode pilot|chain required" >&2; exit 2; }
[[ -n "$WORK_DIR" && -n "$HARNESS_DIR" && -n "$PIN" ]] || { echo "ERROR: --work-dir --harness-dir --pin required" >&2; exit 2; }
if [[ "$MODE" == "chain" && -z "$AFTER" ]]; then
    echo "ERROR: --mode chain requires --after <pilot_job_id>" >&2
    exit 2
fi

JOBS_TSV="$WORK_DIR/jobs.tsv"
chain_export=$(evo2_chain_export_fragment "$JOBS_TSV") || exit 2
if [[ ! -s "$JOBS_TSV" ]]; then
    printf 'cell\tdtype\tk\tn\tsbatch_job_id\tdependency\n' > "$JOBS_TSV"
fi

submit_cell() {
    local cell=$1 dtype=$2 k=$3 n=$4 dep=$5
    local export_spec="ALL,P281_CELL_ID=${cell},P281_DTYPE=${dtype},P281_K=${k},P281_N=${n},P281_WORK_DIR=${WORK_DIR},P281_HARNESS_DIR=${HARNESS_DIR},P281_COLMAT_SHA=${PIN}"
    if [[ -n "$chain_export" ]]; then
        export_spec+=",$chain_export"
    fi
    local -a opts=(
        --parsable
        --nice=10000
        -p perf
        -t 00:30:00
        --job-name="p281-${cell}"
        --chdir="$HARNESS_DIR"
        --output="$WORK_DIR/logs/${cell}-%j.out"
        --export="$export_spec"
    )
    if [[ -n "$dep" ]]; then
        opts+=(--dependency="afterany:${dep}")
    fi
    local jid
    jid=$(sbatch "${opts[@]}" "$HARNESS_DIR/scripts/evo2/p281_438.sbatch")
    jid=${jid%%;*}
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$cell" "$dtype" "$k" "$n" "$jid" "${dep:-none}" >> "$JOBS_TSV"
    printf '%s\n' "$jid"
}

if [[ "$MODE" == "pilot" ]]; then
    jid=$(submit_cell "f64-k2n2" "f64" 2 2 "")
    echo "submitted pilot f64-k2n2 job_id=$jid"
    exit 0
fi

# Chain submission is allowed only after the pilot cell has a published result
# with this pin, this job id, and a PASS frequency guard on every row.
pilot_tsv="$WORK_DIR/results/f64-k2n2.tsv"
[[ -s "$pilot_tsv" ]] || {
    echo "ERROR: pilot result missing ($pilot_tsv); refusing chain submission" >&2
    exit 2
}
python3 - "$pilot_tsv" "$PIN" "$AFTER" <<'PILOTPY'
import csv, sys
path, pin, job = sys.argv[1:4]
rows = list(csv.DictReader(open(path, newline="", encoding="utf-8"), delimiter="\t"))
if not rows:
    raise SystemExit("ERROR: pilot result has no rows; refusing chain submission")
bad = [r for r in rows if r.get("colmat_sha") != pin or r.get("sbatch_job_id") != job
       or r.get("freq_guard") != "PASS" or r.get("verify_ok") != "True" or r.get("status") != "ok"]
if bad:
    raise SystemExit(f"ERROR: pilot result not accepted (pin/job/guard/verify): {bad[0]}; refusing chain submission")
PILOTPY

prev=$AFTER
for spec in \
    "f64 2 3" "f64 2 4" "f64 3 2" "f64 3 3" "f64 3 4" "f64 4 2" "f64 4 3" "f64 4 4" \
    "c64 2 2" "c64 2 3" "c64 2 4" "c64 3 2" "c64 3 3" "c64 3 4" "c64 4 2" "c64 4 3" "c64 4 4"; do
    read -r dtype k n <<< "$spec"
    cell="${dtype}-k${k}n${n}"
    jid=$(submit_cell "$cell" "$dtype" "$k" "$n" "$prev")
    echo "submitted cell $cell job_id=$jid (afterany:$prev)"
    prev=$jid
done

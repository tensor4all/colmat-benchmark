#!/usr/bin/env bash
# Submit GEVD cells for a probe on evo2.
# Usage (on evo2):
#   bash scripts/evo2/submit_gevd.sh --probe p301.1 --harness-dir "$HOME/work/gevd-p301.1/harness"
#   bash scripts/evo2/submit_gevd.sh --probe p310.2 --work-dir "$HOME/work/gevd-p310.2" --harness-dir "$HOME/work/gevd-p310.2/harness"
# The probe id selects the default work/data dir, log names, colmat pin and cell
# grid. Every job is one sbatch --exclusive perf job; every cell is dry-run
# (sbatch --test-only) before it is submitted; the chain uses afterany.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/submit_guard_common.sh"

PROBE=""
WORK_DIR=""
HARNESS_DIR=""
AFTER_BUILD=""
while [[ $# -gt 0 ]]; do
    case "$1" in
        --probe) PROBE="$2"; shift 2 ;;
        --probe=*) PROBE="${1#--probe=}"; shift ;;
        --work-dir) WORK_DIR="$2"; shift 2 ;;
        --harness-dir) HARNESS_DIR="$2"; shift 2 ;;
        --after-build) AFTER_BUILD="$2"; shift 2 ;;
        *) echo "ERROR: unknown option $1" >&2; exit 2 ;;
    esac
done
[[ -n "$PROBE" ]] || { echo "ERROR: --probe is required" >&2; exit 2; }
PIN=ebac44063cd95bf2a701f29536fe10fb1c409b8e
case "$PROBE" in
    p301.1)
        CELL_SPECS=(
            "f64 256 1 64" "c64 256 1 64"
            "f64 1024 1 64" "c64 1024 1 64"
            "f64 2048 1 64" "c64 2048 1 64"
            "f64 1024 1 32" "c64 1024 1 32"
            "f64 1024 1 128" "c64 1024 1 128"
        )
        ;;
    p310.2)
        CELL_SPECS=(
            "f64 256 4 64" "c64 256 4 64"
            "f64 1024 4 64" "c64 1024 4 64"
            "f64 2048 4 64" "c64 2048 4 64"
            "f64 256 8 64" "c64 256 8 64"
            "f64 1024 8 64" "c64 1024 8 64"
            "f64 2048 8 64" "c64 2048 8 64"
        )
        ;;
    *) echo "ERROR: unknown --probe '$PROBE' (expected p301.1 or p310.2)" >&2; exit 2 ;;
esac
[[ -n "$WORK_DIR" ]] || WORK_DIR="$HOME/work/gevd-$PROBE"
[[ -n "$HARNESS_DIR" ]] || { echo "ERROR: --harness-dir is required" >&2; exit 2; }
SBATCH_SCRIPT="$HARNESS_DIR/scripts/evo2/gevd.sbatch"
[[ -r "$SBATCH_SCRIPT" ]] || { echo "ERROR: missing $SBATCH_SCRIPT" >&2; exit 2; }
SCRIPT_SHA256=$(sha256sum "$SBATCH_SCRIPT" | awk '{print $1}')
[[ -n "$SCRIPT_SHA256" ]] || { echo "ERROR: cannot hash $SBATCH_SCRIPT" >&2; exit 2; }
JOBS_TSV="$WORK_DIR/jobs.tsv"
chain_export=$(evo2_chain_export_fragment "$JOBS_TSV") || exit 2
EXPECTED_HEADER=$'colmat_sha\tcell\taction\tdtype\tn\tthreads\tblock_width\tvariant\tsbatch_job_id\tdependency\tscript_sha256'
if [[ -s "$JOBS_TSV" && "$(head -n 1 "$JOBS_TSV")" != "$EXPECTED_HEADER" ]]; then
    echo "ERROR: $JOBS_TSV has an unexpected header; expected the 11-column ledger with script_sha256" >&2
    exit 2
fi

mkdir -p "$WORK_DIR/logs/dry" "$WORK_DIR/results" "$WORK_DIR/bin" "$WORK_DIR/target" "$WORK_DIR/failed-evidence"
if [[ ! -s "$JOBS_TSV" ]]; then
    printf '%s\n' "$EXPECTED_HEADER" > "$JOBS_TSV"
fi

dry_run_and_submit() {
    local cell=$1 action=$2 fmt=$3 n=$4 threads=$5 width=$6 dep=$7
    local variant="-"
    if [[ "$action" == "cell" ]]; then
        if [[ "$width" == "64" ]]; then variant="pinned-public-api"; else variant="benchmark-mirror"; fi
    fi
    local export_spec="ALL,GEVD_PROBE=${PROBE},GEVD_ACTION=${action},GEVD_WORK_DIR=${WORK_DIR},GEVD_HARNESS_DIR=${HARNESS_DIR}"
    if [[ -n "$chain_export" ]]; then
        export_spec+=",$chain_export"
    fi
    if [[ "$action" == "cell" ]]; then
        export_spec+=",GEVD_FMT=${fmt},GEVD_N=${n},GEVD_THREADS=${threads},GEVD_WIDTH=${width}"
    fi
    local -a opts=(
        --parsable
        --nice=10000
        -p perf
        -t 00:30:00
        --job-name="${PROBE}-${cell}"
        --chdir="$HARNESS_DIR"
        --output="$WORK_DIR/logs/${cell}-%j.out"
        --export="$export_spec"
    )
    if [[ -n "$dep" ]]; then
        opts+=(--dependency="afterany:${dep}")
    fi
    local dry_log="$WORK_DIR/logs/dry/${cell}.log"
    if ! sbatch --test-only "${opts[@]}" "$SBATCH_SCRIPT" > "$dry_log" 2>&1; then
        echo "ERROR: dry run failed for $cell; see $dry_log" >&2
        cat "$dry_log" >&2
        exit 2
    fi
    echo "dry run ok: $cell -> $(head -n 1 "$dry_log")" >&2
    local jid
    jid=$(sbatch "${opts[@]}" "$SBATCH_SCRIPT") || {
        echo "ERROR: sbatch failed for $cell" >&2
        exit 2
    }
    jid=${jid%%;*}
    [[ -n "$jid" ]] || { echo "ERROR: sbatch returned no job id for $cell" >&2; exit 2; }
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "$PIN" "$cell" "$action" "$fmt" "$n" "$threads" "$width" "$variant" "$jid" "${dep:-none}" "$SCRIPT_SHA256" >> "$JOBS_TSV"
    printf '%s\n' "$jid"
}

if [[ -n "$AFTER_BUILD" ]]; then
    prev="$AFTER_BUILD"
    echo "reusing build job_id=$prev"
else
    prev=$(dry_run_and_submit "build" "build" "-" "-" "-" "-" "")
    echo "submitted build job_id=$prev"
fi

for spec in "${CELL_SPECS[@]}"; do
    read -r fmt n threads width <<< "$spec"
    cell="${fmt}-n${n}-t${threads}-w${width}"
    jid=$(dry_run_and_submit "$cell" "cell" "$fmt" "$n" "$threads" "$width" "$prev")
    echo "submitted cell $cell job_id=$jid (afterany:$prev)"
    prev=$jid
done

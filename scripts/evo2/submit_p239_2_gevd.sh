#!/usr/bin/env bash
# Submit p239.2 GEVD crossover cells for colmat-rs#464 on evo2.
# Grid: n = 384, 512, 768; threads = 1, 4, 8; dtype = f64, c64; width 64;
# two independent runs per cell (18 cells x 2 = 36 runs). One config per
# sbatch --exclusive job; every job is dry-run (sbatch --test-only) before
# submission; the chain uses afterany (never afterok).
# Usage (on evo2):
#   bash scripts/evo2/submit_p239_2_gevd.sh --work-dir "$HOME/work/p239.2-colmat464" \
#       --harness-dir "$HOME/work/p239.2-colmat464/harness" --after <queue-tail-job-id>
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$SCRIPT_DIR/submit_guard_common.sh"

WORK_DIR="$HOME/work/p239.2-colmat464"
HARNESS_DIR=""
AFTER_BUILD=""
AFTER=""
while [[ $# -gt 0 ]]; do
    case "$1" in
        --work-dir) WORK_DIR="$2"; shift 2 ;;
        --harness-dir) HARNESS_DIR="$2"; shift 2 ;;
        --after-build) AFTER_BUILD="$2"; shift 2 ;;
        --after) AFTER="$2"; shift 2 ;;
        *) echo "ERROR: unknown option $1" >&2; exit 2 ;;
    esac
done
[[ -n "$HARNESS_DIR" ]] || { echo "ERROR: --harness-dir is required" >&2; exit 2; }
PIN=ebac44063cd95bf2a701f29536fe10fb1c409b8e
SBATCH_SCRIPT="$HARNESS_DIR/scripts/evo2/p239_2_gevd.sbatch"
JOBS_TSV="$WORK_DIR/jobs.tsv"
chain_export=$(evo2_chain_export_fragment "$JOBS_TSV") || exit 2

mkdir -p "$WORK_DIR/logs/dry" "$WORK_DIR/results" "$WORK_DIR/bin" "$WORK_DIR/target" "$WORK_DIR/failed-evidence"
if [[ ! -s "$JOBS_TSV" ]]; then
    printf 'colmat_sha\tcell\taction\tdtype\tn\tthreads\tblock_width\tvariant\trun\tsbatch_job_id\tdependency\n' > "$JOBS_TSV"
fi

export_spec_for() {
    local action=$1 fmt=$2 n=$3 threads=$4 width=$5
    local spec="ALL,GEVD_ACTION=${action},GEVD_WORK_DIR=${WORK_DIR},GEVD_HARNESS_DIR=${HARNESS_DIR}"
    if [[ -n "$chain_export" ]]; then
        spec+=",$chain_export"
    fi
    if [[ "$action" == "cell" ]]; then
        spec+=",GEVD_FMT=${fmt},GEVD_N=${n},GEVD_THREADS=${threads},GEVD_WIDTH=${width}"
    fi
    printf '%s\n' "$spec"
}

build_sbatch_opts() {
    local cell=$1 action=$2 fmt=$3 n=$4 threads=$5 width=$6 dep=$7
    local export_spec
    export_spec=$(export_spec_for "$action" "$fmt" "$n" "$threads" "$width")
    SBATCH_OPTS=(
        --parsable
        --nice=10000
        -p perf
        -t 00:30:00
        --job-name="p239.2-${cell}"
        --chdir="$HARNESS_DIR"
        --output="$WORK_DIR/logs/${cell}-%j.out"
        --export="$export_spec"
    )
    if [[ -n "$dep" ]]; then
        SBATCH_OPTS+=(--dependency="afterany:${dep}")
    fi
}

dry_run_one() {
    local cell=$1 action=$2 fmt=$3 n=$4 threads=$5 width=$6 dep=$7
    build_sbatch_opts "$cell" "$action" "$fmt" "$n" "$threads" "$width" "$dep"
    local dry_log="$WORK_DIR/logs/dry/${cell}.log"
    if ! sbatch --test-only "${SBATCH_OPTS[@]}" "$SBATCH_SCRIPT" > "$dry_log" 2>&1; then
        echo "ERROR: dry run failed for $cell; see $dry_log" >&2
        cat "$dry_log" >&2
        exit 2
    fi
    echo "dry run ok: $cell -> $(head -n 1 "$dry_log")" >&2
}

submit_one() {
    local cell=$1 action=$2 fmt=$3 n=$4 threads=$5 width=$6 run=$7 dep=$8
    local variant="-"
    if [[ "$action" == "cell" ]]; then
        variant="pinned-public-api"
    fi
    build_sbatch_opts "$cell" "$action" "$fmt" "$n" "$threads" "$width" "$dep"
    local jid
    jid=$(sbatch "${SBATCH_OPTS[@]}" "$SBATCH_SCRIPT") || {
        echo "ERROR: sbatch failed for $cell" >&2
        exit 2
    }
    jid=${jid%%;*}
    [[ -n "$jid" ]] || { echo "ERROR: sbatch returned no job id for $cell" >&2; exit 2; }
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "$PIN" "$cell" "$action" "$fmt" "$n" "$threads" "$width" "$variant" "$run" "$jid" "${dep:-none}" >> "$JOBS_TSV"
    printf '%s\n' "$jid"
}

# 1. Dry-run every job before any live sbatch. The dependency id in the dry run
# is the current queue tail (or absent), so the exact sbatch options are checked.
dry_dep="${AFTER_BUILD:-$AFTER}"
if [[ -z "$AFTER_BUILD" ]]; then
    dry_run_one "build" "build" "-" "-" "-" "-" "$dry_dep"
fi
for n in 384 512 768; do
    for fmt in f64 c64; do
        for threads in 1 4 8; do
            for run in 1 2; do
                cell="${fmt}-n${n}-t${threads}-w64-r${run}"
                dry_run_one "$cell" "cell" "$fmt" "$n" "$threads" "64" "$dry_dep"
            done
        done
    done
done

# 2. Live submission: build (unless reused) then 36 cells chained with afterany.
if [[ -n "$AFTER_BUILD" ]]; then
    prev="$AFTER_BUILD"
    echo "reusing build job_id=$prev"
else
    prev=$(submit_one "build" "build" "-" "-" "-" "-" "-" "$AFTER")
    echo "submitted build job_id=$prev (afterany:${AFTER:-none})"
fi

for n in 384 512 768; do
    for fmt in f64 c64; do
        for threads in 1 4 8; do
            for run in 1 2; do
                cell="${fmt}-n${n}-t${threads}-w64-r${run}"
                jid=$(submit_one "$cell" "cell" "$fmt" "$n" "$threads" "64" "$run" "$prev")
                echo "submitted cell $cell job_id=$jid (afterany:$prev)"
                prev=$jid
            done
        done
    done
done

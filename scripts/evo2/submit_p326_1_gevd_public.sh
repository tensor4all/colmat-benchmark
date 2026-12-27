#!/usr/bin/env bash
# Submit p326.1 public-API GEVD base/head gate cells for colmat-rs#503 on evo2.
# Grid: n = 256, 384, 512, 768, 1024, 2048; threads = 1, 2, 4, 8, 16;
# dtype = f64, c64; block width 64; one base and one head public-API timing
# per cell inside one exclusive job. Every job is dry-run (sbatch --test-only)
# before submission; the chain uses afterany (never afterok).
# Usage (on evo2):
#   bash scripts/evo2/submit_p326_1_gevd_public.sh \
#       --work-dir "$HOME/work/p326.1-gevd-public" \
#       --harness-dir "$HOME/work/p326.1-gevd-public/harness" [--after <job-id>]
set -euo pipefail

WORK_DIR="$HOME/work/p326.1-gevd-public"
HARNESS_DIR=""
AFTER=""
while [[ $# -gt 0 ]]; do
    case "$1" in
        --work-dir) WORK_DIR="$2"; shift 2 ;;
        --harness-dir) HARNESS_DIR="$2"; shift 2 ;;
        --after) AFTER="$2"; shift 2 ;;
        *) echo "ERROR: unknown option $1" >&2; exit 2 ;;
    esac
done
[[ -n "$HARNESS_DIR" ]] || { echo "ERROR: --harness-dir is required" >&2; exit 2; }
BASE_SHA=e20d626887797c83243d8979ae690237d29e1b5c
HEAD_SHA=ec3cdb8930b7739d996e4b393a18ebb578cad0c0
SBATCH_SCRIPT="$HARNESS_DIR/scripts/evo2/p326_1_gevd_public.sbatch"
JOBS_TSV="$WORK_DIR/jobs.tsv"

mkdir -p "$WORK_DIR/logs/dry" "$WORK_DIR/results" "$WORK_DIR/bin" "$WORK_DIR/failed-evidence"
if [[ ! -s "$JOBS_TSV" ]]; then
    printf 'base_sha\thead_sha\tcell\taction\tdtype\tn\tthreads\tblock_width\tsbatch_job_id\tdependency\n' > "$JOBS_TSV"
fi

export_spec_for() {
    local action=$1 fmt=$2 n=$3 threads=$4
    local spec="ALL,GEVD_ACTION=${action},GEVD_WORK_DIR=${WORK_DIR},GEVD_HARNESS_DIR=${HARNESS_DIR},GEVD_BASE_SHA=${BASE_SHA},GEVD_HEAD_SHA=${HEAD_SHA}"
    if [[ "$action" == "cell" ]]; then
        spec+=",GEVD_FMT=${fmt},GEVD_N=${n},GEVD_THREADS=${threads}"
    fi
    printf '%s\n' "$spec"
}

build_sbatch_opts() {
    local cell=$1 action=$2 fmt=$3 n=$4 threads=$5 dep=$6
    local export_spec
    export_spec=$(export_spec_for "$action" "$fmt" "$n" "$threads")
    SBATCH_OPTS=(
        --parsable
        -p perf
        -t 00:30:00
        --job-name="p326.1-${cell}"
        --chdir="$HARNESS_DIR"
        --output="$WORK_DIR/logs/${cell}-%j.out"
        --export="$export_spec"
    )
    if [[ -n "$dep" ]]; then
        SBATCH_OPTS+=(--dependency="afterany:${dep}")
    fi
}

dry_run_one() {
    local cell=$1 action=$2 fmt=$3 n=$4 threads=$5 dep=$6
    build_sbatch_opts "$cell" "$action" "$fmt" "$n" "$threads" "$dep"
    local dry_log="$WORK_DIR/logs/dry/${cell}.log"
    if ! sbatch --test-only "${SBATCH_OPTS[@]}" "$SBATCH_SCRIPT" > "$dry_log" 2>&1; then
        echo "ERROR: dry run failed for $cell; see $dry_log" >&2
        cat "$dry_log" >&2
        exit 2
    fi
    echo "dry run ok: $cell -> $(head -n 1 "$dry_log")" >&2
}

submit_one() {
    local cell=$1 action=$2 fmt=$3 n=$4 threads=$5 dep=$6
    build_sbatch_opts "$cell" "$action" "$fmt" "$n" "$threads" "$dep"
    local jid
    jid=$(sbatch "${SBATCH_OPTS[@]}" "$SBATCH_SCRIPT") || {
        echo "ERROR: sbatch failed for $cell" >&2
        exit 2
    }
    jid=${jid%%;*}
    [[ -n "$jid" ]] || { echo "ERROR: sbatch returned no job id for $cell" >&2; exit 2; }
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "$BASE_SHA" "$HEAD_SHA" "$cell" "$action" "$fmt" "$n" "$threads" "64" \
        "$jid" "${dep:-none}" >> "$JOBS_TSV"
    printf '%s\n' "$jid"
}

# Cell order: 16T first (all n, starting at n=256), then 8T, 4T, 2T, 1T.
cells=()
for threads in 16 8 4 2 1; do
    if [[ "$threads" == "16" ]]; then
        ns="256 384 512 768 1024 2048"
    else
        ns="2048 1024 768 512 384 256"
    fi
    for n in $ns; do
        for fmt in f64 c64; do
            cells+=("${fmt}-n${n}-t${threads}")
        done
    done
done
[[ ${#cells[@]} -eq 60 ]] || { echo "ERROR: expected 60 cells, built ${#cells[@]}" >&2; exit 2; }

# 1. Dry-run every job before any live sbatch.
dry_dep="$AFTER"
dry_run_one "build" "build" "-" "-" "-" "$dry_dep"
for cell in "${cells[@]}"; do
    IFS=- read -r fmt n threads <<< "$cell"
    n=${n#n}
    threads=${threads#t}
    dry_run_one "$cell" "cell" "$fmt" "$n" "$threads" "$dry_dep"
done

# 2. Live submission: build then 60 cells chained with afterany.
prev=$(submit_one "build" "build" "-" "-" "-" "$AFTER")
echo "submitted build job_id=$prev (afterany:${AFTER:-none})"
for cell in "${cells[@]}"; do
    IFS=- read -r fmt n threads <<< "$cell"
    n=${n#n}
    threads=${threads#t}
    jid=$(submit_one "$cell" "cell" "$fmt" "$n" "$threads" "$prev")
    echo "submitted cell $cell job_id=$jid (afterany:$prev)"
    prev=$jid
done

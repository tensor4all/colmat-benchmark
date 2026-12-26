#!/usr/bin/env bash
# Submit p306.1 colmat-rs#80 jobs on ohtaka.
#
# Modes:
#   submit.sh [--no-submit] prepare   # login node: cargo fetch against pinned colmat-rs lock
#   submit.sh [--no-submit] dry-run   # i8cpu dry-run job (1 --smoke cell, no timing)
#   submit.sh [--no-submit] real      # 3 F1cpu --exclusive jobs (Seq -> Team8 -> Team32, 18 cells),
#                                     # chained with --dependency=afterany:<prev job id> (never afterok)
#
# Use --no-submit (or P306_NO_SUBMIT=1) to print the exact commands and dependency chain
# without invoking sbatch.
set -euo pipefail

COLMAT_REV="273503a6915e2e4e1c21dd1831b9cabb3df5716f"
NO_SUBMIT="${P306_NO_SUBMIT:-0}"
MODE=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --no-submit|--print-plan)
            NO_SUBMIT=1
            shift
            ;;
        prepare|dry-run|real)
            if [[ -n "$MODE" ]]; then
                echo "ERROR: multiple modes specified ($MODE, $1)" >&2
                exit 2
            fi
            MODE="$1"
            shift
            ;;
        -h|--help)
            echo "usage: $0 [--no-submit] prepare|dry-run|real"
            exit 0
            ;;
        *)
            echo "ERROR: unknown argument: $1" >&2
            echo "usage: $0 [--no-submit] prepare|dry-run|real" >&2
            exit 2
            ;;
    esac
done

if [[ -z "$MODE" ]]; then
    echo "usage: $0 [--no-submit] prepare|dry-run|real" >&2
    exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${P306_REPO:-$(cd "$SCRIPT_DIR/../../.." && pwd)}"
P306_ROOT="${P306_ROOT:-$HOME/work/p306.1}"
SBATCH_SCRIPT="$SCRIPT_DIR/ohtaka-team32.sbatch"
LOG_DIR="$P306_ROOT/logs"

if [[ ! -f "$SBATCH_SCRIPT" ]]; then
    echo "ERROR: missing sbatch script: $SBATCH_SCRIPT" >&2
    exit 2
fi

fmt_cmd() {
    local out="" arg
    for arg in "$@"; do
        out+="$(printf '%q ' "$arg")"
    done
    printf '%s' "${out% }"
}

if [[ "$MODE" == "prepare" ]]; then
    cmd=(bash "$SBATCH_SCRIPT" prepare)
    if [[ "$NO_SUBMIT" == "1" ]]; then
        echo "mode=prepare colmat_sha=$COLMAT_REV no_submit=1"
        echo "cmd: $(fmt_cmd "${cmd[@]}")"
        exit 0
    fi
    exec env P306_REPO="$REPO_ROOT" P306_ROOT="$P306_ROOT" "${cmd[@]}"
fi

if [[ "$NO_SUBMIT" != "1" ]]; then
    if ! command -v sbatch >/dev/null 2>&1; then
        echo "ERROR: sbatch not found on PATH (pass --no-submit to preview commands without submitting)" >&2
        exit 2
    fi
    mkdir -p "$LOG_DIR"
fi

if [[ "$MODE" == "dry-run" ]]; then
    cmd=(
        sbatch --parsable
        -p i8cpu -N 1 -n 1 -c 128 --exclusive -t 00:30:00
        -J p306.1-dryrun
        -o "$LOG_DIR/%x.%j.out"
        -e "$LOG_DIR/%x.%j.err"
        --chdir="$REPO_ROOT"
        --export="ALL,P306_REPO=$REPO_ROOT,P306_ROOT=$P306_ROOT"
        "$SBATCH_SCRIPT" dry-run
    )
    if [[ "$NO_SUBMIT" == "1" ]]; then
        echo "mode=dry-run colmat_sha=$COLMAT_REV no_submit=1"
        echo "cmd: $(fmt_cmd "${cmd[@]}")"
        echo "plan: dry-run (1 smoke cell: n=128 f64 Seq 1T, partition=i8cpu, walltime=00:30:00, no timing)"
        exit 0
    fi
    raw_jid=$("${cmd[@]}")
    jid="${raw_jid%%;*}"
    if [[ ! "$jid" =~ ^[0-9]+$ ]]; then
        echo "ERROR: unexpected sbatch output for dry-run: $raw_jid" >&2
        exit 2
    fi
    echo "submitted dry-run job_id=$jid colmat_sha=$COLMAT_REV"
    exit 0
fi

# mode == real: 3 per-class F1cpu --exclusive jobs chained with --dependency=afterany:<prev>
RUN_GROUP="${P306_RUN_GROUP:-$(date -u +%Y%m%dT%H%M%SZ)}"
JOBS_TSV="$P306_ROOT/results/$RUN_GROUP/jobs.tsv"

CLASSES=(
    "Seq:1:8"
    "Team8:8:8"
    "Team32:32:2"
)

total_cells=0
for spec in "${CLASSES[@]}"; do
    IFS=':' read -r _ _ ncells <<< "$spec"
    total_cells=$((total_cells + ncells))
done
if [[ "$total_cells" -ne 18 ]]; then
    echo "ERROR: expected 18 total cells across 3 classes, got $total_cells" >&2
    exit 2
fi

if [[ "$NO_SUBMIT" == "1" ]]; then
    echo "mode=real colmat_sha=$COLMAT_REV run_group=$RUN_GROUP no_submit=1"
else
    mkdir -p "$(dirname "$JOBS_TSV")"
    if [[ ! -s "$JOBS_TSV" ]]; then
        printf 'colmat_sha\trun_group\tcell_class\tthreads\tcells\tsbatch_job_id\tdependency\n' > "$JOBS_TSV"
    fi
fi

prev_id=""
chain_summary=""

for spec in "${CLASSES[@]}"; do
    IFS=':' read -r cls threads ncells <<< "$spec"
    dep_arg=()
    dep_label="none"
    if [[ -n "$prev_id" ]]; then
        dep_arg=(--dependency="afterany:${prev_id}")
        dep_label="afterany:${prev_id}"
    fi
    cmd=(
        sbatch --parsable
        -p F1cpu -N 1 -n 1 -c 128 --exclusive -t 24:00:00
        -J "p306.1-colmat80-${cls}"
        -o "$LOG_DIR/%x.%j.out"
        -e "$LOG_DIR/%x.%j.err"
        --chdir="$REPO_ROOT"
        --export="ALL,P306_REPO=$REPO_ROOT,P306_ROOT=$P306_ROOT,P306_RUN_GROUP=$RUN_GROUP"
        "${dep_arg[@]}"
        "$SBATCH_SCRIPT" real "$cls"
    )
    if [[ "$NO_SUBMIT" == "1" ]]; then
        placeholder="<$(printf '%s' "$cls" | tr '[:lower:]' '[:upper:]')_JOB_ID>"
        echo "[$cls: ${ncells} cells, ${threads}T, dep=${dep_label}] $(fmt_cmd "${cmd[@]}")"
        jid="$placeholder"
    else
        raw_jid=$("${cmd[@]}")
        jid="${raw_jid%%;*}"
        if [[ ! "$jid" =~ ^[0-9]+$ ]]; then
            echo "ERROR: unexpected sbatch output for $cls: $raw_jid" >&2
            exit 2
        fi
        printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
            "$COLMAT_REV" "$RUN_GROUP" "$cls" "$threads" "$ncells" "$jid" "$dep_label" >> "$JOBS_TSV"
        echo "submitted class=$cls cells=$ncells threads=${threads}T job_id=$jid dependency=$dep_label"
    fi
    if [[ -z "$chain_summary" ]]; then
        chain_summary="${cls}(${jid}, ${ncells} cells, ${threads}T)"
    else
        chain_summary+=" -> afterany:${prev_id} -> ${cls}(${jid}, ${ncells} cells, ${threads}T)"
    fi
    prev_id="$jid"
done

echo "dependency_chain: ${chain_summary} [total=${total_cells} cells, colmat_sha=${COLMAT_REV}]"
if [[ "$NO_SUBMIT" != "1" ]]; then
    echo "jobs_tsv: $JOBS_TSV"
fi

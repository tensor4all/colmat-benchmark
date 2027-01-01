#!/usr/bin/env bash
# Submit p281.6 before/after gemm cells on evo2.
# Usage: bash submit_p281_6.sh --work-root "$HOME/work/p281.6" [--dry-run|--submit]
# Every cell is one sbatch --exclusive perf job, chained afterany in cells.tsv order.
# --dry-run runs sbatch --test-only once per suite shape (small, large).
set -euo pipefail

MODE="dry-run"
ROOT="${HOME}/work/p281.6"
while [[ $# -gt 0 ]]; do
    case "$1" in
        --work-root) ROOT="$2"; shift 2 ;;
        --dry-run) MODE="dry-run"; shift ;;
        --submit) MODE="submit"; shift ;;
        *) echo "ERROR: unknown option $1" >&2; exit 2 ;;
    esac
done

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SCRIPT="$ROOT/run.sbatch"
CELLS_TSV="$ROOT/cells.tsv"
HARNESS="$ROOT/harness"
[[ -f "$SCRIPT" ]] || SCRIPT="$SCRIPT_DIR/run.sbatch"
[[ -f "$CELLS_TSV" ]] || CELLS_TSV="$SCRIPT_DIR/cells.tsv"
[[ -f "$SCRIPT" ]] || { echo "ERROR: run.sbatch not found" >&2; exit 2; }
[[ -f "$CELLS_TSV" ]] || { echo "ERROR: cells.tsv not found" >&2; exit 2; }
[[ -x "$SCRIPT" ]] || chmod +x "$SCRIPT"
[[ -d "$HARNESS" ]] || { echo "ERROR: harness not found: $HARNESS" >&2; exit 2; }
mkdir -p "$ROOT/logs"
cd "$ROOT"
JOBS_TSV="$ROOT/jobs.tsv"
if [[ "$MODE" == "submit" ]]; then
    printf 'cell\tsbatch_job_id\tdependency\tsubmitted_at\n' > "$JOBS_TSV"
fi

cell_opts() {
    local cell=$1 suite=$2 vendor=$3 threads=$4 dtypes=$5 regimes=$6 \
          before_sha=$7 after_sha=$8 harness_sha=$9 time_limit=${10} nice=${11}
    local dtypes_env=${dtypes//,/+}
    local regimes_env=${regimes//,/+}
    printf '%s\n' \
        --parsable --partition=perf --time="$time_limit" --nice="$nice" \
        --mem=29000M --exclusive \
        --job-name="A-p281.6-${cell}" \
        --chdir="$ROOT" \
        --output="$ROOT/logs/${cell}-%j.out" \
        --export="ALL,P281_WORK_ROOT=${ROOT},P281_SUITE=${suite},P281_VENDOR=${vendor},P281_THREADS=${threads},P281_DTYPES=${dtypes_env},P281_REGIMES=${regimes_env},P281_BEFORE_SHA=${before_sha},P281_AFTER_SHA=${after_sha},P281_HARNESS_SHA=${harness_sha}"
}

declare -A DRY_DONE=()
prev=""
while IFS=$'\t' read -r cell suite vendor threads dtypes regimes before_sha after_sha harness_sha time_limit nice; do
    [[ "$cell" == "cell" ]] && continue
    if [[ -z "${DRY_DONE[$suite]:-}" ]]; then
        mapfile -t OPTS < <(cell_opts "$cell" "$suite" "$vendor" "$threads" "$dtypes" "$regimes" "$before_sha" "$after_sha" "$harness_sha" "$time_limit" "$nice")
        dry=$(sbatch --test-only "${OPTS[@]}" "$SCRIPT" 2>&1) || {
            echo "ERROR: dry run failed for $cell: $dry" >&2; exit 2;
        }
        echo "dry_run suite=$suite cell=$cell $dry"
        DRY_DONE[$suite]=1
    fi
    if [[ "$MODE" == "dry-run" ]]; then
        continue
    fi
    mapfile -t OPTS < <(cell_opts "$cell" "$suite" "$vendor" "$threads" "$dtypes" "$regimes" "$before_sha" "$after_sha" "$harness_sha" "$time_limit" "$nice")
    dep=""
    submit_opts=("${OPTS[@]}")
    if [[ -n "$prev" ]]; then
        submit_opts+=(--dependency="afterany:${prev}")
        dep="afterany:${prev}"
    fi
    jid=$(sbatch "${submit_opts[@]}" "$SCRIPT")
    jid=${jid%%;*}
    [[ "$jid" =~ ^[0-9]+$ ]] || { echo "ERROR: invalid job id '$jid' for $cell" >&2; exit 2; }
    printf '%s\t%s\t%s\t%s\n' "$cell" "$jid" "${dep:-none}" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$JOBS_TSV"
    echo "submitted cell=$cell job_id=$jid dependency=${dep:-none} nice=$nice time_limit=$time_limit"
    prev="$jid"
done < "$CELLS_TSV"

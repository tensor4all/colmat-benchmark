#!/usr/bin/env bash
# Submit p465.1 four-arm bisection cells on evo2.
# Usage: bash submit_p465_1.sh --work-root "$HOME/work/p465.1-colmat531" [--dry-run|--submit]
# Every cell is one sbatch --exclusive perf job, chained afterany in cells.tsv order.
# --dry-run runs sbatch --test-only once per cell.
set -euo pipefail

MODE="dry-run"
ROOT="${HOME}/work/p465.1-colmat531"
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
TOOLKIT="$ROOT/toolkit"
[[ -f "$SCRIPT" ]] || SCRIPT="$SCRIPT_DIR/run.sbatch"
[[ -f "$CELLS_TSV" ]] || CELLS_TSV="$SCRIPT_DIR/cells.tsv"
[[ -f "$SCRIPT" ]] || { echo "ERROR: run.sbatch not found" >&2; exit 2; }
[[ -f "$CELLS_TSV" ]] || { echo "ERROR: cells.tsv not found" >&2; exit 2; }
[[ -x "$SCRIPT" ]] || chmod +x "$SCRIPT"
[[ -d "$HARNESS" ]] || { echo "ERROR: harness not found: $HARNESS" >&2; exit 2; }
[[ -d "$TOOLKIT" ]] || { echo "ERROR: toolkit not found: $TOOLKIT" >&2; exit 2; }
mkdir -p "$ROOT/logs"
cd "$ROOT"
PYTHONPATH="$TOOLKIT" P465_HARNESS="$HARNESS" P465_TOOLKIT="$TOOLKIT" python3 -c 'import os,pathlib,sys; from campaign_toolkit import record_run as r, descriptor; d=descriptor.set_root(pathlib.Path(os.environ["P465_HARNESS"])); tk=r.toolkit_identity(pathlib.Path(os.environ["P465_TOOLKIT"])); h={"commit": r.git(d.root,"rev-parse","HEAD"), **r.harness_source_state(d)}; bad=tk["dirty"] or h["dirty"]; print("ERROR: v2 requires clean, committed toolkit and harness source" if bad else "source check ok: toolkit=%s harness=%s" % (tk["commit"], h["commit"])); sys.exit(1 if bad else 0)' || exit 1
JOBS_TSV="$ROOT/jobs.tsv"
if [[ "$MODE" == "submit" ]]; then
    printf 'cell\tsbatch_job_id\tdependency\tsubmitted_at\n' > "$JOBS_TSV"
fi

cell_opts() {
    local cell=$1 time_limit=$2 nice=$3 harness_sha=$4
    printf '%s\n' \
        --parsable --partition=perf --time="$time_limit" --nice="$nice" \
        --mem=29000M --exclusive \
        --job-name="A-p465.1-${cell}" \
        --chdir="$ROOT" \
        --output="$ROOT/logs/${cell}-%j.out" \
        --export="ALL,P465_WORK_ROOT=${ROOT},P465_HARNESS_SHA=${harness_sha}"
}

prev=""
while IFS=$'\t' read -r cell time_limit nice harness_sha; do
    [[ "$cell" == "cell" ]] && continue
    mapfile -t OPTS < <(cell_opts "$cell" "$time_limit" "$nice" "$harness_sha")
    if [[ "$MODE" == "dry-run" ]]; then
        dry=$(sbatch --test-only "${OPTS[@]}" "$SCRIPT" cell "$cell" 2>&1) || {
            echo "ERROR: dry run failed for $cell: $dry" >&2; exit 2;
        }
        echo "dry_run cell=$cell $dry"
        continue
    fi
    submit_opts=("${OPTS[@]}")
    dep=""
    if [[ -n "$prev" ]]; then
        submit_opts+=(--dependency="afterany:${prev}")
        dep="afterany:${prev}"
    fi
    jid=$(sbatch "${submit_opts[@]}" "$SCRIPT" cell "$cell")
    jid=${jid%%;*}
    [[ "$jid" =~ ^[0-9]+$ ]] || { echo "ERROR: invalid job id '$jid' for $cell" >&2; exit 2; }
    printf '%s\t%s\t%s\t%s\n' "$cell" "$jid" "${dep:-none}" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$JOBS_TSV"
    echo "submitted cell=$cell job_id=$jid dependency=${dep:-none} nice=$nice time_limit=$time_limit"
    prev="$jid"
done < "$CELLS_TSV"

#!/usr/bin/env bash
# Submit the p465.3 flat-vs-two-level GEMM grid (12T/16T) as TWO exclusive perf jobs
# on evo2: the 16T cells and the 12T cells each in their own job.
# Usage: bash submit_p465_3_2level.sh --work-root "$HOME/work/p465.3-colmat531-2level" [--dry-run|--submit]
set -euo pipefail

MODE="dry-run"
ROOT="${HOME}/work/p465.3-colmat531-2level"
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

time_limit=""
nice=""
harness_sha=""
while IFS=$'\t' read -r cell tl nc hs; do
    [[ "$cell" == "cell" ]] && continue
    time_limit="$tl"; nice="$nc"; harness_sha="$hs"
    break
done < "$CELLS_TSV"
[[ -n "$time_limit" && -n "$nice" && -n "$harness_sha" ]] || { echo "ERROR: cells.tsv has no data row" >&2; exit 2; }

submit_group() {
    local group=$1 mode_arg=$2 label=$3
    local -a opts=(
        --parsable --partition=perf --time="$time_limit" --nice="$nice"
        --mem=29000M --exclusive
        --job-name="A-p465.3-2level-${label}"
        --chdir="$ROOT"
        --output="$ROOT/logs/${mode_arg}-%j.out"
        --export="ALL,P465_WORK_ROOT=${ROOT},P465_HARNESS_SHA=${harness_sha}"
    )
    if [[ "$MODE" == "dry-run" ]]; then
        local dry
        dry=$(sbatch --test-only "${opts[@]}" "$SCRIPT" cell "$mode_arg" 2>&1) || {
            echo "ERROR: dry run failed for $group: $dry" >&2; exit 2;
        }
        echo "dry_run group=$group job=A-p465.3-2level-${label} $dry"
        return 0
    fi
    local jid
    jid=$(sbatch "${opts[@]}" "$SCRIPT" cell "$mode_arg")
    jid=${jid%%;*}
    [[ "$jid" =~ ^[0-9]+$ ]] || { echo "ERROR: invalid job id '$jid' for $group" >&2; exit 2; }
    printf '%s\t%s\n' "$group" "$jid" > "$ROOT/.submitted-${mode_arg}"
    echo "submitted group=$group job_id=$jid job_name=A-p465.3-2level-${label} nice=$nice time_limit=$time_limit"
}

if [[ "$MODE" == "dry-run" ]]; then
    submit_group 16t grid16 16t
    submit_group 12t grid12 12t
    exit 0
fi

rm -f "$ROOT/.submitted-grid16" "$ROOT/.submitted-grid12"
submit_group 16t grid16 16t
submit_group 12t grid12 12t
JOBS_TSV="$ROOT/jobs.tsv"
printf 'cell\tsbatch_job_id\tdependency\tsubmitted_at\n' > "$JOBS_TSV"
now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
while IFS=$'\t' read -r cell tl nc hs; do
    [[ "$cell" == "cell" ]] && continue
    case "$cell" in
        *-16) key=grid16 ;;
        *-12) key=grid12 ;;
        *) echo "ERROR: cell '$cell' has no -12/-16 suffix" >&2; exit 2 ;;
    esac
    jid=$(cut -f2 "$ROOT/.submitted-${key}")
    printf '%s\t%s\tnone\t%s\n' "$cell" "$jid" "$now" >> "$JOBS_TSV"
done < "$CELLS_TSV"
rm -f "$ROOT/.submitted-grid16" "$ROOT/.submitted-grid12"

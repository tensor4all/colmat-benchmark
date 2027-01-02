#!/usr/bin/env bash
# Submit the p465.3 flat-vs-two-level GEMM grid (12T/16T) as ONE exclusive perf job on evo2.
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

OPTS=(
    --parsable --partition=perf --time="$time_limit" --nice="$nice"
    --mem=29000M --exclusive
    --job-name="A-p465.3-2level-grid"
    --chdir="$ROOT"
    --output="$ROOT/logs/grid-%j.out"
    --export="ALL,P465_WORK_ROOT=${ROOT},P465_HARNESS_SHA=${harness_sha}"
)

if [[ "$MODE" == "dry-run" ]]; then
    dry=$(sbatch --test-only "${OPTS[@]}" "$SCRIPT" cell grid 2>&1) || {
        echo "ERROR: dry run failed: $dry" >&2; exit 2;
    }
    echo "dry_run job=A-p465.3-2level-grid $dry"
    exit 0
fi

jid=$(sbatch "${OPTS[@]}" "$SCRIPT" cell grid)
jid=${jid%%;*}
[[ "$jid" =~ ^[0-9]+$ ]] || { echo "ERROR: invalid job id '$jid'" >&2; exit 2; }
JOBS_TSV="$ROOT/jobs.tsv"
printf 'cell\tsbatch_job_id\tdependency\tsubmitted_at\n' > "$JOBS_TSV"
now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
while IFS=$'\t' read -r cell tl nc hs; do
    [[ "$cell" == "cell" ]] && continue
    printf '%s\t%s\tnone\t%s\n' "$cell" "$jid" "$now" >> "$JOBS_TSV"
done < "$CELLS_TSV"
echo "submitted job_id=$jid job_name=A-p465.3-2level-grid nice=$nice time_limit=$time_limit cells=grid"

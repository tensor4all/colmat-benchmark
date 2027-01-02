#!/usr/bin/env bash
# Submit the p465.3 short-section probe as one class A exclusive perf job on evo2.
# Usage: bash submit_p465_3_sections.sh --work-root "$HOME/work/p465.3-colmat531-sections" [--dry-run|--submit]
set -euo pipefail

MODE="dry-run"
ROOT="${HOME}/work/p465.3-colmat531-sections"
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
ARMS="$ROOT/arms.tsv"
[[ -f "$SCRIPT" ]] || SCRIPT="$SCRIPT_DIR/run.sbatch"
[[ -f "$ARMS" ]] || ARMS="$SCRIPT_DIR/arms.tsv"
[[ -f "$SCRIPT" ]] || { echo "ERROR: run.sbatch not found" >&2; exit 2; }
[[ -f "$ARMS" ]] || { echo "ERROR: arms.tsv not found" >&2; exit 2; }
[[ -x "$SCRIPT" ]] || chmod +x "$SCRIPT"
mkdir -p "$ROOT/logs"
cd "$ROOT"

while IFS=$'\t' read -r arm branch commit tt ver bin sha; do
    [[ "$arm" == "arm" ]] && continue
    [[ -n "$arm" ]] || continue
    [[ -x "$ROOT/$bin" ]] || { echo "ERROR: binary missing: $ROOT/$bin" >&2; exit 2; }
    got=$(sha256sum "$ROOT/$bin" | cut -d' ' -f1)
    [[ "$got" == "$sha" ]] || { echo "ERROR: $arm binary sha256 $got != $sha" >&2; exit 2; }
done < "$ARMS"
echo "binary sha check ok"

time_limit="00:20:00"
nice="12000"
OPTS=(
    --parsable --partition=perf --time="$time_limit" --nice="$nice"
    --mem=29000M --exclusive
    --job-name="A-p465.3-sections"
    --chdir="$ROOT"
    --output="$ROOT/logs/sections-%j.out"
    --export="ALL,P465_WORK_ROOT=${ROOT}"
)

if [[ "$MODE" == "dry-run" ]]; then
    dry=$(sbatch --test-only "${OPTS[@]}" "$SCRIPT" cell 2>&1) || {
        echo "ERROR: dry run failed: $dry" >&2; exit 2;
    }
    echo "dry_run job=A-p465.3-sections $dry"
    exit 0
fi

jid=$(sbatch "${OPTS[@]}" "$SCRIPT" cell)
jid=${jid%%;*}
[[ "$jid" =~ ^[0-9]+$ ]] || { echo "ERROR: invalid job id '$jid'" >&2; exit 2; }
now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
printf 'job_id\tjob_name\tnice\ttime_limit\tsubmitted_at\n%s\t%s\t%s\t%s\t%s\n' \
    "$jid" "A-p465.3-sections" "$nice" "$time_limit" "$now" > "$ROOT/jobs.tsv"
echo "submitted job_id=$jid job_name=A-p465.3-sections nice=$nice time_limit=$time_limit"

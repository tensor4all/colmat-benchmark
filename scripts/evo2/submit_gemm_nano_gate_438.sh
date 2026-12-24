#!/usr/bin/env bash
# Dry-run and per-cell Slurm submitter for suite `gemm-nano-gate-438` on evo2.
#
# Usage:
#   bash scripts/evo2/submit_gemm_nano_gate_438.sh --work-dir "$HOME/work/p127.2-nano-gemm" --dry-run
#   bash scripts/evo2/submit_gemm_nano_gate_438.sh --work-dir "$HOME/work/p127.2-nano-gemm" --submit
#
# Enforces:
#   - Work directory is outside any worker slot (`*/projects/workers/*`)
#   - Harness dry-run (`scripts/gemm_nano_gate_438.py plan --dry-run`)
#   - `sbatch --test-only` dry-run for build-verify and every cell before any live sbatch
#   - One cell per `sbatch --exclusive` job on partition `perf` (chained via afterok on build-verify)
set -euo pipefail

MODE="dry-run"
WORK_DIR=""
HARNESS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
COLMAT_REPO=""
UPSTREAM_REPO=""
PROFILE="evo2-zen5-16c-smt-off"
PYTHON_BIN="${EVO2_PYTHON:-python3}"
SBATCH_BIN="${SBATCH_BIN:-sbatch}"

while [[ $# -gt 0 ]]; do
    case "$1" in
        --dry-run) MODE="dry-run"; shift ;;
        --submit) MODE="submit"; shift ;;
        --work-dir) WORK_DIR="$2"; shift 2 ;;
        --harness-dir) HARNESS_DIR="$2"; shift 2 ;;
        --colmat-repo) COLMAT_REPO="$2"; shift 2 ;;
        --upstream-repo) UPSTREAM_REPO="$2"; shift 2 ;;
        --profile) PROFILE="$2"; shift 2 ;;
        --python) PYTHON_BIN="$2"; shift 2 ;;
        *) echo "ERROR: unknown option $1" >&2; exit 2 ;;
    esac
done

[[ -n "$WORK_DIR" ]] || { echo "ERROR: --work-dir is required" >&2; exit 2; }
case "$WORK_DIR" in
    */projects/workers/*|*/projects/workers)
        echo "ERROR: refusing --work-dir inside a worker slot: $WORK_DIR" >&2
        exit 2
        ;;
esac
[[ -n "$COLMAT_REPO" ]] || COLMAT_REPO="$WORK_DIR/extern/colmat"
[[ -n "$UPSTREAM_REPO" ]] || UPSTREAM_REPO="$WORK_DIR/extern/upstream-faer"

SBATCH_SCRIPT="$HARNESS_DIR/scripts/evo2/gemm_nano_gate_438.sbatch"
[[ -r "$SBATCH_SCRIPT" ]] || { echo "ERROR: missing $SBATCH_SCRIPT" >&2; exit 2; }

mkdir -p "$WORK_DIR/logs" "$WORK_DIR/dry"

# 0. Preflight: verify target interpreter can import campaign_toolkit and resolve placement
# (matches EVO2-PREFLIGHT.md step 1a; prevents queued Slurm jobs from failing at startup).
if [[ "${NANO438_SKIP_TOOLKIT_CHECK:-0}" != "1" ]]; then
    if ! bash -c 'source "$1" && evo2_placement_value "$2" "$3" "$4" >/dev/null' _ \
        "$HARNESS_DIR/scripts/evo2/common.sh" "$HARNESS_DIR" "$PROFILE" "$PYTHON_BIN"; then
        echo "ERROR: $PYTHON_BIN cannot import campaign_toolkit or resolve placement for $PROFILE; pass --python <venv/bin/python3>" >&2
        exit 8
    fi
fi

# 1. Harness dry-run plan validation
"$PYTHON_BIN" "$HARNESS_DIR/scripts/gemm_nano_gate_438.py" \
    --harness "$HARNESS_DIR" --profile "$PROFILE" plan --dry-run \
    > "$WORK_DIR/plan.tsv"

mapfile -t CELL_IDS < <(awk -F'\t' 'NR>1 {print $1}' "$WORK_DIR/plan.tsv")
[[ ${#CELL_IDS[@]} -gt 0 ]] || { echo "ERROR: plan.tsv contains no cells" >&2; exit 2; }

# 2. sbatch --test-only dry run for build-verify and every cell
dry_check() {
    local name=$1
    shift
    local out="$WORK_DIR/dry/${name}.test-only.log"
    if ! "$SBATCH_BIN" --test-only \
        --job-name="nano438-${name}" \
        --chdir="$HARNESS_DIR" \
        --output="$WORK_DIR/logs/${name}-%j.out" \
        --export="ALL,NANO438_HARNESS_DIR=$HARNESS_DIR,NANO438_WORK_DIR=$WORK_DIR,EVO2_PYTHON=$PYTHON_BIN" \
        "$SBATCH_SCRIPT" "$@" >"$out" 2>&1; then
        echo "ERROR: sbatch --test-only FAILED for $name (see $out)" >&2
        cat "$out" >&2
        exit 1
    fi
}

dry_check "build-verify" build-verify \
    --colmat-repo "$COLMAT_REPO" \
    --upstream-repo "$UPSTREAM_REPO" \
    --work-dir "$WORK_DIR"

for cid in "${CELL_IDS[@]}"; do
    dry_check "$cid" cell "$cid" --work-dir "$WORK_DIR"
done

echo "dry-run PASS: build-verify + ${#CELL_IDS[@]} cells verified with sbatch --test-only"

if [[ "$MODE" == "dry-run" ]]; then
    exit 0
fi

# 3. Live submission: 1 build-verify job + 1 exclusive job per cell
JOBS_TSV="$WORK_DIR/jobs.tsv"
printf 'step\tcell_id\tjob_id\n' > "$JOBS_TSV"

BUILD_JID=$("$SBATCH_BIN" --parsable \
    --job-name="nano438-build" \
    --chdir="$HARNESS_DIR" \
    --output="$WORK_DIR/logs/build-verify-%j.out" \
    --export="ALL,NANO438_HARNESS_DIR=$HARNESS_DIR,NANO438_WORK_DIR=$WORK_DIR,EVO2_PYTHON=$PYTHON_BIN" \
    "$SBATCH_SCRIPT" build-verify \
    --colmat-repo "$COLMAT_REPO" \
    --upstream-repo "$UPSTREAM_REPO" \
    --work-dir "$WORK_DIR")
BUILD_JID=${BUILD_JID%%;*}
printf 'build-verify\tbuild-verify\t%s\n' "$BUILD_JID" >> "$JOBS_TSV"
echo "submitted build-verify: job_id=$BUILD_JID"

for cid in "${CELL_IDS[@]}"; do
    JID=$("$SBATCH_BIN" --parsable \
        --dependency="afterok:${BUILD_JID}" \
        --job-name="nano438-${cid}" \
        --chdir="$HARNESS_DIR" \
        --output="$WORK_DIR/logs/${cid}-%j.out" \
        --export="ALL,NANO438_HARNESS_DIR=$HARNESS_DIR,NANO438_WORK_DIR=$WORK_DIR,EVO2_PYTHON=$PYTHON_BIN" \
        "$SBATCH_SCRIPT" cell "$cid" --work-dir "$WORK_DIR")
    JID=${JID%%;*}
    printf 'cell\t%s\t%s\n' "$cid" "$JID" >> "$JOBS_TSV"
    echo "submitted cell $cid: job_id=$JID (afterok:$BUILD_JID)"
done

echo "submitted 1 build-verify + ${#CELL_IDS[@]} per-cell exclusive jobs; see $JOBS_TSV"

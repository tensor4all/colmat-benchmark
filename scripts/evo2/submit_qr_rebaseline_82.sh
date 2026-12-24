#!/usr/bin/env bash
# Dry-run and per-cell Slurm submitter for tensor4all/colmat-rs#82 QR re-baseline on evo2.
#
# Usage:
#   bash scripts/evo2/submit_qr_rebaseline_82.sh --work-dir ~/work/p200.1-qr-82 --dry-run
#   bash scripts/evo2/submit_qr_rebaseline_82.sh --work-dir ~/work/p200.1-qr-82 --submit
#
# Enforces:
#   - Harness dry-run (`scripts/qr_rebaseline_82.py plan --dry-run`)
#   - `campaign_toolkit` placement resolution preflight under EVO2_PYTHON
#   - `sbatch --test-only` dry-run for build-verify and every cell before any live sbatch
#   - One cell per `sbatch --exclusive` job on partition `perf` (chained via afterok on build-verify)
#   - Partition TimeLimit and one-cell-first preflight (`scripts/submit/evo2_submit_guard.py`) before any sbatch
set -euo pipefail

MODE="dry-run"
WORK_DIR=""
HARNESS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
COLMAT_REPO=""
UPSTREAM_REPO=""
PROFILE="evo2-zen5-16c-smt-off"
EXPECTED_COLMAT_SHA=""
SBATCH_BIN="${SBATCH_BIN:-sbatch}"
PYTHON_BIN="${EVO2_PYTHON:-python3}"
PARTITION="perf"
WALLTIME="00:30:00"
PARTITION_EXPLICIT=0
TIME_EXPLICIT=0
PARTITION_TIME_LIMIT=""
SCONTROL_OUTPUT=""
CELL_ARG=""
AFTER_ROW=""
ALLOW_BATCH=0
SUBMIT_ALL=0

while [[ $# -gt 0 ]]; do
    case "$1" in
        --dry-run) MODE="dry-run"; shift ;;
        --submit) MODE="submit"; shift ;;
        --work-dir) WORK_DIR="$2"; shift 2 ;;
        --harness-dir) HARNESS_DIR="$2"; shift 2 ;;
        --colmat-repo) COLMAT_REPO="$2"; shift 2 ;;
        --upstream-repo) UPSTREAM_REPO="$2"; shift 2 ;;
        --profile) PROFILE="$2"; shift 2 ;;
        --expected-colmat-sha) EXPECTED_COLMAT_SHA="$2"; shift 2 ;;
        --python) PYTHON_BIN="$2"; shift 2 ;;
        --partition) PARTITION="$2"; PARTITION_EXPLICIT=1; shift 2 ;;
        --partition=*) PARTITION="${1#--partition=}"; PARTITION_EXPLICIT=1; shift ;;
        --time) WALLTIME="$2"; TIME_EXPLICIT=1; shift 2 ;;
        --time=*) WALLTIME="${1#--time=}"; TIME_EXPLICIT=1; shift ;;
        --partition-time-limit) PARTITION_TIME_LIMIT="$2"; shift 2 ;;
        --partition-time-limit=*) PARTITION_TIME_LIMIT="${1#--partition-time-limit=}"; shift ;;
        --scontrol-output) SCONTROL_OUTPUT="$2"; shift 2 ;;
        --scontrol-output=*) SCONTROL_OUTPUT="${1#--scontrol-output=}"; shift ;;
        --cell) CELL_ARG="$2"; shift 2 ;;
        --cell=*) CELL_ARG="${1#--cell=}"; shift ;;
        --all) SUBMIT_ALL=1; shift ;;
        --after-row) AFTER_ROW="$2"; shift 2 ;;
        --after-row=*) AFTER_ROW="${1#--after-row=}"; shift ;;
        --allow-batch) ALLOW_BATCH=1; shift ;;
        *) echo "ERROR: unknown option $1" >&2; exit 2 ;;
    esac
done

[[ -n "$WORK_DIR" ]] || { echo "ERROR: --work-dir is required" >&2; exit 2; }
[[ -n "$COLMAT_REPO" ]] || COLMAT_REPO="$WORK_DIR/extern/colmat"
[[ -n "$UPSTREAM_REPO" ]] || UPSTREAM_REPO="$WORK_DIR/extern/upstream-faer"

SBATCH_SCRIPT="$HARNESS_DIR/scripts/evo2/qr_rebaseline_82.sbatch"
[[ -r "$SBATCH_SCRIPT" ]] || { echo "ERROR: missing $SBATCH_SCRIPT" >&2; exit 2; }

mkdir -p "$WORK_DIR/logs" "$WORK_DIR/dry"

# 1. Harness dry-run plan validation
plan_args=(--harness "$HARNESS_DIR" --profile "$PROFILE" plan --dry-run)
if [[ -n "$EXPECTED_COLMAT_SHA" ]]; then
    plan_args+=(--expected-colmat-sha "$EXPECTED_COLMAT_SHA")
fi
"$PYTHON_BIN" "$HARNESS_DIR/scripts/qr_rebaseline_82.py" "${plan_args[@]}" > "$WORK_DIR/plan.tsv"

mapfile -t CELL_IDS < <(awk -F'\t' 'NR>1 {print $1}' "$WORK_DIR/plan.tsv")
[[ ${#CELL_IDS[@]} -gt 0 ]] || { echo "ERROR: plan.tsv contains no cells" >&2; exit 2; }

# 2. Verify campaign_toolkit placement resolution under target interpreter (fail-closed)
if [[ "${QR82_SKIP_TOOLKIT_CHECK:-0}" != "1" ]]; then
    "$PYTHON_BIN" - "$HARNESS_DIR" "$PROFILE" <<'PY'
import sys
from campaign_toolkit import allocation, descriptor
descriptor.set_root(sys.argv[1])
for p in descriptor.current().profiles():
    if p.get("name") == sys.argv[2]:
        val = p.get("placement", "allocated")
        if val not in allocation.PLACEMENTS:
            raise SystemExit(f"invalid placement {val!r} for {sys.argv[2]!r}")
        print(f"toolkit preflight OK: profile={sys.argv[2]} placement={val}", file=sys.stderr)
        break
else:
    raise SystemExit(f"profile {sys.argv[2]!r} not declared in {sys.argv[1]}")
PY
fi

# 2b. Partition TimeLimit and one-cell-first preflight BEFORE any sbatch (including --test-only).
JOBS_TSV="$WORK_DIR/jobs.tsv"
GUARD_SCRIPT="$HARNESS_DIR/scripts/submit/evo2_submit_guard.py"
SUBMIT_CELLS=()
EXISTING_BUILD_JID=""
if [[ -f "$JOBS_TSV" ]]; then
    EXISTING_BUILD_JID=$(awk -F'\t' '$1=="build-verify" {jid=$3} END {print jid}' "$JOBS_TSV")
fi

if [[ "$MODE" == "submit" ]]; then
    if [[ -n "$CELL_ARG" ]]; then
        found_cell=0
        for cid in "${CELL_IDS[@]}"; do
            if [[ "$cid" == "$CELL_ARG" ]]; then
                found_cell=1
                break
            fi
        done
        [[ $found_cell -eq 1 ]] || { echo "ERROR: unknown --cell '$CELL_ARG'" >&2; exit 2; }
        SUBMIT_CELLS=("$CELL_ARG")
    else
        for cid in "${CELL_IDS[@]}"; do
            if [[ -f "$JOBS_TSV" ]] && awk -F'\t' -v c="$cid" '$1=="cell" && $2==c {found=1} END {exit !found}' "$JOBS_TSV"; then
                continue
            fi
            SUBMIT_CELLS+=("$cid")
            if [[ $ALLOW_BATCH -eq 0 && $SUBMIT_ALL -eq 0 ]]; then
                break
            fi
        done
    fi
    [[ ${#SUBMIT_CELLS[@]} -gt 0 ]] || { echo "ERROR: no remaining unsubmitted cells in $WORK_DIR/plan.tsv" >&2; exit 2; }

    guard_args=(check --partition "$PARTITION" --time "$WALLTIME" --job-count "${#SUBMIT_CELLS[@]}" --jobs-tsv "$JOBS_TSV")
    [[ -n "$PARTITION_TIME_LIMIT" ]] && guard_args+=(--partition-time-limit "$PARTITION_TIME_LIMIT")
    [[ -n "$SCONTROL_OUTPUT" ]] && guard_args+=(--scontrol-output "$SCONTROL_OUTPUT")
    [[ -n "$AFTER_ROW" ]] && guard_args+=(--after-row "$AFTER_ROW")
    [[ $ALLOW_BATCH -eq 1 ]] && guard_args+=(--allow-batch)
    "$PYTHON_BIN" "$GUARD_SCRIPT" "${guard_args[@]}"
elif [[ -n "$PARTITION_TIME_LIMIT" || -n "$SCONTROL_OUTPUT" || $TIME_EXPLICIT -eq 1 || $PARTITION_EXPLICIT -eq 1 || -n "${SCONTROL_BIN:-}" ]] || command -v scontrol >/dev/null 2>&1; then
    guard_args=(check --partition "$PARTITION" --time "$WALLTIME" --job-count 1)
    [[ -n "$PARTITION_TIME_LIMIT" ]] && guard_args+=(--partition-time-limit "$PARTITION_TIME_LIMIT")
    [[ -n "$SCONTROL_OUTPUT" ]] && guard_args+=(--scontrol-output "$SCONTROL_OUTPUT")
    [[ -n "$AFTER_ROW" ]] && guard_args+=(--after-row "$AFTER_ROW")
    "$PYTHON_BIN" "$GUARD_SCRIPT" "${guard_args[@]}"
fi

# 3. sbatch --test-only dry run for build-verify and every cell
export_env="ALL,QR82_HARNESS_DIR=$HARNESS_DIR,QR82_WORK_DIR=$WORK_DIR,EVO2_PYTHON=$PYTHON_BIN"

dry_check() {
    local name=$1
    shift
    local out="$WORK_DIR/dry/${name}.test-only.log"
    if ! "$SBATCH_BIN" --test-only \
        --partition="$PARTITION" \
        --time="$WALLTIME" \
        --job-name="qr82-${name}" \
        --chdir="$HARNESS_DIR" \
        --output="$WORK_DIR/logs/${name}-%j.out" \
        --export="$export_env" \
        "$SBATCH_SCRIPT" "$@" >"$out" 2>&1; then
        echo "ERROR: sbatch --test-only FAILED for $name (see $out)" >&2
        cat "$out" >&2
        exit 1
    fi
}

bv_args=(build-verify --colmat-repo "$COLMAT_REPO" --upstream-repo "$UPSTREAM_REPO" --work-dir "$WORK_DIR")
if [[ -n "$EXPECTED_COLMAT_SHA" ]]; then
    bv_args+=(--expected-colmat-sha "$EXPECTED_COLMAT_SHA")
fi

dry_check "build-verify" "${bv_args[@]}"

for cid in "${CELL_IDS[@]}"; do
    dry_check "$cid" cell "$cid" --work-dir "$WORK_DIR"
done

echo "dry-run PASS: build-verify + ${#CELL_IDS[@]} cells verified with sbatch --test-only"

if [[ "$MODE" == "dry-run" ]]; then
    exit 0
fi

# 4. Live submission: 1 build-verify job (reused if already recorded) + guarded cell job(s) (default: 1 cell)
if [[ ! -s "$JOBS_TSV" ]]; then
    printf 'step\tcell_id\tjob_id\n' > "$JOBS_TSV"
fi

if [[ -n "$EXISTING_BUILD_JID" ]]; then
    BUILD_JID="$EXISTING_BUILD_JID"
    echo "reusing build-verify: job_id=$BUILD_JID"
else
    BUILD_JID=$("$SBATCH_BIN" --parsable \
        --partition="$PARTITION" \
        --time="$WALLTIME" \
        --job-name="qr82-build" \
        --chdir="$HARNESS_DIR" \
        --output="$WORK_DIR/logs/build-verify-%j.out" \
        --export="$export_env" \
        "$SBATCH_SCRIPT" "${bv_args[@]}")
    BUILD_JID=${BUILD_JID%%;*}
    printf 'build-verify\tbuild-verify\t%s\n' "$BUILD_JID" >> "$JOBS_TSV"
    echo "submitted build-verify: job_id=$BUILD_JID"
fi

for cid in "${SUBMIT_CELLS[@]}"; do
    JID=$("$SBATCH_BIN" --parsable \
        --partition="$PARTITION" \
        --time="$WALLTIME" \
        --dependency="afterok:${BUILD_JID}" \
        --job-name="qr82-${cid}" \
        --chdir="$HARNESS_DIR" \
        --output="$WORK_DIR/logs/${cid}-%j.out" \
        --export="$export_env" \
        "$SBATCH_SCRIPT" cell "$cid" --work-dir "$WORK_DIR")
    JID=${JID%%;*}
    printf 'cell\t%s\t%s\n' "$cid" "$JID" >> "$JOBS_TSV"
    echo "submitted cell $cid: job_id=$JID (afterok:$BUILD_JID)"
done

echo "submitted ${#SUBMIT_CELLS[@]} per-cell exclusive job(s); see $JOBS_TSV"

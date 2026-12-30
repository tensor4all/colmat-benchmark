#!/usr/bin/env bash
#SBATCH --partition=perf
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=29000M
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH --time=00:55:00
# One chunk (suite x vendor x thread budget) with the recorder pinned off the measured
# CPUs on the observer L3 domain (8-15) for 1T/4T/8T; 16T passes "none" (profile has no
# observer).  The target binary is prebuilt in a separate job: the cargo shim in
# bin/cached-cargo verifies its sha256 and refuses to run cargo build in this cell.
set -euo pipefail
CELL=${1:?usage: p276.2-cell-pinned.sbatch <small|large> <openblas|mkl|aocl> <threads> <label> [observer|none]}
VENDOR=${2:?usage: missing vendor}
THREADS=${3:?usage: missing threads}
LABEL=${4:?usage: missing label}
OBSERVER=${5:-8-15}
shift 5 || shift $#
EXTRA=("$@")
ROOT=${P276_ROOT:-$HOME/work/tenferro-bench-weekly/p276.2}
CHECKOUT="$ROOT/checkouts/${CELL}-${VENDOR}"
PY="$ROOT/venv-python"
unset EVO2_RECORDER_TASKSET EVO2_CHECKOUT EVO2_FORK_CHECKOUT EVO2_UPSTREAM_CHECKOUT \
      EVO2_OUTPUT_ROOT EVO2_EVIDENCE_ROOT PINNED_EVIDENCE_DIR PINNED_PLACEMENT EVO2_PROFILE
export PATH="$ROOT/bin/cached-cargo:$HOME/.cargo/bin:$PATH"
if [[ "$OBSERVER" == "none" ]]; then
    unset EVO2_RECORDER_TASKSET
else
    export EVO2_RECORDER_TASKSET="$OBSERVER"
fi
export EVO2_PYTHON="$PY"
export EVO2_WORK_ROOT="$ROOT/checkouts"
export PYTHONPATH="$ROOT/toolkit${PYTHONPATH:+:$PYTHONPATH}"
# The rest guard checks every source commit on its remote once before the chain
# and writes the local-mirror insteadOf mapping here; record_run still verifies
# the commit against those refs per chunk without re-asking codeberg.
if [[ -f "$ROOT/records/remote-git.env" ]]; then
    # shellcheck disable=SC1091
    source "$ROOT/records/remote-git.env"
fi
echo "p276.2 pinned chunk cell=$CELL vendor=$VENDOR threads=$THREADS label=$LABEL observer=${EVO2_RECORDER_TASKSET:-none} job=${SLURM_JOB_ID:-unset} host=$(hostname) nproc_all=$(nproc --all) start=$(date -Is)"
cd "$CHECKOUT"
# shellcheck disable=SC1091
source scripts/evo2/common.sh
extra=(--no-publish --threads "$THREADS" --label "$LABEL" "${EXTRA[@]}")
rc=0
( evo2_run_job perf "$CELL" "$VENDOR" -- "${extra[@]}" ) || rc=$?
if [[ $rc -ne 0 ]]; then
    echo "p276.2 pinned chunk failed cell=$CELL vendor=$VENDOR threads=$THREADS label=$LABEL job=${SLURM_JOB_ID:-unset} rc=$rc" >&2
    exit "$rc"
fi
RECEIPT="$CHECKOUT/target/evo2-completion/$SLURM_JOB_ID"
[[ -f "$RECEIPT" ]] || { echo "ERROR: missing completion receipt $RECEIPT" >&2; exit 2; }
"$PY" "$ROOT/scripts/p276.2-record_chunk.py" "$CHECKOUT" "$SLURM_JOB_ID" "$CELL" "$VENDOR" "$THREADS" "$LABEL"
echo "p276.2 pinned chunk done cell=$CELL vendor=$VENDOR threads=$THREADS label=$LABEL job=$SLURM_JOB_ID end=$(date -Is)"

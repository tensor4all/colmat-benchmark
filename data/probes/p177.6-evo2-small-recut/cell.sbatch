#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 01:00:00
# One p177.6 cell row (small suite x vendor x thread budget) in one exclusive allocation.
# The binary is built by the build job; cached-cargo refuses to rebuild inside the cell.
set -euo pipefail
CELL=${1:?usage: cell.sbatch CELL VENDOR THREADS LABEL [extra...]}
VENDOR=${2:?usage: missing vendor}
THREADS=${3:?usage: missing threads}
LABEL=${4:?usage: missing label}
shift 4
WORK=/home/shinaoka/work/p177.6
SLOT=/home/shinaoka/projects/workers/evo-w12/p177.6
unset EVO2_RECORDER_TASKSET EVO2_CHECKOUT EVO2_FORK_CHECKOUT EVO2_UPSTREAM_CHECKOUT \
      EVO2_OUTPUT_ROOT EVO2_EVIDENCE_ROOT PINNED_EVIDENCE_DIR PINNED_PLACEMENT EVO2_PROFILE
export PATH="$SLOT/bin/cached-cargo:$HOME/.cargo/bin:$PATH"
export EVO2_PYTHON=/usr/bin/python3
export PYTHONPATH="$SLOT/toolkits/pinned${PYTHONPATH:+:$PYTHONPATH}"
export EVO2_WORK_ROOT="$SLOT/checkouts"
export EVO2_OUTPUT_ROOT="$WORK/results"
if [[ "$THREADS" == "16" ]]; then
  unset EVO2_RECORDER_TASKSET
else
  export EVO2_RECORDER_TASKSET=8-15
fi
CHECKOUT="$SLOT/checkouts/small-$VENDOR"
echo "p177.6 cell init cell=$CELL vendor=$VENDOR threads=$THREADS label=$LABEL job=${SLURM_JOB_ID:-unset} host=$(hostname) nproc=$(nproc) observer=${EVO2_RECORDER_TASKSET:-none} start=$(date -Is)"
cd "$CHECKOUT"
# shellcheck disable=SC1091
source scripts/evo2/common.sh
rc=0
( evo2_run_job bench "$CELL" "$VENDOR" -- --no-publish --job-arms "$VENDOR" --threads "$THREADS" --label "$LABEL" "$@" ) || rc=$?
echo "p177.6 cell done cell=$CELL vendor=$VENDOR threads=$THREADS label=$LABEL job=${SLURM_JOB_ID:-unset} rc=$rc end=$(date -Is)"
exit "$rc"

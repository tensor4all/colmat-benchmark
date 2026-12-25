#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:10:00
set -euo pipefail

WORK_ROOT="${1:?usage: cell.sbatch WORK_ROOT DTYPE N}"
DTYPE="${2:?usage: cell.sbatch WORK_ROOT DTYPE N}"
N="${3:?usage: cell.sbatch WORK_ROOT DTYPE N}"

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES

source "$WORK_ROOT/scripts/common.sh"
evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / pre

echo "=== cell job=${SLURM_JOB_ID} host=$(hostname) nproc=$(nproc) dtype=${DTYPE} n=${N} ==="
rc=0
python3 "$WORK_ROOT/harness/run_cell.py" "$WORK_ROOT" "$WORK_ROOT/scripts/idle_cpus.py" "$DTYPE" "$N" || rc=$?

evo2_check_power_state / post
exit "$rc"

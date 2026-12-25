#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:30:00
set -euo pipefail
w=$PWD; cd harness
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH" PYTHONPATH="$w/toolkit" CARGO_BUILD_JOBS=4
source scripts/evo2/common.sh
profile=evo2-zen5-16c-smt-off
for arm in before after; do
 git -C "$w/$arm" rev-parse HEAD
 hostname; uname -m; nproc --all; grep Cpus_allowed_list /proc/self/status
 evo2_check_slurm_and_partition perf ""
 evo2_check_power_state / before
 evo2_idle_gate "$PWD" "$(evo2_read_allocated_cpus /)" python3
 taskset -c "$(< /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)" python3 scripts/record_run.py "$profile" p247-tall-tiny --checkout "$w/$arm" --upstream "$w/upstream" --shapes "$1" --engines colmat --reps 5 --aa 3 --prime-ms 2500 --label "${arm}-${1}-${SLURM_JOB_ID}" --job-id "$SLURM_JOB_ID" --no-publish --allow-local-commits
 evo2_check_power_state / after
done

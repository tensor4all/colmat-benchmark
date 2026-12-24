#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --time=00:30:00
set -euo pipefail
w=$PWD
cd harness-pilot
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH" PYTHONPATH="$w/toolkit" CARGO_BUILD_JOBS=4
source scripts/evo2/common.sh
family=$1 shape=$2 dtype=$3 threads=$4 regime=$5
cell="$family-$shape-$dtype-${threads}T"
rev=215534a4077397ba5ca1b25543471d3fd36f7cac
printf '%s\n' "$rev"
hostname; uname -m; nproc --all; grep Cpus_allowed_list /proc/self/status
evo2_check_slurm_and_partition perf ""
observer=$(< /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
for arm in baseline colmat-rs; do
  git -C "$w/$arm" rev-parse HEAD
  evo2_check_power_state / before
  taskset -c "$observer" bash -c 'source scripts/evo2/common.sh; evo2_idle_gate "$PWD" "$(evo2_read_allocated_cpus /)" python3'
  taskset -c "$observer" python3 scripts/record_run.py evo2-zen5-16c-smt-off colmat-470-executable --checkout "$w/$arm" --upstream "$w/upstream" --regimes "$regime" --families "$family" --shapes "$shape" --dtypes "$dtype" --threads "$threads" --engines colmat,faer --reps 5 --aa 4 --prime-ms 250 --label "$arm-$cell-$SLURM_JOB_ID" --job-id "$SLURM_JOB_ID" --no-publish --allow-local-commits
  evo2_check_power_state / after
done
mapfile -t before < <(find data/results/evo2-zen5-16c-smt-off/colmat-470-executable -name run.yaml -path "*baseline-$cell-$SLURM_JOB_ID*/run.yaml")
mapfile -t after < <(find data/results/evo2-zen5-16c-smt-off/colmat-470-executable -name run.yaml -path "*colmat-rs-$cell-$SLURM_JOB_ID*/run.yaml")
[[ ${#before[@]} = 1 && ${#after[@]} = 1 ]]
printf '%s\n' "$PWD/${before[0]}" "$PWD/${after[0]}"
python3 scripts/candidate_compare.py --baseline "${before[0]%/*}" --candidate "${after[0]%/*}" --checkout "$w/colmat-rs" --json "$w/logs/$SLURM_JOB_ID.compare.json"

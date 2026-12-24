#!/bin/bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --time=01:15:00
set -euo pipefail
w=$PWD
candidate=$1 baseline=$2 family=$3 shape=$4 dtype=$5 threads=$6 regime=$7 order=$8
printf '%s\n%s\n' "$candidate" "$baseline"
old=$HOME/work/p248.1-colmat470
if [[ ! -f .prepared ]]; then
  if command -v kache >/dev/null; then kache doctor --verify || kache doctor --repair --verify; fi
  git clone --no-hardlinks "$old/harness-pilot" harness-pilot
  cp colmat-468-{f,c}.yaml harness-pilot/benchmarks/suites/
  git -C harness-pilot add benchmarks/suites/colmat-468-{f,c}.yaml
  git -C harness-pilot -c user.name='Benchmark campaign' -c user.email='benchmark@localhost' commit -m 'Declare p233.2 cells'
  git clone --no-hardlinks "$old/baseline" baseline
  git -C baseline checkout --detach "$baseline"
  git clone --no-hardlinks "$old/colmat-rs" colmat-rs
  git -C colmat-rs fetch https://github.com/tensor4all/colmat-rs.git "$candidate"
  git -C colmat-rs checkout --detach "$candidate"
  touch .prepared
fi
[[ $(git -C baseline rev-parse HEAD) == "$baseline" ]]
[[ $(git -C colmat-rs rev-parse HEAD) == "$candidate" ]]
suite=colmat-468-$order
cd harness-pilot
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH" PYTHONPATH="$old/toolkit" CARGO_BUILD_JOBS=4 PINNED_RETRIES=8
source scripts/evo2/common.sh
cell="$family-$shape-$dtype-${threads}T"
hostname; uname -m; nproc; grep Cpus_allowed_list /proc/self/status
evo2_check_slurm_and_partition bench ""
observer=$(< /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
for arm in baseline colmat-rs; do
  git -C "$w/$arm" rev-parse HEAD
  evo2_check_power_state / before
  taskset -c "$observer" bash -c 'source scripts/evo2/common.sh; evo2_idle_gate "$PWD" "$(evo2_read_allocated_cpus /)" python3'
  taskset -c "$observer" python3 scripts/record_run.py evo2-zen5-16c-smt-off ${suite} --checkout "$w/$arm" --upstream "$old/upstream" --regimes "$regime" --families "$family" --shapes "$shape" --dtypes "$dtype" --threads "$threads" --engines colmat,faer --reps 5 --aa 4 --prime-ms 250 --label "$arm-$cell-$SLURM_JOB_ID" --job-id "$SLURM_JOB_ID" --no-publish --allow-local-commits
  evo2_check_power_state / after
done
mapfile -t before < <(find data/results/evo2-zen5-16c-smt-off/${suite} -name run.yaml -path "*baseline-$cell-$SLURM_JOB_ID*/run.yaml")
mapfile -t after < <(find data/results/evo2-zen5-16c-smt-off/${suite} -name run.yaml -path "*colmat-rs-$cell-$SLURM_JOB_ID*/run.yaml")
[[ ${#before[@]} = 1 && ${#after[@]} = 1 ]]
printf '%s\n' "$PWD/${before[0]}" "$PWD/${after[0]}"
python3 scripts/candidate_compare.py --baseline "${before[0]%/*}" --candidate "${after[0]%/*}" --checkout "$w/colmat-rs" --json "$w/logs/$SLURM_JOB_ID.compare.json"

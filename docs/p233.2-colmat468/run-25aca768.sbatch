#!/bin/bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --time=01:15:00
set -euo pipefail
w=$HOME/work/468-25aca768
h=$w/harness
t=$w/toolkit
candidate=$1 baseline=$2 family=$3 shape=$4 dtype=$5 threads=$6 regime=$7 order=$8 cell_id=${9:-} run=${10:-}
printf 'cell_id=%s run=%s\n%s\n%s\n' "$cell_id" "$run" "$candidate" "$baseline"
expected_harness=eaee674cc7fc5985ce477045188e0dd92e930688
expected_toolkit=764e66540baf6577ccf2da340e620173637961b9
[[ "$candidate" =~ ^[0-9a-f]{40}$ ]] || { echo "ERROR: candidate is not a full 40-hex sha: $candidate" >&2; exit 2; }
[[ "$baseline" =~ ^[0-9a-f]{40}$ ]] || { echo "ERROR: baseline is not a full 40-hex sha: $baseline" >&2; exit 2; }
[[ $(git -C "$h" rev-parse HEAD) == "$expected_harness" ]] || { echo "ERROR: harness head mismatch" >&2; exit 2; }
[[ $(git -C "$t" rev-parse HEAD) == "$expected_toolkit" ]] || { echo "ERROR: toolkit head mismatch" >&2; exit 2; }
[[ $(git -C "$w/baseline" rev-parse HEAD) == "$baseline" ]] || { echo "ERROR: baseline rev mismatch" >&2; exit 2; }
[[ $(git -C "$w/colmat-rs" rev-parse HEAD) == "$candidate" ]] || { echo "ERROR: candidate rev mismatch" >&2; exit 2; }
merge_base=$(git -C "$w/colmat-rs" merge-base "$baseline" "$candidate")
if [[ "$merge_base" != "$baseline" ]]; then
  echo "ERROR: merge-base($baseline, $candidate) = $merge_base != baseline $baseline; baseline is not an ancestor of candidate" >&2
  exit 2
fi
echo "merge-base assertion passed: merge-base($baseline, $candidate) = $merge_base == baseline"
suite=colmat-468-$order
cd "$h"
echo "harness=$(git rev-parse HEAD) toolkit=$(git -C "$t" rev-parse HEAD)"
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH" PYTHONPATH="$t" CARGO_BUILD_JOBS=16 PINNED_RETRIES=8
source scripts/evo2/common.sh
cell="$family-$shape-$dtype-${threads}T-r${run}"
hostname; uname -m; nproc; grep Cpus_allowed_list /proc/self/status
evo2_check_slurm_and_partition bench ""
observer=$(< /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
for arm in baseline colmat-rs; do
  git -C "$w/$arm" rev-parse HEAD
  evo2_check_power_state / before
  taskset -c "$observer" bash -c 'source scripts/evo2/common.sh; evo2_idle_gate "$PWD" "$(evo2_read_allocated_cpus /)" python3'
  taskset -c "$observer" python3 scripts/record_run.py evo2-zen5-16c-smt-off ${suite} --checkout "$w/$arm" --upstream "$w/upstream" --regimes "$regime" --families "$family" --shapes "$shape" --dtypes "$dtype" --threads "$threads" --engines colmat,faer --reps 5 --aa 4 --prime-ms 250 --label "$arm-$cell-$SLURM_JOB_ID" --job-id "$SLURM_JOB_ID" --no-publish --allow-local-commits
  evo2_check_power_state / after
done
mapfile -t before < <(find data/results/evo2-zen5-16c-smt-off/${suite} -name run.yaml -path "*baseline-$cell-$SLURM_JOB_ID*/run.yaml")
mapfile -t after < <(find data/results/evo2-zen5-16c-smt-off/${suite} -name run.yaml -path "*colmat-rs-$cell-$SLURM_JOB_ID*/run.yaml")
[[ ${#before[@]} = 1 && ${#after[@]} = 1 ]]
printf '%s\n' "$PWD/${before[0]}" "$PWD/${after[0]}"
python3 scripts/candidate_compare.py --baseline "${before[0]%/*}" --candidate "${after[0]%/*}" --checkout "$w/colmat-rs" --json "$w/logs/$SLURM_JOB_ID.compare.json"

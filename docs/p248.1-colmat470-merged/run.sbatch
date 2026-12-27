#!/bin/bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --time=01:15:00
set -euo pipefail
w=$HOME/work/p248.1-colmat470/merged-4a5347fb
h=$w/harness
t=$w/toolkit
candidate=4a5347fb7a30fb629a918afb8969e2ac08be2b80
baseline=9ed2c94a669eeec703c35748b3cac72fa9327b68
pr_head=215534a4077397ba5ca1b25543471d3fd36f7cac
family=$1 shape=$2 dtype=$3 threads=$4 regime=$5 cell_id=${6:-} run=${7:-}
printf 'cell_id=%s run=%s\n' "$cell_id" "$run"
printf 'candidate=%s\nbaseline=%s\npr_head=%s\n' "$candidate" "$baseline" "$pr_head"
[[ "$candidate" =~ ^[0-9a-f]{40}$ && "$baseline" =~ ^[0-9a-f]{40}$ && "$pr_head" =~ ^[0-9a-f]{40}$ ]] || { echo "ERROR: revisions must be full 40-hex" >&2; exit 2; }
expected_harness=64f1fdb86b3a5a0883e19f7b303c9028d4fb3755
expected_toolkit=764e66540baf6577ccf2da340e620173637961b9
expected_upstream=0539947ffb757a739d7e703a7d2fa0c792a909c1
[[ $(git -C "$h" rev-parse HEAD) == "$expected_harness" ]] || { echo "ERROR: harness head mismatch" >&2; exit 2; }
[[ $(git -C "$t" rev-parse HEAD) == "$expected_toolkit" ]] || { echo "ERROR: toolkit head mismatch" >&2; exit 2; }
[[ $(git -C "$w/upstream" rev-parse HEAD) == "$expected_upstream" ]] || { echo "ERROR: upstream rev mismatch" >&2; exit 2; }
[[ $(git -C "$w/baseline" rev-parse HEAD) == "$baseline" ]] || { echo "ERROR: baseline rev mismatch" >&2; exit 2; }
[[ $(git -C "$w/merged" rev-parse HEAD) == "$candidate" ]] || { echo "ERROR: candidate rev mismatch" >&2; exit 2; }
[[ $(git -C "$w/merged" rev-parse HEAD^1) == "$baseline" ]] || { echo "ERROR: merge first parent is not baseline" >&2; exit 2; }
[[ $(git -C "$w/merged" rev-parse HEAD^2) == "$pr_head" ]] || { echo "ERROR: merge second parent is not PR head" >&2; exit 2; }
merge_base=$(git -C "$w/merged" merge-base "$baseline" "$candidate")
[[ "$merge_base" == "$baseline" ]] || { echo "ERROR: merge-base($baseline, $candidate) = $merge_base != baseline" >&2; exit 2; }
echo "merge-base assertion passed: merge-base($baseline, $candidate) = $merge_base == baseline; parents=$baseline,$pr_head"
suite=colmat-470-merged
cd "$h"
echo "harness=$(git rev-parse HEAD) toolkit=$(git -C "$t" rev-parse HEAD)"
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH" PYTHONPATH="$t" CARGO_BUILD_JOBS=16 PINNED_RETRIES=8
source scripts/evo2/common.sh
cell="$family-$shape-$dtype-${threads}T-r${run}"
hostname; uname -m; nproc; grep Cpus_allowed_list /proc/self/status
evo2_check_slurm_and_partition bench ""
observer=$(< /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
for arm in baseline merged; do
  git -C "$w/$arm" rev-parse HEAD
  evo2_check_power_state / before
  taskset -c "$observer" bash -c 'source scripts/evo2/common.sh; evo2_idle_gate "$PWD" "$(evo2_read_allocated_cpus /)" python3'
  taskset -c "$observer" python3 scripts/record_run.py evo2-zen5-16c-smt-off ${suite} --checkout "$w/$arm" --upstream "$w/upstream" --regimes "$regime" --families "$family" --shapes "$shape" --dtypes "$dtype" --threads "$threads" --engines colmat,faer --reps 5 --aa 4 --prime-ms 250 --label "$arm-$cell-$SLURM_JOB_ID" --job-id "$SLURM_JOB_ID" --no-publish --allow-local-commits
  evo2_check_power_state / after
done
mapfile -t before < <(find data/results/evo2-zen5-16c-smt-off/${suite} -name run.yaml -path "*baseline-$cell-$SLURM_JOB_ID*/run.yaml")
mapfile -t after < <(find data/results/evo2-zen5-16c-smt-off/${suite} -name run.yaml -path "*merged-$cell-$SLURM_JOB_ID*/run.yaml")
[[ ${#before[@]} = 1 && ${#after[@]} = 1 ]] || { echo "ERROR: expected one baseline and one merged run.yaml, got ${#before[@]} and ${#after[@]}" >&2; exit 2; }
printf '%s\n' "$PWD/${before[0]}" "$PWD/${after[0]}"
python3 scripts/candidate_compare.py --baseline "${before[0]%/*}" --candidate "${after[0]%/*}" --checkout "$w/merged" --merged-commit "$candidate" --json "$w/logs/$SLURM_JOB_ID.compare.json"

#!/bin/bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --time=00:30:00
set -euo pipefail
w=$HOME/work/p312.1-colmat496
h=$w/harness
family=$1 shape=$2 dtype=$3 threads=$4 cell_id=${5:-} run=${6:-}
candidate=1a44443eeff3485e98c49ddc1d61b6178080bd6b
baseline=9ed2c94a669eeec703c35748b3cac72fa9327b68
printf 'cell_id=%s run=%s family=%s shape=%s dtype=%s threads=%s\n' "$cell_id" "$run" "$family" "$shape" "$dtype" "$threads"
printf 'candidate=%s\nbaseline=%s\n' "$candidate" "$baseline"
[[ "$candidate" =~ ^[0-9a-f]{40}$ && "$baseline" =~ ^[0-9a-f]{40}$ ]] || { echo "ERROR: revisions must be full 40-hex" >&2; exit 2; }
[[ "$family" == "panel" || "$family" == "whole" ]] || { echo "ERROR: unknown family $family" >&2; exit 2; }
case "$threads" in
  4) measured=0-3 ;;
  8) measured=0-7 ;;
  *) echo "ERROR: target cells are 4T or 8T, got $threads" >&2; exit 2 ;;
esac
rows=${shape%x*}; cols=${shape#*x}
expected_harness=6fe1e609e323f63f0a7ac9d5d7f0d64ef4c1ade9
[[ $(git -C "$h" rev-parse HEAD) == "$expected_harness" ]] || { echo "ERROR: harness head mismatch" >&2; exit 2; }
[[ -x "$w/bin/tlinalg-143-baseline" && -x "$w/bin/tlinalg-143-candidate" ]] || { echo "ERROR: target binaries missing" >&2; exit 2; }
cd "$h"
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH" PINNED_RETRIES=8
source scripts/evo2/common.sh
hostname; uname -m; nproc; grep Cpus_allowed_list /proc/self/status
evo2_check_slurm_and_partition bench ""
observer=$(< /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
for arm in baseline candidate; do
  evo2_check_power_state / before
  taskset -c "$observer" bash -c 'source scripts/evo2/common.sh; evo2_idle_gate "$1" "$2" python3' _ "$h" "$measured"
  taskset -c "$observer" python3 "$w/scripts/target_measure_one.py" --arm "$arm" --binary "$w/bin/tlinalg-143-$arm" --rows "$rows" --cols "$cols" --dtype "$dtype" --threads "$threads" --repeats 7 --cpus "$measured" --out "$w/target-results/$SLURM_JOB_ID.$arm.json"
  evo2_check_power_state / after
  taskset -c "$observer" bash -c 'source scripts/evo2/common.sh; evo2_idle_gate "$1" "$2" python3' _ "$h" "$measured"
done
python3 "$w/scripts/target_combine.py" --job-id "$SLURM_JOB_ID" --cell-id "$cell_id" --run "$run" --family "$family" --shape "$shape" --dtype "$dtype" --threads "$threads" --baseline "$w/target-results/$SLURM_JOB_ID.baseline.json" --candidate "$w/target-results/$SLURM_JOB_ID.candidate.json" --out "$w/target-results/$SLURM_JOB_ID.json"

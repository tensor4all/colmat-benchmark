#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:40:00
# One `BENCH_PREDICT=1 driver-bench/run.sh` (#272, probe class V) on evo2.
#
# The 1T row measures CPU 0; the wrapper, the build and everything else stay on the other L3
# domain (observer CPUs 8-15) and the measured binaries and timed probes run under
# `BENCH_CPU=0` (taskset). The idle gate checks CPU 0's L3 domain (0-7). All evo2 host, power,
# idle and output-path guards come from scripts/evo2/common.sh.
#
# Usage (from an evo slot with SSH access to evo2, inside a clean harness checkout):
#   ssh evo2 "cd \$HOME/work/p33.6-validation-v/harness && sbatch --parsable --chdir=\$PWD \
#       scripts/evo2/driver_bench_predict.sbatch \$HOME/work/p33.6-validation-v/run-<stamp>"
set -euo pipefail

export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"

checkout=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
cd "$checkout"
out_dir=${1:?usage: driver_bench_predict.sbatch <output run directory>}
case "$out_dir" in /*) ;; *) out_dir="$checkout/$out_dir" ;; esac
case "$out_dir" in
    */projects/workers|*/projects/workers/*) evo2_die "refusing output inside a worker slot: $out_dir" ;;
esac

evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / pre

profile=$(evo2_detect_profile /)
allocated_cpus=$(evo2_read_allocated_cpus /)
echo "evo2 driver-bench predict init: job=${SLURM_JOB_ID:-unset} profile=$profile allocated_cpus=$allocated_cpus checkout=$checkout out=$out_dir"

# Keep the wrapper and every child that is not the measured process off the measured L3 domain.
taskset -pc 8-15 $$ >/dev/null
export BENCH_PREDICT=1 BENCH_CPU=0 CARGO_BUILD_JOBS=8
export PINNED_RETRIES=${PINNED_RETRIES:-3}
export PINNED_WAIT=${PINNED_WAIT:-30}
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES

mkdir -p "$(dirname "$out_dir")"
evo2_idle_gate "$checkout" 0 python3
evo2_check_power_state / pre-run

t0=$(date +%s)
rc=0
driver-bench/run.sh "$out_dir" || rc=$?
wall=$(( $(date +%s) - t0 ))
echo "evo2 driver-bench predict: job=${SLURM_JOB_ID:-unset} rc=$rc wall=${wall}s out=$out_dir"

post_ok=1
if ! (evo2_idle_gate "$checkout" 0 python3); then post_ok=0; fi
if ! (evo2_check_power_state / post); then post_ok=0; fi
if [[ $post_ok -ne 1 ]]; then
    echo "ERROR: post-measurement idle/power drift (job=${SLURM_JOB_ID:-unset}); discard $out_dir" >&2
    exit 2
fi
exit "$rc"

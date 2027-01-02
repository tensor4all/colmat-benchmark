#!/usr/bin/env bash
#SBATCH --partition=perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --mem=29000M
#SBATCH -t 00:55:00
# One p281.6 cell (suite, vendor, thread row) per exclusive evo2 perf Slurm job.
# Runs the gemm grid before (7b9ad9af145a9ee61eff22def10fdc9453562398, colmat 0.35.0)
# and after (ab8af9df84e730a7fffcbe39fb53e5db096a528d, colmat 0.37.0) back-to-back inside one allocation, with the in-job frequency
# sampler and idle/power gates around each arm.
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$HOME/work/p281.6}"

ROOT=${P281_WORK_ROOT:-$PWD}
HARNESS="$ROOT/harness"
SUITE=${P281_SUITE:?P281_SUITE is required}
VENDOR=${P281_VENDOR:?P281_VENDOR is required}
THREADS=${P281_THREADS:?P281_THREADS is required}
# Slurm --export splits on commas, so the submitter encodes comma-separated lists with '+'.
DTYPES=${P281_DTYPES:-f64+c64+f32+c32}
DTYPES=${DTYPES//+/','}
REGIMES=${P281_REGIMES:?P281_REGIMES is required}
REGIMES=${REGIMES//+/','}
BEFORE_SHA=${P281_BEFORE_SHA:-7b9ad9af145a9ee61eff22def10fdc9453562398}
AFTER_SHA=${P281_AFTER_SHA:-ab8af9df84e730a7fffcbe39fb53e5db096a528d}
HARNESS_SHA=${P281_HARNESS_SHA:-8237bb8201f196ad799a0f0598a8930057ef8da7}
PROFILE=evo2-zen5-16c-smt-off

export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
export PYTHONPATH="$ROOT/toolkit${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${P281_BUILD_JOBS:-8}

actual=$(git -C "$HARNESS" rev-parse HEAD)
if [[ "$actual" != "$HARNESS_SHA" ]]; then
    git -C "$HARNESS" checkout --detach "$HARNESS_SHA"
fi
actual=$(git -C "$HARNESS" rev-parse HEAD)
if [[ "$actual" != "$HARNESS_SHA" ]]; then
    echo "ERROR: harness checkout is $actual, expected $HARNESS_SHA" >&2
    exit 2
fi

# shellcheck source=/dev/null
source "$HARNESS/scripts/evo2/common.sh"

evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / before
allocated_cpus=$(evo2_read_allocated_cpus /)
observer_cpus=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
echo "p281.6 job init: job=${SLURM_JOB_ID:-unset} suite=$SUITE vendor=$VENDOR threads=$THREADS dtypes=$DTYPES regimes=$REGIMES harness=$HARNESS_SHA host=$(hostname) nproc=$(nproc) allocated_cpus=$allocated_cpus observer_cpus=$observer_cpus"

mkdir -p "$ROOT/results" "$ROOT/logs"

cd "$HARNESS"
for arm in before after; do
    if [[ "$arm" == before ]]; then expected="$BEFORE_SHA"; else expected="$AFTER_SHA"; fi
    actual=$(git -C "$ROOT/$arm" rev-parse HEAD)
    if [[ "$actual" != "$expected" ]]; then
        echo "ERROR: $arm checkout is $actual, expected $expected" >&2
        exit 2
    fi

    evo2_check_power_state / before
    evo2_idle_gate "$HARNESS" "$allocated_cpus" python3

    label="p281.6-${arm}-${SUITE}-${VENDOR}-${THREADS}t"
    args=(
        "$PROFILE" "$SUITE"
        --vendor "$VENDOR"
        --checkout "$ROOT/$arm"
        --upstream "$ROOT/upstream"
        --families gemm
        --regimes "$REGIMES"
        --dtypes "$DTYPES"
        --threads "$THREADS"
        --reps 5 --aa 3 --prime-ms 250
        --label "$label"
        --job-id "${SLURM_JOB_ID:-manual}"
        --no-publish --allow-local-commits
    )
    rc=0
    if [[ "$THREADS" == "16" ]]; then
        python3 scripts/record_run.py "${args[@]}" || rc=$?
    else
        taskset -c "$observer_cpus" python3 scripts/record_run.py "${args[@]}" || rc=$?
    fi
    echo "p281.6 record_run: arm=$arm suite=$SUITE vendor=$VENDOR threads=$THREADS rc=$rc"

    evo2_check_power_state / after

    dest="$ROOT/results/$SUITE/$VENDOR/${THREADS}t/$arm"
    mkdir -p "$dest"
    for d in "$HARNESS/data/results/$PROFILE/$SUITE"/*"$label"*; do
        [[ -d "$d" ]] || continue
        cp -a "$d" "$dest/"
    done
    if [[ "$rc" -ne 0 ]]; then
        exit "$rc"
    fi
done

evo2_idle_gate "$HARNESS" "$allocated_cpus" python3
evo2_check_power_state / after
echo "p281.6 job done: job=${SLURM_JOB_ID:-unset} suite=$SUITE vendor=$VENDOR threads=$THREADS"

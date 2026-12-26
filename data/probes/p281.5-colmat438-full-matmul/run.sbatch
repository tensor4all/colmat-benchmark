#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:55:00
# One p281.5 cell (suite, vendor, thread row) per exclusive evo2 perf Slurm job.
# Runs the same benchmark-set gemm grid before (7b9ad9af) and after (8b04bff6)
# back-to-back inside one allocation, with the in-job frequency sampler and
# idle/power gates around each arm.
set -euo pipefail

ROOT=${P281_WORK_ROOT:-$HOME/work/p281.5}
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
AFTER_SHA=${P281_AFTER_SHA:-8b04bff659eb62fd895f97126b6db6ca30f26ef3}
PROFILE=evo2-zen5-16c-smt-off

export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
export PYTHONPATH="$ROOT/toolkit${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${P281_BUILD_JOBS:-8}

# shellcheck source=/dev/null
source "$HARNESS/scripts/evo2/common.sh"

evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / before
allocated_cpus=$(evo2_read_allocated_cpus /)
observer_cpus=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
echo "p281.5 job init: job=${SLURM_JOB_ID:-unset} suite=$SUITE vendor=$VENDOR threads=$THREADS dtypes=$DTYPES regimes=$REGIMES host=$(hostname) nproc=$(nproc) allocated_cpus=$allocated_cpus observer_cpus=$observer_cpus"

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

    label="p281.5-${arm}-${SUITE}-${VENDOR}-${THREADS}t"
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
    echo "p281.5 record_run: arm=$arm suite=$SUITE vendor=$VENDOR threads=$THREADS rc=$rc"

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
echo "p281.5 job done: job=${SLURM_JOB_ID:-unset} suite=$SUITE vendor=$VENDOR threads=$THREADS"

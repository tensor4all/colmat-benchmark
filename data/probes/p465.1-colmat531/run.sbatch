#!/usr/bin/env bash
#SBATCH --partition=perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --mem=29000M
#SBATCH -t 00:10:00
# One p465.1 bisection cell per exclusive evo2 perf Slurm job.
# The job measures the four colmat arms (a 0.35.0, b 0.36.0, c 0.37.0,
# d main + threadteam main cc9a71b) back-to-back in one allocation, alternating
# a b c d / d c b a / a b c d: three arm-rounds, each with --aa 3 process sets,
# so nine process sets per arm per cell.
#
# Usage: sbatch run.sbatch cell <cell-id> [rounds]
#        P465_REHEARSE=1 bash run.sbatch rehearse <cell-id> [rounds]
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-${P465_WORK_ROOT:-$HOME/work/p465.1-colmat531}}"

ROOT=${P465_WORK_ROOT:-$PWD}
HARNESS="$ROOT/harness"
TOOLKIT="$ROOT/toolkit"
PROFILE=evo2-zen5-16c-smt-off
VENDOR=mkl
HARNESS_SHA=${P465_HARNESS_SHA:-8237bb8201f196ad799a0f0598a8930057ef8da7}
TOOLKIT_SHA=764e66540baf6577ccf2da340e620173637961b9
UPSTREAM_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
ARM_A_SHA=7b9ad9af145a9ee61eff22def10fdc9453562398
ARM_B_SHA=17e016a12fdee72c7e118c154890317147587075
ARM_C_SHA=ab8af9df84e730a7fffcbe39fb53e5db096a528d
ARM_D_BASE_SHA=1e5771e63b0e86a581743ff19c12836ff6454781
ARM_D_SHA=d7a2df872abf0ea47468b1122e4ddd1b87609f47
THREADTEAM_SHA=cc9a71b71a37293b4fe672286e2b1e0cb8141096
REHEARSE=${P465_REHEARSE:-0}

export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
export PYTHONPATH="$TOOLKIT${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${P465_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$ROOT/failed-evidence/${SLURM_JOB_ID:-manual}}

mode=${1:?mode required: cell|rehearse}
shift
CELL=${1:?cell required}
shift
ROUNDS=${1:-3}
if [[ "$mode" == "rehearse" ]]; then REHEARSE=1; fi

check_revs() {
    local got
    got=$(git -C "$HARNESS" rev-parse HEAD)
    [[ "$got" == "$HARNESS_SHA" ]] || { echo "ERROR: harness $got != $HARNESS_SHA" >&2; exit 2; }
    got=$(git -C "$TOOLKIT" rev-parse HEAD)
    [[ "$got" == "$TOOLKIT_SHA" ]] || { echo "ERROR: toolkit $got != $TOOLKIT_SHA" >&2; exit 2; }
    got=$(git -C "$ROOT/upstream" rev-parse HEAD)
    [[ "$got" == "$UPSTREAM_SHA" ]] || { echo "ERROR: upstream $got != $UPSTREAM_SHA" >&2; exit 2; }
    [[ -z "$(git -C "$ROOT/upstream" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: upstream has tracked modifications" >&2; exit 2; }
    got=$(git -C "$ROOT/a" rev-parse HEAD)
    [[ "$got" == "$ARM_A_SHA" ]] || { echo "ERROR: arm a $got != $ARM_A_SHA" >&2; exit 2; }
    got=$(git -C "$ROOT/b" rev-parse HEAD)
    [[ "$got" == "$ARM_B_SHA" ]] || { echo "ERROR: arm b $got != $ARM_B_SHA" >&2; exit 2; }
    got=$(git -C "$ROOT/c" rev-parse HEAD)
    [[ "$got" == "$ARM_C_SHA" ]] || { echo "ERROR: arm c $got != $ARM_C_SHA" >&2; exit 2; }
    got=$(git -C "$ROOT/d" rev-parse HEAD)
    [[ "$got" == "$ARM_D_SHA" ]] || { echo "ERROR: arm d $got != $ARM_D_SHA" >&2; exit 2; }
    got=$(git -C "$ROOT/d" rev-parse HEAD^)
    [[ "$got" == "$ARM_D_BASE_SHA" ]] || { echo "ERROR: arm d parent $got != $ARM_D_BASE_SHA" >&2; exit 2; }
    grep -q "rev = \"$THREADTEAM_SHA\"" "$ROOT/d/faer/Cargo.toml" || { echo "ERROR: arm d does not pin threadteam $THREADTEAM_SHA" >&2; exit 2; }
    for arm in a b c d; do
        [[ -z "$(git -C "$ROOT/$arm" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: arm $arm has tracked modifications" >&2; exit 2; }
    done
}

case "$CELL" in
    mid-384-c64)
        SUITE=colmat-kernels
        CELL_SELECTORS=(
            "gemm-mid/gemm/384x384x384/c64/c/16"
            "gemm-mid/gemm/384x384x384/c64/f/16"
        ) ;;
    mid-768-f64)
        SUITE=colmat-kernels
        CELL_SELECTORS=(
            "gemm-mid/gemm/768x768x768/f64/c/16"
            "gemm-mid/gemm/768x768x768/f64/f/16"
        ) ;;
    tall-4096x240x16)
        # Declared gemm shape is MxKxN (4096x16x240 = m=4096, n=240, k=16).
        # Kept for reproducing job 11269; the cell was cancelled and replaced.
        SUITE=colmat-kernels
        CELL_SELECTORS=(
            "gemm-tall/gemm/4096x16x240/f64/c/16"
            "gemm-tall/gemm/4096x16x240/f64/f/16"
            "gemm-tall/gemm/4096x16x240/c64/c/16"
            "gemm-tall/gemm/4096x16x240/c64/f/16"
        ) ;;
    cube-1024-f64)
        # 1024^3 f64 lives in the large suite's gemm-large regime.
        SUITE=colmat-kernels-large
        CELL_SELECTORS=(
            "gemm-large/gemm/1024x1024x1024/f64/c/16"
            "gemm-large/gemm/1024x1024x1024/f64/f/16"
        ) ;;
    *) echo "ERROR: unknown cell '$CELL'" >&2; exit 2 ;;
esac

export P465_HARNESS="$HARNESS"
if [[ "$REHEARSE" == "1" ]]; then
    # The evo worker has 8 allocated CPUs and MKL clamps a 16T row to its 12 online
    # CPUs, so the evo rehearsal measures the same shapes/dtypes/orders at 8T.
    for i in "${!CELL_SELECTORS[@]}"; do
        CELL_SELECTORS[$i]=${CELL_SELECTORS[$i]/\/16/\/8}
    done
    export FBENCH_ALLOW_BOOST=${FBENCH_ALLOW_BOOST:-1}
    export PINNED_MAX_BUSY=${PINNED_MAX_BUSY:-1.0}
    export PINNED_IDLE_SECONDS=${PINNED_IDLE_SECONDS:-1}
    export PINNED_RETRIES=1
    export CARGO_BUILD_JOBS=${P465_BUILD_JOBS:-4}
    echo "p465.1 rehearsal init: job=${SLURM_JOB_ID:-unset} mode=$mode cell=$CELL rounds=$ROUNDS host=$(hostname) nproc=$(nproc) harness=$(git -C "$HARNESS" rev-parse HEAD) toolkit=$(git -C "$TOOLKIT" rev-parse HEAD)"
else
    source "$HARNESS/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_host_cpu /
    evo2_check_power_state / before
    allocated_cpus=$(evo2_read_allocated_cpus /)
    observer_cpus=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
    echo "p465.1 job init: job=${SLURM_JOB_ID:-unset} mode=$mode cell=$CELL rounds=$ROUNDS host=$(hostname) nproc=$(nproc) allocated_cpus=$allocated_cpus observer_cpus=$observer_cpus harness=$(git -C "$HARNESS" rev-parse HEAD) toolkit=$(git -C "$TOOLKIT" rev-parse HEAD)"
fi

check_revs
mkdir -p "$ROOT/results/$CELL" "$ROOT/logs"

RUNS_TSV="$ROOT/results/$CELL/runs-${SLURM_JOB_ID:-manual}.tsv"
printf 'cell\tarm\tround\tlabel\tjob_id\trc\tstarted_at\n' > "$RUNS_TSV"

arm_checkout() {
    case "$1" in
        a) echo "$ROOT/a" ;;
        b) echo "$ROOT/b" ;;
        c) echo "$ROOT/c" ;;
        d) echo "$ROOT/d" ;;
        *) echo "ERROR: unknown arm $1" >&2; exit 2 ;;
    esac
}

run_arm_round() {
    local arm=$1 round=$2
    local checkout label rc=0
    checkout=$(arm_checkout "$arm")
    label="p465.1-${arm}-r${round}-${CELL}-j${SLURM_JOB_ID:-manual}"
    local -a args=(
        "$PROFILE" "$SUITE"
        --vendor "$VENDOR"
        --checkout "$checkout"
        --upstream "$ROOT/upstream"
    )
    local sel
    for sel in "${CELL_SELECTORS[@]}"; do
        args+=(--cells "$sel")
    done
    args+=(
        --reps 5 --aa 3 --prime-ms 250
        --label "$label"
        --job-id "${SLURM_JOB_ID:-manual}"
        --no-publish --allow-local-commits
    )
    if [[ "$REHEARSE" == "1" ]]; then
        (cd "$HARNESS" && python3 "$ROOT/rehearse_record.py" "${args[@]}") || rc=$?
    else
        evo2_check_power_state / before
        evo2_idle_gate "$HARNESS" "$allocated_cpus" python3
        (cd "$HARNESS" && python3 "$ROOT/record_run_p465.py" "${args[@]}") || rc=$?
        evo2_check_power_state / after
    fi
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$CELL" "$arm" "$round" "$label" "${SLURM_JOB_ID:-manual}" "$rc" "$(date -Iseconds)" \
        >> "$RUNS_TSV"
    echo "p465.1 record_run: cell=$CELL arm=$arm round=$round label=$label rc=$rc"

    local -a found=()
    shopt -s nullglob
    for d in "$HARNESS/data/results/$PROFILE/$SUITE"/*"$label"*; do
        [[ -d "$d" ]] || continue
        found+=("$d")
    done
    shopt -u nullglob
    if [[ ${#found[@]} -ne 1 ]]; then
        echo "ERROR: expected one run directory for label $label, found ${#found[@]}" >&2
        exit 2
    fi
    local dest="$ROOT/results/$CELL/$arm"
    mkdir -p "$dest"
    cp -a "${found[0]}" "$dest/"
    if [[ "$rc" -ne 0 ]]; then
        exit "$rc"
    fi
}

for ((round = 1; round <= ROUNDS; round++)); do
    if (( round % 2 == 1 )); then
        order=(a b c d)
    else
        order=(d c b a)
    fi
    for arm in "${order[@]}"; do
        run_arm_round "$arm" "$round"
    done
done

if [[ "$REHEARSE" != "1" ]]; then
    evo2_idle_gate "$HARNESS" "$allocated_cpus" python3
    evo2_check_power_state / after
fi
echo "p465.1 job done: job=${SLURM_JOB_ID:-unset} cell=$CELL rounds=$ROUNDS"

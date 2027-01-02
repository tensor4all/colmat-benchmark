#!/usr/bin/env bash
#SBATCH --partition=perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --mem=29000M
#SBATCH -t 00:10:00
# One p465.1 branches bisection cell per exclusive evo2 perf Slurm job.
# The job measures the active colmat arms from arms.tsv (b 0.36.0, c 0.37.0
# pin, r1/r2/r3 the core bisect/531-* branches from v0.37.0 tag c9ed2620)
# back-to-back in one allocation, alternating forward / reverse / forward:
# three arm-rounds, each with --aa 3 process sets, so nine process sets per
# arm per cell. The superseded non-compiling local-pin candidates r2-local and
# r3-local stay recorded in arms.tsv with active=no and are not checked out.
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
    local got arm base commit active dep_change compile_status
    got=$(git -C "$HARNESS" rev-parse HEAD)
    [[ "$got" == "$HARNESS_SHA" ]] || { echo "ERROR: harness $got != $HARNESS_SHA" >&2; exit 2; }
    got=$(git -C "$TOOLKIT" rev-parse HEAD)
    [[ "$got" == "$TOOLKIT_SHA" ]] || { echo "ERROR: toolkit $got != $TOOLKIT_SHA" >&2; exit 2; }
    got=$(git -C "$ROOT/upstream" rev-parse HEAD)
    [[ "$got" == "$UPSTREAM_SHA" ]] || { echo "ERROR: upstream $got != $UPSTREAM_SHA" >&2; exit 2; }
    [[ -z "$(git -C "$ROOT/upstream" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: upstream has tracked modifications" >&2; exit 2; }
    [[ -f "$ROOT/arms.tsv" ]] || { echo "ERROR: arms.tsv not found in $ROOT" >&2; exit 2; }
    while IFS=$'\t' read -r arm base commit active dep_change compile_status; do
        [[ "$arm" == "arm" ]] && continue
        [[ -n "$arm" ]] || continue
        [[ "$active" == "yes" ]] || continue
        [[ -d "$ROOT/$arm" ]] || { echo "ERROR: arm $arm checkout missing: $ROOT/$arm" >&2; exit 2; }
        got=$(git -C "$ROOT/$arm" rev-parse HEAD)
        [[ "$got" == "$commit" ]] || { echo "ERROR: arm $arm $got != $commit" >&2; exit 2; }
        [[ -z "$(git -C "$ROOT/$arm" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: arm $arm has tracked modifications" >&2; exit 2; }
        if [[ "$commit" != "$base" ]]; then
            got=$(git -C "$ROOT/$arm" rev-parse HEAD^)
            [[ "$got" == "$base" ]] || { echo "ERROR: arm $arm parent $got != $base" >&2; exit 2; }
        fi
        case "$arm" in
            r1)
                grep -q 'threadteam = { version = "=0.6.1"' "$ROOT/$arm/faer/Cargo.toml" || { echo "ERROR: arm r1 does not pin threadteam =0.6.1 in faer/Cargo.toml" >&2; exit 2; }
                grep -q 'threadteam = "=0.6.1"' "$ROOT/$arm/faer-ffi/Cargo.toml" || { echo "ERROR: arm r1 does not pin threadteam =0.6.1 in faer-ffi/Cargo.toml" >&2; exit 2; }
                ;;
            r2)
                grep -q 'gemm = { package = "t4a-gemm", version = "=0.20.1"' "$ROOT/$arm/faer/Cargo.toml" || { echo "ERROR: arm r2 does not pin t4a-gemm =0.20.1" >&2; exit 2; }
                grep -q 'gemm-common = { package = "t4a-gemm-common", version = "=0.20.4"' "$ROOT/$arm/faer/Cargo.toml" || { echo "ERROR: arm r2 does not pin t4a-gemm-common =0.20.4" >&2; exit 2; }
                ;;
            r3)
                grep -q 't4a-private-gemm-x86 = { version = "=0.1.30"' "$ROOT/$arm/faer/Cargo.toml" || { echo "ERROR: arm r3 does not pin t4a-private-gemm-x86 =0.1.30" >&2; exit 2; }
                ;;
        esac
    done < "$ROOT/arms.tsv"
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
    local arm=$1
    [[ -d "$ROOT/$arm" ]] || { echo "ERROR: unknown arm $arm" >&2; exit 2; }
    echo "$ROOT/$arm"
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

ACTIVE_ARMS=()
while IFS=$'\t' read -r arm base commit active dep_change compile_status; do
    [[ "$arm" == "arm" ]] && continue
    [[ -n "$arm" ]] || continue
    if [[ "$active" == "yes" ]]; then ACTIVE_ARMS+=("$arm"); fi
done < "$ROOT/arms.tsv"
[[ ${#ACTIVE_ARMS[@]} -gt 0 ]] || { echo "ERROR: no active arms in arms.tsv" >&2; exit 2; }

for ((round = 1; round <= ROUNDS; round++)); do
    order=()
    if (( round % 2 == 1 )); then
        order=("${ACTIVE_ARMS[@]}")
    else
        for ((i = ${#ACTIVE_ARMS[@]} - 1; i >= 0; i--)); do
            order+=("${ACTIVE_ARMS[$i]}")
        done
    fi
    echo "p465.1 round $round order: ${order[*]}"
    for arm in "${order[@]}"; do
        run_arm_round "$arm" "$round"
    done
done

if [[ "$REHEARSE" != "1" ]]; then
    evo2_idle_gate "$HARNESS" "$allocated_cpus" python3
    evo2_check_power_state / after
fi
echo "p465.1 job done: job=${SLURM_JOB_ID:-unset} cell=$CELL rounds=$ROUNDS"

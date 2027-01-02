#!/usr/bin/env bash
#SBATCH --partition=perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --mem=29000M
#SBATCH -t 00:45:00
# One p465.3 2-level GEMM grid job on evo2: the 16T group (384^3 c64,
# 768^3 f64, 1024^3 f64, both orders) and the 12T group are submitted as
# separate exclusive perf jobs (grid16 / grid12; grid runs all six).
# Two arms (1454351 flat vs 165e24d two levels), three rounds alternating
# 1454351 165e24d / 165e24d 1454351 / 1454351 165e24d, each round --aa 3,
# so nine process sets per arm per cell (three engines: colmat, faer,
# lapack-mkl). The 12T cells declare the explicit CPU set 0-11 (8 + 4 cores
# of the two L3 domains); the 16T cells use 0-15.
#
# Usage: sbatch run.sbatch cell grid16|grid12|grid [rounds]
#        P465_REHEARSE=1 taskset -c 0-11 bash run.sbatch rehearse <cell-id> [rounds]
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-${P465_WORK_ROOT:-$HOME/work/p465.3-colmat531-2level}}"

ROOT=${P465_WORK_ROOT:-$PWD}
HARNESS="$ROOT/harness"
TOOLKIT="$ROOT/toolkit"
PROFILE=evo2-zen5-16c-smt-off
VENDOR=mkl
HARNESS_SHA=${P465_HARNESS_SHA:-4b94f90e54561015f46a6ee4e0dac2b56833967b}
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
    local got arm tt colmat_branch base commit pinned_tt colmat_version active condition dep_change compile_status
    got=$(git -C "$HARNESS" rev-parse HEAD)
    [[ "$got" == "$HARNESS_SHA" ]] || { echo "ERROR: harness $got != $HARNESS_SHA" >&2; exit 2; }
    got=$(git -C "$TOOLKIT" rev-parse HEAD)
    [[ "$got" == "$TOOLKIT_SHA" ]] || { echo "ERROR: toolkit $got != $TOOLKIT_SHA" >&2; exit 2; }
    got=$(git -C "$ROOT/upstream" rev-parse HEAD)
    [[ "$got" == "$UPSTREAM_SHA" ]] || { echo "ERROR: upstream $got != $UPSTREAM_SHA" >&2; exit 2; }
    [[ -z "$(git -C "$ROOT/upstream" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: upstream has tracked modifications" >&2; exit 2; }
    [[ -z "$(git -C "$HARNESS" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: harness has tracked modifications" >&2; exit 2; }
    [[ -z "$(git -C "$TOOLKIT" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: toolkit has tracked modifications" >&2; exit 2; }
    [[ -f "$ROOT/arms.tsv" ]] || { echo "ERROR: arms.tsv not found in $ROOT" >&2; exit 2; }
    while IFS=$'\t' read -r arm tt colmat_branch base commit pinned_tt colmat_version active condition dep_change compile_status; do
        [[ "$arm" == "arm" ]] && continue
        [[ -n "$arm" ]] || continue
        [[ "$active" == "yes" ]] || continue
        [[ -d "$ROOT/$arm" ]] || { echo "ERROR: arm $arm checkout missing: $ROOT/$arm" >&2; exit 2; }
        got=$(git -C "$ROOT/$arm" rev-parse HEAD)
        [[ "$got" == "$commit" ]] || { echo "ERROR: arm $arm $got != $commit" >&2; exit 2; }
        got=$(git -C "$ROOT/$arm" rev-parse HEAD^)
        [[ "$got" == "$base" ]] || { echo "ERROR: arm $arm parent $got != $base" >&2; exit 2; }
        [[ -z "$(git -C "$ROOT/$arm" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: arm $arm has tracked modifications" >&2; exit 2; }
        grep -q "version = \"$colmat_version\"" "$ROOT/$arm/faer/Cargo.toml" || { echo "ERROR: arm $arm colmat version != $colmat_version" >&2; exit 2; }
        grep -q "rev = \"$tt\"" "$ROOT/$arm/faer/Cargo.toml" || { echo "ERROR: arm $arm does not pin threadteam rev $tt in faer/Cargo.toml" >&2; exit 2; }
        grep -q "git+https://github.com/tensor4all/threadteam-rs?rev=$pinned_tt#$pinned_tt" "$ROOT/$arm/Cargo.lock" || { echo "ERROR: arm $arm Cargo.lock does not resolve threadteam $pinned_tt" >&2; exit 2; }
    done < "$ROOT/arms.tsv"
}

set_cell() {
    local cell=$1
    case "$cell" in
        mid-384-c64-12)
            SUITE=colmat-kernels
            CELL_SELECTORS=("gemm-mid/gemm/384x384x384/c64/c/12" "gemm-mid/gemm/384x384x384/c64/f/12") ;;
        mid-384-c64-16)
            SUITE=colmat-kernels
            CELL_SELECTORS=("gemm-mid/gemm/384x384x384/c64/c/16" "gemm-mid/gemm/384x384x384/c64/f/16") ;;
        mid-768-f64-12)
            SUITE=colmat-kernels
            CELL_SELECTORS=("gemm-mid/gemm/768x768x768/f64/c/12" "gemm-mid/gemm/768x768x768/f64/f/12") ;;
        mid-768-f64-16)
            SUITE=colmat-kernels
            CELL_SELECTORS=("gemm-mid/gemm/768x768x768/f64/c/16" "gemm-mid/gemm/768x768x768/f64/f/16") ;;
        cube-1024-f64-12)
            SUITE=colmat-kernels-large
            CELL_SELECTORS=("gemm-large/gemm/1024x1024x1024/f64/c/12" "gemm-large/gemm/1024x1024x1024/f64/f/12") ;;
        cube-1024-f64-16)
            SUITE=colmat-kernels-large
            CELL_SELECTORS=("gemm-large/gemm/1024x1024x1024/f64/c/16" "gemm-large/gemm/1024x1024x1024/f64/f/16") ;;
        *) echo "ERROR: unknown cell '$cell'" >&2; exit 2 ;;
    esac
}

if [[ "$CELL" == "grid" ]]; then
    CELLS=(mid-384-c64-12 mid-384-c64-16 mid-768-f64-12 mid-768-f64-16 cube-1024-f64-12 cube-1024-f64-16)
elif [[ "$CELL" == "grid16" ]]; then
    CELLS=(mid-384-c64-16 mid-768-f64-16 cube-1024-f64-16)
elif [[ "$CELL" == "grid12" ]]; then
    CELLS=(mid-384-c64-12 mid-768-f64-12 cube-1024-f64-12)
else
    CELLS=("$CELL")
fi

export P465_HARNESS="$HARNESS"
if [[ "$REHEARSE" == "1" ]]; then
    export FBENCH_ALLOW_BOOST=${FBENCH_ALLOW_BOOST:-1}
    export PINNED_MAX_BUSY=${PINNED_MAX_BUSY:-1.0}
    export PINNED_IDLE_SECONDS=${PINNED_IDLE_SECONDS:-1}
    export PINNED_RETRIES=1
    export CARGO_BUILD_JOBS=${P465_BUILD_JOBS:-4}
    echo "p465.3-2level rehearsal init: job=${SLURM_JOB_ID:-unset} mode=$mode cell=$CELL rounds=$ROUNDS host=$(hostname) nproc=$(nproc) harness=$(git -C "$HARNESS" rev-parse HEAD) toolkit=$(git -C "$TOOLKIT" rev-parse HEAD)"
else
    source "$HARNESS/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_host_cpu /
    evo2_check_power_state / before
    allocated_cpus=$(evo2_read_allocated_cpus /)
    observer_cpus=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
    echo "p465.3-2level job init: job=${SLURM_JOB_ID:-unset} mode=$mode cell=$CELL rounds=$ROUNDS host=$(hostname) nproc=$(nproc) allocated_cpus=$allocated_cpus observer_cpus=$observer_cpus harness=$(git -C "$HARNESS" rev-parse HEAD) toolkit=$(git -C "$TOOLKIT" rev-parse HEAD)"
fi

check_revs
mkdir -p "$ROOT/logs"

ACTIVE_ARMS=()
while IFS=$'\t' read -r arm tt colmat_branch base commit pinned_tt colmat_version active condition dep_change compile_status; do
    [[ "$arm" == "arm" ]] && continue
    [[ -n "$arm" ]] || continue
    if [[ "$active" == "yes" ]]; then ACTIVE_ARMS+=("$arm"); fi
done < "$ROOT/arms.tsv"
[[ ${#ACTIVE_ARMS[@]} -gt 0 ]] || { echo "ERROR: no active arms in arms.tsv" >&2; exit 2; }

arm_checkout() {
    local arm=$1
    [[ -d "$ROOT/$arm" ]] || { echo "ERROR: unknown arm $arm" >&2; exit 2; }
    echo "$ROOT/$arm"
}

run_arm_round() {
    local arm=$1 round=$2
    local checkout label rc=0
    checkout=$(arm_checkout "$arm")
    label="p465.3-2level-${arm}-r${round}-${CELL}-j${SLURM_JOB_ID:-manual}"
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
    echo "p465.3-2level record_run: cell=$CELL arm=$arm round=$round label=$label rc=$rc"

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

for CELL in "${CELLS[@]}"; do
    set_cell "$CELL"
    # Rehearsal on the evo worker runs the selected cell at its declared thread
    # count under `taskset -c 0-11` (12 CPUs of the host); the 12T cell is the
    # rehearsal target.
    mkdir -p "$ROOT/results/$CELL"
    RUNS_TSV="$ROOT/results/$CELL/runs-${SLURM_JOB_ID:-manual}.tsv"
    printf 'cell\tarm\tround\tlabel\tjob_id\trc\tstarted_at\n' > "$RUNS_TSV"
    for ((round = 1; round <= ROUNDS; round++)); do
        order=()
        if (( round % 2 == 1 )); then
            order=("${ACTIVE_ARMS[@]}")
        else
            for ((i = ${#ACTIVE_ARMS[@]} - 1; i >= 0; i--)); do
                order+=("${ACTIVE_ARMS[$i]}")
            done
        fi
        echo "p465.3-2level cell=$CELL round $round order: ${order[*]}"
        for arm in "${order[@]}"; do
            run_arm_round "$arm" "$round"
        done
    done
done

if [[ "$REHEARSE" != "1" ]]; then
    evo2_idle_gate "$HARNESS" "$allocated_cpus" python3
    evo2_check_power_state / after
fi
echo "p465.3-2level job done: job=${SLURM_JOB_ID:-unset} cell=$CELL rounds=$ROUNDS"

#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:30:00
# evo2 Slurm wrapper for one probe grid per job (e.g. B2 stride sensitivity, #270).
# Sources scripts/evo2/common.sh so host CPU, power state (boost=0, scaling_max_freq=3000000,
# scaling_governor=performance), Slurm allocation, and idle gate follow the same fail-closed
# contract as run.sbatch / perf.sbatch.
#
# Usage (from an evo worker, inside a checkout under ~/work/<campaign>/ on evo2):
#   ssh evo2 "cd \$HOME/work/colmat-bench-270/harness && sbatch --parsable \
#     --chdir=\$HOME/work/colmat-bench-270/harness \
#     scripts/evo2/probe.sbatch scripts/probe_b2_stride.py \
#     benchmarks/probes/b2-stride/B2-trsm-upanel-234.yaml \
#     \$HOME/work/colmat-bench-270/results/upanel-234"
set -euo pipefail

evo2_locate_common() {
    local dir
    for dir in \
        "${EVO2_SCRIPTS_DIR:-}" \
        "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" \
        "$PWD/scripts/evo2" \
        "${SLURM_SUBMIT_DIR:+$SLURM_SUBMIT_DIR/scripts/evo2}"; do
        if [[ -n "$dir" && -r "$dir/common.sh" ]]; then
            printf '%s\n' "$dir/common.sh"
            return 0
        fi
    done
    echo "ERROR: cannot locate scripts/evo2/common.sh (submit with --chdir=<checkout> or set EVO2_SCRIPTS_DIR)" >&2
    exit 2
}

EVO2_COMMON_SH=$(evo2_locate_common)
# shellcheck source=scripts/evo2/common.sh
source "$EVO2_COMMON_SH"

evo2_run_probe_job() {
    if [[ $# -lt 3 ]]; then
        evo2_die "usage: probe.sbatch <probe_script> <grid_yaml> <out_dir> [-- <extra probe args>]"
    fi
    local probe_script=$1
    local grid_yaml=$2
    local out_dir=$3
    shift 3
    local -a extra_args=()
    if [[ $# -gt 0 ]]; then
        if [[ "$1" == "--" ]]; then
            shift
        fi
        extra_args=("$@")
    fi

    local arg
    for arg in "${extra_args[@]}"; do
        case "$arg" in
            --o|--o=*|--ou|--ou=*|--out|--out=*) evo2_die "pass out_dir positionally, not via --out" ;;
        esac
    done

    local checkout=${EVO2_CHECKOUT:-$PWD}
    [[ -d "$checkout" ]] || evo2_die "checkout directory does not exist: $checkout"
    checkout=$(realpath -- "$checkout")
    local home_real workers_real
    [[ "$out_dir" == /* ]] || out_dir="$checkout/$out_dir"
    out_dir=$(realpath -m -- "$out_dir")
    home_real=$(realpath -m -- "${HOME:-/nonexistent}")
    workers_real=$(realpath -m -- "$home_real/projects/workers")
    if [[ "$out_dir" == "$workers_real" || "$out_dir" == "$workers_real"/* ]]; then
        evo2_die "refusing out_dir inside a worker slot: $out_dir (workers root $workers_real)"
    fi
    if [[ "$out_dir" == */target/probes || "$out_dir" == */target/probes/* ]]; then
        evo2_die "refusing out_dir inside target/probes: $out_dir; pass a campaign result directory outside the checkout"
    fi

    local host_root=${EVO2_HOST_ROOT:-/}
    local python_bin=${EVO2_PYTHON:-python3}
    local mode="bench"
    if [[ "${SLURM_JOB_PARTITION:-}" == "perf" ]]; then
        mode="perf"
    fi

    echo "evo2 probe init: common_sh=$EVO2_COMMON_SH host_root=$host_root python=$python_bin script=$probe_script grid=$grid_yaml out=$out_dir"

    # 1. Fail-closed preflight checks (exact same guards as run.sbatch / perf.sbatch).
    evo2_check_slurm_and_partition "$mode" ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu "$host_root"
    evo2_check_power_state "$host_root" "pre"

    local profile
    profile=$(evo2_detect_profile "$host_root")
    local allocated_cpus
    allocated_cpus=$(evo2_read_allocated_cpus "$host_root")

    cd "$checkout" || evo2_die "cannot cd to checkout $checkout"
    [[ -r "$probe_script" ]] || evo2_die "probe script not found: $probe_script"
    [[ -r "$grid_yaml" ]] || evo2_die "probe grid YAML not found: $grid_yaml"

    export PINNED_PLACEMENT=allocated
    export PINNED_RETRIES=${PINNED_RETRIES:-3}
    export PINNED_WAIT=${PINNED_WAIT:-30}
    export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-${EVO2_EVIDENCE_ROOT:-$checkout/failed-evidence}/$SLURM_JOB_ID}"
    mkdir -p "$PINNED_EVIDENCE_DIR" "$out_dir"

    # 2. Idle gate against allocated CPUs before building or timing.
    evo2_idle_gate "$checkout" "$allocated_cpus" "$python_bin"

    # 3. Build parallelism derived from allocation and clean build env (no -C target-cpu=native).
    local nproc_val
    nproc_val=$(evo2_trim "$(nproc)")
    [[ "$nproc_val" =~ ^[1-9][0-9]*$ ]] || evo2_die "invalid nproc output '$nproc_val'"
    export CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-$nproc_val}"
    unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES

    # 4. Re-verify power state immediately before running the probe.
    evo2_check_power_state "$host_root" "pre-run"

    echo "job=$SLURM_JOB_ID partition=${SLURM_JOB_PARTITION:-unset} profile=$profile allocated_cpus=$allocated_cpus placement=$PINNED_PLACEMENT checkout=$checkout out=$out_dir"

    local t0 rc=0
    t0=$(date +%s)
    "$python_bin" "$probe_script" \
        --grid "$grid_yaml" \
        --profile "$profile" \
        --out "$out_dir" \
        --slurm-job-id "$SLURM_JOB_ID" \
        "${extra_args[@]}" || rc=$?
    echo "probe: rc=$rc wall=$(( $(date +%s) - t0 ))s"

    # 5. Post-measurement power-state verification.
    if ! (evo2_check_power_state "$host_root" "post"); then
        echo "ERROR: post-measurement power drift detected after probe (job=$SLURM_JOB_ID); discard $out_dir" >&2
        exit 2
    fi

    exit "$rc"
}

evo2_run_probe_job "$@"

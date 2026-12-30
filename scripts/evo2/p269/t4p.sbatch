#!/usr/bin/env bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 02:00:00
#SBATCH -J p269-t4p
# evo2 p269 job script: Probe class T4p (team placement policy Close vs Spread vs Auto:
# benchmarks/probes/T4p-placement-policy.yaml).
#
# Placement on evo2-zen5-16c-smt-off (16 logical CPUs, SMT off, 2 L3 domains of 8 CPUs):
#   - probe_t4p.py requires placement=declared (resolved from benchmarks/profiles.yaml via
#     evo2_resolve_placement) so each policy runs on its own L3-topology CPU mask:
#       2T:  close=0-1  (1 L3), spread=0,8       (2 L3), auto=0-1  (1 L3)
#       4T:  close=0-3  (1 L3), spread=0-1,8-9   (2 L3), auto=0-3  (1 L3)
#       8T:  close=0-7  (1 L3), spread=0-3,8-11  (2 L3), auto=0-7  (1 L3)
#       16T: close=0-15 (2 L3), spread=0-15      (2 L3), auto=0-15 (2 L3; close==spread)
#     BLOCKED on the documented profile: `evo2-zen5-16c-smt-off` declares placement: allocated
#     (benchmarks/profiles.yaml), so a live run stops at the fail-closed check below, before the idle
#     gate and the build, and probe_t4p.py refuses the same way. A live T4p run needs an evo2 profile
#     whose rows can be pinned to one declared mask per policy (docs/p269-evo2-preflight.md).
#
# Cell counts (benchmarks/probes/T4p-placement-policy.yaml):
#   - 4 shapes (128^3, 512^3, 1024^3, 2048^3) x 1 order (f) x 4 widths (2, 4, 8, 16) = 16 cells
#   - 3 placement policies (close, spread, auto) -> 48 (cell, candidate) pairs
#   - 5 sets x 48 = 240 timed runs across 60 pinned.sh invocations (4 widths x 3 policies x 5 sets)
# Walltime estimate: ~15-45 min incl. in-job build, 60 pinned.sh idle windows, and reference_gemm_f64
# at 2048^3 per invocation; header requests 02:00:00 on partition `bench`.
#
# Usage:
#   bash scripts/evo2/p269/t4p.sbatch --dry-run [--out <dir>] [-- <extra probe_t4p.py args>]
#   sbatch --chdir=<checkout> scripts/evo2/p269/t4p.sbatch [--out <dir>] [-- <extra probe_t4p.py args>]
set -euo pipefail

P269_FAMILY="t4p"
P269_GRID="benchmarks/probes/T4p-placement-policy.yaml"
P269_PRODUCER="scripts/probe_t4p.py"
P269_DEFAULT_PROFILE="evo2-zen5-16c-smt-off"
P269_DEFAULT_PARTITION="bench"
P269_DEFAULT_WALLTIME="02:00:00"

p269_usage() {
    cat <<'EOF'
Usage:
  t4p.sbatch [--dry-run] [--out <dir>] [-- <extra probe_t4p.py args>]

Runs T4p-placement-policy (benchmarks/probes/T4p-placement-policy.yaml) on evo2-zen5-16c-smt-off
(widths 2, 4, 8, 16 x working sets 128..2048 x {close, spread, auto}). The producer needs
placement=declared; the documented profile declares allocated, so a live run refuses to start.
EOF
}

p269_die() {
    echo "ERROR: $*" >&2
    exit 2
}

p269_repo_root() {
    if [[ -n "${EVO2_CHECKOUT:-}" ]]; then
        printf '%s\n' "$EVO2_CHECKOUT"
    elif [[ -f "$PWD/scripts/evo2/common.sh" ]]; then
        printf '%s\n' "$PWD"
    elif [[ -n "${SLURM_SUBMIT_DIR:-}" && -f "${SLURM_SUBMIT_DIR}/scripts/evo2/common.sh" ]]; then
        printf '%s\n' "$SLURM_SUBMIT_DIR"
    else
        cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd
    fi
}

evo2_locate_common() {
    local dir
    for dir in \
        "${EVO2_SCRIPTS_DIR:-}" \
        "${EVO2_CHECKOUT:+$EVO2_CHECKOUT/scripts/evo2}" \
        "$PWD/scripts/evo2" \
        "${SLURM_SUBMIT_DIR:+$SLURM_SUBMIT_DIR/scripts/evo2}" \
        "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; do
        if [[ -n "$dir" && -r "$dir/common.sh" ]]; then
            printf '%s\n' "$dir/common.sh"
            return 0
        fi
    done
    p269_die "cannot locate scripts/evo2/common.sh (submit with --chdir=<checkout> or set EVO2_SCRIPTS_DIR)"
}

p269_realpath() {
    "${EVO2_PYTHON:-python3}" -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$1"
}

p269_validate_out_dir() {
    local checkout_real=$1
    local raw_out=$2
    local resolved home_real workers_real

    [[ "$raw_out" == /* ]] || raw_out="$checkout_real/$raw_out"
    resolved=$(p269_realpath "$raw_out")
    if [[ "$resolved" == "$checkout_real" || "$resolved" == "$checkout_real"/* ]]; then
        p269_die "refusing out_dir inside harness checkout: $resolved (checkout $checkout_real)"
    fi
    home_real=$(p269_realpath "${HOME:-/nonexistent}")
    workers_real=$(p269_realpath "$home_real/projects/workers")
    if [[ "$resolved" == "$workers_real" || "$resolved" == "$workers_real"/* ]]; then
        p269_die "refusing out_dir inside a worker slot: $resolved (workers root $workers_real)"
    fi
    if [[ "$resolved" == */target/probes || "$resolved" == */target/probes/* ]]; then
        p269_die "refusing out_dir inside target/probes: $resolved"
    fi
    printf '%s\n' "$resolved"
}

p269_build_argv() {
    local python_bin=$1 profile=$2 out_dir=$3 job_id=$4 fork_co=$5 upstream_co=$6
    shift 6
    PROBE_ARGV=(
        "$python_bin"
        "$P269_PRODUCER"
        --grid "$P269_GRID"
        --profile "$profile"
        --out "$out_dir"
        --slurm-job-id "$job_id"
        --colmat-checkout "$fork_co"
        --upstream-checkout "$upstream_co"
    )
    if [[ $# -gt 0 ]]; then
        PROBE_ARGV+=("$@")
    fi
}

main() {
    local dry_run=0
    local out_dir=""
    local -a extra_args=()
    local in_extra=0 tok

    while [[ $# -gt 0 ]]; do
        tok=$1
        shift
        if [[ $in_extra -eq 1 ]]; then
            extra_args+=("$tok")
            continue
        fi
        case "$tok" in
            --) in_extra=1 ;;
            --dry-run) dry_run=1 ;;
            --out)
                [[ $# -gt 0 && -n "${1:-}" ]] || p269_die "--out requires a directory path"
                out_dir=$1
                shift
                ;;
            --out=*)
                out_dir=${tok#--out=}
                [[ -n "$out_dir" ]] || p269_die "--out requires a non-empty directory path"
                ;;
            -h|--help)
                p269_usage
                exit 0
                ;;
            -*)
                p269_die "unknown option '$tok' (see --help)"
                ;;
            *)
                if [[ -z "$out_dir" ]]; then
                    out_dir=$tok
                else
                    p269_die "unexpected positional argument '$tok' (pass producer flags after '--')"
                fi
                ;;
        esac
    done

    local arg
    for arg in ${extra_args[@]+"${extra_args[@]}"}; do
        case "$arg" in
            --o|--o=*|--ou|--ou=*|--out|--out=*)
                p269_die "pass output directory via --out before '--', not after '--'"
                ;;
            --grid|--grid=*|--profile|--profile=*|--slurm-job-id|--slurm-job-id=*)
                p269_die "cannot override $arg after '--': managed by t4p.sbatch"
                ;;
            --colmat-checkout|--colmat-checkout=*|--upstream-checkout|--upstream-checkout=*)
                p269_die "cannot pass $arg after '--': set EVO2_FORK_CHECKOUT / EVO2_UPSTREAM_CHECKOUT instead"
                ;;
            --allow-host-mismatch|--allow-boost)
                p269_die "refusing $arg on evo2 measurement job"
                ;;
        esac
    done

    local checkout
    checkout=$(p269_repo_root)
    [[ -d "$checkout" ]] || p269_die "checkout directory does not exist: $checkout"
    checkout=$(p269_realpath "$checkout")

    local out_base=${P269_OUT_ROOT:-$HOME/work/colmat-p269/results}
    if [[ -z "$out_dir" ]]; then
        out_dir="$out_base/$P269_FAMILY"
    fi
    out_dir=$(p269_validate_out_dir "$checkout" "$out_dir")

    local python_bin=${EVO2_PYTHON:-python3}
    local fork_checkout=${EVO2_FORK_CHECKOUT:-$checkout/extern/colmat}
    local upstream_checkout=${EVO2_UPSTREAM_CHECKOUT:-$checkout/extern/upstream-faer}

    if [[ $dry_run -eq 1 ]]; then
        local profile=${EVO2_PROFILE:-$P269_DEFAULT_PROFILE}
        local job_id=${SLURM_JOB_ID:-<SLURM_JOB_ID>}
        [[ -r "$checkout/$P269_PRODUCER" ]] || p269_die "producer script not found: $checkout/$P269_PRODUCER"
        [[ -r "$checkout/$P269_GRID" ]] || p269_die "grid YAML not found: $checkout/$P269_GRID"

        local placement
        EVO2_COMMON_SH=$(evo2_locate_common)
        # shellcheck source=scripts/evo2/common.sh
        source "$EVO2_COMMON_SH"
        if ! placement=$(evo2_placement_value "$checkout" "$profile" "$python_bin" 2>/dev/null); then
            placement="unresolved"
        fi
        p269_build_argv "$python_bin" "$profile" "$out_dir" "$job_id" \
            "$fork_checkout" "$upstream_checkout" ${extra_args[@]+"${extra_args[@]}"}
        echo "plan: p269-$P269_FAMILY profile=$profile placement=$placement partition=$P269_DEFAULT_PARTITION walltime=$P269_DEFAULT_WALLTIME"
        if [[ "$placement" == "unresolved" ]]; then
            echo "  note: placement unresolved here (campaign_toolkit not importable in this shell); the live job reads it from benchmarks/profiles.yaml"
        elif [[ "$placement" != "declared" ]]; then
            echo "  BLOCKED: probe_t4p.py needs placement=declared; profile '$profile' declares '$placement', so a live run stops at the wrapper's placement check (docs/p269-evo2-preflight.md)"
        fi
        echo "  grid: $P269_GRID (4 shapes x 1 order x 4 widths [2,4,8,16] = 16 cells x 3 policies [close,spread,auto] = 48 cell-candidates x 5 sets = 240 timed runs)"
        echo "  note: 2T/4T/8T have distinct close vs spread masks across evo2's 2 L3 domains (0-7, 8-15); 16T spans all 16 CPUs (close==spread)"
        echo "  checkout: $checkout"
        echo "  out_dir: $out_dir"
        echo "  cmd: cd $checkout && ${PROBE_ARGV[*]}"
        return 0
    fi

    EVO2_COMMON_SH=$(evo2_locate_common)
    # shellcheck source=scripts/evo2/common.sh
    source "$EVO2_COMMON_SH"

    local host_root=${EVO2_HOST_ROOT:-/}
    local mode="bench"
    if [[ "${SLURM_JOB_PARTITION:-}" == "perf" ]]; then
        mode="perf"
    fi

    echo "evo2 p269-t4p init: common_sh=$EVO2_COMMON_SH host_root=$host_root python=$python_bin grid=$P269_GRID out=$out_dir"

    evo2_check_slurm_and_partition "$mode" ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu "$host_root"
    evo2_check_power_state "$host_root" "pre"

    local profile allocated_cpus
    profile=$(evo2_detect_profile "$host_root")
    allocated_cpus=$(evo2_read_allocated_cpus "$host_root")

    cd "$checkout" || evo2_die "cannot cd to checkout $checkout"
    [[ -r "$P269_PRODUCER" ]] || evo2_die "producer script not found: $P269_PRODUCER"
    [[ -r "$P269_GRID" ]] || evo2_die "grid YAML not found: $P269_GRID"
    [[ -d "$fork_checkout" ]] || evo2_die "fork checkout not found: $fork_checkout"
    [[ -d "$upstream_checkout" ]] || evo2_die "upstream checkout not found: $upstream_checkout"

    evo2_resolve_placement "$checkout" "$profile" "$python_bin"

    # Fail closed with the reason, before the idle gate and the build: probe_t4p.py resolves one
    # declared mask per placement policy, which allocated placement (srun names the CPUs) cannot give.
    if [[ "$PINNED_PLACEMENT" != "declared" ]]; then
        evo2_die "p269-t4p needs placement 'declared' but profile '$profile' declares '$PINNED_PLACEMENT': probe_t4p.py cannot time close/spread/auto without one declared mask per policy. A live T4p run needs an evo2 profile with placement: declared (docs/p269-evo2-preflight.md)"
    fi

    if [[ "$EVO2_EFFECTIVE_MODE" == "perf" ]]; then
        export PINNED_RETRIES=${PINNED_RETRIES:-3}
    else
        export PINNED_RETRIES=${PINNED_RETRIES:-8}
    fi
    export PINNED_WAIT=${PINNED_WAIT:-30}
    export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-${EVO2_EVIDENCE_ROOT:-$checkout/failed-evidence}/$SLURM_JOB_ID}"
    mkdir -p "$PINNED_EVIDENCE_DIR" "$out_dir"

    evo2_idle_gate "$checkout" "$allocated_cpus" "$python_bin"

    local nproc_val
    nproc_val=$(evo2_trim "$(nproc)")
    [[ "$nproc_val" =~ ^[1-9][0-9]*$ ]] || evo2_die "invalid nproc output '$nproc_val'"
    export CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-$nproc_val}"
    unset BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM \
        FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS

    evo2_check_power_state "$host_root" "pre-run"

    echo "job=$SLURM_JOB_ID family=$P269_FAMILY partition=${SLURM_JOB_PARTITION:-unset} profile=$profile allocated_cpus=$allocated_cpus placement=$PINNED_PLACEMENT checkout=$checkout out=$out_dir"

    p269_build_argv "$python_bin" "$profile" "$out_dir" "$SLURM_JOB_ID" \
        "$fork_checkout" "$upstream_checkout" ${extra_args[@]+"${extra_args[@]}"}

    local t0 rc=0
    t0=$(date +%s)
    "${PROBE_ARGV[@]}" || rc=$?
    echo "probe: family=$P269_FAMILY rc=$rc wall=$(( $(date +%s) - t0 ))s"

    if ! (evo2_check_power_state "$host_root" "post"); then
        echo "ERROR: post-measurement power drift detected after p269-t4p (job=$SLURM_JOB_ID); discard $out_dir" >&2
        exit 2
    fi

    echo "SUMMARY job=$SLURM_JOB_ID family=$P269_FAMILY status=$rc"
    exit "$rc"
}

main "$@"

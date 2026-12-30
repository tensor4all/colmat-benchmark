#!/usr/bin/env bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 00:30:00
#SBATCH -J p269-t1c
# evo2 p269 job script: Probe class T1c (team sync under synthetic contention:
# benchmarks/probes/T1c-team-contention.yaml).
#
# Placement on evo2-zen5-16c-smt-off (16 logical CPUs, SMT off, 2 L3 domains of 8 CPUs):
#   - Widths [2, 4, 8] all sit inside L3 domain 0 (CPUs 0-1, 0-3, 0-7; observer 8-15).
#   - T1c-team-contention.yaml declares `idle_gate: skip` because probe_t1c injects synthetic
#     busy-spinner threads on the measured CPUs by design. This wrapper still runs a pre-job
#     evo2_idle_gate check BEFORE launching probe_t1c.py so no foreign workload contaminates
#     the controlled contention baseline, while probe_t1c.py skips per-attempt pinned.sh.
#   - For paired threadteam-rs#102/#114 before/after runs, pass --width <w> --pair <before> <after>
#     (planned per width by scripts/evo2/p269/submit.sh); each arm writes to <out>/<sha> using its
#     provenance-checked binary under $P269_T1C_BIN_ROOT/<sha>/probe_t1c.
#
# Cell counts (benchmarks/probes/T1c-team-contention.yaml):
#   - 3 declared width cells (2T, 4T, 8T)
#   - 2 contention modes per width (shared-1x, oversub-2x) -> 6 (cell, candidate) pairs
#   - 5 sets x 6 = 30 timed runs (prime_ms=100, samples=11..201, min_sample_ms=50, interleave=abba)
# Walltime estimate: ~4-8 min incl. in-job build; header requests 00:30:00 on partition `bench`
# (also fits within partition `perf`'s walltime ceiling if submitted with -p perf).
#
# Usage:
#   bash scripts/evo2/p269/t1c.sbatch --dry-run [--width <w>] [--pair <before> <after>] [--out <dir>] [-- <extra probe_t1c.py args>]
#   sbatch --chdir=<checkout> scripts/evo2/p269/t1c.sbatch [--width <w>] [--pair <before> <after>] [--out <dir>] [-- <extra probe_t1c.py args>]
set -euo pipefail

P269_FAMILY="t1c"
P269_GRID="benchmarks/probes/T1c-team-contention.yaml"
P269_PRODUCER="scripts/probe_t1c.py"
P269_DEFAULT_PROFILE="evo2-zen5-16c-smt-off"
P269_DEFAULT_PARTITION="bench"
P269_DEFAULT_WALLTIME="00:30:00"

p269_usage() {
    cat <<'EOF'
Usage:
  t1c.sbatch [--dry-run] [--width <w>] [--pair <before> <after>] [--out <dir>] [-- <extra probe_t1c.py args>]

Runs T1c-team-contention (benchmarks/probes/T1c-team-contention.yaml) on evo2-zen5-16c-smt-off
(widths 2, 4, 8 x {shared-1x, oversub-2x}, idle_gate: skip inside probe_t1c.py). With --pair, runs
both full-SHA arms in one exclusive job for the selected --width.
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
    local out_dir="" width="" before="" after=""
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
            --width) width=${1:?missing width}; shift ;;
            --pair) before=${1:?missing before SHA}; after=${2:?missing after SHA}; shift 2 ;;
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

    if [[ -n "$before" ]]; then
        [[ "$width" =~ ^[1-9][0-9]*$ ]] || p269_die 'paired jobs require one --width'
        [[ "$before" =~ ^[0-9a-f]{40}$ && "$after" =~ ^[0-9a-f]{40}$ && "$before" != "$after" ]] || p269_die 'invalid revision pair'
    fi

    # The producer's argparse accepts any unique prefix of a long option, so an argument after
    # '--' is refused when its option name is a prefix (abbreviation included) of one this
    # wrapper manages: otherwise it would land after the managed one and override what was
    # checked (the width, and in paired mode the provenance-checked binary and colmat rev).
    local -a managed=(out grid profile slurm-job-id colmat-checkout upstream-checkout
                      allow-host-mismatch allow-boost)
    [[ -z "$width" ]] || managed+=(widths)
    [[ -z "$before" ]] || managed+=(binary colmat-rev)
    local arg name m
    for arg in ${extra_args[@]+"${extra_args[@]}"}; do
        [[ "$arg" == --?* ]] || continue
        name=${arg#--}
        name=${name%%=*}
        [[ -n "$name" ]] || continue
        for m in "${managed[@]}"; do
            [[ "$m" == "$name"* ]] || continue
            case "$m" in
                out) p269_die "pass output directory via --out before '--', not after '--' (got $arg)" ;;
                colmat-checkout|upstream-checkout)
                    p269_die "cannot pass $arg after '--': set EVO2_FORK_CHECKOUT / EVO2_UPSTREAM_CHECKOUT instead" ;;
                allow-host-mismatch|allow-boost) p269_die "refusing $arg on evo2 measurement job" ;;
                *) p269_die "cannot override $arg after '--': --$m is managed by t1c.sbatch" ;;
            esac
        done
    done
    if [[ -n "$width" ]]; then
        extra_args+=(--widths "$width")
    fi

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

    run_probe() {
        if [[ -z "$before" ]]; then
            "${PROBE_ARGV[@]}" "$@"
            return
        fi
        local sha arm_out binary colmat_rev digest previous=""
        colmat_rev=${P269_T1C_COLMAT_REV:-$(<"$checkout/pins/colmat.rev")}
        for sha in "$before" "$after"; do
            arm_out=$(p269_validate_out_dir "$checkout" "$out_dir/$sha") || return
            [[ "$arm_out" == "$out_dir/$sha" ]] || p269_die "unexpected paired output path: $arm_out"
            binary="${P269_T1C_BIN_ROOT:-$out_dir}/$sha/probe_t1c"
            if [[ $# == 0 || ${P269_CHECK_ARTIFACTS:-0} == 1 ]]; then
                [[ ${P269_T1C_COLMAT_REV:-} =~ ^[0-9a-f]{40}$ && -x "$binary" ]] || p269_die "missing colmat revision or paired probe binary: $binary"
                digest=$(sha256sum "$binary") || return
                digest=${digest%% *}
                [[ "$digest" != "$previous" ]] || p269_die 'T1c arms have identical binaries'
                previous=$digest
                # The builder attests both revisions and the exact artifact digest.
                grep -Fxq "$sha $colmat_rev $digest" "$binary.provenance" || p269_die "missing or mismatched provenance: $binary.provenance"
            fi
            if [[ $# == 0 ]]; then
                evo2_check_power_state "$host_root" "pre-$sha"
            fi
            "$python_bin" "$P269_PRODUCER" --grid "$P269_GRID" --profile "$profile" \
                --slurm-job-id "$job_id" --out "$arm_out" --binary "$binary" \
                --colmat-rev "$colmat_rev" "${extra_args[@]}" "$@" || return
        done
    }

    if [[ $dry_run -eq 1 ]]; then
        local profile=${EVO2_PROFILE:-$P269_DEFAULT_PROFILE}
        local job_id=${SLURM_JOB_ID:-<SLURM_JOB_ID>}
        [[ -r "$checkout/$P269_PRODUCER" ]] || p269_die "producer script not found: $checkout/$P269_PRODUCER"
        [[ -r "$checkout/$P269_GRID" ]] || p269_die "grid YAML not found: $checkout/$P269_GRID"

        p269_build_argv "$python_bin" "$profile" "$out_dir" "$job_id" \
            "$fork_checkout" "$upstream_checkout" ${extra_args[@]+"${extra_args[@]}"}
        local placement
        EVO2_COMMON_SH=$(evo2_locate_common)
        # shellcheck source=scripts/evo2/common.sh
        source "$EVO2_COMMON_SH"
        if ! placement=$(evo2_placement_value "$checkout" "$profile" "$python_bin" 2>/dev/null); then
            placement="unresolved"
        fi
        echo "plan: p269-$P269_FAMILY profile=$profile placement=$placement partition=$P269_DEFAULT_PARTITION walltime=$P269_DEFAULT_WALLTIME"
        if [[ "$placement" == "unresolved" ]]; then
            echo "  note: placement unresolved here (campaign_toolkit not importable in this shell); the live job reads it from benchmarks/profiles.yaml"
        fi
        echo "  grid: $P269_GRID (3 width cells [2,4,8] x 2 candidates [shared-1x,oversub-2x] = 6 cell-candidates x 5 sets = 30 timed runs)"
        if [[ -n "$before" ]]; then
            echo "  revisions: $before $after"
        fi
        echo "  note: every width (2, 4, 8) fits inside one 8-CPU L3 domain; which CPU mask each row got is read back from its evidence (allocated placement: srun names the CPUs); per-attempt idle_gate=skip by design"
        echo "  checkout: $checkout"
        echo "  out_dir: $out_dir"
        (cd "$checkout" && run_probe --dry-run)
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

    echo "evo2 p269-t1c init: common_sh=$EVO2_COMMON_SH host_root=$host_root python=$python_bin grid=$P269_GRID out=$out_dir"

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

    export PINNED_RETRIES=${PINNED_RETRIES:-3}
    export PINNED_WAIT=${PINNED_WAIT:-30}
    export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-${EVO2_EVIDENCE_ROOT:-$checkout/failed-evidence}/$SLURM_JOB_ID}"
    mkdir -p "$PINNED_EVIDENCE_DIR" "$out_dir"

    # Pre-job quiet-host check before synthetic spinners start (probe_t1c.py skips per-attempt pinned.sh).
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
    local job_id=$SLURM_JOB_ID
    run_probe || rc=$?
    echo "probe: family=$P269_FAMILY rc=$rc wall=$(( $(date +%s) - t0 ))s"

    if ! (evo2_check_power_state "$host_root" "post"); then
        echo "ERROR: post-measurement power drift detected after p269-t1c (job=$SLURM_JOB_ID); discard $out_dir" >&2
        exit 2
    fi

    echo "SUMMARY job=$SLURM_JOB_ID family=$P269_FAMILY status=$rc"
    exit "$rc"
}

main "$@"

#!/usr/bin/env bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 01:00:00
#SBATCH -J p269-t1
# evo2 p269 job script: Probe class T1 (team sync overhead: benchmarks/probes/T1-team-sync.yaml).
#
# Placement on evo2-zen5-16c-smt-off (16 logical CPUs, SMT off, 2 L3 domains of 8 CPUs):
#   - Domain 0: CPUs 0-7  (32 MiB shared L3)
#   - Domain 1: CPUs 8-15 (32 MiB shared L3)
#   - Widths 1..8 run inside ONE L3 domain (l3_domains=1, single-domain, observer 8-15).
#   - Widths 9..16 necessarily span BOTH L3 domains (l3_domains=2, split-domain, no observer at 16T).
# Every declared width in T1-team-sync.yaml ([1, 2, 4, 8, 16]) is run; no cells are dropped and no
# other host is invented. Each width row carries its L3 domain count and single-/split-domain label
# in its row label, log line, output directory name, and row-labels.tsv index.
#
# Cell counts (benchmarks/probes/T1-team-sync.yaml):
#   - 5 declared width cells (1T, 2T, 4T, 8T single-domain; 16T split-domain)
#   - 3 candidates per width (team-create, empty-dispatch, barrier) -> 15 (cell, candidate) pairs
#   - 5 sets x 15 = 75 timed runs (prime_ms=250, samples=21..501, min_sample_ms=50, interleave=rotate)
# Walltime estimate: ~6-12 min incl. in-job build and pinned.sh idle checks; header requests 01:00:00
# on partition `bench` (may also be submitted to `perf` with -t 00:30:00 if build is warm).
#
# Usage:
#   bash scripts/evo2/p269/t1.sbatch --dry-run [--out <dir>] [-- <extra probe_t1.py args>]
#   sbatch --chdir=<checkout> scripts/evo2/p269/t1.sbatch [--out <dir>] [-- <extra probe_t1.py args>]
set -euo pipefail

P269_FAMILY="t1"
P269_GRID="benchmarks/probes/T1-team-sync.yaml"
P269_PRODUCER="scripts/probe_t1.py"
P269_DEFAULT_PROFILE="evo2-zen5-16c-smt-off"
P269_DEFAULT_PARTITION="bench"
P269_DEFAULT_WALLTIME="01:00:00"
P269_L3_DOMAIN_SIZE=8
P269_L3_DOMAIN_COUNT=2
P269_WIDTHS=(1 2 4 8 16)

p269_usage() {
    cat <<'EOF'
Usage:
  t1.sbatch [--dry-run] [--out <dir>] [-- <extra probe_t1.py args>]

Runs T1-team-sync (benchmarks/probes/T1-team-sync.yaml) on evo2-zen5-16c-smt-off across all
5 declared widths (1, 2, 4, 8, 16), labeling every row with its L3 domain count and whether it
runs single-domain (widths 1..8) or split-domain (widths 9..16).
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

# Derive evo2 L3 domain metadata for one T1 width (16 CPUs, SMT off, 2 L3 domains of 8: 0-7, 8-15).
# Sets: ROW_L3_DOMAINS, ROW_DOMAIN_CLASS, ROW_CPUS, ROW_OBSERVER, ROW_LABEL.
p269_t1_domain_meta() {
    local w=$1
    local max_cpus=$(( P269_L3_DOMAIN_SIZE * P269_L3_DOMAIN_COUNT ))
    [[ "$w" =~ ^[1-9][0-9]*$ ]] || p269_die "invalid T1 width '$w'"
    (( w <= max_cpus )) || p269_die "T1 width $w exceeds evo2's $max_cpus logical CPUs"

    if (( w <= P269_L3_DOMAIN_SIZE )); then
        ROW_L3_DOMAINS=1
        ROW_DOMAIN_CLASS="single-domain"
        ROW_OBSERVER="8-15"
    else
        ROW_L3_DOMAINS=2
        ROW_DOMAIN_CLASS="split-domain"
        if (( w < max_cpus )); then
            ROW_OBSERVER="${w}-$(( max_cpus - 1 ))"
        else
            ROW_OBSERVER="none"
        fi
    fi

    if (( w == 1 )); then
        ROW_CPUS="0"
    else
        ROW_CPUS="0-$(( w - 1 ))"
    fi
    ROW_LABEL="t1-w${w}-${ROW_L3_DOMAINS}l3-${ROW_DOMAIN_CLASS}"
}

p269_validate_out_dir() {
    local checkout_real=$1
    local raw_out=$2
    local resolved home_real workers_real

    [[ "$raw_out" == /* ]] || raw_out="$checkout_real/$raw_out"
    resolved=$(realpath -m -- "$raw_out")
    if [[ "$resolved" == "$checkout_real" || "$resolved" == "$checkout_real"/* ]]; then
        p269_die "refusing out_dir inside harness checkout: $resolved (checkout $checkout_real)"
    fi
    home_real=$(realpath -m -- "${HOME:-/nonexistent}")
    workers_real=$(realpath -m -- "$home_real/projects/workers")
    if [[ "$resolved" == "$workers_real" || "$resolved" == "$workers_real"/* ]]; then
        p269_die "refusing out_dir inside a worker slot: $resolved (workers root $workers_real)"
    fi
    if [[ "$resolved" == */target/probes || "$resolved" == */target/probes/* ]]; then
        p269_die "refusing out_dir inside target/probes: $resolved"
    fi
    printf '%s\n' "$resolved"
}

p269_build_row_argv() {
    local python_bin=$1 profile=$2 w=$3 row_out=$4 job_id=$5 fork_co=$6 upstream_co=$7
    shift 7
    ROW_ARGV=(
        "$python_bin"
        "$P269_PRODUCER"
        --grid "$P269_GRID"
        --profile "$profile"
        --widths "$w"
        --out "$row_out"
        --slurm-job-id "$job_id"
        --colmat-checkout "$fork_co"
        --upstream-checkout "$upstream_co"
    )
    if [[ $# -gt 0 ]]; then
        ROW_ARGV+=("$@")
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
                p269_die "cannot override $arg after '--': managed by t1.sbatch"
                ;;
            --widths|--widths=*|--width|--width=*)
                p269_die "cannot pass $arg after '--': t1.sbatch runs all 5 declared widths with L3 domain labels"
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
    checkout=$(realpath -- "$checkout")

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

        echo "plan: p269-$P269_FAMILY profile=$profile placement=declared partition=$P269_DEFAULT_PARTITION walltime=$P269_DEFAULT_WALLTIME"
        echo "  topology: evo2 16 logical CPUs (SMT off), $P269_L3_DOMAIN_COUNT L3 domains of $P269_L3_DOMAIN_SIZE (0-7, 8-15)"
        echo "  grid: $P269_GRID (5 width cells x 3 candidates = 15 cell-candidates x 5 sets = 75 timed runs)"
        echo "  checkout: $checkout"
        echo "  out_dir: $out_dir"
        local w
        for w in "${P269_WIDTHS[@]}"; do
            p269_t1_domain_meta "$w"
            p269_build_row_argv "$python_bin" "$profile" "$w" "$out_dir/$ROW_LABEL" "$job_id" \
                "$fork_checkout" "$upstream_checkout" ${extra_args[@]+"${extra_args[@]}"}
            echo "  row: label=$ROW_LABEL width=${w}T l3_domains=$ROW_L3_DOMAINS domain_class=$ROW_DOMAIN_CLASS cpus=$ROW_CPUS observer=$ROW_OBSERVER"
            echo "    cmd: cd $checkout && ${ROW_ARGV[*]}"
        done
        return 0
    fi

    # Live Slurm execution path (fail-closed gates shared with scripts/evo2/common.sh).
    EVO2_COMMON_SH=$(evo2_locate_common)
    # shellcheck source=scripts/evo2/common.sh
    source "$EVO2_COMMON_SH"

    local host_root=${EVO2_HOST_ROOT:-/}
    local mode="bench"
    if [[ "${SLURM_JOB_PARTITION:-}" == "perf" ]]; then
        mode="perf"
    fi

    echo "evo2 p269-t1 init: common_sh=$EVO2_COMMON_SH host_root=$host_root python=$python_bin grid=$P269_GRID out=$out_dir"

    evo2_check_slurm_and_partition "$mode" ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu "$host_root"
    evo2_check_power_state "$host_root" "pre"

    local profile allocated_cpus
    profile=$(evo2_detect_profile "$host_root")
    [[ "$profile" == "evo2-zen5-16c-smt-off" ]] || evo2_die "p269-t1 L3-domain placement labels require SMT-off profile 'evo2-zen5-16c-smt-off' (got '$profile')"
    allocated_cpus=$(evo2_read_allocated_cpus "$host_root")

    cd "$checkout" || evo2_die "cannot cd to checkout $checkout"
    [[ -r "$P269_PRODUCER" ]] || evo2_die "producer script not found: $P269_PRODUCER"
    [[ -r "$P269_GRID" ]] || evo2_die "grid YAML not found: $P269_GRID"
    [[ -d "$fork_checkout" ]] || evo2_die "fork checkout not found: $fork_checkout"
    [[ -d "$upstream_checkout" ]] || evo2_die "upstream checkout not found: $upstream_checkout"

    evo2_resolve_placement "$checkout" "$profile" "$python_bin"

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

    local labels_tsv="$out_dir/row-labels.tsv"
    printf 'row_label\twidth\tl3_domains\tdomain_class\tcpus\tobserver\tout_dir\trc\n' > "$labels_tsv"

    local worst_rc=0 w t0 rc row_out
    for w in "${P269_WIDTHS[@]}"; do
        p269_t1_domain_meta "$w"
        row_out="$out_dir/$ROW_LABEL"
        mkdir -p "$row_out"
        p269_build_row_argv "$python_bin" "$profile" "$w" "$row_out" "$SLURM_JOB_ID" \
            "$fork_checkout" "$upstream_checkout" ${extra_args[@]+"${extra_args[@]}"}
        echo "row start: label=$ROW_LABEL width=${w}T l3_domains=$ROW_L3_DOMAINS domain_class=$ROW_DOMAIN_CLASS cpus=$ROW_CPUS observer=$ROW_OBSERVER out=$row_out"
        t0=$(date +%s)
        rc=0
        "${ROW_ARGV[@]}" || rc=$?
        echo "row end: label=$ROW_LABEL width=${w}T l3_domains=$ROW_L3_DOMAINS domain_class=$ROW_DOMAIN_CLASS rc=$rc wall=$(( $(date +%s) - t0 ))s"
        printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
            "$ROW_LABEL" "$w" "$ROW_L3_DOMAINS" "$ROW_DOMAIN_CLASS" "$ROW_CPUS" "$ROW_OBSERVER" "$row_out" "$rc" \
            >> "$labels_tsv"
        if (( rc > worst_rc )); then
            worst_rc=$rc
        fi
    done

    if ! (evo2_check_power_state "$host_root" "post"); then
        echo "ERROR: post-measurement power drift detected after p269-t1 (job=$SLURM_JOB_ID); discard $out_dir" >&2
        exit 2
    fi

    echo "SUMMARY job=$SLURM_JOB_ID family=$P269_FAMILY status=$worst_rc labels=$labels_tsv"
    exit "$worst_rc"
}

main "$@"

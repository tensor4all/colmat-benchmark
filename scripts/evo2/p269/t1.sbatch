#!/usr/bin/env bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 01:00:00
#SBATCH -J p269-t1
# evo2 p269 job script: Probe class T1 (team sync overhead: benchmarks/probes/T1-team-sync.yaml).
#
# Placement on evo2-zen5-16c-smt-off (16 logical CPUs, SMT off, 2 L3 domains of 8 CPUs):
#   - Domain 0: CPUs 0-7  (32 MiB shared L3)
#   - Domain 1: CPUs 8-15 (32 MiB shared L3)
# Every declared width in T1-team-sync.yaml ([1, 2, 4, 8, 16]) is run; no cells are dropped and no
# other host is invented. The row directory is named `t1-w<width>` and carries no CPU or L3 claim.
#
# Nothing about the placement is declared here: after the row, scripts/evo2/p269/observed_row.py reads
# the affinity the measured process reported in the row's own records.jsonl (the mask), the L3 topology
# from sysfs (the domains that mask covers) and the observer reservation from the row's manifest, and
# the result goes into row-labels.tsv with a verdict.
# That is what the profile allows: evo2-zen5-16c-smt-off is `placement: allocated`, so Slurm names the
# CPUs of every row (pinned.sh launches it as `srun -c <threads> --exact`, and probe_runner verifies
# the CPU count, not the mask), and only the read-back can say which L3 domain a 1..8T row really hit.
# A row whose evidence is incomplete or contradictory, or whose read-back mask includes a CPU the
# observer reservation claims (the frequency sampler then sat on measured CPUs), fails the job.
#
# Cell counts (benchmarks/probes/T1-team-sync.yaml):
#   - 5 declared width cells (1T, 2T, 4T, 8T intended single-domain; 16T split-domain); the read-back
#     records which domain(s) each row actually got
#   - 3 candidates per width (team-create, empty-dispatch, barrier) -> 15 (cell, candidate) pairs
#   - 5 sets x 15 = 75 timed runs (prime_ms=250, samples=21..501, min_sample_ms=50, interleave=rotate)
# Walltime estimate: ~6-12 min incl. in-job build and pinned.sh idle checks; header requests 01:00:00
# on partition `bench` (may also be submitted to `perf` with -t 00:30:00 if build is warm).
#
# Usage:
#   bash scripts/evo2/p269/t1.sbatch --dry-run [--width <w>] [--out <dir>] [-- <extra probe_t1.py args>]
#   sbatch --chdir=<checkout> scripts/evo2/p269/t1.sbatch [--width <w>] [--out <dir>] [-- <extra probe_t1.py args>]
set -euo pipefail

P269_FAMILY="t1"
P269_GRID="benchmarks/probes/T1-team-sync.yaml"
P269_PRODUCER="scripts/probe_t1.py"
P269_DEFAULT_PROFILE="evo2-zen5-16c-smt-off"
P269_OBSERVED_ROW="scripts/evo2/p269/observed_row.py"
P269_DEFAULT_PARTITION="bench"
P269_DEFAULT_WALLTIME="01:00:00"
P269_WIDTHS=()

p269_usage() {
    cat <<'EOF'
Usage:
  t1.sbatch [--dry-run] [--width <w>] [--out <dir>] [-- <extra probe_t1.py args>]

Runs T1-team-sync (benchmarks/probes/T1-team-sync.yaml) on evo2-zen5-16c-smt-off for one
--width cell (used by per-cell submission) or all 5 declared widths (1, 2, 4, 8, 16). Each row's
CPU mask, L3 domain count, single-/split-domain class and observer set are read back from the
row's evidence into row-labels.tsv after it runs.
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

# Name one T1 row directory. Sets ROW_LABEL; it names the width and nothing the run has not
# verified yet (the mask and L3 labels are read back into row-labels.tsv after the run).
p269_t1_row_label() {
    local w=$1 candidate
    [[ "$w" =~ ^[1-9][0-9]*$ ]] || p269_die "invalid T1 width '$w'"
    for candidate in "${P269_WIDTHS[@]}"; do
        [[ "$candidate" == "$w" ]] && ROW_LABEL="t1-w${w}" && return 0
    done
    p269_die "T1 width $w is not one of the declared widths (${P269_WIDTHS[*]})"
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
            --width) P269_WIDTHS=("${1:?missing width}"); shift ;;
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

    # The producer's argparse accepts any unique prefix of a long option, so an argument after
    # '--' is refused when its option name is a prefix (abbreviation included) of one this
    # wrapper manages: otherwise it would land after the managed one and override what was
    # checked (e.g. --wid 4 overriding --width 2).
    local -a managed=(out grid profile slurm-job-id widths colmat-checkout upstream-checkout
                      allow-host-mismatch allow-boost)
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
                widths) p269_die "cannot pass $arg after '--': --widths is managed by t1.sbatch" ;;
                colmat-checkout|upstream-checkout)
                    p269_die "cannot pass $arg after '--': set EVO2_FORK_CHECKOUT / EVO2_UPSTREAM_CHECKOUT instead" ;;
                allow-host-mismatch|allow-boost) p269_die "refusing $arg on evo2 measurement job" ;;
                *) p269_die "cannot override $arg after '--': --$m is managed by t1.sbatch" ;;
            esac
        done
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
    if (( ${#P269_WIDTHS[@]} == 0 )); then
        local widths
        widths=$(cd "$checkout" && "$python_bin" -c '
import pathlib, sys, yaml
if pathlib.Path("scripts/probe_grid.py").is_file():
    sys.path.insert(0, "scripts")
    from probe_grid import load_probe_grid
    widths = load_probe_grid(sys.argv[1])["team_widths"]
else:
    widths = yaml.safe_load(pathlib.Path(sys.argv[1]).read_text())["team_widths"]
print(*widths)
' "$P269_GRID")
        read -r -a P269_WIDTHS <<< "$widths"
    fi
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
        echo "plan: p269-$P269_FAMILY profile=$profile placement=$placement partition=$P269_DEFAULT_PARTITION walltime=$P269_DEFAULT_WALLTIME"
        if [[ "$placement" == "unresolved" ]]; then
            echo "  note: placement unresolved here (campaign_toolkit not importable in this shell); the live job reads it from benchmarks/profiles.yaml"
        fi
        echo "  topology: evo2 16 logical CPUs (SMT off), 2 L3 domains of 8 (0-7, 8-15); the row's mask is read back after it runs"
        echo "  grid: $P269_GRID (5 width cells x 3 candidates = 15 cell-candidates x 5 sets = 75 timed runs)"
        echo "  checkout: $checkout"
        echo "  out_dir: $out_dir"
        local w
        for w in "${P269_WIDTHS[@]}"; do
            p269_t1_row_label "$w"
            p269_build_row_argv "$python_bin" "$profile" "$w" "$out_dir/$ROW_LABEL" "$job_id" \
                "$fork_checkout" "$upstream_checkout" ${extra_args[@]+"${extra_args[@]}"}
            echo "  row: label=$ROW_LABEL width=${w}T cpus/l3_domains/domain_class/observer=read back after the run into row-labels.tsv"
            (cd "$checkout" && "${ROW_ARGV[@]}" --dry-run)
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
    [[ "$profile" == "evo2-zen5-16c-smt-off" ]] || evo2_die "p269-t1 requires the 16-CPU SMT-off profile 'evo2-zen5-16c-smt-off' (got '$profile'): the row widths and their L3 read-back are only meaningful on that topology"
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
    printf 'row_label\twidth\tl3_domains\tdomain_class\tcpus\tobserver_declared\tplacement\tverdict\tout_dir\trc\n' > "$labels_tsv"

    local worst_rc=0 w t0 rc row_out observed
    local obs_cpus obs_l3 obs_class obs_observer obs_placement obs_verdict
    for w in "${P269_WIDTHS[@]}"; do
        p269_t1_row_label "$w"
        # Each row destination is validated on its own, not only the parent: `mkdir -p` follows a
        # pre-existing row-directory symlink, and the producer refuses only paths inside the checkout.
        row_out=$(p269_validate_out_dir "$checkout" "$out_dir/$ROW_LABEL")
        if [[ "$row_out" != "$out_dir"/* ]]; then
            p269_die "row destination $row_out resolves outside the run directory $out_dir"
        fi
        mkdir -p "$row_out"
        p269_build_row_argv "$python_bin" "$profile" "$w" "$row_out" "$SLURM_JOB_ID" \
            "$fork_checkout" "$upstream_checkout" ${extra_args[@]+"${extra_args[@]}"}
        echo "row start: label=$ROW_LABEL width=${w}T out=$row_out"
        t0=$(date +%s)
        rc=0
        "${ROW_ARGV[@]}" || rc=$?
        echo "row end: label=$ROW_LABEL width=${w}T rc=$rc wall=$(( $(date +%s) - t0 ))s"

        # Read the placement back from the row's own evidence; nothing here is declared by this script.
        observed=$("$python_bin" "$checkout/$P269_OBSERVED_ROW" --run-dir "$row_out" --width "$w" \
            --sysfs-root "$host_root") || p269_die "cannot read the placement evidence of row $ROW_LABEL ($row_out)"
        IFS=$'\t' read -r obs_cpus obs_l3 obs_class obs_observer obs_placement obs_verdict <<< "$observed"
        echo "row observed: label=$ROW_LABEL width=${w}T cpus=$obs_cpus l3_domains=$obs_l3 domain_class=$obs_class observer_declared=$obs_observer placement=$obs_placement verdict=$obs_verdict"
        if [[ "$obs_verdict" == "observer-overlap" ]]; then
            echo "ERROR: row $ROW_LABEL measured on $obs_cpus, which includes a CPU of its declared observer" \
                "$obs_observer: the frequency sampler sat on a measured CPU and the row is not publishable" >&2
            (( rc == 0 )) && rc=1
        elif [[ "$obs_verdict" != "ok" ]]; then
            echo "ERROR: row $ROW_LABEL placement read-back verdict '$obs_verdict' (cpus=$obs_cpus" \
                "l3_domains=$obs_l3 observer_declared=$obs_observer); the row is not publishable" >&2
            (( rc == 0 )) && rc=1
        fi
        printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
            "$ROW_LABEL" "$w" "$obs_l3" "$obs_class" "$obs_cpus" "$obs_observer" "$obs_placement" "$obs_verdict" \
            "$row_out" "$rc" >> "$labels_tsv"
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

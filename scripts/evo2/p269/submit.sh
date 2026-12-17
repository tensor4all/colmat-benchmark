#!/usr/bin/env bash
# evo2 p269 submit / dry-run helper for T1, T1c, T3, and T4p probe jobs (#269).
#
# Usage:
#   scripts/evo2/p269/submit.sh --dry-run
#   scripts/evo2/p269/submit.sh --dry-run --job t1 --job t3 --out-root "$HOME/work/colmat-p269/results"
#   scripts/evo2/p269/submit.sh --job t1 --out-root "$HOME/work/colmat-p269/results"
#
# Behavior:
#   - `--dry-run` requires NO Slurm (`sbatch` is never invoked) and touches NOTHING on disk:
#     1. Checks `bash -n` on every selected job script.
#     2. Validates the declared YAML grids and expands cell counts offline (without touching
#        benchmarks/campaign.yaml or Slurm; pass `--skip-grid-check` to omit).
#     3. Runs every selected job script with `--dry-run` to print exact producer command lines.
#     4. Prints the exact `sbatch --parsable ...` command and one-shot `sacct` check command.
#   - Live submission (without `--dry-run`) requires `sbatch` on the host, runs every selected
#     job's `--dry-run` gate first, submits one Slurm job per selected family (with a clean
#     `--export` allowlist), and never polls (`sacct` command printed for one-shot checking).
set -euo pipefail

P269_HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
P269_REPO_DEFAULT=$(cd "$P269_HERE/../../.." && pwd)
P269_ALL_JOBS=(t1 t1c t3 t4p)
P269_EXPORT="HOME,USER,PATH,CARGO_HOME,RUSTUP_HOME,EVO2_CHECKOUT,EVO2_FORK_CHECKOUT,EVO2_UPSTREAM_CHECKOUT,EVO2_PYTHON,EVO2_PROFILE,EVO2_SCRIPTS_DIR,EVO2_EVIDENCE_ROOT"

usage() {
    cat <<'EOF'
Usage:
  scripts/evo2/p269/submit.sh [options]

Options:
  --dry-run                  Run syntax, grid, and job dry-run checks only; never call sbatch
  --job <t1|t1c|t3|t4p|all>  Job family to select (repeatable; default: all four in order)
  --out-root <dir>           External results base (default: $HOME/work/colmat-p269/results)
  --checkout <dir>           Harness checkout path (default: repo root containing this script)
  --partition <bench|perf>   Override Slurm partition (default: bench)
  --time <HH:MM:SS>          Override Slurm walltime (default: per-job header walltime)
  --dependency <spec>        Optional Slurm --dependency spec (e.g. afterok:12345)
  --skip-grid-check          Skip Python YAML grid parsing check during --dry-run
  -h, --help                 Show this help
EOF
}

die() {
    echo "ERROR: $*" >&2
    exit 2
}

job_script() {
    printf '%s\n' "scripts/evo2/p269/$1.sbatch"
}

job_walltime() {
    case "$1" in
        t1)  echo "01:00:00" ;;
        t1c) echo "00:30:00" ;;
        t3)  echo "02:00:00" ;;
        t4p) echo "02:00:00" ;;
        *)   die "unknown job '$1'" ;;
    esac
}

job_grid_path() {
    case "$1" in
        t1)  echo "benchmarks/probes/T1-team-sync.yaml" ;;
        t1c) echo "benchmarks/probes/T1c-team-contention.yaml" ;;
        t3)  echo "benchmarks/tuning/gemm-f64.yaml" ;;
        t4p) echo "benchmarks/probes/T4p-placement-policy.yaml" ;;
        *)   die "unknown job '$1'" ;;
    esac
}

validate_out_root() {
    local checkout_real=$1
    local raw_out=$2
    local resolved home_real workers_real

    [[ "$raw_out" == /* ]] || raw_out="$checkout_real/$raw_out"
    resolved=$(realpath -m -- "$raw_out")
    if [[ "$resolved" == "$checkout_real" || "$resolved" == "$checkout_real"/* ]]; then
        die "refusing --out-root inside harness checkout: $resolved (checkout $checkout_real)"
    fi
    home_real=$(realpath -m -- "${HOME:-/nonexistent}")
    workers_real=$(realpath -m -- "$home_real/projects/workers")
    if [[ "$resolved" == "$workers_real" || "$resolved" == "$workers_real"/* ]]; then
        die "refusing --out-root inside a worker slot: $resolved (workers root $workers_real)"
    fi
    if [[ "$resolved" == */target/probes || "$resolved" == */target/probes/* ]]; then
        die "refusing --out-root inside target/probes: $resolved"
    fi
    printf '%s\n' "$resolved"
}

check_grids_offline() {
    local checkout=$1
    local python_bin=$2
    shift 2
    "$python_bin" - "$checkout" "$@" <<'PY'
import pathlib
import sys

root = pathlib.Path(sys.argv[1])
jobs = sys.argv[2:]
sys.path.insert(0, str(root / "scripts"))

import probe_grid  # noqa: E402
import tune_sweep  # noqa: E402

PROBE_YAMLS = {
    "t1": root / "benchmarks" / "probes" / "T1-team-sync.yaml",
    "t1c": root / "benchmarks" / "probes" / "T1c-team-contention.yaml",
    "t3": root / "benchmarks" / "probes" / "T3-width-choice.yaml",
    "t4p": root / "benchmarks" / "probes" / "T4p-placement-policy.yaml",
}

for job in jobs:
    pg = probe_grid.load_probe_grid(PROBE_YAMLS[job])
    p_cells = probe_grid.expand_probe_cells(pg)
    cands = sum(len(c["candidates"]) for c in p_cells)
    sets = pg["repetitions"]["sets"]
    if job == "t3":
        tg_path = root / "benchmarks" / "tuning" / "gemm-f64.yaml"
        tg = tune_sweep.load_grid(tg_path)
        t_cells = tune_sweep.expand_cells(tg)
        if len(t_cells) != len(p_cells):
            raise SystemExit(
                f"ERROR: T3 probe grid ({len(p_cells)} cells) != gemm-f64.yaml ({len(t_cells)} cells)"
            )
        t_cands = sum(
            len(tune_sweep.eligible_candidates_for_width(tg["candidates"], c["width_requested"]))
            for c in t_cells
        )
        print(
            f"grid-check ok: {job} ({PROBE_YAMLS[job].name} + {tg_path.name}) "
            f"cells={len(t_cells)} cell_candidates={t_cands} sets={sets} timed_runs={t_cands * sets}"
        )
    else:
        print(
            f"grid-check ok: {job} ({PROBE_YAMLS[job].name}) "
            f"cells={len(p_cells)} cell_candidates={cands} sets={sets} timed_runs={cands * sets}"
        )
PY
}

main() {
    local dry_run=0
    local skip_grid_check=0
    local checkout=${EVO2_CHECKOUT:-$P269_REPO_DEFAULT}
    local out_root=${P269_OUT_ROOT:-$HOME/work/colmat-p269/results}
    local partition="bench"
    local walltime_override=""
    local dependency=""
    local -a wanted=()

    while [[ $# -gt 0 ]]; do
        case "$1" in
            --dry-run) dry_run=1 ;;
            --skip-grid-check) skip_grid_check=1 ;;
            --job)
                shift
                [[ $# -gt 0 && -n "${1:-}" ]] || die "--job requires a job name (t1, t1c, t3, t4p, all)"
                wanted+=("$1")
                ;;
            --job=*)
                wanted+=("${1#*=}")
                ;;
            --out-root)
                shift
                [[ $# -gt 0 && -n "${1:-}" ]] || die "--out-root requires a directory path"
                out_root=$1
                ;;
            --out-root=*)
                out_root=${1#*=}
                ;;
            --checkout)
                shift
                [[ $# -gt 0 && -n "${1:-}" ]] || die "--checkout requires a directory path"
                checkout=$1
                ;;
            --checkout=*)
                checkout=${1#*=}
                ;;
            --partition)
                shift
                [[ $# -gt 0 && -n "${1:-}" ]] || die "--partition requires bench or perf"
                partition=$1
                ;;
            --partition=*)
                partition=${1#*=}
                ;;
            --time)
                shift
                [[ $# -gt 0 && -n "${1:-}" ]] || die "--time requires a Slurm duration"
                walltime_override=$1
                ;;
            --time=*)
                walltime_override=${1#*=}
                ;;
            --dependency)
                shift
                [[ $# -gt 0 && -n "${1:-}" ]] || die "--dependency requires a Slurm dependency spec"
                dependency=$1
                ;;
            --dependency=*)
                dependency=${1#*=}
                ;;
            -h|--help)
                usage
                exit 0
                ;;
            *)
                die "unknown argument '$1' (see --help)"
                ;;
        esac
        shift
    done

    case "$partition" in
        bench|perf) ;;
        *) die "invalid --partition '$partition' (expected 'bench' or 'perf')" ;;
    esac

    if [[ ${#wanted[@]} -eq 0 ]]; then
        wanted=("${P269_ALL_JOBS[@]}")
    fi

    local -a selected=()
    local j seen want_all=0
    for j in "${wanted[@]}"; do
        case "$j" in
            all)
                want_all=1
                ;;
            t1|t1c|t3|t4p)
                seen=0
                local s
                for s in ${selected[@]+"${selected[@]}"}; do
                    [[ "$s" == "$j" ]] && seen=1
                done
                [[ $seen -eq 0 ]] && selected+=("$j")
                ;;
            *)
                die "unknown job '$j' (expected one of: t1, t1c, t3, t4p, all)"
                ;;
        esac
    done
    if [[ $want_all -eq 1 ]]; then
        selected=("${P269_ALL_JOBS[@]}")
    fi

    [[ -d "$checkout" ]] || die "checkout directory does not exist: $checkout"
    checkout=$(realpath -- "$checkout")
    out_root=$(validate_out_root "$checkout" "$out_root")

    local python_bin=${EVO2_PYTHON:-python3}
    local head_short
    head_short=$(git -C "$checkout" rev-parse --short HEAD 2>/dev/null || echo "unknown")

    # Always validate syntax of selected job scripts before dry-run or submit.
    for j in "${selected[@]}"; do
        local sc="$checkout/$(job_script "$j")"
        [[ -r "$sc" ]] || die "missing job script: $sc"
        bash -n "$sc" || die "bash -n failed on $sc"
    done

    # Validate explicit --time and enforce perf partition 30m ceiling using common.sh's time parser.
    if [[ -n "$walltime_override" || "$partition" == "perf" ]]; then
        # shellcheck source=scripts/evo2/common.sh
        source "$checkout/scripts/evo2/common.sh"
        if [[ -n "$walltime_override" ]]; then
            evo2_parse_slurm_time_sec "$walltime_override" >/dev/null || die "invalid --time value '$walltime_override'"
        fi
        if [[ "$partition" == "perf" ]]; then
            for j in "${selected[@]}"; do
                local wt=${walltime_override:-$(job_walltime "$j")}
                local sec
                sec=$(evo2_parse_slurm_time_sec "$wt") || die "invalid walltime '$wt' for perf partition"
                (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || die "job '$j' walltime '$wt' (${sec}s) exceeds perf 30m ceiling (1800s); use --partition bench or pass --time <= 00:30:00"
            done
        fi
    fi

    if [[ $dry_run -eq 1 ]]; then
        echo "p269 dry-run: checkout=$checkout head=$head_short out_root=$out_root partition=$partition"
        echo "dry-run: no directories created, no sbatch or Slurm calls made"
        if [[ $skip_grid_check -eq 0 ]]; then
            echo
            echo "== offline YAML grid verification (no campaign.yaml / no Slurm)"
            check_grids_offline "$checkout" "$python_bin" "${selected[@]}"
        fi
        local wt sc job_out
        local -a sbatch_cmd=()
        for j in "${selected[@]}"; do
            wt=${walltime_override:-$(job_walltime "$j")}
            sc=$(job_script "$j")
            job_out="$out_root/$j"
            sbatch_cmd=(
                sbatch --parsable
                -p "$partition"
                -t "$wt"
                -N 1 -n 1 -c 16 --exclusive
                --chdir="$checkout"
                -J "p269-$j"
                -o "$out_root/logs/%x.%j.out"
                -e "$out_root/logs/%x.%j.err"
                --export="$P269_EXPORT"
            )
            [[ -n "$dependency" ]] && sbatch_cmd+=(--dependency="$dependency")
            sbatch_cmd+=("$sc" --out "$job_out")

            echo
            echo "== job $j: grid=$(job_grid_path "$j") partition=$partition walltime=$wt"
            echo "  sbatch: cd $checkout && ${sbatch_cmd[*]}"
            echo "  script dry-run ($sc --dry-run --out $job_out):"
            (
                cd "$checkout"
                EVO2_CHECKOUT="$checkout" bash "$sc" --dry-run --out "$job_out"
            ) | sed 's/^/    /'
        done
        echo
        echo "note: sbatch --test-only requires a Slurm host and is not run by --dry-run."
        echo "after live submission on evo2, check status once (no polling):"
        echo "  sacct -j <job_ids_csv> --format=JobID,JobName,Partition,State,Elapsed,ExitCode -P"
        return 0
    fi

    # Live submission path (only on a host with Slurm's sbatch).
    command -v sbatch >/dev/null 2>&1 || die "sbatch not found on PATH: run this helper on a Slurm host (use --dry-run offline)"

    for j in "${selected[@]}"; do
        local sc="$checkout/$(job_script "$j")"
        local job_out="$out_root/$j"
        (
            cd "$checkout"
            EVO2_CHECKOUT="$checkout" bash "$sc" --dry-run --out "$job_out" >/dev/null
        ) || die "dry-run gate failed for $j; nothing submitted"
    done

    mkdir -p "$out_root/logs" || die "cannot create $out_root/logs"

    local -a submitted_ids=()
    local wt sc job_out jid
    local -a sbatch_cmd=()
    for j in "${selected[@]}"; do
        wt=${walltime_override:-$(job_walltime "$j")}
        sc=$(job_script "$j")
        job_out="$out_root/$j"
        sbatch_cmd=(
            sbatch --parsable
            -p "$partition"
            -t "$wt"
            -N 1 -n 1 -c 16 --exclusive
            --chdir="$checkout"
            -J "p269-$j"
            -o "$out_root/logs/%x.%j.out"
            -e "$out_root/logs/%x.%j.err"
            --export="$P269_EXPORT"
        )
        [[ -n "$dependency" ]] && sbatch_cmd+=(--dependency="$dependency")
        sbatch_cmd+=("$sc" --out "$job_out")

        jid=$(cd "$checkout" && EVO2_CHECKOUT="$checkout" "${sbatch_cmd[@]}") || die "sbatch failed for $j"
        jid=${jid%%;*}
        submitted_ids+=("$jid")
        echo "submitted p269-$j: job=$jid partition=$partition walltime=$wt out=$job_out"
    done

    local ids_csv
    ids_csv=$(IFS=,; echo "${submitted_ids[*]}")
    echo
    echo "next (check once after completion, no polling):"
    echo "  sacct -j $ids_csv --format=JobID,JobName,Partition,State,Elapsed,ExitCode -P"
}

main "$@"

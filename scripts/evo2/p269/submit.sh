#!/usr/bin/env bash
# Plan exclusive evo2 jobs; only --submit contacts Slurm.
set -euo pipefail

die() { echo "ERROR: $*" >&2; exit 2; }
checkout=${EVO2_CHECKOUT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)}
out=${P269_OUT_ROOT:-$HOME/work/colmat-bench/probes-269}
python=${EVO2_PYTHON:-python3}
partition=bench time_override= dependency= submit=0 strict=0 custom_pair=0
# First parent and merge commit of threadteam-rs#114, verified upstream.
before=8bd203a2b5f69748a4534e4265b0c4d3e1c2e512
after=1e106ff3fdb71b77494e213691e369ec552cd225
jobs=()
while (($#)); do
    case "$1" in
        --dry-run) submit=0;;
        --submit) submit=1;;
        --strict) strict=1;;
        --job) jobs+=("${2:?missing job}"); shift;;
        --checkout) checkout=${2:?missing checkout}; shift;;
        --out-root) out=${2:?missing output root}; shift;;
        --partition) partition=${2:?missing partition}; shift;;
        --time) time_override=${2:?missing time}; shift;;
        --dependency) dependency=${2:?missing dependency}; shift;;
        --pair) before=${2:?missing before revision}; after=${3:?missing after revision}; custom_pair=1; shift 2;;
        --skip-grid-check) :;; # Backward compatibility; cell expansion is mandatory.
        -h|--help)
            echo 'Usage: submit.sh [--dry-run|--submit] [--strict] [--job t1|t1c|t3|t4p|all] [--pair BEFORE AFTER] [--checkout DIR] [--out-root DIR] [--partition bench|perf] [--time HH:MM:SS] [--dependency SPEC]'
            echo 'Custom pairs resolve in THREADTEAM_CHECKOUT; live T1c needs P269_T1C_BIN_ROOT and P269_T1C_COLMAT_REV.'
            exit 0;;
        *) die "unknown option $1";;
    esac
    shift
done
resolve_existing_path() {
    "$python" -c 'import pathlib, sys; print(pathlib.Path(sys.argv[1]).resolve(strict=True))' "$1" 2>/dev/null
}
resolve_path() {
    "$python" -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$1"
}
[[ "$partition" == bench || "$partition" == perf ]] || die 'expected bench or perf partition'
checkout=$(resolve_existing_path "$checkout") || die "checkout directory does not exist: $checkout"
[[ -d "$checkout" ]] || die "checkout path is not a directory: $checkout"
cd "$checkout"
out=$(resolve_path "$out")
workers=$(resolve_path "$HOME/projects/workers")
case "$out/" in "$checkout/"*|"$workers/"*|*/target/probes/*) die "output must be outside the checkout and worker slots: $out";; esac
export EVO2_CHECKOUT="$checkout"
source scripts/evo2/common.sh
[[ ${#jobs[@]} != 0 && " ${jobs[*]} " != *' all '* ]] || jobs=(t1 t1c t3 t4p)
for dir in "${EVO2_FORK_CHECKOUT:-$checkout/extern/colmat}" "${EVO2_UPSTREAM_CHECKOUT:-$checkout/extern/upstream-faer}"; do
    if [[ ! -d "$dir" ]]; then
        (( strict || submit )) && die "missing external checkout: $dir"
        echo "NOTE: missing external checkout: $dir (plan only)" >&2
    fi
done

resolve_pair_rev() {
    local result
    # Reject warnings too: git may resolve an ambiguous ref with a warning.
    result=$(git -C "$THREADTEAM_CHECKOUT" rev-parse --verify --end-of-options "$1^{commit}" 2>&1) || return 1
    [[ "$result" =~ ^[0-9a-f]{40}$ ]] || return 1
    printf '%s\n' "$result"
}
if [[ " ${jobs[*]} " == *' t1c '* ]]; then
    original="$before / $after"
    if [[ -n ${THREADTEAM_CHECKOUT:-} ]]; then
        before=$(resolve_pair_rev "$before") && after=$(resolve_pair_rev "$after") || die "unresolved or ambiguous pair: $original"
    elif (( custom_pair )); then
        die "pair $original requires THREADTEAM_CHECKOUT"
    else
        for sha in "$before" "$after"; do
            resolved=$(gh api "repos/tensor4all/threadteam-rs/commits/$sha" --jq .sha) && [[ "$resolved" == "$sha" ]] || die "unresolved pair: $original"
        done
    fi
    [[ "$before" != "$after" ]] || die "pair resolves to the same commit: $original"
fi

check_grid_offline() {
    local job=$1
    "$python" - "$checkout" "$job" <<'PY'
import pathlib
import sys

root = pathlib.Path(sys.argv[1])
job = sys.argv[2]
sys.path.insert(0, str(root / "scripts"))

import probe_grid  # noqa: E402
import tune_sweep  # noqa: E402

PROBE_YAMLS = {
    "t1": root / "benchmarks" / "probes" / "T1-team-sync.yaml",
    "t1c": root / "benchmarks" / "probes" / "T1c-team-contention.yaml",
    "t3": root / "benchmarks" / "probes" / "T3-width-choice.yaml",
    "t4p": root / "benchmarks" / "probes" / "T4p-placement-policy.yaml",
}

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

plan() {
    local phase=$1 job sc grid widths width name wt rc sec seen="|"
    local -a args command
    for job in "${jobs[@]}"; do
        case "$job" in
            t1) grid=benchmarks/probes/T1-team-sync.yaml; wt=01:00:00;;
            t1c) grid=benchmarks/probes/T1c-team-contention.yaml; wt=00:30:00;;
            t3|t4p) grid=; wt=02:00:00;;
            *) die "unknown job $job";;
        esac
        case "$seen" in
            *"|$job|"*) continue ;;
        esac
        seen="${seen}${job}|"
        sc="scripts/evo2/p269/$job.sbatch"
        wt=${time_override:-$wt}
        sec=$(evo2_parse_slurm_time_sec "$wt") || die "invalid walltime: $wt"
        [[ "$partition" != perf ]] || (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || die "walltime $wt exceeds perf ceiling"
        bash -n "$sc"
        if [[ "$phase" == check ]]; then
            check_grid_offline "$job" || die "offline grid check failed for $job; nothing submitted"
        fi
        widths=family
        if [[ -n "$grid" ]]; then
            widths=$(PYTHONPATH="scripts${PYTHONPATH:+:$PYTHONPATH}" "$python" -c '
import sys
from probe_grid import expand_probe_cells, load_probe_grid
cells = expand_probe_cells(load_probe_grid(sys.argv[1]))
widths = [c["width_requested"] for c in cells]
if not widths or len(widths) != len(set(widths)):
    raise SystemExit("expected exactly one cell per width")
print(*widths)
' "$grid") || die "cannot expand $grid"
        fi
        for width in $widths; do
            name="p269-$job"
            args=()
            if [[ "$width" != family ]]; then
                name+="-w$width"
                args+=(--width "$width")
            fi
            if [[ "$job" == t1c ]]; then
                args+=(--pair "$before" "$after")
            fi
            args+=(--out "$out/$name")
            command=(sbatch --parsable --exclusive --nice=10000 -N 1 -n 1 -c 16 -p "$partition" -t "$wt"
                     --chdir="$checkout" -J "$name" -o "$out/logs/%x.%j.out" -e "$out/logs/%x.%j.err"
                     --export=HOME,USER,PATH,CARGO_HOME,RUSTUP_HOME,EVO2_CHECKOUT,EVO2_FORK_CHECKOUT,EVO2_UPSTREAM_CHECKOUT,EVO2_PYTHON,P269_T1C_BIN_ROOT,P269_T1C_COLMAT_REV)
            [[ -z "$dependency" ]] || command+=(--dependency="$dependency")
            command+=("$sc" "${args[@]}")
            if [[ "$phase" == check ]]; then
                if [[ "$job" == t1c ]]; then
                    printf 'revisions: %s %s cell=%s\n' "$before" "$after" "$name"
                    if (( submit )); then
                        P269_CHECK_ARTIFACTS=1 bash "$sc" --dry-run "${args[@]}" >/dev/null || die 'T1c artifact preflight failed'
                    fi
                elif [[ "$job" == t1 ]]; then
                    printf 'revision: %s cell=%s\n' "$(git rev-parse HEAD)" "$name"
                fi
                printf ' +'; printf ' %q' bash "$sc" --dry-run "${args[@]}"; printf '\n'
                rc=0
                bash "$sc" --dry-run "${args[@]}" || rc=$?
                printf 'dry-run cell=%s exit=%s\n' "$name" "$rc"
                (( rc == 0 )) || die "dry-run gate failed for $name; nothing submitted"
                printf ' '; printf '%q ' "${command[@]}"; printf '\n'
            else
                "${command[@]}"
            fi
        done
    done
}

plan check
if (( submit )); then
    command -v sbatch >/dev/null || die 'sbatch is not on PATH'
    mkdir -p "$out/logs"
    plan submit
fi

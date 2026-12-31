#!/usr/bin/env bash
cd "$SLURM_SUBMIT_DIR"
# p406.3 repeat on evo2 partition perf: householder_apply-f64-f-1024x64-16t
# for colmat-rs#518 (before 460d103b, after 335fb5f7).
# Mode:
#   rehearsal -> one real 16T before cell to its record file (dry-run validation)
#   full      -> all 12 ABBA runs (6 rounds per arm) inside ONE job
set -euo pipefail

W=/home/shinaoka/work/p406.3-518-16t-repeat
H=$W/harness
T=$W/toolkit
BEFORE=$W/extern/colmat-before
AFTER=$W/extern/colmat-after
UP=$W/extern/upstream-faer
PROFILE=evo2-zen5-16c-smt-off
BEFORE_SHA=460d103b6dafff60850a99233decaecf7a1550cf
AFTER_SHA=335fb5f76621695821f6636966025356c9e9d679
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=1d7d4cc07fd983f59ea1246b919ebb716de8638e
TOOLKIT_SHA=6184315c529b7661fc01479972c6ab5035bcf428

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/cells" "$W/compare" "$W/build"

mode=${1:-full}
case "$mode" in
    rehearsal|full) ;;
    *) echo "ERROR: mode must be rehearsal or full (got '$mode')" >&2; exit 2 ;;
esac

source "$H/scripts/evo2/common.sh"
evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu /
evo2_check_power_state / before
profile=$(evo2_detect_profile /)
allocated_cpus=$(evo2_read_allocated_cpus /)

check_revs() {
    local got repo
    got=$(git -C "$BEFORE" rev-parse HEAD)
    [[ "$got" == "$BEFORE_SHA" ]] || { echo "ERROR: before $got != $BEFORE_SHA" >&2; exit 2; }
    got=$(git -C "$AFTER" rev-parse HEAD)
    [[ "$got" == "$AFTER_SHA" ]] || { echo "ERROR: after $got != $AFTER_SHA" >&2; exit 2; }
    got=$(git -C "$UP" rev-parse HEAD)
    [[ "$got" == "$FAER_SHA" ]] || { echo "ERROR: upstream $got != $FAER_SHA" >&2; exit 2; }
    got=$(git -C "$H" rev-parse HEAD)
    [[ "$got" == "$HARNESS_SHA" ]] || { echo "ERROR: harness $got != $HARNESS_SHA" >&2; exit 2; }
    got=$(git -C "$T" rev-parse HEAD)
    [[ "$got" == "$TOOLKIT_SHA" ]] || { echo "ERROR: toolkit $got != $TOOLKIT_SHA" >&2; exit 2; }
    [[ $(git -C "$AFTER" merge-base "$BEFORE_SHA" "$AFTER_SHA") == "$BEFORE_SHA" ]] || { echo "ERROR: before is not merge-base with after" >&2; exit 2; }
    for repo in "$BEFORE" "$AFTER" "$UP"; do
        [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: $repo has tracked modifications" >&2; exit 2; }
    done
    [[ -z "$(git -C "$H" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: harness has tracked modifications" >&2; exit 2; }
    [[ -z "$(git -C "$T" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: toolkit has tracked modifications" >&2; exit 2; }
}

echo "p406.3 init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

cells_tsv="$W/cells/${SLURM_JOB_ID:-manual}.tsv"
printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tround\tlabel\ttime_limit\tstarted_at\tended_at\trc\n' \
    > "$cells_tsv"

if [[ "$mode" == "rehearsal" ]]; then
    specs=("before:rehearsal")
else
    specs=(
        "before:1" "after:1" "after:2" "before:2"
        "before:3" "after:3" "after:4" "before:4"
        "before:5" "after:5" "after:6" "before:6"
    )
fi

for spec in "${specs[@]}"; do
    arm=${spec%%:*}
    round=${spec##*:}
    if [[ "$arm" == "before" ]]; then
        checkout=$BEFORE
    else
        checkout=$AFTER
    fi
    if [[ "$round" == "rehearsal" ]]; then
        label="p406.3-518-rehearsal-${arm}-f-16t-j${SLURM_JOB_ID:-manual}"
        step_name="rehearsal"
    else
        label="p406.3-518-${arm}-f-16t-r${round}-j${SLURM_JOB_ID:-manual}"
        step_name="measure"
    fi

    evo2_idle_gate "$H" "$allocated_cpus" python3
    started_at=$(date -Iseconds)
    cmd=(
        python3 "$H/scripts/record_run.py" "$PROFILE" p371-518-f
        --vendor openblas
        --checkout "$checkout"
        --upstream "$UP"
        --cells "target/householder_apply/1024x64/f64/f/16"
        --engines colmat,faer,lapack-openblas
        --reps 5 --aa 3 --prime-ms 250
        --label "$label"
        --job-id "${SLURM_JOB_ID:-manual}"
        --no-publish --allow-local-commits
    )
    echo "record_run: mode=$mode label=$label arm=$arm round=$round cmd=${cmd[*]}"
    rc=0
    (cd "$H" && "${cmd[@]}") || rc=$?
    ended_at=$(date -Iseconds)
    echo "record_run: label=$label rc=$rc started=$started_at ended=$ended_at"
    printf '%s\tp371-518-f-16t\t%s\t%s\tp371-518-f\t16\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "$step_name" "${SLURM_JOB_ID:-manual}" "$arm" "$round" "$label" \
        "${SLURM_TIMELIMIT:-unset}" "$started_at" "$ended_at" "$rc" >> "$cells_tsv"

    if [[ "$rc" -ne 0 ]]; then
        echo "ERROR: record_run failed for label=$label rc=$rc" >&2
        exit "$rc"
    fi
    if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
        echo "ERROR: post-measurement power drift after label=$label job=${SLURM_JOB_ID:-unset}" >&2
        exit 2
    fi
done

echo "p406.3 done: job=${SLURM_JOB_ID:-unset} mode=$mode runs=${#specs[@]}"

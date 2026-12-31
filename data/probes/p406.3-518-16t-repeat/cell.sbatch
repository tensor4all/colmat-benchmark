#!/usr/bin/env bash
cd "$SLURM_SUBMIT_DIR"
# One p406.3 repeat cell on evo2 partition perf: one arm-round of
# householder_apply-f64-f-1024x64-16t for colmat-rs#518 (before 460d103b, after 335fb5f7).
# The job only measures this one cell to its record file; no build, compare or other cells.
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
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/cells" "$W/compare" "$W/build"

arm=${1:?arm required}
round=${2:?round required}
case "$arm" in before|after) ;; *) echo "ERROR: arm must be before or after" >&2; exit 2 ;; esac
case "$round" in 1|2|3|4|5|6) ;; *) echo "ERROR: round must be 1..6" >&2; exit 2 ;; esac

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

echo "p406.3 cell init: job=${SLURM_JOB_ID:-unset} arm=$arm round=$round host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

if [[ "$arm" == "before" ]]; then checkout=$BEFORE; else checkout=$AFTER; fi
label="p406.3-518-${arm}-f-16t-r${round}-j${SLURM_JOB_ID:-manual}"

printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tround\tlabel\ttime_limit\tstarted_at\n' \
    > "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
evo2_idle_gate "$H" "$allocated_cpus" python3
printf 'measure\tp371-518-f-16t\t%s\t%s\tp371-518-f\t16\t%s\t%s\t%s\t%s\n' \
    "${SLURM_JOB_ID:-manual}" "$arm" "$round" "$label" "${SLURM_TIMELIMIT:-00:10:00}" \
    "$(date -Iseconds)" >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"

cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" p371-518-f --vendor openblas --checkout "$checkout" --upstream "$UP" --cells "target/householder_apply/1024x64/f64/f/16" --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
echo "record_run: label=$label arm=$arm round=$round cmd=${cmd[*]}"
rc=0
(cd "$H" && "${cmd[@]}") || rc=$?
echo "record_run: label=$label rc=$rc"

if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
    echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

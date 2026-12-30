#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 01:00:00
# One p371.1 evo2 perf job for ONLY the 16T ABBA work still missing after
# job 10083 timed out at the 01:00:00 limit.  Job 10083 finished rounds 1 and 2
# for both suites except the C-order before-round-2 run, which was interrupted
# incomplete; this job runs that run and round 3 (before, after) for both
# suites: C before r2, F before r3, C before r3, F after r3, C after r3.
# Results stay under /home/shinaoka/work/p371.1-colmat518/ on evo2.
# colmat-rs#518 cells only.
#
# Hand-written job (campaign-toolkit#218 is not done).  All paths to harness
# scripts are absolute paths of the submit folder, because Slurm runs a copy
# of this script in /var/spool/slurmd/job<id>/.  P371_REHEARSAL=1 runs the
# same script on evo with small cell selectors and skips the evo2-only guards.
set -euo pipefail

W=${P371_WORK_DIR:-/home/shinaoka/work/p371.1-colmat518}
H=$W/harness
T=$W/toolkit
BEFORE=$W/extern/colmat-before
AFTER=$W/extern/colmat-after
UP=$W/extern/upstream-faer
PROFILE=${P371_PROFILE:-evo2-zen5-16c-smt-off}
REHEARSAL=${P371_REHEARSAL:-0}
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
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/compare" "$W/cells"

source "$H/scripts/evo2/common.sh"

if [[ "$REHEARSAL" == "1" ]]; then
    profile=$PROFILE
    allocated_cpus=rehearsal
    observer=rehearsal
else
    evo2_check_slurm_and_partition perf ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu /
    evo2_check_power_state / before
    profile=$(evo2_detect_profile /)
    allocated_cpus=$(evo2_read_allocated_cpus /)
    observer=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
fi

check_revs() {
    local got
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
    local repo
    for repo in "$BEFORE" "$AFTER" "$UP"; do
        [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: $repo has tracked modifications" >&2; exit 2; }
    done
}

echo "p371.1 r3 job init: job=${SLURM_JOB_ID:-unset} mode=cell16 host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD 2>/dev/null || echo rehearsal) toolkit=$(git -C "$T" rev-parse HEAD 2>/dev/null || echo rehearsal) rehearsal=$REHEARSAL"
if [[ "$REHEARSAL" != "1" ]]; then
    check_revs
fi

# family|shape|dtype|order|regime|slug (production cell selectors, unchanged)
F_BASE=(
  "target/householder_apply/1024x64/f64/f"
  "target/qr/1024x64/f64/f"
  "target/lu/1024x64/c64/f"
  "target/lu/64x1024/f64/f"
  "target/svd_values/512/c64/f"
  "target/eigh/64/f64/f"
  "gemm-tiny/gemm/64x64x64/f64/f"
  "gemm-tiny/gemm/32x32x32/c64/f"
)
C_BASE=(
  "target/qr_factor/1024x64/f64/c"
  "target/qr/1024x64/f64/c"
  "target/lu/1024x64/c64/c"
  "target/lu/64x1024/f64/c"
  "target/householder_apply/1024x64/f64/c"
)
if [[ -n "${P371_CELLS_F:-}" ]]; then
    read -r -a F_BASE <<<"$P371_CELLS_F"
fi
if [[ -n "${P371_CELLS_C:-}" ]]; then
    read -r -a C_BASE <<<"$P371_CELLS_C"
fi

run_suite() {
    local arm=$1 threads=$2 suite=$3 round=$4
    shift 4
    local checkout label rc=0
    if [[ "$arm" == "before" ]]; then
        checkout=$BEFORE
    else
        checkout=$AFTER
    fi
    label="p371.1-518-${arm}-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
    local -a cell_args=()
    local c
    for c in "$@"; do
        cell_args+=(--cells "${c}/${threads}")
    done
    local -a cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" "$suite" --vendor openblas --checkout "$checkout" --upstream "$UP" "${cell_args[@]}" --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    echo "record_run: label=$label threads=$threads suite=$suite cells=${#@} cmd=${cmd[*]}"
    if [[ "$threads" == "16" ]]; then
        (cd "$H" && "${cmd[@]}") || rc=$?
    else
        (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    fi
    echo "record_run: label=$label rc=$rc"
    return $rc
}

# Remaining ABBA work in continuation order: C before r2 (F before r2 already
# completed in 10083), then round 3 before/after for both suites.
ITEMS=(
  "before:2:c"
  "before:3:f"
  "before:3:c"
  "after:3:f"
  "after:3:c"
)

threads=16
rc=0
printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tround\tlabel\ttime_limit\tstarted_at\n' \
    > "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
for item in "${ITEMS[@]}"; do
    IFS=: read -r arm round letter <<<"$item"
    if [[ "$letter" == "f" ]]; then
        suite=p371-518-f
        cells=("${F_BASE[@]}")
    else
        suite=p371-518-c
        cells=("${C_BASE[@]}")
    fi
    if [[ "$REHEARSAL" != "1" ]]; then
        evo2_idle_gate "$H" "$allocated_cpus" python3
    fi
    label="p371.1-518-${arm}-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
    printf 'measure\tp371-518-%s-%st\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "${suite##*-}" "$threads" "${SLURM_JOB_ID:-manual}" "$arm" "$suite" \
        "$threads" "$round" "$label" "${SLURM_TIMELIMIT:-01:00:00}" \
        "$(date -Iseconds)" >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    run_suite "$arm" "$threads" "$suite" "$round" "${cells[@]}" || { rc=$?; break; }
done

echo "p371.1 r3 cell done threads=$threads job=${SLURM_JOB_ID:-unset} rc=$rc"
if [[ "$REHEARSAL" != "1" ]]; then
    if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
        echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
        exit 2
    fi
fi
exit "$rc"

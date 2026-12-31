#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:05:00
# One-cell 8T rehearsal for p411.1-518-d357ce4c: LU n=512, f64, F, 8T.
# Same 8T recorder placement as run.sbatch (observer on 8-15, measured on 0-7).
cd "$SLURM_SUBMIT_DIR"
set -euo pipefail

W="$SLURM_SUBMIT_DIR"
S=${P411_SLOT_DIR:-$HOME/projects/workers/evo-w13/p411.1-518-d357ce4c}
H=$S/harness
T=$S/toolkit
BEFORE=$S/colmat-before
UP=$S/upstream-faer
PROFILE=evo2-zen5-16c-smt-off

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export TMPDIR=${TMPDIR:-$S/tmp}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$S/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$TMPDIR" "$W/rehearsal"

source "$H/scripts/evo2/common.sh"
evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu /
evo2_check_power_state / before
profile=$(evo2_detect_profile /)
allocated_cpus=$(evo2_read_allocated_cpus /)
# Observer CPUs outside the 8T measured set 0-7 (the other L3 domain).
observer_cpus=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
cpu_mhz=$(awk '/^cpu MHz/{print $4; exit}' /proc/cpuinfo)

echo "p411.1 rehearsal init: job=${SLURM_JOB_ID:-unset} host=$(hostname) nproc=$(nproc) mhz=$cpu_mhz profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer_cpus harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"

suite=p411-518-8t-f
label="p411.1-518-before-${suite}-8t-rehearsal-j${SLURM_JOB_ID:-manual}"
evo2_idle_gate "$H" "$allocated_cpus" python3
suite_dir="$H/data/results/$PROFILE/$suite"
mkdir -p "$suite_dir" "$W/rehearsal/$suite"
before_list="$W/rehearsal/.before-${SLURM_JOB_ID:-manual}.txt"
after_list="$W/rehearsal/.after-${SLURM_JOB_ID:-manual}.txt"
ls -1d "$suite_dir"/*/ 2>/dev/null | LC_ALL=C sort > "$before_list" || true
started_at=$(date -Iseconds)
cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" "$suite" \
    --vendor openblas --checkout "$BEFORE" --upstream "$UP" \
    --cells target/lu/512/f64/f/8 --engines colmat,faer,lapack-openblas \
    --reps 5 --aa 3 --prime-ms 250 --label "$label" \
    --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
cmd=(taskset -c "$observer_cpus" "${cmd[@]}")
echo "rehearsal record_run: label=$label cmd=${cmd[*]}"
rc=0
(cd "$H" && "${cmd[@]}") || rc=$?
ended_at=$(date -Iseconds)
ls -1d "$suite_dir"/*/ 2>/dev/null | LC_ALL=C sort > "$after_list" || true
while IFS= read -r nd; do
    [[ -n "$nd" ]] || continue
    cp -a "$nd" "$W/rehearsal/$suite/"
done < <(LC_ALL=C comm -13 "$before_list" "$after_list" || true)
rm -f "$before_list" "$after_list"
echo "rehearsal record_run: label=$label rc=$rc started=$started_at ended=$ended_at"
if [[ "$rc" -ne 0 ]]; then
    echo "ERROR: rehearsal record_run failed rc=$rc" >&2
    exit "$rc"
fi
evo2_check_power_state / after
echo "p411.1 rehearsal done: job=${SLURM_JOB_ID:-unset}"

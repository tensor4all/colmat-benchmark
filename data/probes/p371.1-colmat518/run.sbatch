#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:45:00
# One p371.1 evo2 perf job: `build` or one measurement `cell`
# (arm, family, shape, dtype, order, threads, regime, slug).
# Results stay under ~/work/p371.1/ on evo2. colmat-rs#518 cells only.
set -euo pipefail

W=${P371_WORK_DIR:-$HOME/work/p371.1}
H=$W/harness
T=$W/toolkit
BEFORE=$W/extern/colmat-before
AFTER=$W/extern/colmat-after
UP=$W/extern/upstream-faer
PROFILE=evo2-zen5-16c-smt-off
BEFORE_SHA=f62ce33db86be6751e3e5af2af8f556543c341da
AFTER_SHA=7701004debc4cb07f4a84b6b1e54ab06057e4c37
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=307a1145dfaae60219dbd0753673a5ae183da1f8
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/compare"

source "$H/scripts/evo2/common.sh"

mode=$1
shift
evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu /
evo2_check_power_state / before
profile=$(evo2_detect_profile /)
allocated_cpus=$(evo2_read_allocated_cpus /)
observer=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)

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
}

echo "p371.1 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

# family|shape|dtype|order|regime|slug
SPECS=(
  "householder_apply|1024x64|f64|f|target|householder_apply-f64-f-1024x64"
  "qr|1024x64|f64|f|target|qr-f64-f-1024x64"
  "lu|1024x64|c64|f|target|lu-c64-f-1024x64"
  "lu|64x1024|f64|f|target|lu-f64-f-64x1024"
  "svd_values|512|c64|f|target|svd_values-c64-f-512"
  "eigh|64|f64|f|target|eigh-f64-f-64"
  "qr_factor|1024x64|f64|c|target|qr_factor-f64-c-1024x64"
  "qr|1024x64|f64|c|target|qr-f64-c-1024x64"
  "lu|1024x64|c64|c|target|lu-c64-c-1024x64"
  "lu|64x1024|f64|c|target|lu-f64-c-64x1024"
  "householder_apply|1024x64|f64|c|target|householder_apply-f64-c-1024x64"
  "gemm|64x64x64|f64|f|gemm-tiny|gemm-f64-f-64x64x64"
  "gemm|32x32x32|c64|f|gemm-tiny|gemm-c64-f-32x32x32"
)

run_record() {
    local label=$1 threads=$2 suite=$3 family=$4 shape=$5 dtype=$6 order=$7 regime=$8 checkout=$9
    local -a cmd=(python3 scripts/record_run.py "$PROFILE" "$suite" --checkout "$checkout" --upstream "$UP" --families "$family" --regimes "$regime" --shapes "$shape" --dtypes "$dtype" --threads "$threads" --engines colmat,faer --reps 5 --aa 3 --prime-ms 250 --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    echo "record_run: label=$label threads=$threads cmd=${cmd[*]}"
    local rc=0
    if [[ "$threads" == "16" ]]; then
        (cd "$H" && "${cmd[@]}") || rc=$?
    else
        (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    fi
    echo "record_run: label=$label rc=$rc"
    return $rc
}

rc=0
if [[ "$mode" == "build" ]]; then
    source "$H/scripts/evo2/common.sh"
    evo2_idle_gate "$H" "$allocated_cpus" python3
    build_arm() {
        local rev=$1 repo=$2
        local out="$W/build/pin-none-${rev:0:12}.env"
        echo "build: rev=$rev vendor=none"
        BENCH_VENDOR=none BENCH_FEATURES="" \
            "$H/scripts/build_for_faer_rev.sh" --checkout "$repo" --upstream "$UP" \
            --vendor none --out "$out" --bin fbench --target-profile "$PROFILE"
        local bindir
        bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$out")
        echo "build: binary=$bindir/fbench sha256=$(sha256sum "$bindir/fbench" | awk '{print $1}')"
        "$bindir/fbench" info --threads 1 > "$W/build/fbench-info-none-${rev:0:12}.txt"
        head -5 "$W/build/fbench-info-none-${rev:0:12}.txt"
    }
    build_arm "$BEFORE_SHA" "$BEFORE"
    build_arm "$AFTER_SHA" "$AFTER"

    # Representative correctness check for every spec at 4T on both revisions.
    verify_specs() {
        local envf=$1 threads=$2
        local bindir
        bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf")
        for spec in "${SPECS[@]}"; do
            IFS='|' read -r family shape dtype order regime slug <<<"$spec"
            echo "verify: $(basename "$envf") family=$family shape=$shape dtype=$dtype order=$order threads=$threads"
            FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
                "$bindir/fbench" verify --threads "$threads" --n "$shape" --dtype "$dtype" \
                --family "$family" --regime "$regime" --rows colmat,faer
        done
    }
    verify_specs "$W/build/pin-none-${BEFORE_SHA:0:12}.env" 4
    verify_specs "$W/build/pin-none-${AFTER_SHA:0:12}.env" 4
    python3 - "$W" "$BEFORE_SHA" "$AFTER_SHA" "$FAER_SHA" "$H" "$T" <<'PY'
import json, pathlib, subprocess, sys
w, before, after, faer, h, t = sys.argv[1:]
def rev(p): return subprocess.check_output(['git','-C',p,'rev-parse','HEAD'], text=True).strip()
out = {
    'campaign': 'p371.1-colmat518',
    'colmat_before': before,
    'colmat_after': after,
    'upstream_faer': faer,
    'harness': rev(h),
    'toolkit': rev(t),
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'slurm_job_id': __import__('os').environ.get('SLURM_JOB_ID'),
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json', out)
PY
    echo "p371.1 build done job=${SLURM_JOB_ID:-unset}"
else
    arm=$1 family=$2 shape=$3 dtype=$4 order=$5 threads=$6 regime=$7 slug=$8
    suite="p371-518-$order"
    evo2_check_power_state / before
    evo2_idle_gate "$H" "$allocated_cpus" python3
    rc=0
    if [[ "$arm" == "before" ]]; then
        checkout=$BEFORE
        label="p371.1-518-before-${slug}-${threads}t-j${SLURM_JOB_ID}"
    elif [[ "$arm" == "after" ]]; then
        checkout=$AFTER
        label="p371.1-518-after-${slug}-${threads}t-j${SLURM_JOB_ID}"
    else
        echo "ERROR: unknown arm $arm" >&2
        exit 2
    fi
    run_record "$label" "$threads" "$suite" "$family" "$shape" "$dtype" "$order" "$regime" "$checkout" || rc=$?
    if [[ "$arm" == "after" && $rc -eq 0 ]]; then
        if [[ -z "${P371_BEFORE_JOB:-}" ]]; then
            echo "ERROR: P371_BEFORE_JOB is unset for after cell" >&2
            rc=2
        else
            bpat="p371.1-518-before-${slug}-${threads}t-j${P371_BEFORE_JOB}"
            mapfile -t bdirs < <(find "$H/data/results/$PROFILE/$suite" -maxdepth 1 -type d -name "*${bpat}*")
            mapfile -t cdirs < <(find "$H/data/results/$PROFILE/$suite" -maxdepth 1 -type d -name "*${label}*")
            if [[ ${#bdirs[@]} -eq 1 && ${#cdirs[@]} -eq 1 ]]; then
                python3 "$H/scripts/candidate_compare.py" \
                    --baseline "${bdirs[0]}" --candidate "${cdirs[0]}" \
                    --checkout "$AFTER" --json "$W/compare/$SLURM_JOB_ID.compare.json" || rc=$?
            else
                echo "ERROR: expected one before and one after run dir; got ${#bdirs[@]} and ${#cdirs[@]}" >&2
                rc=2
            fi
        fi
    fi
    echo "p371.1 cell done arm=$arm family=$family shape=$shape dtype=$dtype order=$order threads=$threads job=${SLURM_JOB_ID:-unset} rc=$rc"
fi

if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
    echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

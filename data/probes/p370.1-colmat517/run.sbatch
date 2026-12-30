#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 00:45:00
# One p370.1 evo2 perf job: `build` or one measurement `cell` (arm, shape, threads).
# Results stay under ~/work/p370.1-colmat517/ on evo2. colmat-rs#517 cells only.
set -euo pipefail

W=${P370_WORK_DIR:-$HOME/work/p370.1-colmat517}
H=$W/harness
T=$W/toolkit
BEFORE=$W/extern/colmat-before
AFTER=$W/extern/colmat-after
UP=$W/extern/upstream-faer
PROFILE=evo2-zen5-16c-smt-off
SUITE=p370-517-f
BEFORE_SHA=f62ce33db86be6751e3e5af2af8f556543c341da
AFTER_SHA=11e70abe707b26c526d32b14992db2d097bde273
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1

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
    [[ "$got" == "307a1145dfaae60219dbd0753673a5ae183da1f8" ]] || { echo "ERROR: harness $got != 307a1145" >&2; exit 2; }
    got=$(git -C "$T" rev-parse HEAD)
    [[ "$got" == "4d1ddd57e37a5748c0761515bbd9e92e73308748" ]] || { echo "ERROR: toolkit $got != 4d1ddd57" >&2; exit 2; }
    [[ $(git -C "$AFTER" merge-base "$BEFORE_SHA" "$AFTER_SHA") == "$BEFORE_SHA" ]] || { echo "ERROR: before is not merge-base with after" >&2; exit 2; }
}

echo "p370.1 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

run_record() {
    local label=$1 threads=$2 checkout=$3 shape=$4
    local -a cmd=(python3 scripts/record_run.py "$PROFILE" "$SUITE" --vendor openblas --checkout "$checkout" --upstream "$UP" --families triangular_solve --regimes target --shapes "$shape" --dtypes f64 --threads "$threads" --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    echo "record_run: label=$label threads=$threads cmd=${cmd[*]}"
    local rc=0
    (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    echo "record_run: label=$label rc=$rc"
    return $rc
}

rc=0
if [[ "$mode" == "build" ]]; then
    source "$H/scripts/evo2/common.sh"
    evo2_idle_gate "$H" "$allocated_cpus" python3
    build_arm() {
        local rev=$1 repo=$2
        local vendor=openblas features=fbench/link-openblas
        local out="$W/build/pin-${vendor}-${rev:0:12}.env"
        echo "build: rev=$rev vendor=$vendor features=$features"
        BENCH_VENDOR="$vendor" BENCH_FEATURES="$features" \
            "$H/scripts/build_for_faer_rev.sh" --checkout "$repo" --upstream "$UP" \
            --vendor "$vendor" --out "$out" --bin fbench --target-profile "$PROFILE"
        local bindir
        bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$out")
        echo "build: binary=$bindir/fbench sha256=$(sha256sum "$bindir/fbench" | awk '{print $1}')"
        "$bindir/fbench" info --threads 1 > "$W/build/fbench-info-${vendor}-${rev:0:12}.txt"
        head -5 "$W/build/fbench-info-${vendor}-${rev:0:12}.txt"
    }
    build_arm "$BEFORE_SHA" "$BEFORE"
    build_arm "$AFTER_SHA" "$AFTER"

    verify_one() {
        local envf=$1 threads=$2 shape=$3 order=$4 rows=$5
        local bindir
        bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf")
        echo "verify: $(basename "$envf") family=triangular_solve shape=$shape threads=$threads order=$order rows=$rows"
        FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads "$threads" --n "$shape" --dtype f64 \
            --family triangular_solve --regime target --rows "$rows"
    }
    verify_one "$W/build/pin-openblas-${BEFORE_SHA:0:12}.env" 4 1024 f colmat,faer,lapack-openblas
    verify_one "$W/build/pin-openblas-${AFTER_SHA:0:12}.env" 4 1024 f colmat,faer,lapack-openblas
    python3 - "$W" "$BEFORE_SHA" "$AFTER_SHA" "$FAER_SHA" "$H" "$T" <<'PY'
import json, pathlib, subprocess, sys
w, before, after, faer, h, t = sys.argv[1:]
def rev(p): return subprocess.check_output(['git','-C',p,'rev-parse','HEAD'], text=True).strip()
out = {
    'campaign': 'p370.1-colmat517',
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
    echo "p370.1 build done job=${SLURM_JOB_ID:-unset}"
else
    arm=$1; shape=$2; threads=$3
    evo2_check_power_state / before
    evo2_idle_gate "$H" "$allocated_cpus" python3
    rc=0
    if [[ "$arm" == "before" ]]; then
        checkout=$BEFORE
        label="p370.1-517-before-${shape}-${threads}t-j${SLURM_JOB_ID}"
    elif [[ "$arm" == "after" ]]; then
        checkout=$AFTER
        label="p370.1-517-after-${shape}-${threads}t-j${SLURM_JOB_ID}"
    else
        echo "ERROR: unknown arm $arm" >&2
        exit 2
    fi
    run_record "$label" "$threads" "$checkout" "$shape" || rc=$?
    if [[ "$arm" == "after" && $rc -eq 0 ]]; then
        if [[ -z "${P370_BEFORE_JOB:-}" ]]; then
            echo "ERROR: P370_BEFORE_JOB is unset for after cell" >&2
            rc=2
        else
            bpat="p370.1-517-before-${shape}-${threads}t-j${P370_BEFORE_JOB}"
            mapfile -t bdirs < <(find "$H/data/results/$PROFILE/$SUITE" -maxdepth 1 -type d -name "*${bpat}*")
            mapfile -t cdirs < <(find "$H/data/results/$PROFILE/$SUITE" -maxdepth 1 -type d -name "*${label}*")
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
    echo "p370.1 cell done arm=$arm shape=$shape threads=$threads job=${SLURM_JOB_ID:-unset} rc=$rc"
fi

if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
    echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

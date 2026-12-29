#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:45:00
# One p223.3 evo2 perf job: `build` or one measurement `cell`.
# Results stay under ~/work/p223.3-82/ on evo2. colmat-rs#82 cells only.
set -euo pipefail

W=${P223_WORK_DIR:-$HOME/work/p223.3-82}
H=$W/harness
T=$W/toolkit
CAND=$W/extern/colmat-candidate
UP=$W/extern/upstream-faer
PROFILE=evo2-zen5-16c-smt-off
CAND_SHA=ab8af9df84e730a7fffcbe39fb53e5db096a528d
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
    got=$(git -C "$CAND" rev-parse HEAD)
    [[ "$got" == "$CAND_SHA" ]] || { echo "ERROR: candidate $got != $CAND_SHA" >&2; exit 2; }
    got=$(git -C "$UP" rev-parse HEAD)
    [[ "$got" == "$FAER_SHA" ]] || { echo "ERROR: upstream $got != $FAER_SHA" >&2; exit 2; }
}

echo "p223.3 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

run_record() {
    local label=$1 threads=$2; shift 2
    local -a cmd=(python3 scripts/record_run.py "$PROFILE" "$@" --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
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
        local rev=$1 repo=$2 vendor=$3 features=$4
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
    build_arm "$CAND_SHA" "$CAND" openblas fbench/link-openblas
    build_arm "$CAND_SHA" "$CAND" mkl fbench/link-mkl

    # Representative correctness check per built arm (full verify runs in each cell).
    verify_one() {
        local envf=$1 fams=$2 shape=$3 threads=$4 order=$5 rows=$6
        local bindir
        bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf")
        echo "verify: $(basename "$envf") family=$fams shape=$shape threads=$threads order=$order rows=$rows"
        FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads "$threads" --n "$shape" --dtype f64 \
            --family "$fams" --regime linalg-tall --rows "$rows"
    }
    verify_one "$W/build/pin-openblas-${CAND_SHA:0:12}.env" qr_factor,qr 4096x256 4 f colmat,faer,lapack-openblas
    verify_one "$W/build/pin-mkl-${CAND_SHA:0:12}.env" qr_factor,qr 4096x256 4 f colmat,faer,lapack-mkl
    python3 - "$W" "$CAND_SHA" "$FAER_SHA" "$H" "$T" <<'PY'
import json, pathlib, subprocess, sys
w, cand, faer, h, t = sys.argv[1:]
def rev(p): return subprocess.check_output(['git','-C',p,'rev-parse','HEAD'], text=True).strip()
out = {
    'campaign': 'p223.3-colmat-82',
    'colmat_candidate': cand,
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
    echo "p223.3 build done job=${SLURM_JOB_ID:-unset}"
else
    kind=$1; shape=$2; threads=$3
    evo2_check_power_state / before
    evo2_idle_gate "$H" "$allocated_cpus" python3
    rc=0
    if [[ "$kind" == "82-mkl" || "$kind" == "82-openblas" ]]; then
        vendor=${kind#82-}
        suite="p223-82-${vendor}"
        label="p223.3-82-${vendor}-${shape}-${threads}t-j${SLURM_JOB_ID}"
        evo2_idle_gate "$H" "$allocated_cpus" python3
        run_record "$label" "$threads" "$suite" \
            --vendor "$vendor" --checkout "$CAND" --upstream "$UP" \
            --families qr_factor,qr --regimes linalg-tall --shapes "$shape" \
            --dtypes f64 --threads "$threads" --reps 5 --aa 3 --prime-ms 250 || rc=$?
    else
        echo "ERROR: unknown cell kind $kind" >&2
        exit 2
    fi
    echo "p223.3 cell done kind=$kind shape=$shape threads=$threads job=${SLURM_JOB_ID:-unset} rc=$rc"
fi

if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
    echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

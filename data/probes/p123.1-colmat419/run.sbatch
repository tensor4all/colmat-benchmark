#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:59:00
# One p123.1 evo2 perf job: `build`, or `cellset <threads>` running every B2 and
# LU/Cholesky guard cell of that thread count sequentially in the same job.
# Results stay under ~/work/p123.1-colmat419/ on evo2. colmat-rs#419 acceptance only.
set -euo pipefail

W=${P123_WORK_DIR:-$HOME/work/p123.1-colmat419}
H=$W/harness
T=$W/toolkit
CAND=$W/colmat-rs
UP=$W/upstream-faer
PROFILE=evo2-zen5-16c-smt-off
CAND_SHA=f62ce33db86be6751e3e5af2af8f556543c341da
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=307a1145dfaae60219dbd0753673a5ae183da1f8
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-16}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_WAIT=${PINNED_WAIT:-30}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/results"

source "$H/scripts/evo2/common.sh"

mode=${1:?mode required}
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
    got=$(git -C "$H" rev-parse HEAD)
    [[ "$got" == "$HARNESS_SHA" ]] || { echo "ERROR: harness $got != $HARNESS_SHA" >&2; exit 2; }
    got=$(git -C "$T" rev-parse HEAD)
    [[ "$got" == "$TOOLKIT_SHA" ]] || { echo "ERROR: toolkit $got != $TOOLKIT_SHA" >&2; exit 2; }
    got=$(git -C "$CAND" rev-parse HEAD)
    [[ "$got" == "$CAND_SHA" ]] || { echo "ERROR: colmat $got != $CAND_SHA" >&2; exit 2; }
    got=$(git -C "$UP" rev-parse HEAD)
    [[ "$got" == "$FAER_SHA" ]] || { echo "ERROR: upstream $got != $FAER_SHA" >&2; exit 2; }
}

measured_cpus_for_threads() {
    case "$1" in
        1) printf '%s\n' "0" ;;
        4) printf '%s\n' "0-3" ;;
        *) echo "ERROR: no measured CPU set for ${1}T in profile $PROFILE" >&2; return 2 ;;
    esac
}

run_b2_cell() {
    local grid=$1 out_dir=$2
    shift 2
    # shellcheck disable=SC1090
    source "$W/build/pin-none-${CAND_SHA:0:12}.env"
    local bin="$BIN_DIR/probe_b2_stride"
    [[ -x "$bin" ]] || { echo "ERROR: missing $bin" >&2; return 2; }
    evo2_resolve_placement "$H" "$profile" python3
    export PINNED_PLACEMENT
    local measured cell_rc=0
    measured=$(measured_cpus_for_threads 1)
    evo2_idle_gate "$H" "$measured" python3
    evo2_check_power_state / pre-run
    echo "p123.1 b2 start: grid=$grid out=$out_dir binary=$bin placement=$PINNED_PLACEMENT args=$*"
    (cd "$H" && taskset -c "$observer" python3 scripts/probe_b2_stride.py \
        --grid "$H/$grid" --profile "$PROFILE" --out "$out_dir" \
        --slurm-job-id "$SLURM_JOB_ID" --binary "$bin" \
        --colmat-rev "$CAND_SHA" --target-cpu default "$@") || cell_rc=$?
    echo "p123.1 b2 done grid=$grid out=$out_dir job=$SLURM_JOB_ID rc=$cell_rc"
    return "$cell_rc"
}

run_guard_cell() {
    local family=$1 shape=$2 threads=$3
    local measured cell_rc=0 label
    measured=$(measured_cpus_for_threads "$threads")
    evo2_idle_gate "$H" "$measured" python3
    evo2_check_power_state / pre-run
    label="p123.1-419-${family}-${shape}-${threads}t-j${SLURM_JOB_ID}"
    echo "p123.1 guard start: family=$family shape=$shape threads=$threads label=$label"
    (cd "$H" && taskset -c "$observer" python3 scripts/record_run.py "$PROFILE" p123-419-guards \
        --checkout "$CAND" --upstream "$UP" --regimes guards \
        --families "$family" --shapes "$shape" --dtypes f64 --threads "$threads" \
        --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
        --label "$label" --job-id "$SLURM_JOB_ID" --no-publish --allow-local-commits) || cell_rc=$?
    echo "p123.1 guard done family=$family shape=$shape threads=$threads job=$SLURM_JOB_ID rc=$cell_rc"
    return "$cell_rc"
}

echo "p123.1 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

rc=0
if [[ "$mode" == "build" ]]; then
    out="$W/build/pin-none-${CAND_SHA:0:12}.env"
    "$H/scripts/build_for_faer_rev.sh" --checkout "$CAND" --upstream "$UP" \
        --vendor none --out "$out" --bin fbench --bin probe_b2_stride --target-profile "$PROFILE"
    # shellcheck disable=SC1090
    source "$out"
    [[ -x "$BIN_DIR/fbench" ]] || { echo "ERROR: missing $BIN_DIR/fbench" >&2; exit 2; }
    [[ -x "$BIN_DIR/probe_b2_stride" ]] || { echo "ERROR: missing $BIN_DIR/probe_b2_stride" >&2; exit 2; }
    sha256sum "$BIN_DIR/fbench" "$BIN_DIR/probe_b2_stride" > "$W/build/binaries.sha256"
    "$BIN_DIR/fbench" info --threads 1 > "$W/build/fbench-info.txt" || true
    python3 "$H/scripts/probe_b2_stride.py" --grid "$H/benchmarks/probes/b2-stride/B2-trsm-upanel-234.yaml" --profile "$PROFILE" --dry-run > "$W/build/b2-upanel-plan.txt"
    python3 "$H/scripts/probe_b2_stride.py" --grid "$H/benchmarks/probes/b2-stride/B2-stride-270.yaml" --profile "$PROFILE" --dry-run > "$W/build/b2-stride-plan.txt"
    python3 - "$W" "$CAND_SHA" "$FAER_SHA" "$HARNESS_SHA" "$TOOLKIT_SHA" <<'PY'
import json, os, pathlib, subprocess, sys
w, cand, faer, harness, toolkit = sys.argv[1:]
def rev(p):
    return subprocess.check_output(['git', '-C', p, 'rev-parse', 'HEAD'], text=True).strip()
bin_dir = None
for line in pathlib.Path(w, 'build', f'pin-none-{cand[:12]}.env').read_text().splitlines():
    if line.startswith('BIN_DIR='):
        bin_dir = line.split('=', 1)[1].strip().strip("'\"")
out = {
    'campaign': 'p123.1-colmat419',
    'colmat': cand,
    'upstream_faer': faer,
    'harness': harness,
    'toolkit': toolkit,
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'bin_dir': bin_dir,
    'binaries_sha256': pathlib.Path(w, 'build', 'binaries.sha256').read_text().splitlines(),
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json', out)
PY
    echo "p123.1 build done job=${SLURM_JOB_ID:-unset}"
elif [[ "$mode" == "cellset" ]]; then
    threads=${1:?threads required}
    shift
    measured_cpus_for_threads "$threads" >/dev/null
    echo "p123.1 cellset start: threads=$threads cells=$*"
    for spec in "$@"; do
        IFS='|' read -r -a f <<< "$spec"
        kind=${f[0]:-}
        cell_rc=0
        case "$kind" in
            b2)
                [[ ${#f[@]} -ge 3 ]] || { echo "ERROR: bad b2 spec '$spec'" >&2; exit 2; }
                grid=${f[1]}
                out_dir=${f[2]}
                extra=("${f[@]:3}")
                ( run_b2_cell "$grid" "$out_dir" "${extra[@]}" ) || cell_rc=$?
                ;;
            guard)
                [[ ${#f[@]} -eq 4 ]] || { echo "ERROR: bad guard spec '$spec'" >&2; exit 2; }
                [[ "${f[3]}" == "$threads" ]] || { echo "ERROR: guard spec '$spec' is not in the ${threads}T cellset" >&2; exit 2; }
                ( run_guard_cell "${f[1]}" "${f[2]}" "${f[3]}" ) || cell_rc=$?
                ;;
            *)
                echo "ERROR: unknown cell spec '$spec'" >&2
                exit 2
                ;;
        esac
        if [[ $cell_rc -ne 0 ]]; then
            echo "p123.1 cellset cell failed: spec=$spec rc=$cell_rc" >&2
            rc=$cell_rc
        fi
    done
    echo "p123.1 cellset done: threads=$threads rc=$rc"
else
    echo "ERROR: unknown mode $mode" >&2
    exit 2
fi

if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
    echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

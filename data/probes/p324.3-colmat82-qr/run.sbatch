#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:45:00
# p324.3 evo2 perf job: colmat-rs#82 qr_factor 4096x256 f64 F, 1/4/8T, MKL arm.
# colmat-rs main = 1e5771e63b0e86a581743ff19c12836ff6454781 (after #518 / colmat 0.37.2)
# upstream faer  = 0539947ffb757a739d7e703a7d2fa0c792a909c1 (faer-v0.24.4)
# Modes: build | cell | (P324_REHEARSE=1 for the local evo rehearsal).
cd "$SLURM_SUBMIT_DIR"
set -euo pipefail

W="$SLURM_SUBMIT_DIR"
S=${P324_SLOT_DIR:-$HOME/projects/workers/evo-w12/p324.3-colmat82-qr}
H=$S/harness
T=$S/toolkit
COL=$S/colmat
UP=$S/upstream-faer
PROFILE=${P324_PROFILE:-evo2-zen5-16c-smt-off}
SUITE=${P324_SUITE:-p324-82-qr-mkl}
REHEARSE=${P324_REHEARSE:-0}
COL_SHA=1e5771e63b0e86a581743ff19c12836ff6454781
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=69f26d08c64947c4faadda122f41af7881ad0bbc
TOOLKIT_SHA=6184315c529b7661fc01479972c6ab5035bcf428

export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export CAMPAIGN_JOB_CLASS=A
export TMPDIR="$S/tmp"
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_WAIT=${PINNED_WAIT:-30}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$TMPDIR" "$W/logs" "$W/build" "$W/cells" "$W/runs"

mode=${1:?mode required}
shift || true
case "$mode" in build|cell) ;; *) echo "ERROR: mode must be build or cell (got '$mode')" >&2; exit 2 ;; esac

if [[ "$REHEARSE" == "1" ]]; then
    export FBENCH_ALLOW_BOOST=1 PINNED_MAX_BUSY=1.0 PINNED_IDLE_SECONDS=1
    allocated_cpus=""
    observer_cpus=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
else
    source "$H/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu /
    evo2_check_power_state / before
    PROFILE=$(evo2_detect_profile /)
    allocated_cpus=$(evo2_read_allocated_cpus /)
    observer_cpus=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
fi
cpu_mhz=$(awk '/^cpu MHz/{print $4; exit}' /proc/cpuinfo)
[[ -n "$cpu_mhz" ]] || cpu_mhz=0

check_revs() {
    local got repo
    got=$(git -C "$COL" rev-parse HEAD)
    [[ "$got" == "$COL_SHA" ]] || { echo "ERROR: colmat $got != $COL_SHA" >&2; exit 2; }
    got=$(git -C "$UP" rev-parse HEAD)
    [[ "$got" == "$FAER_SHA" ]] || { echo "ERROR: upstream $got != $FAER_SHA" >&2; exit 2; }
    got=$(git -C "$H" rev-parse HEAD)
    [[ "$got" == "$HARNESS_SHA" ]] || { echo "ERROR: harness $got != $HARNESS_SHA" >&2; exit 2; }
    got=$(git -C "$T" rev-parse HEAD)
    [[ "$got" == "$TOOLKIT_SHA" ]] || { echo "ERROR: toolkit $got != $TOOLKIT_SHA" >&2; exit 2; }
    for repo in "$COL" "$UP" "$H" "$T"; do
        [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: $repo has tracked modifications" >&2; exit 2; }
    done
}

echo "p324.3 init: job=${SLURM_JOB_ID:-manual} mode=$mode rehearse=$REHEARSE host=$(hostname) nproc=$(nproc) mhz=$cpu_mhz profile=$PROFILE allocated_cpus=$allocated_cpus observer_cpus=$observer_cpus suite=$SUITE harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

if [[ "$mode" == "build" ]]; then
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_idle_gate "$H" "$allocated_cpus" python3
    fi
    vendor=mkl
    features=fbench/link-mkl
    out="$W/build/pin-${vendor}-${COL_SHA:0:12}.env"
    echo "build: rev=$COL_SHA vendor=$vendor features=$features"
    BENCH_VENDOR="$vendor" BENCH_FEATURES="$features" \
        "$H/scripts/build_for_faer_rev.sh" --checkout "$COL" --upstream "$UP" \
        --vendor "$vendor" --out "$out" --bin fbench --target-profile "$PROFILE"
    bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$out")
    sha=$(sha256sum "$bindir/fbench" | awk '{print $1}')
    echo "build: binary=$bindir/fbench sha256=$sha"
    "$bindir/fbench" info --threads 1 > "$W/build/fbench-info-mkl.txt"
    head -5 "$W/build/fbench-info-mkl.txt"
    for t in 1 4 8; do
        echo "verify: threads=$t family=qr_factor shape=4096x256 dtype=f64 order=f regime=linalg-tall rows=colmat,lapack-mkl"
        FBENCH_ORDER=f FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads "$t" --n 4096x256 --dtype f64 \
            --family qr_factor --regime linalg-tall --rows colmat,lapack-mkl
    done
    python3 - "$W" "$H" "$T" "$COL" "$UP" "$COL_SHA" "$FAER_SHA" "$PROFILE" "$cpu_mhz" "$observer_cpus" <<'PY'
import hashlib, json, os, pathlib, subprocess, sys
w, h, t, col, up, col_sha, faer_sha, profile, mhz, observer = sys.argv[1:]
def git(p, *a):
    return subprocess.check_output(['git', '-C', p, *a], text=True).strip()
def sha(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
bin_path = f'{h}/target/faer-rev/{col_sha[:12]}-mkl/release/fbench'
info_lines = pathlib.Path(w, 'build', 'fbench-info-mkl.txt').read_text().splitlines()
out = {
    'campaign': 'p324.3-colmat82-qr',
    'colmat_sha': col_sha,
    'colmat_version': git(col, 'show', f'{col_sha}:faer/Cargo.toml').split('version = "')[1].split('"')[0],
    'upstream_faer_sha': faer_sha,
    'harness_sha': git(h, 'rev-parse', 'HEAD'),
    'toolkit_sha': git(t, 'rev-parse', 'HEAD'),
    'profile': profile,
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'cpu_mhz': float(mhz),
    'observer_cpus': observer,
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'slurm_job_class': os.environ.get('CAMPAIGN_JOB_CLASS'),
    'time_limit': os.environ.get('SLURM_TIMELIMIT'),
    'fbench_path': bin_path,
    'fbench_sha256': sha(bin_path),
    'fbench_info': info_lines,
    'rustc': subprocess.check_output(['rustc', '-vV'], text=True).strip(),
    'cargo': subprocess.check_output(['cargo', '-vV'], text=True).strip(),
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json', out['colmat_sha'], out['fbench_sha256'])
PY
    echo "p324.3 build done: job=${SLURM_JOB_ID:-manual} arm=$mode"
else
    suite_dir="$H/data/results/$PROFILE/$SUITE"
    mkdir -p "$suite_dir" "$W/runs/$SUITE"
    before_list="$W/cells/.before-${SLURM_JOB_ID:-manual}-${SUITE}.txt"
    after_list="$W/cells/.after-${SLURM_JOB_ID:-manual}-${SUITE}.txt"
    ls -1d "$suite_dir"/*/ 2>/dev/null | LC_ALL=C sort > "$before_list" || true
    threads_arg=${1:-1,4,8}
    label="p324.3-82-qr-mkl-${SUITE}-t${threads_arg//,/_}-j${SLURM_JOB_ID:-manual}"
    cells_tsv="$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    if [[ ! -f "$cells_tsv" ]]; then
        printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tround\tlabel\ttime_limit\tstarted_at\tended_at\trc\n' > "$cells_tsv"
    fi
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_idle_gate "$H" "$allocated_cpus" python3
    fi
    started_at=$(date -Iseconds)
    if [[ "$REHEARSE" == "1" ]]; then
        export P324_HARNESS="$H"
        cmd=(python3 "$W/rehearse_record.py" "$PROFILE" "$SUITE" \
            --vendor mkl --checkout "$COL" --upstream "$UP" \
            --engines colmat,lapack-mkl --threads "$threads_arg" \
            --reps 5 --aa 6 --prime-ms 250 --label "$label" \
            --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    else
        cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" "$SUITE" \
            --vendor mkl --checkout "$COL" --upstream "$UP" \
            --engines colmat,lapack-mkl --threads "$threads_arg" \
            --reps 5 --aa 6 --prime-ms 250 --label "$label" \
            --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    fi
    echo "record_run: label=$label threads=$threads_arg observer_taskset=$observer_cpus cmd=${cmd[*]}"
    rc=0
    (cd "$H" && taskset -c "$observer_cpus" "${cmd[@]}") || rc=$?
    ended_at=$(date -Iseconds)
    ls -1d "$suite_dir"/*/ 2>/dev/null | LC_ALL=C sort > "$after_list" || true
    dest="$W/runs/$SUITE"
    if [[ "$REHEARSE" == "1" ]]; then
        dest="$W/rehearsal/$SUITE"
        mkdir -p "$dest"
    fi
    while IFS= read -r nd; do
        [[ -n "$nd" ]] || continue
        cp -a "$nd" "$dest/"
        rm -rf -- "$nd"
    done < <(LC_ALL=C comm -13 "$before_list" "$after_list" || true)
    rm -f "$before_list" "$after_list"
    echo "record_run: label=$label rc=$rc started=$started_at ended=$ended_at"
    printf 'measure\tp324-82-qr-mkl\t%s\tmkl\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "${SLURM_JOB_ID:-manual}" "$SUITE" "$threads_arg" "aa6" "$label" \
        "${SLURM_TIMELIMIT:-unset}" "$started_at" "$ended_at" "$rc" >> "$cells_tsv"
    if [[ "$rc" -ne 0 ]]; then
        echo "ERROR: record_run failed for label=$label rc=$rc" >&2
        exit "$rc"
    fi
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_check_power_state / after
    fi
    echo "p324.3 cell done: job=${SLURM_JOB_ID:-manual} suite=$SUITE threads=$threads_arg"
fi

if [[ "$REHEARSE" != "1" ]]; then
    evo2_check_power_state / after
fi

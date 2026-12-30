#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:45:00
# One p376.2 evo2 perf job: `build` or one measurement `cell <threads>`.
# Each cell job runs n=512,1024,2048 for one thread count with before/after
# alternating ABBA in the same job: three rounds per arm (before, after, after,
# before, before, after).  Each ABBA item records one fbench run (colmat, faer,
# lapack-openblas) and one instrumented stage/digest probe run.
# Data and logs stay under ~/work/p376.2-colmat519/ on evo2; checkouts and
# cargo target dirs live inside the slot.
set -euo pipefail

W=${P376_WORK_DIR:-$HOME/work/p376.2-colmat519}
S=${P376_SLOT_DIR:-$HOME/projects/workers/evo-w13/p376.2-colmat519}
H=$W/harness
T=$S/toolkit
BEFORE=$S/colmat-before
AFTER=$S/colmat-after
UP=$S/upstream-faer
PROBE_BIN_BEFORE=$S/probe-target-before/release/svd-stage-probe
PROBE_BIN_AFTER=$S/probe-target-after/release/svd-stage-probe
PROFILE=evo2-zen5-16c-smt-off
SUITE=p376-519-svd-thin
BEFORE_SHA=f62ce33db86be6751e3e5af2af8f556543c341da
AFTER_SHA=2b2022165329d085d252799685661298edb0f731
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=1d7d4cc07fd983f59ea1246b919ebb716de8638e
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/cells" "$W/stage" "$W/dry"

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
    local repo
    for repo in "$BEFORE" "$AFTER" "$UP"; do
        [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: $repo has tracked modifications" >&2; exit 2; }
    done
}

echo "p376.2 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

run_record() {
    local label=$1 threads=$2 checkout=$3 shape=$4
    local -a cmd=(python3 scripts/record_run.py "$PROFILE" "$SUITE" --vendor openblas --checkout "$checkout" --upstream "$UP" --families svd_thin --regimes target --shapes "$shape" --dtypes f64 --threads "$threads" --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    echo "record_run: label=$label threads=$threads shape=$shape cmd=${cmd[*]}"
    local rc=0
    (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    echo "record_run: label=$label rc=$rc"
    return $rc
}

run_probe() {
    local label=$1 threads=$2 arm=$3 shape=$4
    local bin="$PROBE_BIN_BEFORE"
    [[ "$arm" == "after" ]] && bin="$PROBE_BIN_AFTER"
    local measured=""
    case "$threads" in
        1) measured=0 ;;
        2) measured=0-1 ;;
        3) measured=0-2 ;;
        4) measured=0-3 ;;
        8) measured=0-7 ;;
        *) echo "ERROR: bad threads $threads" >&2; return 2 ;;
    esac
    local log="$W/stage/${label}.tsv"
    local freq="$W/stage/${label}.freq.csv"
    taskset -c "$observer" python3 "$W/scripts/sample_freq.py" "$measured" "$freq" 0.1 &
    local spid=$!
    local rc=0
    taskset -c "$measured" "$bin" "$shape" "$threads" 5 1 > "$log" 2> "${log%.tsv}.err" || rc=$?
    kill "$spid" 2>/dev/null || true
    wait "$spid" 2>/dev/null || true
    echo "stage_probe: label=$label threads=$threads shape=$shape bin=$bin rc=$rc log=$log freq=$freq"
    return $rc
}

rc=0
if [[ "$mode" == "build" ]]; then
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
        echo "verify: $(basename "$envf") family=svd_thin shape=$shape threads=$threads order=$order rows=$rows"
        FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads "$threads" --n "$shape" --dtype f64 \
            --family svd_thin --regime target --rows "$rows"
    }
    verify_one "$W/build/pin-openblas-${BEFORE_SHA:0:12}.env" 1 512 f colmat,faer,lapack-openblas
    verify_one "$W/build/pin-openblas-${AFTER_SHA:0:12}.env" 1 512 f colmat,faer,lapack-openblas

    build_probe() {
        local name=$1 dir=$2 target=$3
        echo "probe build: name=$name dir=$dir target=$target"
        (
            cd "$dir"
            env -u RUSTFLAGS -u CARGO_ENCODED_RUSTFLAGS \
                CARGO_TARGET_DIR="$target" CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-8}" \
                cargo build --release
        )
        echo "probe build: name=$name binary=$target/release/svd-stage-probe sha256=$(sha256sum "$target/release/svd-stage-probe" | awk '{print $1}')"
    }
    build_probe before "$S/probe-before" "$S/probe-target-before"
    build_probe after "$S/probe-after" "$S/probe-target-after"

    # Sanity: before and after must produce bit-identical SVD outputs (digest) and
    # the instrumented stage counters must be nonzero.
    taskset -c 0 "$PROBE_BIN_BEFORE" 512 1 1 1 > "$W/build/sanity-before-512-1t.tsv"
    taskset -c 0 "$PROBE_BIN_AFTER" 512 1 1 1 > "$W/build/sanity-after-512-1t.tsv"
    taskset -c 0-3 "$PROBE_BIN_BEFORE" 512 4 1 1 > "$W/build/sanity-before-512-4t.tsv"
    taskset -c 0-3 "$PROBE_BIN_AFTER" 512 4 1 1 > "$W/build/sanity-after-512-4t.tsv"
    python3 - "$W" <<'PY'
import pathlib, sys
w = pathlib.Path(sys.argv[1])
def parse(p):
    dig = None
    stages = None
    for line in p.read_text().splitlines():
        f = line.split('\t')
        if f[0] == 'DIGEST':
            dig = f[4]
        elif f[0] == 'SAMPLE':
            stages = tuple(float(x) for x in f[4:7])
    return dig, stages
ok = True
for t in ('1t', '4t'):
    bd, bs = parse(w / 'build' / f'sanity-before-512-{t}.tsv')
    ad, as_ = parse(w / 'build' / f'sanity-after-512-{t}.tsv')
    print(f'sanity 512 {t}: before_digest={bd} after_digest={ad} match={bd==ad} before_stages={bs} after_stages={as_}')
    if bd is None or bd != ad:
        ok = False
    for label, st in (('before', bs), ('after', as_)):
        if st is None or not all(x > 0 for x in st):
            print(f'ERROR: {label} {t} stage counters not all positive: {st}')
            ok = False
if not ok:
    raise SystemExit('ERROR: probe sanity failed')
print('probe sanity ok')
PY

    python3 - "$W" "$S" "$BEFORE_SHA" "$AFTER_SHA" "$FAER_SHA" "$H" "$T" <<'PY'
import hashlib, json, pathlib, subprocess, sys, os
w, s, before, after, faer, h, t = [pathlib.Path(x) if i < 2 else x for i, x in enumerate(sys.argv[1:])]
def rev(p): return subprocess.check_output(['git','-C',str(p),'rev-parse','HEAD'], text=True).strip()
def sha(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
out = {
    'campaign': 'p376.2-colmat519',
    'colmat_before': before,
    'colmat_after': after,
    'upstream_faer': faer,
    'harness': rev(h),
    'toolkit': rev(t),
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'probe_before_sha256': sha(s / 'probe-target-before/release/svd-stage-probe'),
    'probe_after_sha256': sha(s / 'probe-target-after/release/svd-stage-probe'),
    'probe_source_sha256': sha(w / 'probe/main.rs'),
    'instrument_py_sha256': sha(w / 'instrument.py'),
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json', out)
PY
    echo "p376.2 build done job=${SLURM_JOB_ID:-unset}"
else
    threads=$1
    case "$threads" in
        1|2|3|4|8) ;;
        *) echo "ERROR: threads must be 1, 2, 3, 4 or 8, got '$threads'" >&2; exit 2 ;;
    esac
    evo2_check_power_state / before
    rc=0
    printf 'step\tcell_id\tjob_id\tarm\tshape\tthreads\tround\tlabel\tdependency\ttime_limit\tsubmitted_at\n' \
        > "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    for shape in 512 1024 2048; do
        for item in before:1 after:1 after:2 before:2 before:3 after:3; do
            arm=${item%%:*}
            round=${item##*:}
            if [[ "$arm" == "before" ]]; then
                checkout=$BEFORE
            else
                checkout=$AFTER
            fi
            label="p376.2-519-${arm}-${shape}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
            evo2_check_power_state / before
            evo2_idle_gate "$H" "$allocated_cpus" python3
            printf 'measure\tp376-519-%s-%st\t%s\t%s\t%s\t%s\t%s\t%s\t-\t%s\t%s\n' \
                "$shape" "$threads" "${SLURM_JOB_ID:-manual}" "$arm" "$shape" "$threads" \
                "$round" "$label" "${SLURM_TIMELIMIT:-00:45:00}" "$(date -Iseconds)" \
                >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
            run_record "$label" "$threads" "$checkout" "$shape" || { rc=$?; break 2; }
            evo2_check_power_state / before
            evo2_idle_gate "$H" "$allocated_cpus" python3
            printf 'stage\tp376-519-%s-%st\t%s\t%s\t%s\t%s\t%s\t%s\t-\t%s\t%s\n' \
                "$shape" "$threads" "${SLURM_JOB_ID:-manual}" "$arm" "$shape" "$threads" \
                "$round" "$label" "${SLURM_TIMELIMIT:-00:45:00}" "$(date -Iseconds)" \
                >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
            run_probe "$label" "$threads" "$arm" "$shape" || { rc=$?; break 2; }
        done
    done
    echo "p376.2 cell done threads=$threads job=${SLURM_JOB_ID:-unset} rc=$rc"
fi

if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
    echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

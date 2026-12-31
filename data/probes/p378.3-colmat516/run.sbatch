#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:15:00
# p378.3 evo2 perf job: build / cell <threshold> / rehearse <m> <n> <threshold>.
#
# colmat-rs#516 recursion_threshold sweep, 1T, f64 F order whole lu_in_place factorization:
#   before = 460d103b6dafff60850a99233decaecf7a1550cf (base)
#   after  = 2f16396586eb49a95a3a065826f73734696ce4cb (PR #516 head)
# Thresholds 8, 12, 16, 24, 32; shapes 38x8, 39x8, 34x16, 36x16, 39x16, 50x50,
# 64x64, 128x128; alignments page_start (start on 4 KiB page) and page_end
# (end on 4 KiB page).  Each cell job runs one threshold over all eight shapes
# and both alignments with before/after alternating ABBA in the same job (three
# rounds per arm: before, after, after, before, before, after).
# Results stay under ~/work/p378.3-colmat516/ on evo2; checkouts, probe targets
# and scratch builds stay inside the worker slot ~/projects/workers/evo-w16/p378.3-colmat516/.
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"

W=${P378_WORK_DIR:-$HOME/work/p378.3-colmat516}
S=${P378_SLOT_DIR:-$HOME/projects/workers/evo-w16/p378.3-colmat516}
H=$W/harness
T=$S/toolkit
BEFORE=$S/colmat-before
AFTER=$S/colmat-after
TRACE=$S/colmat-after-trace
UP=$S/upstream-faer
PROFILE=${P378_PROFILE:-evo2-zen5-16c-smt-off}
BEFORE_SHA=460d103b6dafff60850a99233decaecf7a1550cf
AFTER_SHA=2f16396586eb49a95a3a065826f73734696ce4cb
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=a5295a04167f058429b92d047168e0f8ea4c0345
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748
REHEARSE=${P378_REHEARSE:-0}

SHAPES=("38,8" "39,8" "34,16" "36,16" "39,16" "50,50" "64,64" "128,128")
THRESHOLDS=(8 12 16 24 32)
ALIGNMENTS=("page_start" "page_end")

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/cells" "$W/probe" "$W/trace"

check_revs() {
    local got repo
    local pairs=("$BEFORE:$BEFORE_SHA" "$AFTER:$AFTER_SHA" "$TRACE:$AFTER_SHA")
    local clean_repos=("$BEFORE" "$AFTER")
    if [[ "$REHEARSE" != "1" ]]; then
        pairs+=("$UP:$FAER_SHA" "$H:$HARNESS_SHA" "$T:$TOOLKIT_SHA")
        clean_repos+=("$UP" "$H" "$T")
    fi
    for pair in "${pairs[@]}"; do
        repo=${pair%%:*}
        want=${pair##*:}
        got=$(git -C "$repo" rev-parse HEAD)
        [[ "$got" == "$want" ]] || { echo "ERROR: $repo HEAD $got != $want" >&2; exit 2; }
    done
    [[ $(git -C "$AFTER" merge-base "$BEFORE_SHA" "$AFTER_SHA") == "$BEFORE_SHA" ]] || { echo "ERROR: before is not merge-base with after" >&2; exit 2; }
    for repo in "${clean_repos[@]}"; do
        [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: $repo has tracked modifications" >&2; exit 2; }
    done
    # The trace checkout is the after revision with the p378_trace instrumentation only.
    grep -q 'fn p378_trace' "$TRACE/faer/src/linalg/lu/partial_pivoting/factor.rs" || { echo "ERROR: trace checkout is not instrumented" >&2; exit 2; }
    [[ -z "$(git -C "$TRACE" status --porcelain --untracked-files=no | grep -v 'faer/src/linalg/lu/partial_pivoting/factor.rs' || true)" ]] || { echo "ERROR: trace checkout has unexpected tracked modifications" >&2; exit 2; }
}

mode=${1:?mode required}
shift

PROBE_CPU=0
if [[ "$REHEARSE" == "1" ]]; then
    echo "p378.3 rehearsal init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$PROFILE rehearse=1"
else
    source "$H/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu /
    evo2_check_power_state / before
    profile=$(evo2_detect_profile /)
    allocated_cpus=$(evo2_read_allocated_cpus /)
    observer=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
    echo "p378.3 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
fi
if [[ "$mode" == "build" || "$mode" == "cell" ]]; then
    check_revs
fi

build_fbench_arm() {
    local rev=$1 repo=$2
    local vendor=openblas features=fbench/link-openblas
    local out="$W/build/pin-${vendor}-${rev:0:12}.env"
    echo "build fbench: rev=$rev vendor=$vendor features=$features"
    BENCH_VENDOR="$vendor" BENCH_FEATURES="$features" \
        "$H/scripts/build_for_faer_rev.sh" --checkout "$repo" --upstream "$UP" \
        --vendor "$vendor" --out "$out" --bin fbench --target-profile "$PROFILE"
    local bindir
    bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$out")
    echo "build fbench: binary=$bindir/fbench sha256=$(sha256sum "$bindir/fbench" | awk '{print $1}')"
    "$bindir/fbench" info --threads 1 > "$W/build/fbench-info-${vendor}-${rev:0:12}.txt" || true
}

build_probe_arm() {
    local arm=$1 variant=$2 repo=$3
    local dir="$S/probe-build-${arm}-${variant}"
    local target="$S/probe-target-${arm}-${variant}"
    mkdir -p "$dir/src"
    cp "$W/probe/main.rs" "$dir/src/main.rs"
    cat > "$dir/Cargo.toml" <<TOML
[package]
name = "probe_lu"
version = "0.1.0"
edition = "2021"

[dependencies]
colmat = { path = "$repo/faer", default-features = false, features = ["std", "rayon", "threadteam"] }
TOML
    echo "build probe: arm=$arm variant=$variant repo=$repo target=$target"
    (
        cd "$dir"
        RUSTC_WRAPPER= CARGO_TARGET_DIR="$target" CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-8}" \
            env -u RUSTFLAGS -u CARGO_ENCODED_RUSTFLAGS \
            cargo build --release
    )
    echo "build probe: binary=$target/release/probe_lu sha256=$(sha256sum "$target/release/probe_lu" | awk '{print $1}')"
}

probe_bin() {
    local arm=$1 variant=$2
    if [[ "$arm" == "before" ]]; then
        printf '%s\n' "$S/probe-target-before-standard/release/probe_lu"
    elif [[ "$variant" == "trace" ]]; then
        printf '%s\n' "$S/probe-target-after-trace/release/probe_lu"
    else
        printf '%s\n' "$S/probe-target-after-standard/release/probe_lu"
    fi
}

run_probe_cell() {
    local arm=$1 round=$2 thr=$3 m=$4 n=$5 align=$6 out=$7
    local bin
    bin=$(probe_bin "$arm" standard)
    local label="p378.3-516-${arm}-${align}-${m}x${n}-t${thr}-r${round}-j${SLURM_JOB_ID:-manual}"
    taskset -c "$PROBE_CPU" "$bin" --m "$m" --n "$n" --threshold "$thr" \
        --alignment "$align" --reps 5 --prime-ms 250 --variant standard --label "$label" >> "$out"
}

run_trace_sweep() {
    local trace_bin
    trace_bin=$(probe_bin after trace)
    : > "$W/trace/observed.tsv"
    printf 'arm\talignment\tm\tn\tthreshold\tstart_mod_4096\tend_mod_4096\tleaf_widths\tleaf_count\teligible_count\tkernel_ran\teligible_declined\tkernel_declined\tkernel_details\n' > "$W/trace/observed.tsv"
    for align in "${ALIGNMENTS[@]}"; do
        for thr in "${THRESHOLDS[@]}"; do
            for spec in "${SHAPES[@]}"; do
                IFS=, read -r m n <<< "$spec"
                local log="$W/trace/${align}-${m}x${n}-t${thr}.log"
                local js="$W/trace/${align}-${m}x${n}-t${thr}.json"
                : > "$log"
                P378_TRACE_FILE="$log" taskset -c "$PROBE_CPU" "$trace_bin" \
                    --m "$m" --n "$n" --threshold "$thr" --alignment "$align" \
                    --reps 1 --prime-ms 0 --variant trace \
                    --label "p378.3-516-trace-after-${align}-${m}x${n}-t${thr}" \
                    > "$js"
                python3 - "$log" "$js" "$align" "$m" "$n" "$thr" >> "$W/trace/observed.tsv" <<'PY'
import json, pathlib, sys
log = pathlib.Path(sys.argv[1])
js = pathlib.Path(sys.argv[2])
align, m, n, thr = sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
rec = json.loads(js.read_text().strip())
leaves, details = [], []
eligible_count, ran, eligible_declined, declined = 0, 0, 0, 0
for line in log.read_text().splitlines():
    parts = line.split('\t')
    if not parts:
        continue
    if parts[0] == 'LEAF':
        leaves.append(int(parts[2]))
    elif parts[0] == 'KERNEL':
        elig = int(parts[3])
        kind = parts[4]
        if elig:
            eligible_count += 1
        details.append(f"{parts[1]}x{parts[2]}:e{elig}:{kind}")
        if kind == 'ran':
            ran += 1
        else:
            declined += 1
            if elig:
                eligible_declined += 1
print('\t'.join([
    'after', align, str(m), str(n), str(thr),
    str(rec['start_mod_4096']), str(rec['end_mod_4096']),
    ','.join(map(str, leaves)), str(len(leaves)),
    str(eligible_count), str(ran), str(eligible_declined), str(declined),
    ';'.join(details),
]))
PY
            done
        done
    done
}

rc=0
if [[ "$mode" == "build" ]]; then
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_idle_gate "$H" "$allocated_cpus" python3
    fi
    echo "short_f64 tests: repo=$AFTER"
    (
        cd "$AFTER/faer"
        RUSTC_WRAPPER= CARGO_TARGET_DIR="$S/test-target-after" CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-8}" \
            env -u RUSTFLAGS -u CARGO_ENCODED_RUSTFLAGS \
            cargo test --lib short_f64 -- --nocapture
    ) > "$W/build/short_f64-tests-after.txt" 2>&1
    if grep -q 'skipped:' "$W/build/short_f64-tests-after.txt"; then
        echo "ERROR: short_f64 test skipped on $(hostname)" >&2
        cat "$W/build/short_f64-tests-after.txt" >&2
        exit 2
    fi
    echo "short_f64 tests: passed (no skips)"

    build_fbench_arm "$BEFORE_SHA" "$BEFORE"
    build_fbench_arm "$AFTER_SHA" "$AFTER"
    build_probe_arm before standard "$BEFORE"
    build_probe_arm after standard "$AFTER"
    build_probe_arm after trace "$TRACE"

    verify_env() {
        local envf=$1
        bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf"
    }
    for arm in before after; do
        if [[ "$arm" == "before" ]]; then sha=$BEFORE_SHA; else sha=$AFTER_SHA; fi
        envf="$W/build/pin-openblas-${sha:0:12}.env"
        bindir=$(verify_env "$envf")
        echo "verify 1t: $(basename "$envf") shape=38x8,39x8,34x16,36x16,39x16,50x50,64x64,128x128 threads=1 order=f"
        FBENCH_ORDER=f FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads 1 \
            --n 38x8,39x8,34x16,36x16,39x16,50x50,64x64,128x128 --dtype f64 \
            --family lu,full_piv_lu,solve --regime target --rows colmat,faer,lapack-openblas \
            > "$W/build/verify-1t-${arm}.txt"
        echo "verify 1t: $arm done"
    done

    for arm in before after; do
        bin=$(probe_bin "$arm" standard)
        : > "$W/build/sanity-probe-${arm}.jsonl"
        for spec in 38,8,8 50,50,8 128,128,8 39,16,32; do
            IFS=, read -r m n thr <<< "$spec"
            for align in "${ALIGNMENTS[@]}"; do
                taskset -c "$PROBE_CPU" "$bin" --m "$m" --n "$n" --threshold "$thr" \
                    --alignment "$align" --reps 1 --prime-ms 20 --variant standard \
                    --label "p378.3-build-sanity-${arm}-${align}-${m}x${n}-t${thr}" \
                    >> "$W/build/sanity-probe-${arm}.jsonl"
            done
        done
    done

    run_trace_sweep

    bindir_before=$(verify_env "$W/build/pin-openblas-${BEFORE_SHA:0:12}.env")
    bindir_after=$(verify_env "$W/build/pin-openblas-${AFTER_SHA:0:12}.env")
    python3 - "$W" "$S" "$BEFORE_SHA" "$AFTER_SHA" "$FAER_SHA" "$H" "$T" "$bindir_before" "$bindir_after" <<'PY'
import hashlib, json, pathlib, subprocess, sys, os
w, s, before, after, faer, h, t, bdir_before, bdir_after = sys.argv[1:]
def rev(p): return subprocess.check_output(['git','-C',p,'rev-parse','HEAD'], text=True).strip()
def sha(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
out = {
    'campaign': 'p378.3-colmat516',
    'colmat_before': before,
    'colmat_after': after,
    'upstream_faer': faer,
    'harness': rev(h),
    'toolkit': rev(t),
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'fbench_before_sha256': sha(f"{bdir_before}/fbench"),
    'fbench_after_sha256': sha(f"{bdir_after}/fbench"),
    'probe_before_sha256': sha(f"{s}/probe-target-before-standard/release/probe_lu"),
    'probe_after_sha256': sha(f"{s}/probe-target-after-standard/release/probe_lu"),
    'probe_after_trace_sha256': sha(f"{s}/probe-target-after-trace/release/probe_lu"),
    'probe_source_sha256': sha(f"{w}/probe/main.rs"),
    'trace_factor_sha256': sha(f"{s}/colmat-after-trace/faer/src/linalg/lu/partial_pivoting/factor.rs"),
    'thresholds': [8, 12, 16, 24, 32],
    'shapes': ['38x8', '39x8', '34x16', '36x16', '39x16', '50x50', '64x64', '128x128'],
    'alignments': ['page_start', 'page_end'],
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json', out)
PY
    echo "p378.3 build done job=${SLURM_JOB_ID:-unset}"
elif [[ "$mode" == "cell" ]]; then
    thr=${1:?threshold required}
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_check_power_state / before
    fi
    probe_out="$W/probe/${SLURM_JOB_ID:-manual}.jsonl"
    : > "$probe_out"
    printf 'step\tcell_id\tjob_id\tarm\talignment\tthreshold\tshape\tround\tlabel\ttime_limit\tstarted_at\n' \
        > "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    for item in before:1 after:1 after:2 before:2 before:3 after:3; do
        arm=${item%%:*}; round=${item##*:}
        if [[ "$REHEARSE" != "1" ]]; then
            evo2_check_power_state / before
            evo2_idle_gate "$H" 0 python3
        fi
        for spec in "${SHAPES[@]}"; do
            IFS=, read -r m n <<< "$spec"
            for align in "${ALIGNMENTS[@]}"; do
                label="p378.3-516-${arm}-${align}-${m}x${n}-t${thr}-r${round}-j${SLURM_JOB_ID:-manual}"
                printf 'measure\tp378.3-516-t%s\t%s\t%s\t%s\t%s\t%dx%d\t%s\t%s\t%s\t%s\n' \
                    "$thr" "${SLURM_JOB_ID:-manual}" "$arm" "$align" "$thr" "$m" "$n" "$round" "$label" \
                    "${SLURM_TIMELIMIT:-00:15:00}" "$(date -Iseconds)" \
                    >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
                run_probe_cell "$arm" "$round" "$thr" "$m" "$n" "$align" "$probe_out" || { rc=$?; break 3; }
            done
        done
    done
    echo "p378.3 cell done threshold=$thr job=${SLURM_JOB_ID:-unset} records=$(wc -l < "$probe_out") rc=$rc"
elif [[ "$mode" == "rehearse" ]]; then
    m=${1:?m required}; n=${2:?n required}; thr=${3:?threshold required}
    probe_out="$W/probe/rehearse.jsonl"
    : > "$probe_out"
    printf 'step\tcell_id\tjob_id\tarm\talignment\tthreshold\tshape\tround\tlabel\ttime_limit\tstarted_at\n' \
        > "$W/cells/rehearse.tsv"
    for item in before:1 after:1; do
        arm=${item%%:*}; round=${item##*:}
        for align in "${ALIGNMENTS[@]}"; do
            label="p378.3-516-${arm}-${align}-${m}x${n}-t${thr}-r${round}-jmanual"
            printf 'measure\tp378.3-516-t%s\tmanual\t%s\t%s\t%s\t%dx%d\t%s\t%s\t%s\t%s\n' \
                "$thr" "$arm" "$align" "$thr" "$m" "$n" "$round" "$label" "rehearse" "$(date -Iseconds)" \
                >> "$W/cells/rehearse.tsv"
            run_probe_cell "$arm" "$round" "$thr" "$m" "$n" "$align" "$probe_out" || { rc=$?; break 2; }
        done
    done
    echo "p378.3 rehearse done shape=${m}x${n} threshold=$thr records=$(wc -l < "$probe_out") rc=$rc"
elif [[ "$mode" == "rehearse-build-probes" ]]; then
    build_probe_arm before standard "$BEFORE"
    build_probe_arm after standard "$AFTER"
    build_probe_arm after trace "$TRACE"
    run_trace_sweep
    echo "p378.3 rehearse-build-probes done"
else
    echo "ERROR: unknown mode $mode" >&2
    exit 2
fi

if [[ "$REHEARSE" != "1" ]]; then
    if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
        echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
        exit 2
    fi
fi
exit "$rc"

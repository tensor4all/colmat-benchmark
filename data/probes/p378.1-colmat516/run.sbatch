#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:59:00
# One p378.1 evo2 perf job: `build`, `cell <kind> <threads> <dtypes>`, or `rehearse`.
#
# colmat-rs#516 short f64 LU panels (AVX-512F):
#   before = 460d103b6dafff60850a99233decaecf7a1550cf (merge-base)
#   after  = 0c61af241c6720b816b4a1f496c7c7debbae45f7 (PR head)
# Each cell job runs its cells with before/after alternating ABBA in the same
# job: three rounds per arm (before, after, after, before, before, after).
# Results stay under ~/work/p378.1-colmat516/ on evo2; checkouts and cargo target
# dirs stay inside ~/projects/workers/evo-w14/p378.1-colmat516/.
set -euo pipefail

W=${P378_WORK_DIR:-$HOME/work/p378.1-colmat516}
S=${P378_SLOT_DIR:-$HOME/projects/workers/evo-w14/p378.1-colmat516}
H=$W/harness
T=$S/toolkit
BEFORE=$S/colmat-before
AFTER=$S/colmat-after
UP=$S/upstream-faer
PROFILE=${P378_PROFILE:-evo2-zen5-16c-smt-off}
BEFORE_SHA=460d103b6dafff60850a99233decaecf7a1550cf
AFTER_SHA=0c61af241c6720b816b4a1f496c7c7debbae45f7
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=${P378_HARNESS_SHA:-a5295a04167f058429b92d047168e0f8ea4c0345}
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748
REHEARSE=${P378_REHEARSE:-0}

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/cells" "$W/compare" "$W/probe"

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

mode=${1:?mode required}
shift

if [[ "$REHEARSE" == "1" ]]; then
    # Rehearsal on the evo worker: same script, small sizes, another folder.
    export FBENCH_ALLOW_BOOST=${FBENCH_ALLOW_BOOST:-1}
    observer=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list 2>/dev/null || echo 8-11)
    echo "p378.1 rehearsal init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$PROFILE observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD) rehearse=1"
else
    source "$H/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu /
    evo2_check_power_state / before
    profile=$(evo2_detect_profile /)
    allocated_cpus=$(evo2_read_allocated_cpus /)
    observer=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)
    echo "p378.1 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
fi
check_revs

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
    cat > "$dir/Cargo.toml" <<EOF
[package]
name = "probe_lu"
version = "0.1.0"
edition = "2021"

[dependencies]
colmat = { path = "$repo/faer", default-features = false, features = ["std", "rayon", "threadteam"] }
EOF
    local -a rustflags=()
    if [[ "$variant" == "aligned" ]]; then
        rustflags=(-C llvm-args=-align-loops=64)
    fi
    echo "build probe: arm=$arm variant=$variant repo=$repo target=$target"
    (
        cd "$dir"
        if [[ ${#rustflags[@]} -gt 0 ]]; then
            RUSTC_WRAPPER= CARGO_TARGET_DIR="$target" CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-8}" \
                RUSTFLAGS="${rustflags[*]}" env -u CARGO_ENCODED_RUSTFLAGS \
                cargo build --release
        else
            RUSTC_WRAPPER= CARGO_TARGET_DIR="$target" CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-8}" \
                env -u RUSTFLAGS -u CARGO_ENCODED_RUSTFLAGS \
                cargo build --release
        fi
    )
    echo "build probe: binary=$target/release/probe_lu sha256=$(sha256sum "$target/release/probe_lu" | awk '{print $1}')"
}

probe_bin() {
    local arm=$1 variant=$2
    if [[ "$arm" == "before" ]]; then
        printf '%s\n' "$S/probe-target-before-${variant}/release/probe_lu"
    else
        printf '%s\n' "$S/probe-target-after-${variant}/release/probe_lu"
    fi
}

checkout_for() {
    if [[ "$1" == "before" ]]; then printf '%s\n' "$BEFORE"; else printf '%s\n' "$AFTER"; fi
}

run_record() {
    local label=$1 threads=$2 checkout=$3 suite=$4 dtypes=$5
    local -a cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" "$suite" --vendor openblas \
        --checkout "$checkout" --upstream "$UP" --regimes square,rect \
        --families lu,full_piv_lu,solve --dtypes "$dtypes" --threads "$threads" \
        --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
        --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    echo "record_run: label=$label threads=$threads suite=$suite dtypes=$dtypes cmd=${cmd[*]}"
    local rc=0
    (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    echo "record_run: label=$label rc=$rc"
    return $rc
}

run_record_1t() {
    local label=$1 threads=$2 checkout=$3
    local shapes="50,23,32,34,35,36,37,38,39,40,41,42,43,44,45,46,47"
    local -a cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" p378-516-1t --vendor openblas \
        --checkout "$checkout" --upstream "$UP" --regimes target --families lu \
        --shapes "$shapes" --dtypes f64 --threads "$threads" \
        --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
        --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    echo "record_run: label=$label threads=$threads suite=p378-516-1t cmd=${cmd[*]}"
    local rc=0
    (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    echo "record_run: label=$label rc=$rc"
    return $rc
}

run_record_rehearse() {
    local label=$1 threads=$2 checkout=$3 suite=$4 regime=$5 family=$6 shape=$7 dtype=$8
    local wrapper="$W/rehearse_record.py"
    local -a cmd
    if [[ -x "$wrapper" ]]; then
        cmd=(python3 "$wrapper" "$PROFILE" "$suite" --vendor openblas --checkout "$checkout" \
            --upstream "$UP" --regimes "$regime" --families "$family" --shapes "$shape" \
            --dtypes "$dtype" --threads "$threads" --engines colmat,faer,lapack-openblas \
            --reps 5 --aa 3 --prime-ms 250 --label "$label" --job-id manual \
            --no-publish --allow-local-commits --rehearse-only)
    else
        cmd=(python3 scripts/record_run.py "$PROFILE" "$suite" --vendor openblas --checkout "$checkout" \
            --upstream "$UP" --regimes "$regime" --families "$family" --shapes "$shape" \
            --dtypes "$dtype" --threads "$threads" --engines colmat,faer,lapack-openblas \
            --reps 5 --aa 3 --prime-ms 250 --label "$label" --job-id manual \
            --no-publish --allow-local-commits --rehearse-only)
    fi
    echo "rehearsal record_run: label=$label threads=$threads suite=$suite cmd=${cmd[*]}"
    local rc=0
    (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    echo "rehearsal record_run: label=$label rc=$rc"
    return $rc
}

if [[ "$mode" == "rehearse" ]]; then
    # settings + build + the smallest cell of every suite and kind, on evo, from another folder
    if [[ -n "${FBENCH_OPENBLAS_SYSTEM:-}" ]]; then
        export FBENCH_OPENBLAS_SYSTEM
    fi
    build_fbench_arm "$BEFORE_SHA" "$BEFORE"
    build_fbench_arm "$AFTER_SHA" "$AFTER"
    build_probe_arm before standard "$BEFORE"
    build_probe_arm after standard "$AFTER"
    build_probe_arm before aligned "$BEFORE"
    build_probe_arm after aligned "$AFTER"
    rc=0
    for arm in before after; do
        checkout=$(checkout_for "$arm")
        run_record_rehearse "p378.1-rehearse-1t-${arm}" 1 "$checkout" p378-516-1t target lu 23 f64 || { rc=$?; break; }
        for threads in 4 8; do
            run_record_rehearse "p378.1-rehearse-gridf-${threads}t-${arm}" "$threads" "$checkout" p378-516-grid-f square lu 32 f64 || { rc=$?; break 2; }
            run_record_rehearse "p378.1-rehearse-gridc-${threads}t-${arm}" "$threads" "$checkout" p378-516-grid-c square lu 32 f64 || { rc=$?; break 2; }
        done
    done
    if [[ $rc -eq 0 ]]; then
        : > "$W/rehearsal-probe.jsonl"
        for variant in standard aligned; do
            for arm in before after; do
                bin=$(probe_bin "$arm" "$variant")
                "$bin" --m 23 --n 8 --threshold 24 --reps 2 --prime-ms 50 --variant "$variant" \
                    --label "p378.1-rehearse-probe-${arm}-${variant}" >> "$W/rehearsal-probe.jsonl" || { rc=$?; break 2; }
            done
        done
        echo "rehearsal probe: $(cat "$W/rehearsal-probe.jsonl" | wc -l) records"
    fi
    echo "p378.1 rehearsal done job=${SLURM_JOB_ID:-unset} rc=$rc"
    exit "$rc"
fi

rc=0
if [[ "$mode" == "build" ]]; then
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_idle_gate "$H" "$allocated_cpus" python3
    fi
    build_fbench_arm "$BEFORE_SHA" "$BEFORE"
    build_fbench_arm "$AFTER_SHA" "$AFTER"
    build_probe_arm before standard "$BEFORE"
    build_probe_arm after standard "$AFTER"
    build_probe_arm before aligned "$BEFORE"
    build_probe_arm after aligned "$AFTER"

    verify_one() {
        local envf=$1 threads=$2 shape=$3 order=$4 rows=$5
        local bindir
        bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf")
        echo "verify: $(basename "$envf") shape=$shape threads=$threads order=$order rows=$rows"
        FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads "$threads" --n "$shape" --dtype f64 \
            --family lu --regime target --rows "$rows"
    }
    verify_one "$W/build/pin-openblas-${BEFORE_SHA:0:12}.env" 1 50 f colmat,faer,lapack-openblas
    verify_one "$W/build/pin-openblas-${AFTER_SHA:0:12}.env" 1 50 f colmat,faer,lapack-openblas
    for order in f c; do
        for arm in "$BEFORE_SHA" "$AFTER_SHA"; do
            envf="$W/build/pin-openblas-${arm:0:12}.env"
            bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf")
            echo "verify grid-$order: $(basename "$envf") shape=32 threads=4"
            FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
                "$bindir/fbench" verify --threads 4 --n 32 --dtype f64 \
                --family lu,full_piv_lu,solve --regime square --rows colmat,faer,lapack-openblas
        done
    done
    # Probe sanity: before and after must factor the same residual-bounded 23x8 threshold-24 panel.
    for arm in before after; do
        for variant in standard aligned; do
            bin=$(probe_bin "$arm" "$variant")
            "$bin" --m 23 --n 8 --threshold 24 --reps 1 --prime-ms 20 --variant "$variant" \
                --label "p378.1-build-sanity-${arm}-${variant}" > "$W/build/sanity-probe-${arm}-${variant}.jsonl"
        done
    done
    python3 - "$W" "$S" "$BEFORE_SHA" "$AFTER_SHA" "$FAER_SHA" "$H" "$T" <<'PY'
import hashlib, json, pathlib, subprocess, sys, os
w, s, before, after, faer, h, t = sys.argv[1:]
def rev(p): return subprocess.check_output(['git','-C',p,'rev-parse','HEAD'], text=True).strip()
def sha(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
out = {
    'campaign': 'p378.1-colmat516',
    'colmat_before': before,
    'colmat_after': after,
    'upstream_faer': faer,
    'harness': rev(h),
    'toolkit': rev(t),
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'fbench_before_sha256': sha(f"{w}/harness/target/faer-rev/{before[:12]}-openblas/release/fbench"),
    'fbench_after_sha256': sha(f"{w}/harness/target/faer-rev/{after[:12]}-openblas/release/fbench"),
    'probe_before_standard_sha256': sha(f"{s}/probe-target-before-standard/release/probe_lu"),
    'probe_after_standard_sha256': sha(f"{s}/probe-target-after-standard/release/probe_lu"),
    'probe_before_aligned_sha256': sha(f"{s}/probe-target-before-aligned/release/probe_lu"),
    'probe_after_aligned_sha256': sha(f"{s}/probe-target-after-aligned/release/probe_lu"),
    'probe_source_sha256': sha(f"{w}/probe/main.rs"),
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json', out)
PY
    echo "p378.1 build done job=${SLURM_JOB_ID:-unset}"
elif [[ "$mode" == "cell" ]]; then
    kind=${1:?kind required}
    threads=${2:?threads required}
    dtypes=${3:-f64}
    evo2_check_power_state / before
    printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tdtypes\tround\tlabel\ttime_limit\tstarted_at\n' \
        > "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    if [[ "$kind" == "1t" ]]; then
        [[ "$threads" == "1" ]] || { echo "ERROR: 1t kind needs threads 1" >&2; exit 2; }
        for item in before:1 after:1 after:2 before:2 before:3 after:3; do
            arm=${item%%:*}; round=${item##*:}
            checkout=$(checkout_for "$arm")
            evo2_check_power_state / before
            evo2_idle_gate "$H" "$allocated_cpus" python3
            label="p378.1-516-${arm}-1t-f64-r${round}-j${SLURM_JOB_ID:-manual}"
            printf 'measure\tp378-516-1t\t%s\t%s\tp378-516-1t\t1\tf64\t%s\t%s\t%s\t%s\n' \
                "${SLURM_JOB_ID:-manual}" "$arm" "$round" "$label" "${SLURM_TIMELIMIT:-00:59:00}" "$(date -Iseconds)" \
                >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
            run_record_1t "$label" 1 "$checkout" || { rc=$?; break; }
        done
        if [[ $rc -eq 0 ]]; then
            probe_out="$W/probe/${SLURM_JOB_ID:-manual}.jsonl"
            : > "$probe_out"
            PROBE_SHAPES=("50,50,8" "50,50,24" "23,23,8" "32,32,8" "32,24,24" "23,8,24")
            for m in $(seq 34 47); do PROBE_SHAPES+=("${m},8,24"); done
            for variant in standard aligned; do
                for item in before:1 after:1 after:2 before:2 before:3 after:3; do
                    arm=${item%%:*}; round=${item##*:}
                    evo2_check_power_state / before
                    evo2_idle_gate "$H" 0 python3
                    bin=$(probe_bin "$arm" "$variant")
                    for spec in "${PROBE_SHAPES[@]}"; do
                        IFS=, read -r m n thr <<< "$spec"
                        label="p378.1-516-probe-${arm}-${variant}-${m}x${n}-t${thr}-r${round}-j${SLURM_JOB_ID:-manual}"
                        taskset -c 0 "$bin" --m "$m" --n "$n" --threshold "$thr" \
                            --reps 5 --prime-ms 250 --variant "$variant" --label "$label" \
                            >> "$probe_out" || { rc=$?; break 2; }
                    done
                done
            done
            echo "p378.1 probe done records=$(wc -l < "$probe_out") rc=$rc"
        fi
    else
        case "$kind" in
            grid-f) suite=p378-516-grid-f ;;
            grid-c) suite=p378-516-grid-c ;;
            *) echo "ERROR: unknown cell kind $kind" >&2; exit 2 ;;
        esac
        case "$threads" in 4|8) ;; *) echo "ERROR: grid threads must be 4 or 8" >&2; exit 2 ;; esac
        for item in before:1 after:1 after:2 before:2 before:3 after:3; do
            arm=${item%%:*}; round=${item##*:}
            checkout=$(checkout_for "$arm")
            evo2_check_power_state / before
            evo2_idle_gate "$H" "$allocated_cpus" python3
            label="p378.1-516-${arm}-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
            printf 'measure\tp378-516-%s-%st-%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                "${suite##*-}" "$threads" "$dtypes" "${SLURM_JOB_ID:-manual}" "$arm" "$suite" "$threads" "$dtypes" "$round" "$label" \
                "${SLURM_TIMELIMIT:-00:59:00}" "$(date -Iseconds)" \
                >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
            run_record "$label" "$threads" "$checkout" "$suite" "$dtypes" || { rc=$?; break; }
        done
        if [[ $rc -eq 0 ]]; then
            shopt -s nullglob
            : > "$W/compare/${SLURM_JOB_ID:-manual}.status.tsv"
            for round in 1 2 3; do
                bpat="p378.1-516-before-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
                cpat="p378.1-516-after-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
                bdirs=("$H/data/results/$PROFILE/$suite"/*"${bpat}"*)
                cdirs=("$H/data/results/$PROFILE/$suite"/*"${cpat}"*)
                cmp="$W/compare/${SLURM_JOB_ID:-manual}-${suite##*-}-${dtypes}-r${round}.compare.json"
                if [[ ${#bdirs[@]} -eq 1 && ${#cdirs[@]} -eq 1 ]]; then
                    crc=0
                    python3 "$H/scripts/candidate_compare.py" \
                        --baseline "${bdirs[0]}" --candidate "${cdirs[0]}" \
                        --checkout "$AFTER" --json "$cmp" || crc=$?
                    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$suite" "$threads" "$dtypes" "$round" "$crc" "$cmp" \
                        >> "$W/compare/${SLURM_JOB_ID:-manual}.status.tsv"
                else
                    printf '%s\t%s\t%s\t%s\t2\tdirs:%s/%s\n' "$suite" "$threads" "$dtypes" "$round" "${#bdirs[@]}" "${#cdirs[@]}" \
                        >> "$W/compare/${SLURM_JOB_ID:-manual}.status.tsv"
                fi
            done
        fi
    fi
    echo "p378.1 cell done kind=$kind threads=$threads dtypes=$dtypes job=${SLURM_JOB_ID:-unset} rc=$rc"
else
    echo "ERROR: unknown mode $mode" >&2
    exit 2
fi

if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
    echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

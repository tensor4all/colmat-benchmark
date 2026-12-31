#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:59:00
# One p378.1 evo2 perf job: `build`, `cell 1t`, `cell grid <sq|rect> <threads>`,
# or `part2 grid <sq|rect> <threads> ...` (second-half job: missing rounds only).
#
# colmat-rs#516 short f64 LU panels (AVX-512F):
#   before = 460d103b6dafff60850a99233decaecf7a1550cf (merge-base)
#   after  = 61c0d883cf7136b6ee652a2a534ac361fc388966 (PR head)
# Each cell job runs its cells with before/after alternating ABBA in the same
# job: three rounds per arm (before, after, after, before, before, after).
# Results stay under ~/work/p378.1-colmat516/ on evo2; checkouts, probe targets
# and scratch builds stay inside the worker slot ~/projects/workers/evo-w13/p378.1-colmat516/.
# The harness cargo target directory lives inside the harness folder itself
# ($W/harness/target): record_run/report_run resolves the rehearsal scratch under
# target/ and requires it to be below the harness root (d.root).
set -euo pipefail

W=${P378_WORK_DIR:-$HOME/work/p378.1-colmat516}
S=${P378_SLOT_DIR:-$HOME/projects/workers/evo-w13/p378.1-colmat516}
H=$W/harness
T=$S/toolkit
BEFORE=$S/colmat-before
AFTER=$S/colmat-after
UP=$S/upstream-faer
PROFILE=${P378_PROFILE:-evo2-zen5-16c-smt-off}
BEFORE_SHA=460d103b6dafff60850a99233decaecf7a1550cf
AFTER_SHA=61c0d883cf7136b6ee652a2a534ac361fc388966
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
    export FBENCH_ALLOW_BOOST=${FBENCH_ALLOW_BOOST:-1}
    observer=$(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list 2>/dev/null || echo 4-11)
    PROBE_CPU=${P378_PROBE_CPU:-4}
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
    PROBE_CPU=0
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
    cat > "$dir/Cargo.toml" <<TOML
[package]
name = "probe_lu"
version = "0.1.0"
edition = "2021"

[dependencies]
colmat = { path = "$repo/faer", default-features = false, features = ["std", "rayon", "threadteam"] }
TOML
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

record_cmd() {
    if [[ "$REHEARSE" == "1" && -x "$W/rehearse_record.py" ]]; then
        printf '%s\n' "python3 $W/rehearse_record.py"
    else
        printf '%s\n' "python3 $H/scripts/record_run.py"
    fi
}

run_record_1t() {
    local label=$1 threads=$2 checkout=$3
    local -a cmd
    if [[ "$REHEARSE" == "1" && -x "$W/rehearse_record.py" ]]; then
        cmd=(python3 "$W/rehearse_record.py" "$PROFILE" p378-516-1t --vendor openblas \
            --checkout "$checkout" --upstream "$UP" --regimes target --threads "$threads" \
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
            --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits --rehearse-only)
    else
        cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" p378-516-1t --vendor openblas \
            --checkout "$checkout" --upstream "$UP" --regimes target --threads "$threads" \
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
            --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    fi
    echo "record_run: label=$label threads=$threads suite=p378-516-1t cmd=${cmd[*]}"
    local rc=0
    (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    echo "record_run: label=$label rc=$rc"
    return $rc
}

run_record_grid() {
    local label=$1 regime=$2 threads=$3 checkout=$4
    local -a cmd
    if [[ "$REHEARSE" == "1" && -x "$W/rehearse_record.py" ]]; then
        cmd=(python3 "$W/rehearse_record.py" "$PROFILE" p378-516-grid --vendor openblas \
            --checkout "$checkout" --upstream "$UP" --regimes "$regime" --threads "$threads" \
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
            --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits --rehearse-only)
    else
        cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" p378-516-grid --vendor openblas \
            --checkout "$checkout" --upstream "$UP" --regimes "$regime" --threads "$threads" \
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
            --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    fi
    echo "record_run: label=$label regime=$regime threads=$threads suite=p378-516-grid cmd=${cmd[*]}"
    local rc=0
    (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    echo "record_run: label=$label rc=$rc"
    return $rc
}

run_record_grid_p2() {
    local label=$1 regime=$2 threads=$3 checkout=$4 shape=$5
    local -a cmd
    if [[ "$REHEARSE" == "1" && -x "$W/rehearse_record.py" ]]; then
        cmd=(python3 "$W/rehearse_record.py" "$PROFILE" p378-516-grid --vendor openblas \
            --checkout "$checkout" --upstream "$UP" --regimes "$regime" --threads "$threads" \
            --families lu --shapes "$shape" --dtypes f64 \
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
            --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    else
        cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" p378-516-grid --vendor openblas \
            --checkout "$checkout" --upstream "$UP" --regimes "$regime" --threads "$threads" \
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
            --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    fi
    echo "record_run: label=$label regime=$regime threads=$threads suite=p378-516-grid cmd=${cmd[*]}"
    local rc=0
    (cd "$H" && taskset -c "$observer" "${cmd[@]}") || rc=$?
    echo "record_run: label=$label rc=$rc"
    return $rc
}

run_probe() {
    local job=${SLURM_JOB_ID:-manual}
    local probe_out="$W/probe/${job}.jsonl"
    : > "$probe_out"
    # (m,n,threshold): default-threshold squares (8), threshold-24 narrow panels and controls (24)
    local -a PROBE_SHAPES=()
    local m
    for m in 23 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 50; do
        PROBE_SHAPES+=("${m},${m},8")
    done
    PROBE_SHAPES+=(23,8,24 32,24,24 34,8,24 34,16,24 36,8,24 36,16,24 37,8,24 37,16,24 38,8,24 38,16,24 39,8,24 39,16,24 47,8,24 47,16,24 63,8,24 50,50,24)
    local rc=0
    for variant in standard aligned; do
        for item in before:1 after:1 after:2 before:2 before:3 after:3; do
            local arm=${item%%:*} round=${item##*:}
            if [[ "$REHEARSE" != "1" ]]; then
                evo2_check_power_state / before
                evo2_idle_gate "$H" 0 python3
            fi
            local bin
            bin=$(probe_bin "$arm" "$variant")
            for spec in "${PROBE_SHAPES[@]}"; do
                local IFS=,
                read -r m n thr <<< "$spec"
                local label="p378.1-516-probe-${arm}-${variant}-${m}x${n}-t${thr}-r${round}-j${job}"
                taskset -c "$PROBE_CPU" "$bin" --m "$m" --n "$n" --threshold "$thr" \
                    --reps 5 --prime-ms 250 --variant "$variant" --label "$label" \
                    >> "$probe_out" || { rc=$?; break 2; }
            done
        done
    done
    echo "p378.1 probe done records=$(wc -l < "$probe_out") rc=$rc"
    return $rc
}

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

    verify_env() {
        local envf=$1
        bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf"
    }
    verify_1t() {
        local envf=$1 threads=$2 shape=$3 order=$4 rows=$5
        local bindir
        bindir=$(verify_env "$envf")
        echo "verify 1t: $(basename "$envf") shape=$shape threads=$threads order=$order rows=$rows"
        FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads "$threads" --n "$shape" --dtype f64 \
            --family lu,full_piv_lu,solve --regime target --rows "$rows"
    }
    for arm in "$BEFORE_SHA" "$AFTER_SHA"; do
        envf="$W/build/pin-openblas-${arm:0:12}.env"
        verify_1t "$envf" 1 38x8,39x16,23x8,32 f colmat,faer,lapack-openblas
    done
    for order in f c; do
        for arm in "$BEFORE_SHA" "$AFTER_SHA"; do
            envf="$W/build/pin-openblas-${arm:0:12}.env"
            bindir=$(verify_env "$envf")
            echo "verify grid square: $(basename "$envf") shape=32 threads=4 order=$order"
            FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
                "$bindir/fbench" verify --threads 4 --n 32,64 --dtype f64 \
                --family lu,full_piv_lu,solve --regime square --rows colmat,faer,lapack-openblas
            echo "verify grid rect: $(basename "$envf") shape=1024x64 threads=4 order=$order"
            FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
                "$bindir/fbench" verify --threads 4 --n 1024x64 --dtype f64 \
                --family lu,full_piv_lu --regime rect --rows colmat,faer,lapack-openblas
        done
    done
    for arm in before after; do
        for variant in standard aligned; do
            bin=$(probe_bin "$arm" "$variant")
            : > "$W/build/sanity-probe-${arm}-${variant}.jsonl"
            for spec in 23,8,24 39,16,24 32,32,8; do
                IFS=, read -r m n thr <<< "$spec"
                "$bin" --m "$m" --n "$n" --threshold "$thr" --reps 1 --prime-ms 20 --variant "$variant" \
                    --label "p378.1-build-sanity-${arm}-${variant}-${m}x${n}-t${thr}" \
                    >> "$W/build/sanity-probe-${arm}-${variant}.jsonl"
            done
        done
    done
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
    'campaign': 'p378.1-colmat516',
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
elif [[ "$mode" == "rehearse" ]]; then
    # One real record cell of each kind (1t, grid square, grid rect) on the rehearsal host,
    # written to the real record file under the rehearsal harness's data/results tree.
    kind=${1:?kind required}
    case "$kind" in
      1t)
        label="p378.1-516-before-1t-rehearse-r1-jmanual"
        (cd "$H" && taskset -c "$observer" python3 "$W/rehearse_record.py" "$PROFILE" p378-516-1t \
            --vendor openblas --checkout "$BEFORE" --upstream "$UP" --regimes target --threads 1 \
            --families lu --shapes 38x8 --dtypes f64 \
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
            --label "$label" --job-id manual --no-publish --allow-local-commits)
        ;;
      grid)
        sub=${2:?sq|rect required}
        threads=${3:?threads required}
        case "$sub" in
            sq) regime=square; shape=32 ;;
            rect) regime=rect; shape=1024x64 ;;
            *) echo "ERROR: unknown grid kind $sub" >&2; exit 2 ;;
        esac
        label="p378.1-516-before-grid${sub}-${threads}t-rehearse-r1-jmanual"
        (cd "$H" && taskset -c "$observer" python3 "$W/rehearse_record.py" "$PROFILE" p378-516-grid \
            --vendor openblas --checkout "$BEFORE" --upstream "$UP" --regimes "$regime" --threads "$threads" \
            --families lu --shapes "$shape" --dtypes f64 \
            --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
            --label "$label" --job-id manual --no-publish --allow-local-commits)
        ;;
      probe)
        : > "$W/rehearsal-probe.jsonl"
        for variant in standard aligned; do
            for arm in before after; do
                bin=$(probe_bin "$arm" "$variant")
                for spec in 39,8,24 39,16,24 23,8,24 32,32,8; do
                    IFS=, read -r m n thr <<< "$spec"
                    taskset -c "$PROBE_CPU" "$bin" --m "$m" --n "$n" --threshold "$thr" \
                        --reps 2 --prime-ms 50 --variant "$variant" \
                        --label "p378.1-rehearse-probe-${arm}-${variant}-${m}x${n}-t${thr}-r1-jmanual" \
                        >> "$W/rehearsal-probe.jsonl"
                done
            done
        done
        echo "rehearsal probe: $(wc -l < "$W/rehearsal-probe.jsonl") records"
        ;;
      *) echo "ERROR: unknown rehearse kind $kind" >&2; exit 2 ;;
    esac
elif [[ "$mode" == "cell" ]]; then
    kind=${1:?kind required}
    shift
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_check_power_state / before
    fi
    printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tdtypes\tround\tlabel\ttime_limit\tstarted_at\n' \
        > "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    rc=0
    if [[ "$kind" == "1t" ]]; then
        for item in before:1 after:1 after:2 before:2 before:3 after:3; do
            arm=${item%%:*}; round=${item##*:}
            checkout=$(checkout_for "$arm")
            if [[ "$REHEARSE" != "1" ]]; then
                evo2_check_power_state / before
                evo2_idle_gate "$H" "$allocated_cpus" python3
            fi
            label="p378.1-516-${arm}-1t-r${round}-j${SLURM_JOB_ID:-manual}"
            printf 'measure\tp378-516-1t\t%s\t%s\tp378-516-1t\t1\tf64\t%s\t%s\t%s\t%s\n' \
                "${SLURM_JOB_ID:-manual}" "$arm" "$round" "$label" "${SLURM_TIMELIMIT:-00:59:00}" "$(date -Iseconds)" \
                >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
            run_record_1t "$label" 1 "$checkout" || { rc=$?; break; }
        done
        if [[ $rc -eq 0 ]]; then
            shopt -s nullglob
            : > "$W/compare/${SLURM_JOB_ID:-manual}-1t.status.tsv"
            for round in 1 2 3; do
                bpat="p378.1-516-before-1t-r${round}-j${SLURM_JOB_ID:-manual}"
                cpat="p378.1-516-after-1t-r${round}-j${SLURM_JOB_ID:-manual}"
                bdirs=("$H/data/results/$PROFILE/p378-516-1t"/*"${bpat}"*)
                cdirs=("$H/data/results/$PROFILE/p378-516-1t"/*"${cpat}"*)
                cmp="$W/compare/${SLURM_JOB_ID:-manual}-1t-r${round}.compare.json"
                if [[ ${#bdirs[@]} -eq 1 && ${#cdirs[@]} -eq 1 ]]; then
                    crc=0
                    python3 "$H/scripts/candidate_compare.py" \
                        --baseline "${bdirs[0]}" --candidate "${cdirs[0]}" \
                        --checkout "$AFTER" --json "$cmp" || crc=$?
                    printf '%s\t%s\t%s\t%s\t%s\t%s\n' p378-516-1t 1 f64 "$round" "$crc" "$cmp" \
                        >> "$W/compare/${SLURM_JOB_ID:-manual}-1t.status.tsv"
                else
                    printf '%s\t%s\t%s\t%s\t2\tdirs:%s/%s\n' p378-516-1t 1 f64 "$round" "${#bdirs[@]}" "${#cdirs[@]}" \
                        >> "$W/compare/${SLURM_JOB_ID:-manual}-1t.status.tsv"
                fi
            done
        fi
        if [[ $rc -eq 0 ]]; then
            run_probe || rc=$?
        fi
    elif [[ "$kind" == "grid" ]]; then
        sub=${1:?sq|rect required}; shift
        threads=${1:?threads required}; shift
        case "$sub" in
            sq) regime=square ;;
            rect) regime=rect ;;
            *) echo "ERROR: unknown grid kind $sub" >&2; exit 2 ;;
        esac
        case "$threads" in 4|8) ;; *) echo "ERROR: grid threads must be 4 or 8" >&2; exit 2 ;; esac
        for item in before:1 after:1 after:2 before:2 before:3 after:3; do
            arm=${item%%:*}; round=${item##*:}
            checkout=$(checkout_for "$arm")
            if [[ "$REHEARSE" != "1" ]]; then
                evo2_check_power_state / before
                evo2_idle_gate "$H" "$allocated_cpus" python3
            fi
            label="p378.1-516-${arm}-grid${sub}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
            printf 'measure\tp378-516-grid-%s-%s\t%s\t%s\tp378-516-grid\t%s\tf64,c64,f32,c32\t%s\t%s\t%s\t%s\n' \
                "$sub" "$threads" "${SLURM_JOB_ID:-manual}" "$arm" "$threads" "$round" "$label" \
                "${SLURM_TIMELIMIT:-00:59:00}" "$(date -Iseconds)" \
                >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
            run_record_grid "$label" "$regime" "$threads" "$checkout" || { rc=$?; break; }
        done
        if [[ $rc -eq 0 ]]; then
            shopt -s nullglob
            : > "$W/compare/${SLURM_JOB_ID:-manual}-${sub}.status.tsv"
            for round in 1 2 3; do
                bpat="p378.1-516-before-grid${sub}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
                cpat="p378.1-516-after-grid${sub}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
                bdirs=("$H/data/results/$PROFILE/p378-516-grid"/*"${bpat}"*)
                cdirs=("$H/data/results/$PROFILE/p378-516-grid"/*"${cpat}"*)
                cmp="$W/compare/${SLURM_JOB_ID:-manual}-grid${sub}-r${round}.compare.json"
                if [[ ${#bdirs[@]} -eq 1 && ${#cdirs[@]} -eq 1 ]]; then
                    crc=0
                    python3 "$H/scripts/candidate_compare.py" \
                        --baseline "${bdirs[0]}" --candidate "${cdirs[0]}" \
                        --checkout "$AFTER" --json "$cmp" || crc=$?
                    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$regime" "$threads" "$sub" "$round" "$crc" "$cmp" \
                        >> "$W/compare/${SLURM_JOB_ID:-manual}-${sub}.status.tsv"
                else
                    printf '%s\t%s\t%s\t%s\t2\tdirs:%s/%s\n' "$regime" "$threads" "$sub" "$round" "${#bdirs[@]}" "${#cdirs[@]}" \
                        >> "$W/compare/${SLURM_JOB_ID:-manual}-${sub}.status.tsv"
                fi
            done
        fi
    else
        echo "ERROR: unknown cell kind $kind" >&2
        exit 2
    fi
    echo "p378.1 cell done kind=$kind job=${SLURM_JOB_ID:-unset} rc=$rc"
elif [[ "$mode" == "part2" ]]; then
    # Second-half job: run only the missing ABBA items of the named grid cells.
    # Unchanged record_run cell arguments and labels; a round whose record dir
    # already has run.yaml is skipped.  Args: part2 grid <sub> <threads> [<sub> <threads> ...]
    [[ "${1:-}" == "grid" ]] || { echo "ERROR: part2 mode is 'part2 grid <sub> <threads> ...'" >&2; exit 2; }
    shift
    [[ $# -ge 2 && $(( $# % 2 )) -eq 0 ]] || { echo "ERROR: part2 grid needs <sub> <threads> pairs" >&2; exit 2; }
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_check_power_state / before
    fi
    cell_tsv="$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    [[ -f "$cell_tsv" ]] || printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tdtypes\tround\tlabel\ttime_limit\tstarted_at\n' > "$cell_tsv"
    rc=0
    shopt -s nullglob
    rehearse_done=0
    while [[ $# -ge 2 ]]; do
        sub=$1; threads=$2; shift 2
        case "$sub" in
            sq) regime=square; shape=32 ;;
            rect) regime=rect; shape=1024x64 ;;
            *) echo "ERROR: unknown grid kind $sub" >&2; exit 2 ;;
        esac
        case "$threads" in 4|8) ;; *) echo "ERROR: grid threads must be 4 or 8" >&2; exit 2 ;; esac
        for item in before:1 after:1 after:2 before:2 before:3 after:3; do
            arm=${item%%:*}; round=${item##*:}
            label="p378.1-516-${arm}-grid${sub}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
            existing=("$H/data/results/$PROFILE/p378-516-grid"/*"p378.1-516-${arm}-grid${sub}-${threads}t-r${round}-j"*/run.yaml)
            if [[ ${#existing[@]} -gt 0 ]]; then
                echo "part2 skip: round already recorded: ${existing[0]}"
                continue
            fi
            checkout=$(checkout_for "$arm")
            if [[ "$REHEARSE" != "1" ]]; then
                evo2_check_power_state / before
                evo2_idle_gate "$H" "$allocated_cpus" python3
            fi
            printf 'measure\tp378-516-grid-%s-%s\t%s\t%s\tp378-516-grid\t%s\tf64,c64,f32,c32\t%s\t%s\t%s\t%s\n' \
                "$sub" "$threads" "${SLURM_JOB_ID:-manual}" "$arm" "$threads" "$round" "$label" \
                "${SLURM_TIMELIMIT:-00:59:00}" "$(date -Iseconds)" \
                >> "$cell_tsv"
            run_record_grid_p2 "$label" "$regime" "$threads" "$checkout" "$shape" || { rc=$?; break 2; }
            if [[ "$REHEARSE" == "1" ]]; then
                rehearse_done=1
                break
            fi
        done
        if [[ "$REHEARSE" == "1" && "$rehearse_done" == "1" ]]; then
            break
        fi
    done
    echo "p378.1 part2 done job=${SLURM_JOB_ID:-unset} rc=$rc"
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

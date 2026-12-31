#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 01:00:00
# p411.1 evo2 perf job: colmat-rs#518 measurement on evo2.
#   before = 460d103b6dafff60850a99233decaecf7a1550cf (base on main)
#   after  = d357ce4c559c5191a20a45b8664731811d0ea179 (fix/513-self-scaling)
# Modes: build <before|after>, cell <8|16>.
# r3-only copy: runs only the missing round after:3 (10586 completed all others).
# Results stay under $SLURM_SUBMIT_DIR on evo2; checkouts, harness target and
# scratch stay in the worker slot on evo2.
cd "$SLURM_SUBMIT_DIR"
set -euo pipefail

W="$SLURM_SUBMIT_DIR"
S=${P411_SLOT_DIR:-$HOME/projects/workers/evo-w13/p411.1-518-d357ce4c}
H=$S/harness
T=$S/toolkit
BEFORE=$S/colmat-before
AFTER=$S/colmat-after
UP=$S/upstream-faer
PROFILE=evo2-zen5-16c-smt-off
BEFORE_SHA=460d103b6dafff60850a99233decaecf7a1550cf
AFTER_SHA=d357ce4c559c5191a20a45b8664731811d0ea179
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=1d7d4cc07fd983f59ea1246b919ebb716de8638e
TOOLKIT_SHA=6184315c529b7661fc01479972c6ab5035bcf428

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export TMPDIR=${TMPDIR:-$S/tmp}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$S/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$TMPDIR" "$W/logs" "$W/build" "$W/cells" "$W/runs"

mode=${1:?mode required}
shift || true
case "$mode" in build|cell) ;; *) echo "ERROR: mode must be build or cell (got '$mode')" >&2; exit 2 ;; esac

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
[[ -n "$cpu_mhz" ]] || cpu_mhz=$(awk '/^cpu MHz/{print $4; exit}' /proc/cpuinfo || true)

check_revs() {
    local got repo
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
    for repo in "$BEFORE" "$AFTER" "$UP"; do
        [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: $repo has tracked modifications" >&2; exit 2; }
    done
    [[ -z "$(git -C "$H" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: harness has tracked modifications" >&2; exit 2; }
    [[ -z "$(git -C "$T" status --porcelain --untracked-files=no)" ]] || { echo "ERROR: toolkit has tracked modifications" >&2; exit 2; }
    [[ ! -L "$H/target" ]] || { echo "ERROR: $H/target must not be a symlink" >&2; exit 2; }
    mkdir -p "$H/target"
}

echo "p411.1 init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) mhz=$cpu_mhz profile=$profile allocated_cpus=$allocated_cpus harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

build_arm() {
    local arm=$1 rev repo
    case "$arm" in
        before) rev=$BEFORE_SHA; repo=$BEFORE ;;
        after) rev=$AFTER_SHA; repo=$AFTER ;;
        *) echo "ERROR: build arm must be before or after (got '$arm')" >&2; exit 2 ;;
    esac
    local vendor=openblas features=fbench/link-openblas
    local out="$W/build/pin-${vendor}-${rev:0:12}.env"
    echo "build: arm=$arm rev=$rev vendor=$vendor features=$features"
    BENCH_VENDOR="$vendor" BENCH_FEATURES="$features" \
        "$H/scripts/build_for_faer_rev.sh" --checkout "$repo" --upstream "$UP" \
        --vendor "$vendor" --out "$out" --bin fbench --target-profile "$PROFILE"
    local bindir
    bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$out")
    local sha
    sha=$(sha256sum "$bindir/fbench" | awk '{print $1}')
    echo "build: arm=$arm binary=$bindir/fbench sha256=$sha"
    "$bindir/fbench" info --threads 1 > "$W/build/fbench-info-${arm}.txt"
    head -5 "$W/build/fbench-info-${arm}.txt"
}

verify_specs() {
    local arm=$1 envf=$2
    local bindir
    bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf")
    local spec family shape dtype order regime threads
    for spec in \
        "householder_apply|1024x64|f64|f|target|16" \
        "householder_apply|1024x64|f64|c|target|16" \
        "qr|1024x64|f64|f|target|16" \
        "qr|1024x64|f64|c|target|16" \
        "lu|512|f64|f|target|16" \
        "lu|1024|f64|f|target|16" \
        "lu|2048|f64|f|target|16" \
        "lu|4096|f64|f|target|16" \
        "full_piv_lu|1024|f64|f|target|16" \
        "eigh|1024|f64|f|target|16" \
        "svd_values|1024|f64|f|target|16"; do
        IFS='|' read -r family shape dtype order regime threads <<<"$spec"
        echo "verify: arm=$arm family=$family shape=$shape dtype=$dtype order=$order threads=$threads"
        FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads "$threads" --n "$shape" --dtype "$dtype" \
            --family "$family" --regime "$regime" --rows colmat,faer,lapack-openblas
    done
}

if [[ "$mode" == "build" ]]; then
    arm=${1:?build arm required}
    evo2_idle_gate "$H" "$allocated_cpus" python3
    build_arm "$arm"
    if [[ "$arm" == "before" ]]; then envf="$W/build/pin-openblas-${BEFORE_SHA:0:12}.env"; else envf="$W/build/pin-openblas-${AFTER_SHA:0:12}.env"; fi
    verify_specs "$arm" "$envf"
    python3 - "$W" "$H" "$T" "$arm" "$BEFORE_SHA" "$AFTER_SHA" "$FAER_SHA" "$PROFILE" "$cpu_mhz" <<'PY'
import hashlib, json, os, pathlib, subprocess, sys
w, h, t, arm, before, after, faer, profile, mhz = sys.argv[1:]
rev = before if arm == 'before' else after
def git(p, *a):
    return subprocess.check_output(['git', '-C', p, *a], text=True).strip()
def sha(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
out = {
    'campaign': 'p411.1-518-d357ce4c',
    'arm': arm,
    'colmat_before': before,
    'colmat_after': after,
    'arm_rev': rev,
    'upstream_faer': faer,
    'harness': git(h, 'rev-parse', 'HEAD'),
    'toolkit': git(t, 'rev-parse', 'HEAD'),
    'profile': profile,
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'cpu_mhz': float(mhz) if mhz else None,
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'time_limit': os.environ.get('SLURM_TIMELIMIT'),
    'fbench_sha256': sha(f'{h}/target/faer-rev/{rev[:12]}-openblas/release/fbench'),
}
pathlib.Path(w, 'build', f'build-provenance-{arm}.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance-' + arm + '.json', out)
PY
    echo "p411.1 build done: job=${SLURM_JOB_ID:-unset} arm=$arm"
else
    threads=${1:?cell threads required}
    case "$threads" in 8|16) ;; *) echo "ERROR: cell threads must be 8 or 16 (got '$threads')" >&2; exit 2 ;; esac
    cells_tsv="$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tround\tlabel\ttime_limit\tstarted_at\tended_at\trc\n' > "$cells_tsv"
    specs=("after:3")
    for spec in "${specs[@]}"; do
        arm=${spec%%:*}
        round=${spec##*:}
        if [[ "$arm" == "before" ]]; then checkout=$BEFORE; else checkout=$AFTER; fi
        if [[ "$threads" == "8" ]]; then
            suites=(p411-518-8t-f)
            cells_by_suite=("target/lu/512/f64/f/8|target/lu/1024/f64/f/8|target/lu/2048/f64/f/8|target/lu/4096/f64/f/8")
        else
            suites=(p411-518-16t-f p411-518-16t-c)
            cells_by_suite=(
                "target/householder_apply/1024x64/f64/f/16|target/qr/1024x64/f64/f/16|target/lu/512/f64/f/16|target/lu/1024/f64/f/16|target/lu/2048/f64/f/16|target/lu/4096/f64/f/16|target/full_piv_lu/1024/f64/f/16|target/eigh/1024/f64/f/16|target/svd_values/1024/f64/f/16"
                "target/householder_apply/1024x64/f64/c/16|target/qr/1024x64/f64/c/16"
            )
        fi
        for idx in "${!suites[@]}"; do
            suite=${suites[$idx]}
            cells_spec=${cells_by_suite[$idx]}
            IFS='|' read -r -a cells <<<"$cells_spec"
            label="p411.1-518-${arm}-${suite}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
            cell_args=()
            for c in "${cells[@]}"; do cell_args+=(--cells "$c"); done
            evo2_idle_gate "$H" "$allocated_cpus" python3
            suite_dir="$H/data/results/$PROFILE/$suite"
            mkdir -p "$suite_dir" "$W/runs/$suite"
            before_list="$W/cells/.before-${SLURM_JOB_ID:-manual}-${suite}.txt"
            after_list="$W/cells/.after-${SLURM_JOB_ID:-manual}-${suite}.txt"
            ls -1d "$suite_dir"/*/ 2>/dev/null | LC_ALL=C sort > "$before_list" || true
            started_at=$(date -Iseconds)
            cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" "$suite" \
                --vendor openblas --checkout "$checkout" --upstream "$UP" \
                "${cell_args[@]}" --engines colmat,faer,lapack-openblas \
                --reps 5 --aa 3 --prime-ms 250 --label "$label" \
                --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
            if [[ "$threads" == "8" ]]; then
                cmd=(taskset -c "$observer_cpus" "${cmd[@]}")
            fi
            echo "record_run: label=$label arm=$arm suite=$suite threads=$threads round=$round cmd=${cmd[*]}"
            rc=0
            (cd "$H" && "${cmd[@]}") || rc=$?
            ended_at=$(date -Iseconds)
            ls -1d "$suite_dir"/*/ 2>/dev/null | LC_ALL=C sort > "$after_list" || true
            while IFS= read -r nd; do
                [[ -n "$nd" ]] || continue
                cp -a "$nd" "$W/runs/$suite/"
            done < <(LC_ALL=C comm -13 "$before_list" "$after_list" || true)
            rm -f "$before_list" "$after_list"
            echo "record_run: label=$label rc=$rc started=$started_at ended=$ended_at"
            printf 'measure\tp411-518-%s-%st\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                "$suite" "$threads" "${SLURM_JOB_ID:-manual}" "$arm" "$suite" "$threads" "$round" \
                "$label" "${SLURM_TIMELIMIT:-unset}" "$started_at" "$ended_at" "$rc" >> "$cells_tsv"
            if [[ "$rc" -ne 0 ]]; then
                echo "ERROR: record_run failed for label=$label rc=$rc" >&2
                exit "$rc"
            fi
            evo2_check_power_state / after
        done
    done
    echo "p411.1 cell done: job=${SLURM_JOB_ID:-unset} threads=$threads"
fi

evo2_check_power_state / after

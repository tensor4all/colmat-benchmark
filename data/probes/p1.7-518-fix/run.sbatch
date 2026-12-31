#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=11000
#SBATCH -t 01:00:00
# p1.7 evo2 perf job: colmat-rs#518 fix measurement.
#   before = 460d103b6dafff60850a99233decaecf7a1550cf (base on main)
#   after  = 0b391d6cfa17a3a592af467f5ea6e7240b601666 (fix/513-self-scaling)
# Modes: build (both revisions + verify), cell (3 ABBA rounds of both suites).
# Results stay under $HOME/work/p1.7-518-fix on evo2; checkouts in the
# worker slot scratch directory.
set -euo pipefail
cd "$SLURM_SUBMIT_DIR"

W=${P17_WORK_DIR:-$HOME/work/p1.7-518-fix}
S=${P17_SLOT_DIR:-$HOME/projects/workers/evo-w8/p1.7-518-fix}
H=$W/harness
T=$W/toolkit
BEFORE=$S/colmat-before
AFTER=$S/colmat-after
UP=$S/upstream-faer
PROFILE=evo2-zen5-16c-smt-off
BEFORE_SHA=460d103b6dafff60850a99233decaecf7a1550cf
AFTER_SHA=0b391d6cfa17a3a592af467f5ea6e7240b601666
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=1d7d4cc07fd983f59ea1246b919ebb716de8638e
TOOLKIT_SHA=6184315c529b7661fc01479972c6ab5035bcf428

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
export TMPDIR=${TMPDIR:-$S/tmp}
mkdir -p "$PINNED_EVIDENCE_DIR" "$TMPDIR" "$W/logs" "$W/build" "$W/cells" "$W/compare"

source "$H/scripts/evo2/common.sh"

mode=${1:?mode required}
shift || true
case "$mode" in build|cell) ;; *) echo "ERROR: mode must be build or cell (got '$mode')" >&2; exit 2 ;; esac

evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu /
evo2_check_power_state / before
profile=$(evo2_detect_profile /)
allocated_cpus=$(evo2_read_allocated_cpus /)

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
    [[ -d "$H/target" && ! -L "$H/target" ]] || { echo "ERROR: $H/target must be a real directory, not a symlink" >&2; exit 2; }
}

echo "p1.7 init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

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

verify_specs() {
    local envf=$1
    local bindir
    bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf")
    local spec family shape dtype order regime
    for spec in \
        "householder_apply|1024x64|f64|f|target" \
        "qr|1024x64|f64|f|target" \
        "lu|2048|f64|f|target" \
        "lu|4096|f64|f|target" \
        "householder_apply|1024x64|f64|c|target" \
        "qr|1024x64|f64|c|target"; do
        IFS='|' read -r family shape dtype order regime <<<"$spec"
        echo "verify: $(basename "$envf") family=$family shape=$shape dtype=$dtype order=$order threads=16"
        FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
            "$bindir/fbench" verify --threads 16 --n "$shape" --dtype "$dtype" \
            --family "$family" --regime "$regime" --rows colmat,faer,lapack-openblas
    done
}

if [[ "$mode" == "build" ]]; then
    evo2_idle_gate "$H" "$allocated_cpus" python3
    build_arm "$BEFORE_SHA" "$BEFORE"
    build_arm "$AFTER_SHA" "$AFTER"
    verify_specs "$W/build/pin-openblas-${BEFORE_SHA:0:12}.env"
    verify_specs "$W/build/pin-openblas-${AFTER_SHA:0:12}.env"
    python3 - "$W" "$S" "$BEFORE_SHA" "$AFTER_SHA" "$FAER_SHA" "$H" "$T" <<'PY'
import hashlib, json, os, pathlib, subprocess, sys
w, s, before, after, faer, h, t = sys.argv[1:]
def rev(p): return subprocess.check_output(['git', '-C', p, 'rev-parse', 'HEAD'], text=True).strip()
def sha(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
out = {
    'campaign': 'p1.7-518-fix',
    'colmat_before': before,
    'colmat_after': after,
    'upstream_faer': faer,
    'harness': rev(h),
    'toolkit': rev(t),
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'fbench_before_sha256': sha(f'{w}/harness/target/faer-rev/{before[:12]}-openblas/release/fbench'),
    'fbench_after_sha256': sha(f'{w}/harness/target/faer-rev/{after[:12]}-openblas/release/fbench'),
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json', out)
PY
    echo "p1.7 build done: job=${SLURM_JOB_ID:-unset}"
else
    cells_tsv="$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tround\tlabel\ttime_limit\tstarted_at\tended_at\trc\n' \
        > "$cells_tsv"
    F_CELLS=(
        "target/householder_apply/1024x64/f64/f/16"
        "target/qr/1024x64/f64/f/16"
        "target/lu/2048/f64/f/16"
        "target/lu/4096/f64/f/16"
    )
    C_CELLS=(
        "target/householder_apply/1024x64/f64/c/16"
        "target/qr/1024x64/f64/c/16"
    )
    specs=("before:1" "after:1" "after:2" "before:2" "before:3" "after:3")
    for spec in "${specs[@]}"; do
        arm=${spec%%:*}
        round=${spec##*:}
        if [[ "$arm" == "before" ]]; then checkout=$BEFORE; else checkout=$AFTER; fi
        for suite in f c; do
            if [[ "$suite" == "f" ]]; then
                cells=("${F_CELLS[@]}")
            else
                cells=("${C_CELLS[@]}")
            fi
            label="p1.7-518-fix-${arm}-${suite}-16t-r${round}-j${SLURM_JOB_ID:-manual}"
            cell_args=()
            for c in "${cells[@]}"; do cell_args+=(--cells "$c"); done
            evo2_idle_gate "$H" "$allocated_cpus" python3
            started_at=$(date -Iseconds)
            cmd=(python3 "$H/scripts/record_run.py" "$PROFILE" "p17-518-${suite}" \
                --vendor openblas --checkout "$checkout" --upstream "$UP" \
                "${cell_args[@]}" --engines colmat,faer,lapack-openblas \
                --reps 5 --aa 3 --prime-ms 250 --label "$label" \
                --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
            echo "record_run: label=$label arm=$arm suite=$suite round=$round cmd=${cmd[*]}"
            rc=0
            (cd "$H" && "${cmd[@]}") || rc=$?
            ended_at=$(date -Iseconds)
            echo "record_run: label=$label rc=$rc started=$started_at ended=$ended_at"
            printf 'measure\tp17-518-%s-16t\t%s\t%s\tp17-518-%s\t16\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                "$suite" "${SLURM_JOB_ID:-manual}" "$arm" "$suite" "$round" "$label" \
                "${SLURM_TIMELIMIT:-unset}" "$started_at" "$ended_at" "$rc" >> "$cells_tsv"
            if [[ "$rc" -ne 0 ]]; then
                echo "ERROR: record_run failed for label=$label rc=$rc" >&2
                exit "$rc"
            fi
            evo2_check_power_state / after
        done
    done
    echo "p1.7 cell done: job=${SLURM_JOB_ID:-unset} runs=12"
fi

evo2_check_power_state / after

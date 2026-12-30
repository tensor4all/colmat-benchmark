#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 01:00:00
# One p371.1 evo2 perf job: `build` or `cell <threads>` (4 or 16).
# Each cell job runs all 13 probe cells for its thread count, before/after
# alternating ABBA in the same job: three rounds per arm
# (before, after, after, before, before, after).  Every arm-round invokes
# record_run once for the F-order suite and once for the C-order suite with the
# exact cells selected (--cells), so the whole job stays inside one hour.
# Results stay under ~/work/p371.1-colmat518/ on evo2. colmat-rs#518 cells only.
set -euo pipefail

W=${P371_WORK_DIR:-$HOME/work/p371.1-colmat518}
H=$W/harness
T=$W/toolkit
BEFORE=$W/extern/colmat-before
AFTER=$W/extern/colmat-after
UP=$W/extern/upstream-faer
PROFILE=evo2-zen5-16c-smt-off
BEFORE_SHA=460d103b6dafff60850a99233decaecf7a1550cf
AFTER_SHA=335fb5f76621695821f6636966025356c9e9d679
FAER_SHA=0539947ffb757a739d7e703a7d2fa0c792a909c1
HARNESS_SHA=1d7d4cc07fd983f59ea1246b919ebb716de8638e
TOOLKIT_SHA=4d1ddd57e37a5748c0761515bbd9e92e73308748

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_EVIDENCE_DIR=${PINNED_EVIDENCE_DIR:-$W/failed-evidence/${SLURM_JOB_ID:-manual}}
mkdir -p "$PINNED_EVIDENCE_DIR" "$W/logs" "$W/build" "$W/compare" "$W/cells"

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

echo "p371.1 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus observer_cpus=$observer harness=$(git -C "$H" rev-parse HEAD) toolkit=$(git -C "$T" rev-parse HEAD)"
check_revs

# family|shape|dtype|order|regime|slug
SPECS=(
  "householder_apply|1024x64|f64|f|target|householder_apply-f64-f-1024x64"
  "qr|1024x64|f64|f|target|qr-f64-f-1024x64"
  "lu|1024x64|c64|f|target|lu-c64-f-1024x64"
  "lu|64x1024|f64|f|target|lu-f64-f-64x1024"
  "svd_values|512|c64|f|target|svd_values-c64-f-512"
  "eigh|64|f64|f|target|eigh-f64-f-64"
  "qr_factor|1024x64|f64|c|target|qr_factor-f64-c-1024x64"
  "qr|1024x64|f64|c|target|qr-f64-c-1024x64"
  "lu|1024x64|c64|c|target|lu-c64-c-1024x64"
  "lu|64x1024|f64|c|target|lu-f64-c-64x1024"
  "householder_apply|1024x64|f64|c|target|householder_apply-f64-c-1024x64"
  "gemm|64x64x64|f64|f|gemm-tiny|gemm-f64-f-64x64x64"
  "gemm|32x32x32|c64|f|gemm-tiny|gemm-c64-f-32x32x32"
)

# Exact cell selectors (regime/family/shape/dtype/order), threads appended per job.
F_BASE=(
  "target/householder_apply/1024x64/f64/f"
  "target/qr/1024x64/f64/f"
  "target/lu/1024x64/c64/f"
  "target/lu/64x1024/f64/f"
  "target/svd_values/512/c64/f"
  "target/eigh/64/f64/f"
  "gemm-tiny/gemm/64x64x64/f64/f"
  "gemm-tiny/gemm/32x32x32/c64/f"
)
C_BASE=(
  "target/qr_factor/1024x64/f64/c"
  "target/qr/1024x64/f64/c"
  "target/lu/1024x64/c64/c"
  "target/lu/64x1024/f64/c"
  "target/householder_apply/1024x64/f64/c"
)

run_suite() {
    local arm=$1 threads=$2 suite=$3 round=$4
    shift 4
    local checkout label rc=0
    if [[ "$arm" == "before" ]]; then
        checkout=$BEFORE
    else
        checkout=$AFTER
    fi
    label="p371.1-518-${arm}-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
    local -a cell_args=()
    local c
    for c in "$@"; do
        cell_args+=(--cells "${c}/${threads}")
    done
    # The campaign build template names {vendor}, and the pinned campaign-toolkit
    # (4d1ddd57, #193) refuses a vendorless suite whose template requires one.  As in
    # p370.1, declare the OpenBLAS arm and record with --vendor openblas; the
    # comparison of interest is still the colmat/faer rows.
    local -a cmd=(python3 scripts/record_run.py "$PROFILE" "$suite" --vendor openblas --checkout "$checkout" --upstream "$UP" "${cell_args[@]}" --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label "$label" --job-id "${SLURM_JOB_ID:-manual}" --no-publish --allow-local-commits)
    echo "record_run: label=$label threads=$threads suite=$suite cells=${#@} cmd=${cmd[*]}"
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

    # Correctness check for every spec at 4T on both revisions.
    verify_specs() {
        local envf=$1 threads=$2
        local bindir
        bindir=$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$envf")
        local spec family shape dtype order regime slug
        for spec in "${SPECS[@]}"; do
            IFS='|' read -r family shape dtype order regime slug <<<"$spec"
            echo "verify: $(basename "$envf") family=$family shape=$shape dtype=$dtype order=$order threads=$threads"
            FBENCH_ORDER="$order" FBENCH_PROFILE="$PROFILE" \
                "$bindir/fbench" verify --threads "$threads" --n "$shape" --dtype "$dtype" \
                --family "$family" --regime "$regime" --rows colmat,faer,lapack-openblas
        done
    }
    verify_specs "$W/build/pin-openblas-${BEFORE_SHA:0:12}.env" 4
    verify_specs "$W/build/pin-openblas-${AFTER_SHA:0:12}.env" 4
    python3 - "$W" "$BEFORE_SHA" "$AFTER_SHA" "$FAER_SHA" "$H" "$T" <<'PY'
import json, pathlib, subprocess, sys
w, before, after, faer, h, t = sys.argv[1:]
def rev(p): return subprocess.check_output(['git','-C',p,'rev-parse','HEAD'], text=True).strip()
out = {
    'campaign': 'p371.1-colmat518',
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
    echo "p371.1 build done job=${SLURM_JOB_ID:-unset}"
else
    threads=$1
    case "$threads" in
        4|16) ;;
        *) echo "ERROR: threads must be 4 or 16, got '$threads'" >&2; exit 2 ;;
    esac
    evo2_check_power_state / before
    rc=0
    printf 'step\tcell_id\tjob_id\tarm\tsuite\tthreads\tround\tlabel\ttime_limit\tstarted_at\n' \
        > "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
    for item in before:1 after:1 after:2 before:2 before:3 after:3; do
        arm=${item%%:*}
        round=${item##*:}
        for suite in p371-518-f p371-518-c; do
            if [[ "$suite" == "p371-518-f" ]]; then
                cells=("${F_BASE[@]}")
            else
                cells=("${C_BASE[@]}")
            fi
            evo2_idle_gate "$H" "$allocated_cpus" python3
            label="p371.1-518-${arm}-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
            printf 'measure\tp371-518-%s-%st\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                "${suite##*-}" "$threads" "${SLURM_JOB_ID:-manual}" "$arm" "$suite" \
                "$threads" "$round" "$label" "${SLURM_TIMELIMIT:-01:00:00}" \
                "$(date -Iseconds)" >> "$W/cells/${SLURM_JOB_ID:-manual}.tsv"
            run_suite "$arm" "$threads" "$suite" "$round" "${cells[@]}" || { rc=$?; break 2; }
        done
    done

    # Diagnostic faer-control comparison for each suite and ABBA round pair.
    # The primary result is the ABBA median; a control refusal is recorded, not fatal here.
    if [[ $rc -eq 0 ]]; then
        : > "$W/compare/${SLURM_JOB_ID:-manual}.status.tsv"
        for suite in p371-518-f p371-518-c; do
            for round in 1 2 3; do
                bpat="p371.1-518-before-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
                cpat="p371.1-518-after-${suite##*-}-${threads}t-r${round}-j${SLURM_JOB_ID:-manual}"
                mapfile -t bdirs < <(find "$H/data/results/$PROFILE/$suite" -maxdepth 1 -type d -name "*${bpat}*")
                mapfile -t cdirs < <(find "$H/data/results/$PROFILE/$suite" -maxdepth 1 -type d -name "*${cpat}*")
                cmp="$W/compare/${SLURM_JOB_ID:-manual}-${suite##*-}-r${round}.compare.json"
                if [[ ${#bdirs[@]} -eq 1 && ${#cdirs[@]} -eq 1 ]]; then
                    crc=0
                    python3 "$H/scripts/candidate_compare.py" \
                        --baseline "${bdirs[0]}" --candidate "${cdirs[0]}" \
                        --checkout "$AFTER" --json "$cmp" || crc=$?
                    printf '%s\t%s\t%s\t%s\n' "$suite" "$round" "$crc" "$cmp" \
                        >> "$W/compare/${SLURM_JOB_ID:-manual}.status.tsv"
                else
                    printf '%s\t%s\t%s\t%s\n' "$suite" "$round" "2" \
                        "dirs:${#bdirs[@]}/${#cdirs[@]}" >> "$W/compare/${SLURM_JOB_ID:-manual}.status.tsv"
                fi
            done
        done
    fi
    echo "p371.1 cell done threads=$threads job=${SLURM_JOB_ID:-unset} rc=$rc"
fi

if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
    echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

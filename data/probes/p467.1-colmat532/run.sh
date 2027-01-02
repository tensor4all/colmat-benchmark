#!/usr/bin/env bash
set -euo pipefail

cd "$SLURM_SUBMIT_DIR"
export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
export CARGO_BUILD_JOBS=48
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS

mkdir -p logs results build bin
source ./guard.sh

BASE_SHA="6a3d1a0b4e7421d7ce98393b365f69a30c4f912f"
MAIN_SHA="1e5771e63b0e86a581743ff19c12836ff6454781"
BRANCH_SHA="4f3bd8da57a2558d0593d9066ec1eba14343ad4e"
FAER_SHA="0539947ffb757a739d7e703a7d2fa0c792a909c1"

EXP_BASE_BIN_SHA="9a79a254716d499b7dad1cfe3cbca4f30ee976b74546fb130cb57a2956531d42"
EXP_MAIN_BIN_SHA="3fc2c1d6101d44c8b027da7a644a48b4f3a53bbcd9dc95b11dc84376b5e629e4"
EXP_REUSED_LOCK_SHA="37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da"

echo "=== p467.1 colmat-rs#532 build+3arm-cells job=${SLURM_JOB_ID} host=$(hostname) date=$(date -Is) ==="
echo "cwd=$PWD submit_dir=$SLURM_SUBMIT_DIR"

read -ra ALLOC_ARR <<< "$(get_allocated_cpus)"
NUM_ALLOC="${#ALLOC_ARR[@]}"
if (( NUM_ALLOC < 60 )); then
    echo "ERROR: expected 60 allocated CPUs on keyaki, got $NUM_ALLOC" >&2
    exit 2
fi

check_host_and_power pre
dump_host_facts results/host_facts.txt

# 1. Verify git pins for branch and upstream faer
got_branch="$(git -C src/colmat-branch rev-parse HEAD)"
got_faer="$(git -C src/upstream-faer rev-parse HEAD)"
[[ "$got_branch" == "$BRANCH_SHA" ]] || { echo "ERROR: branch $got_branch != $BRANCH_SHA" >&2; exit 2; }
[[ "$got_faer" == "$FAER_SHA" ]] || { echo "ERROR: upstream faer $got_faer != $FAER_SHA" >&2; exit 2; }
echo "pins verified: branch=$got_branch faer=$got_faer"

# 2. Verify reused baseline and main binaries from job 19149 (staged into bin/)
echo -e "arm\tcolmat_sha\tbin_sha256\tlock_sha256\tbuild_s\tsource" > results/binaries_sha256.tsv

verify_reused_bin() {
    local arm="$1"
    local colmat_sha="$2"
    local exp_sha="$3"
    local bin_path="bin/fbench-${arm}"
    if [[ ! -x "$bin_path" ]]; then
        echo "ERROR: missing reused binary ${bin_path}" >&2
        exit 3
    fi
    local got_sha
    got_sha="$(sha256sum "$bin_path" | awk '{print $1}')"
    if [[ "$got_sha" != "$exp_sha" ]]; then
        echo "ERROR: sha256 mismatch for ${bin_path}: got ${got_sha}, expected ${exp_sha}" >&2
        exit 3
    fi
    echo -e "${arm}\t${colmat_sha}\t${got_sha}\t${EXP_REUSED_LOCK_SHA}\t0\treused-19149" >> results/binaries_sha256.tsv
    echo "verified reused ${bin_path} sha256=${got_sha}"
}

verify_reused_bin baseline "$BASE_SHA" "$EXP_BASE_BIN_SHA"
verify_reused_bin main "$MAIN_SHA" "$EXP_MAIN_BIN_SHA"

# 3. Build fbench-branch with the exact 19149 harness build recipe
env_out="$PWD/build/pin-openblas-branch.env"
t0=$(date +%s)
echo "--- building branch (${BRANCH_SHA}) ---"
BENCH_VENDOR=openblas \
    src/harness/scripts/build_for_faer_rev.sh \
    --checkout "$PWD/src/colmat-branch" \
    --upstream "$PWD/src/upstream-faer" \
    --vendor openblas \
    --out "$env_out" \
    --bin fbench \
    --target-cpu default \
    --target-features default
t1=$(date +%s)
dt=$((t1 - t0))
bin_dir="$(bash -c 'source "$1"; printf %s "$BIN_DIR"' _ "$env_out")"
cp -f "$bin_dir/fbench" "bin/fbench-branch"
chmod +x "bin/fbench-branch"
branch_bin_sha="$(sha256sum "bin/fbench-branch" | awk '{print $1}')"
branch_lock_sha="$(bash -c 'source "$1"; printf %s "$BUILD_LOCK_SHA256"' _ "$env_out")"
echo -e "branch\t${BRANCH_SHA}\t${branch_bin_sha}\t${branch_lock_sha}\t${dt}\tbuilt-in-job-${SLURM_JOB_ID}" >> results/binaries_sha256.tsv
cp -f "$env_out" "results/pin-openblas-branch.env"
echo "built bin/fbench-branch in ${dt}s bin_sha256=${branch_bin_sha} lock_sha256=${branch_lock_sha}"

env -u OPENBLAS_NUM_THREADS -u OMP_NUM_THREADS -u RAYON_NUM_THREADS -u MKL_NUM_THREADS \
    bin/fbench-branch info --threads 1 > results/fbench-info-branch-t1.txt
env -u OPENBLAS_NUM_THREADS -u OMP_NUM_THREADS -u RAYON_NUM_THREADS -u MKL_NUM_THREADS \
    bin/fbench-branch info --threads 60 > results/fbench-info-branch-t60.txt
echo "--- fbench info (branch, 60T) ---"
grep -E '^(vendor\.|host\.|threads\.)' results/fbench-info-branch-t60.txt

# 4. Correctness verification on fbench-branch (order=f, 4T + 60T smoke)
PIN_4="$(slice_cpus_from_alloc 4 "${ALLOC_ARR[@]}")"
PIN_60="$(slice_cpus_from_alloc 60 "${ALLOC_ARR[@]}")"
echo "--- verify branch order=f 4T ---"
env -u OPENBLAS_NUM_THREADS -u OMP_NUM_THREADS -u RAYON_NUM_THREADS -u MKL_NUM_THREADS \
    FBENCH_ORDER=f FBENCH_PROFILE="keyaki-zen2-60c-smt-off" \
    taskset -c "$PIN_4" bin/fbench-branch verify \
    --threads 4 --n 4096x256 --dtype f64,c64 \
    --family householder_apply --regime linalg-tall \
    --rows colmat,faer,lapack-openblas

echo "--- verify branch order=f 60T smoke ---"
env -u OPENBLAS_NUM_THREADS -u OMP_NUM_THREADS -u RAYON_NUM_THREADS -u MKL_NUM_THREADS \
    FBENCH_ORDER=f FBENCH_PROFILE="keyaki-zen2-60c-smt-off" \
    taskset -c "$PIN_60" bin/fbench-branch verify \
    --threads 60 --n 4096x96 --dtype f64 \
    --family householder_apply --regime linalg-tall \
    --rows colmat,faer,lapack-openblas

# 5. Three-arm order=f scaling cells: T = 16, 32, 60; shapes 4096x96, 4096x256, 16384x256; f64/c64
IDLE_SECS=3
MAX_BUSY_PCT=5.0
CELLS_SPEC="4096x96:f64,4096x256:f64,16384x256:f64,4096x96:c64,4096x256:c64,16384x256:c64"

for T in 16 32 60; do
    PIN_CPUS="$(slice_cpus_from_alloc "$T" "${ALLOC_ARR[@]}")"
    if (( T < 60 )); then
        OBSERVER_PIN="${ALLOC_ARR[$((NUM_ALLOC - 1))]}"
    else
        OBSERVER_PIN=""
    fi
    WATCH_CPUS="$PIN_CPUS"
    echo "--- order=f threads=${T} cells=${CELLS_SPEC} pin_cpus=${PIN_CPUS} observer=${OBSERVER_PIN:-none} ---"
    check_host_and_power "f-t${T}-pre"
    check_idle_domain "f-t${T}-pre" 3

    if [[ -n "$OBSERVER_PIN" ]]; then
        taskset -c "$OBSERVER_PIN" python3 driver.py \
            --work-dir "$PWD" \
            --mode cells --order f --threads "$T" --cpus "$PIN_CPUS" --observer "$OBSERVER_PIN" \
            --cells "$CELLS_SPEC" \
            --job-id "$SLURM_JOB_ID" --host "$(hostname -s)" \
            --nproc-all "$(nproc --all)" --nproc-alloc "$NUM_ALLOC" \
            --rounds 3 --reps 5 --prime-ms 250 \
            --out-tsv "results/rows_f_t${T}.tsv" \
            --out-jsonl "results/rows_f_t${T}.jsonl"
    else
        python3 driver.py \
            --work-dir "$PWD" \
            --mode cells --order f --threads "$T" --cpus "$PIN_CPUS" --observer "" \
            --cells "$CELLS_SPEC" \
            --job-id "$SLURM_JOB_ID" --host "$(hostname -s)" \
            --nproc-all "$(nproc --all)" --nproc-alloc "$NUM_ALLOC" \
            --rounds 3 --reps 5 --prime-ms 250 \
            --out-tsv "results/rows_f_t${T}.tsv" \
            --out-jsonl "results/rows_f_t${T}.jsonl"
    fi

    check_idle_domain "f-t${T}-post" 1
    check_host_and_power "f-t${T}-post"
done

python3 harvest.py --work-dir "$PWD"
echo "P467_1_OK job=${SLURM_JOB_ID} branch=${BRANCH_SHA} bin_sha256=${branch_bin_sha} lock_sha256=${branch_lock_sha} date=$(date -Is)"

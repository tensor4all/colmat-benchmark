#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 00:30:00
# One p281.2 cell (dtype, k, n) per exclusive evo2 perf Slurm job.
# Builds/refreshes the probe inside the job, runs the cell measurement with the
# existing FreqSampler over measured CPU 0 and observer CPUs 8-15, then gates the
# staged result on post-measurement idle and power checks before publishing it.
set -euo pipefail

export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
export CARGO_BUILD_JOBS=4

CELL_ID=${P281_CELL_ID:?P281_CELL_ID is required}
DTYPE=${P281_DTYPE:?P281_DTYPE is required}
K=${P281_K:?P281_K is required}
N=${P281_N:?P281_N is required}
WORK_DIR=${P281_WORK_DIR:?P281_WORK_DIR is required}
HARNESS_DIR=${P281_HARNESS_DIR:?P281_HARNESS_DIR is required}
COLMAT_SHA=${P281_COLMAT_SHA:?P281_COLMAT_SHA is required}

source "$HARNESS_DIR/scripts/evo2/common.sh"

evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / before

profile=$(evo2_detect_profile /)
allocated_cpus=$(evo2_read_allocated_cpus /)
echo "p281 job init: job=${SLURM_JOB_ID:-unset} cell=$CELL_ID dtype=$DTYPE k=$K n=$N profile=$profile allocated_cpus=$allocated_cpus nproc=$(nproc) host=$(hostname)"

actual_sha=$(git -C "$WORK_DIR/extern/colmat" rev-parse HEAD)
if [[ "$actual_sha" != "$COLMAT_SHA" ]]; then
    echo "ERROR: colmat checkout is $actual_sha, expected pin $COLMAT_SHA" >&2
    exit 2
fi

harness_rev=""
if [[ -r "$HARNESS_DIR/HARNESS_REV" ]]; then
    harness_rev=$(tr -d '[:space:]' < "$HARNESS_DIR/HARNESS_REV")
elif git -C "$HARNESS_DIR" rev-parse HEAD >/dev/null 2>&1; then
    harness_rev=$(git -C "$HARNESS_DIR" rev-parse HEAD)
else
    harness_rev="unknown"
fi

mkdir -p "$WORK_DIR/bin" "$WORK_DIR/target" "$WORK_DIR/results" "$WORK_DIR/staging" "$WORK_DIR/logs" "$WORK_DIR/failed-evidence"

echo "p281 build: cargo build --release --locked --manifest-path $HARNESS_DIR/p281-probe/Cargo.toml (colmat pin $actual_sha harness $harness_rev)"
cargo build --release --locked \
    --manifest-path "$HARNESS_DIR/p281-probe/Cargo.toml" \
    --target-dir "$WORK_DIR/target"
cp "$WORK_DIR/target/release/p281-probe" "$WORK_DIR/bin/p281-probe"
binary_sha=$(sha256sum "$WORK_DIR/bin/p281-probe" | awk '{print $1}')
echo "p281 binary: sha256=$binary_sha harness_rev=$harness_rev"

# Archive any previous final artifacts for this cell so a failed rerun can never
# leave stale accepted rows behind.
attempt_dir="$WORK_DIR/results/attempts/${CELL_ID}-${SLURM_JOB_ID:-nojob}-$(date +%s)"
for suffix in .tsv .raw.tsv .meta.json .stderr.txt; do
    f="$WORK_DIR/results/${CELL_ID}${suffix}"
    if [[ -e "$f" ]]; then
        mkdir -p "$attempt_dir"
        mv "$f" "$attempt_dir/"
    fi
done

stage_dir="$WORK_DIR/staging/${SLURM_JOB_ID:-nojob}"
rm -rf "$stage_dir"
mkdir -p "$stage_dir"

evo2_idle_gate "$HARNESS_DIR" "$allocated_cpus" python3

rc=0
python3 "$HARNESS_DIR/scripts/p281_438_run.py" \
    --harness "$HARNESS_DIR" \
    --work-dir "$WORK_DIR" \
    --out-dir "$stage_dir" \
    --probe-bin "$WORK_DIR/bin/p281-probe" \
    --cell-id "$CELL_ID" \
    --dtype "$DTYPE" \
    --k "$K" \
    --n "$N" \
    --pin "$COLMAT_SHA" \
    --binary-sha "$binary_sha" \
    --harness-rev "$harness_rev" \
    --cpus-measured 0 \
    --cpus-observer 8-15 || rc=$?
echo "p281 runner: cell=$CELL_ID job=${SLURM_JOB_ID:-unset} rc=$rc wall_epoch=$(date +%s)"

post_ok=1
if ! (evo2_idle_gate "$HARNESS_DIR" "$allocated_cpus" python3); then
    post_ok=0
fi
if ! evo2_check_power_state / after; then
    post_ok=0
fi
if [[ "$post_ok" -ne 1 ]]; then
    fail_dir="$WORK_DIR/failed-evidence/${SLURM_JOB_ID:-nojob}"
    mkdir -p "$fail_dir"
    mv "$stage_dir"/* "$fail_dir"/ 2>/dev/null || true
    echo "ERROR: post-measurement idle/power drift after p281 job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi

# Publish staged artifacts only after the post checks pass.
for f in "$stage_dir"/*; do
    [[ -e "$f" ]] || continue
    mv "$f" "$WORK_DIR/results/"
done
exit "$rc"

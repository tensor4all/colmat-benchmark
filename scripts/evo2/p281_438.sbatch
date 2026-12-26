#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:30:00
# One p281.2 cell (dtype, k, n) per exclusive evo2 perf Slurm job.
# Builds the probe inside the first job only, then runs the cell measurement with
# the existing FreqSampler over measured CPU 0 and observer CPUs 8-15.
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

mkdir -p "$WORK_DIR/bin" "$WORK_DIR/target" "$WORK_DIR/results" "$WORK_DIR/logs"

evo2_idle_gate "$HARNESS_DIR" "$allocated_cpus" python3

if [[ ! -x "$WORK_DIR/bin/p281-probe" ]]; then
    echo "p281 build: cargo build --release --manifest-path $HARNESS_DIR/p281-probe/Cargo.toml (colmat pin $actual_sha)"
    cargo build --release --locked \
        --manifest-path "$HARNESS_DIR/p281-probe/Cargo.toml" \
        --target-dir "$WORK_DIR/target"
    cp "$WORK_DIR/target/release/p281-probe" "$WORK_DIR/bin/p281-probe"
fi

rc=0
python3 "$HARNESS_DIR/scripts/p281_438_run.py" \
    --harness "$HARNESS_DIR" \
    --work-dir "$WORK_DIR" \
    --probe-bin "$WORK_DIR/bin/p281-probe" \
    --cell-id "$CELL_ID" \
    --dtype "$DTYPE" \
    --k "$K" \
    --n "$N" \
    --pin "$COLMAT_SHA" \
    --cpus-measured 0 \
    --cpus-observer 8-15 || rc=$?
echo "p281 runner: cell=$CELL_ID job=${SLURM_JOB_ID:-unset} rc=$rc wall_epoch=$(date +%s)"

if ! evo2_check_power_state / after; then
    echo "ERROR: post-measurement power drift after p281 job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

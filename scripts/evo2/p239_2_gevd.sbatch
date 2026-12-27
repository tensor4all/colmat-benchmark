#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:30:00
# One p239.2 GEVD action per exclusive evo2 perf job: either the release build
# (followed by verify-only checks at n = 384, 512, 768) or one
# (dtype, n, threads, block width, run) cell recorded by driver-bench/gevd/record.py.
set -euo pipefail

export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
export CARGO_BUILD_JOBS=4

ACTION=${GEVD_ACTION:?GEVD_ACTION is required}
WORK_DIR=${GEVD_WORK_DIR:?GEVD_WORK_DIR is required}
HARNESS_DIR=${GEVD_HARNESS_DIR:?GEVD_HARNESS_DIR is required}

source "$HARNESS_DIR/scripts/evo2/common.sh"

evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / before

profile=$(evo2_detect_profile /)
allocated_cpus=$(evo2_read_allocated_cpus /)
harness_rev=$(git -C "$HARNESS_DIR" rev-parse HEAD 2>/dev/null || echo unknown)
echo "p239.2 gevd job init: job=${SLURM_JOB_ID:-unset} action=$ACTION profile=$profile allocated_cpus=$allocated_cpus nproc=$(nproc) host=$(hostname) harness_rev=$harness_rev"

mkdir -p "$WORK_DIR/bin" "$WORK_DIR/target" "$WORK_DIR/results" "$WORK_DIR/logs" "$WORK_DIR/failed-evidence"

if [[ "$ACTION" == "build" ]]; then
    rm -f "$WORK_DIR/bin/driver-bench-gevd"
    cargo build --release --locked \
        --manifest-path "$HARNESS_DIR/driver-bench/gevd/Cargo.toml" \
        --target-dir "$WORK_DIR/target"
    cp "$WORK_DIR/target/release/driver-bench-gevd" "$WORK_DIR/bin/driver-bench-gevd"
    sha256sum "$WORK_DIR/bin/driver-bench-gevd"
    "$WORK_DIR/bin/driver-bench-gevd" --version
    for n in 384 512 768; do
        "$WORK_DIR/bin/driver-bench-gevd" f64 "$n" 1 64 --verify-only
    done
    exit 0
fi

[[ "$ACTION" == "cell" ]] || { echo "ERROR: unknown GEVD_ACTION=$ACTION" >&2; exit 2; }
FMT=${GEVD_FMT:?GEVD_FMT is required}
N=${GEVD_N:?GEVD_N is required}
THREADS=${GEVD_THREADS:?GEVD_THREADS is required}
WIDTH=${GEVD_WIDTH:?GEVD_WIDTH is required}
BIN="$WORK_DIR/bin/driver-bench-gevd"
[[ -x "$BIN" ]] || { echo "ERROR: binary missing: $BIN" >&2; exit 2; }
PYTHON_BIN=/home/shinaoka/work/colmat-evo2-weekly-20261221/venv/bin/python
export PYTHONPATH=/home/shinaoka/work/colmat-evo2-weekly-20261221/toolkit${PYTHONPATH:+:$PYTHONPATH}

evo2_idle_gate "$HARNESS_DIR" "$allocated_cpus" python3

rc=0
"$PYTHON_BIN" "$HARNESS_DIR/driver-bench/gevd/record.py" \
    "$BIN" "$WORK_DIR/results" "$FMT" "$N" "$THREADS" "$WIDTH" || rc=$?
echo "p239.2 gevd cell: job=${SLURM_JOB_ID:-unset} fmt=$FMT n=$N threads=$THREADS width=$WIDTH rc=$rc"

post_ok=1
if ! (evo2_idle_gate "$HARNESS_DIR" "$allocated_cpus" python3); then
    post_ok=0
fi
if ! (evo2_check_power_state / after); then
    post_ok=0
fi
if [[ "$post_ok" -ne 1 ]]; then
    fail_dir="$WORK_DIR/failed-evidence/${SLURM_JOB_ID:-nojob}"
    mkdir -p "$fail_dir"
    if [[ -d "$WORK_DIR/results/${SLURM_JOB_ID:-nojob}" ]]; then
        mv "$WORK_DIR/results/${SLURM_JOB_ID:-nojob}" "$fail_dir/result"
    fi
    echo "ERROR: post-measurement idle/power drift after p239.2 gevd job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

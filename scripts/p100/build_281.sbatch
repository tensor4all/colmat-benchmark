#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:20:00
set -euo pipefail

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
REPO="$1"
echo "build_281 job=$SLURM_JOB_ID host=$(hostname) nproc=$(nproc) repo=$REPO"
# Run from the checkout so rustup picks its rust-toolchain.toml (same fingerprint as
# measure.py's in-job build) and scrub the same ambient build variables as common.sh.
cd "$REPO"
unset BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM \
    FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
CARGO_BUILD_JOBS=$(nproc) cargo build --release -p colmat --features bench-internals --example llt_route_bench
test -x "$REPO/target/release/examples/llt_route_bench"
echo "build complete; waiting for 1m loadavg <= 0.35 before llt_route_bench jobs"
for i in $(seq 1 60); do
    l1=$(awk '{print $1}' /proc/loadavg)
    echo "cooldown attempt $i/60 loadavg_1m=$l1"
    if awk -v l="$l1" 'BEGIN { exit !(l <= 0.35) }'; then
        echo "cooldown ok: loadavg_1m=$l1"
        exit 0
    fi
    sleep 10
done
echo "WARNING: cooldown reached max iterations with loadavg_1m=$(awk '{print $1}' /proc/loadavg)" >&2

#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 00:20:00
set -euo pipefail

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
REPO="$1"
echo "build_281 job=$SLURM_JOB_ID host=$(hostname) nproc=$(nproc) repo=$REPO"
# Run from the checkout so rustup picks its rust-toolchain.toml (same fingerprint as
# measure.py's in-job build) and scrub ambient build variables (common.sh's list plus
# CARGO_TARGET_DIR, CARGO_BUILD_TARGET, and RUSTUP_TOOLCHAIN).
cd "$REPO"
unset BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM \
    FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS \
    CARGO_TARGET_DIR CARGO_BUILD_TARGET RUSTUP_TOOLCHAIN
CARGO_BUILD_JOBS=$(nproc) cargo build --release -p colmat --features bench-internals --example llt_route_bench
test -x "$REPO/target/release/examples/llt_route_bench"
echo "build complete"

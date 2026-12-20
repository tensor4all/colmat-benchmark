#!/usr/bin/env bash
# evo2 CI smoke cell for the published crate `colmat`.
#
# Measured version: COLMAT_VERSION="0.37.0" (published on crates.io, resolved
# exactly by ci/evo2/smoke/Cargo.toml and its committed Cargo.lock).
# Cell: f64 gemm, shape 1024x1024x1024, 16 threads (evo2-zen5-16c), one warm-up
# call plus 3 timed reps. Writes one CSV under $CI_OUT with columns
# version,host,nproc,mhz,shape,threads,rep,time_ms, and build time separately
# in $CI_OUT/build_time.txt. meta.txt is written by the gate.
set -euo pipefail

COLMAT_VERSION="0.37.0"

: "${CI_OUT:?CI_OUT must be set}"
: "${CI_REPO:?CI_REPO must be set}"
: "${CI_SHA:?CI_SHA must be set}"

SHAPE=1024
THREADS=16
REPS=3

export PATH="$HOME/.cargo/bin:$PATH"
export CARGO_BUILD_JOBS="$(nproc 2>/dev/null || echo 4)"

work="$(mktemp -d "${TMPDIR:-/tmp}/colmat-smoke.XXXXXXXX")"
trap 'rm -rf "$work"' EXIT

mkdir -p "$CI_OUT"

# Keep all Cargo writes inside the job's own work directory.
export CARGO_HOME="$work/cargo"
unset RUSTC_WRAPPER CARGO_BUILD_RUSTC_WRAPPER || true

# Checkout and build inside the job only.
git clone --quiet --no-checkout "$CI_REPO" "$work/repo"
if ! git -C "$work/repo" cat-file -e "${CI_SHA}^{commit}" 2>/dev/null; then
    git -C "$work/repo" fetch --quiet origin "$CI_SHA"
fi
git -C "$work/repo" -c advice.detachedHead=false checkout --quiet --detach "$CI_SHA"

build_start=$(date +%s)
cargo build --quiet --release --locked \
    --manifest-path "$work/repo/ci/evo2/smoke/Cargo.toml" \
    --target-dir "$work/target"
build_seconds=$(( $(date +%s) - build_start ))
printf 'build_seconds=%s\n' "$build_seconds" > "$CI_OUT/build_time.txt"

"$work/target/release/evo2-smoke" \
    --shape "$SHAPE" --threads "$THREADS" --reps "$REPS" \
    > "$work/smoke.csv"
mv "$work/smoke.csv" "$CI_OUT/smoke.csv"

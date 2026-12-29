#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:30:00
set -euo pipefail

DRY=0
if [[ "${1:-}" == --dry-run ]]; then DRY=1; shift; fi

WORK_ROOT="${1:?usage: build_and_verify.sbatch [--dry-run] WORK_ROOT}"
COLMAT_SHA="54ab1f080431b31f670b0c3ee62e0d9bdc46dee3"
PFAPACK_SHA="5ad8a9b11020db5ac6acc9705408213ee67a1294"
MVMC_SHA="74b157fd6f330abed6b86f92f43f96fc8419919f"

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES
export CARGO_BUILD_JOBS="$(nproc)"

source "$WORK_ROOT/scripts/common.sh"

if (( DRY )); then
    evo2_check_host_cpu /
    evo2_check_power_state / pre
    test "$(git -C "$WORK_ROOT/colmat-rs" rev-parse HEAD)" = "$COLMAT_SHA"
    test "$(git -C "$WORK_ROOT/pfapack" rev-parse HEAD)" = "$PFAPACK_SHA"
    test "$(git -C "$WORK_ROOT/mvmc-rs" rev-parse HEAD)" = "$MVMC_SHA"
    for f in harness/generate.py harness/smoke_verify.py harness/runner.f90 \
             harness/colmat-probe/Cargo.toml harness/mvmc-probe/Cargo.toml \
             scripts/common.sh scripts/idle_cpus.py; do
        test -f "$WORK_ROOT/$f"
    done
    python3 -I -c 'import ast, sys; ast.parse(open(sys.argv[1]).read())' "$WORK_ROOT/harness/generate.py"
    python3 -I -c 'import ast, sys; ast.parse(open(sys.argv[1]).read())' "$WORK_ROOT/harness/smoke_verify.py"
    gfortran --version >/dev/null
    RUSTUP_TOOLCHAIN=1.96.0 rustc --version >/dev/null
    RUSTUP_TOOLCHAIN=1.96.0 cargo --version >/dev/null
    echo "dry-run ok: kind=build-verify colmat_sha=$COLMAT_SHA host=$(hostname)"
    exit 0
fi

evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / pre

mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/bin" "$WORK_ROOT/results" "$WORK_ROOT/matrices"
rm -f "$WORK_ROOT/correctness-passed.stamp"

# 1. Record host facts on evo2
{
  echo "hostname: $(hostname)"
  echo "date_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "slurm_job_id: ${SLURM_JOB_ID}"
  echo "colmat_sha: ${COLMAT_SHA}"
  echo "pfapack_sha: ${PFAPACK_SHA}"
  echo "mvmc_sha: ${MVMC_SHA}"
  echo "cpu_model: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2- | xargs)"
  echo "nproc: $(nproc)"
  echo "cpus_allowed_list: $(grep Cpus_allowed_list /proc/self/status | cut -f2)"
  echo "online_cpus: $(cat /sys/devices/system/cpu/online)"
  echo "l3_cpu0: $(cat /sys/devices/system/cpu/cpu0/cache/index3/shared_cpu_list)"
  echo "l3_cpu8: $(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)"
  echo "smt_active: $(cat /sys/devices/system/cpu/smt/active)"
  echo "governor: $(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor)"
  echo "scaling_max_freq: $(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_max_freq)"
  echo "per_cpu_boost: $(for c in $(seq 0 15); do printf '%d=%s ' "$c" "$(cat /sys/devices/system/cpu/cpu$c/cpufreq/boost)"; done)"
  echo "avx512_flags: $(grep -m1 -o 'avx512[^ ]*' /proc/cpuinfo | tr '\n' ' ')"
  echo "rustc_1_96: $(RUSTUP_TOOLCHAIN=1.96.0 rustc --version)"
  echo "cargo_1_96: $(RUSTUP_TOOLCHAIN=1.96.0 cargo --version)"
  echo "gfortran: $(gfortran --version | head -n1)"
  echo "rustflags: '${RUSTFLAGS:-}'"
  echo "cargo_encoded_rustflags: '${CARGO_ENCODED_RUSTFLAGS:-}'"
} > "$WORK_ROOT/results/host-facts.txt"
cat "$WORK_ROOT/results/host-facts.txt"

# 2. Clone / checkout pinned repositories
if [[ ! -d "$WORK_ROOT/colmat-rs/.git" ]]; then
  git clone https://github.com/tensor4all/colmat-rs.git "$WORK_ROOT/colmat-rs"
fi
git -C "$WORK_ROOT/colmat-rs" fetch origin "$COLMAT_SHA" || true
git -C "$WORK_ROOT/colmat-rs" checkout --detach "$COLMAT_SHA"
test "$(git -C "$WORK_ROOT/colmat-rs" rev-parse HEAD)" = "$COLMAT_SHA"

if [[ ! -d "$WORK_ROOT/pfapack/.git" ]]; then
  git clone https://github.com/basnijholt/pfapack.git "$WORK_ROOT/pfapack"
fi
git -C "$WORK_ROOT/pfapack" checkout --detach "$PFAPACK_SHA"
test "$(git -C "$WORK_ROOT/pfapack" rev-parse HEAD)" = "$PFAPACK_SHA"

if [[ ! -d "$WORK_ROOT/mvmc-rs/.git" ]]; then
  git clone https://github.com/AtelierArith/mvmc-rs.git "$WORK_ROOT/mvmc-rs"
fi
git -C "$WORK_ROOT/mvmc-rs" fetch origin "$MVMC_SHA" || true
git -C "$WORK_ROOT/mvmc-rs" checkout --detach "$MVMC_SHA"
test "$(git -C "$WORK_ROOT/mvmc-rs" rev-parse HEAD)" = "$MVMC_SHA"

# 3. Generate deterministic seeded matrices
python3 "$WORK_ROOT/harness/generate.py" "$WORK_ROOT/matrices"
cp "$WORK_ROOT/matrices/manifest.json" "$WORK_ROOT/results/matrices-manifest.json"

# 4. AVX-512 & Pfaffian correctness checks FIRST (both default and x86-v4)
cd "$WORK_ROOT/colmat-rs"
echo "=== [1/6] colmat default: pfaffian + no_step_alloc ==="
RUSTUP_TOOLCHAIN=1.96.0 cargo test -p colmat --profile ci --test pfaffian --test no_step_alloc -- --nocapture \
  2>&1 | tee "$WORK_ROOT/logs/default-pfaffian-tests.log"

echo "=== [2/6] colmat x86-v4: pfaffian + no_step_alloc ==="
RUSTUP_TOOLCHAIN=1.96.0 cargo test -p colmat --profile ci --features x86-v4 --test pfaffian --test no_step_alloc -- --nocapture \
  2>&1 | tee "$WORK_ROOT/logs/x86v4-pfaffian-tests.log"

echo "=== [3/6] colmat default: lib linalg::pfaffian ==="
RUSTUP_TOOLCHAIN=1.96.0 cargo test -p colmat --profile ci --lib linalg::pfaffian \
  2>&1 | tee "$WORK_ROOT/logs/default-pfaffian-lib.log"

echo "=== [4/6] colmat x86-v4: lib linalg::pfaffian ==="
RUSTUP_TOOLCHAIN=1.96.0 cargo test -p colmat --profile ci --features x86-v4 --lib linalg::pfaffian \
  2>&1 | tee "$WORK_ROOT/logs/x86v4-pfaffian-lib.log"

echo "=== [5/6] colmat default: pfaffian_dispatch_avx512 ==="
RUSTUP_TOOLCHAIN=1.96.0 cargo test -p colmat --profile ci --features bench-internals --test pfaffian_dispatch_avx512 -- --nocapture \
  2>&1 | tee "$WORK_ROOT/logs/default-dispatch-avx512.log"

echo "=== [6/6] colmat x86-v4: pfaffian_dispatch_avx512 ==="
RUSTUP_TOOLCHAIN=1.96.0 cargo test -p colmat --profile ci --features bench-internals,x86-v4 --test pfaffian_dispatch_avx512 -- --nocapture \
  2>&1 | tee "$WORK_ROOT/logs/x86v4-dispatch-avx512.log"

# 5. Build all 4 release benchmark binaries (no RUSTFLAGS, no target-cpu=native)
echo "=== Building colmat-probe (default) ==="
cd "$WORK_ROOT/harness/colmat-probe"
CARGO_TARGET_DIR="$WORK_ROOT/target-colmat-default" RUSTUP_TOOLCHAIN=1.96.0 \
  cargo build --release 2>&1 | tee "$WORK_ROOT/logs/build-colmat-default.log"
cp "$WORK_ROOT/target-colmat-default/release/pfaffian-colmat-probe" "$WORK_ROOT/bin/pfaffian-colmat-probe-default"

echo "=== Building colmat-probe (x86-v4) ==="
CARGO_TARGET_DIR="$WORK_ROOT/target-colmat-x86v4" RUSTUP_TOOLCHAIN=1.96.0 \
  cargo build --release --features x86-v4 2>&1 | tee "$WORK_ROOT/logs/build-colmat-x86v4.log"
cp "$WORK_ROOT/target-colmat-x86v4/release/pfaffian-colmat-probe" "$WORK_ROOT/bin/pfaffian-colmat-probe-x86v4"

echo "=== Building mvmc-probe (default scalar backend) ==="
cd "$WORK_ROOT/harness/mvmc-probe"
CARGO_TARGET_DIR="$WORK_ROOT/target-mvmc" RUSTUP_TOOLCHAIN=1.96.0 \
  cargo build --release 2>&1 | tee "$WORK_ROOT/logs/build-mvmc.log"
cp "$WORK_ROOT/target-mvmc/release/pfaffian-mvmc-probe" "$WORK_ROOT/bin/pfaffian-mvmc-probe"

echo "=== Building fortran-runner (PfaPack + OpenBLAS) ==="
mkdir -p "$WORK_ROOT/fortran-build"
cd "$WORK_ROOT/fortran-build"
for src in "$WORK_ROOT/pfapack/original_source/fortran/"*.f; do
  base="$(basename "$src" .f)"
  gfortran -O3 -c "$src" -o "${base}.o"
done 2>&1 | tee "$WORK_ROOT/logs/build-fortran.log"
gfortran -O3 "$WORK_ROOT/harness/runner.f90" "$WORK_ROOT/fortran-build/"*.o -lopenblas -o "$WORK_ROOT/bin/fortran-runner" \
  2>&1 | tee -a "$WORK_ROOT/logs/build-fortran.log"
ldd "$WORK_ROOT/bin/fortran-runner" > "$WORK_ROOT/logs/fortran-ldd.log"

# Record binary checksums
(cd "$WORK_ROOT/bin" && sha256sum pfaffian-colmat-probe-default pfaffian-colmat-probe-x86v4 pfaffian-mvmc-probe fortran-runner) \
  > "$WORK_ROOT/results/binaries.sha256"
cat "$WORK_ROOT/results/binaries.sha256"

# 6. Untimed smoke correctness across all 4 implementations and all 12 matrices
echo "=== Running smoke_verify.py ==="
python3 "$WORK_ROOT/harness/smoke_verify.py" "$WORK_ROOT" 2>&1 | tee "$WORK_ROOT/logs/smoke-verify.log"

# Stamp correctness passed
echo "passed job=${SLURM_JOB_ID} colmat_sha=${COLMAT_SHA} utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  > "$WORK_ROOT/correctness-passed.stamp"
echo "=== build_and_verify COMPLETE ==="

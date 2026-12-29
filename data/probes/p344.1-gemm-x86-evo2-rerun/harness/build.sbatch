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

WORK_ROOT="${1:?usage: build.sbatch [--dry-run] WORK_ROOT}"
BEFORE_SHA="f1c1946126f400d4120e4d78eba4329fefdadaec"
AFTER_SHA="d6470bc905db4d3c76bcd39b4d3f7654052cb7d2"

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES
export CARGO_BUILD_JOBS=16

check_host() {
  hostname | grep -qx 'EVO-X2'
  grep -qi 'ryzen ai max+ 395' /proc/cpuinfo
  test "$(nproc --all)" = 16
  test "$(cat /sys/devices/system/cpu/smt/active)" = 0
}

check_power() {
  test "$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor)" = performance
  for c in $(seq 0 15); do
    test "$(cat /sys/devices/system/cpu/cpu$c/cpufreq/boost)" = 0
  done
}

if (( DRY )); then
  check_host
  check_power
  test -f "$WORK_ROOT/harness/probe/Cargo.toml"
  test -f "$WORK_ROOT/harness/probe/src/main.rs"
  python3 -I -c 'import ast, sys; ast.parse(open(sys.argv[1]).read())' "$WORK_ROOT/harness/idle_cpus.py"
  rustc --version >/dev/null
  cargo --version >/dev/null
  echo "dry-run ok: kind=build host=$(hostname) nproc_all=$(nproc --all)"
  exit 0
fi

test "${SLURM_JOB_PARTITION:-}" = perf
check_host
check_power

mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/bin" "$WORK_ROOT/results"
echo "=== build job=${SLURM_JOB_ID} host=$(hostname) ==="

{
  echo "hostname: $(hostname)"
  echo "date_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "slurm_job_id: ${SLURM_JOB_ID}"
  echo "before_sha: ${BEFORE_SHA}"
  echo "after_sha: ${AFTER_SHA}"
  echo "cpu_model: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2- | xargs)"
  echo "nproc: $(nproc)"
  echo "nproc_all: $(nproc --all)"
  echo "cpus_allowed_list: $(grep Cpus_allowed_list /proc/self/status | cut -f2)"
  echo "online_cpus: $(cat /sys/devices/system/cpu/online)"
  echo "l3_cpu0: $(cat /sys/devices/system/cpu/cpu0/cache/index3/shared_cpu_list)"
  echo "l3_cpu8: $(cat /sys/devices/system/cpu/cpu8/cache/index3/shared_cpu_list)"
  echo "smt_active: $(cat /sys/devices/system/cpu/smt/active)"
  echo "governor: $(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor)"
  echo "scaling_max_freq: $(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_max_freq)"
  echo "per_cpu_boost: $(for c in $(seq 0 15); do printf '%d=%s ' "$c" "$(cat /sys/devices/system/cpu/cpu$c/cpufreq/boost)"; done)"
  echo "avx512_flags: $(grep -m1 -o 'avx512[^ ]*' /proc/cpuinfo | tr '\n' ' ')"
  echo "rustc: $(rustc --version)"
  echo "cargo: $(cargo --version)"
  echo "rustflags: '${RUSTFLAGS:-}'"
  echo "cargo_encoded_rustflags: '${CARGO_ENCODED_RUSTFLAGS:-}'"
} > "$WORK_ROOT/results/host-facts.txt"
cat "$WORK_ROOT/results/host-facts.txt"

kache doctor --verify > "$WORK_ROOT/logs/kache-doctor.log" 2>&1
tail -n 5 "$WORK_ROOT/logs/kache-doctor.log"

if [[ ! -d "$WORK_ROOT/repo/.git" ]]; then
  git clone https://github.com/tensor4all/t4a-private-gemm-x86.git "$WORK_ROOT/repo"
fi
git -C "$WORK_ROOT/repo" fetch origin --tags
rm -rf "$WORK_ROOT/probe"
cp -a "$WORK_ROOT/harness/probe" "$WORK_ROOT/probe"

echo "=== build before ${BEFORE_SHA} ==="
git -C "$WORK_ROOT/repo" checkout --detach "$BEFORE_SHA"
test "$(git -C "$WORK_ROOT/repo" rev-parse HEAD)" = "$BEFORE_SHA"
cd "$WORK_ROOT/probe"
CARGO_TARGET_DIR="$WORK_ROOT/target-before" cargo build --release --offline 2>&1 | tee "$WORK_ROOT/logs/build-before.log"
cp "$WORK_ROOT/target-before/release/gemm-x86-probe" "$WORK_ROOT/bin/probe-before"

echo "=== build after ${AFTER_SHA} ==="
git -C "$WORK_ROOT/repo" checkout --detach "$AFTER_SHA"
test "$(git -C "$WORK_ROOT/repo" rev-parse HEAD)" = "$AFTER_SHA"
CARGO_TARGET_DIR="$WORK_ROOT/target-after" cargo build --release --offline 2>&1 | tee "$WORK_ROOT/logs/build-after.log"
cp "$WORK_ROOT/target-after/release/gemm-x86-probe" "$WORK_ROOT/bin/probe-after"

echo "=== self-check before ==="
"$WORK_ROOT/bin/probe-before" --check 2>&1 | tee "$WORK_ROOT/logs/self-check-before.log"
echo "=== self-check after ==="
"$WORK_ROOT/bin/probe-after" --check 2>&1 | tee "$WORK_ROOT/logs/self-check-after.log"
grep -q 'SELF_CHECK fork_threads ok threads=1 participants=1 distinct_threads=1' "$WORK_ROOT/logs/self-check-before.log"
grep -q 'SELF_CHECK fork_threads ok threads=4 participants=4 distinct_threads=4' "$WORK_ROOT/logs/self-check-before.log"
grep -q 'SELF_CHECK fork_threads ok threads=8 participants=8 distinct_threads=8' "$WORK_ROOT/logs/self-check-before.log"
grep -q 'SELF_CHECK fork_threads ok threads=16 participants=16 distinct_threads=16' "$WORK_ROOT/logs/self-check-before.log"
grep -q 'SELF_CHECK fork_threads ok threads=1 participants=1 distinct_threads=1' "$WORK_ROOT/logs/self-check-after.log"
grep -q 'SELF_CHECK fork_threads ok threads=4 participants=4 distinct_threads=4' "$WORK_ROOT/logs/self-check-after.log"
grep -q 'SELF_CHECK fork_threads ok threads=8 participants=8 distinct_threads=8' "$WORK_ROOT/logs/self-check-after.log"
grep -q 'SELF_CHECK fork_threads ok threads=16 participants=16 distinct_threads=16' "$WORK_ROOT/logs/self-check-after.log"
grep -q 'SELF_CHECK ok dtype=f64' "$WORK_ROOT/logs/self-check-before.log"
grep -q 'SELF_CHECK ok dtype=c64' "$WORK_ROOT/logs/self-check-before.log"
grep -q 'SELF_CHECK ok dtype=f64' "$WORK_ROOT/logs/self-check-after.log"
grep -q 'SELF_CHECK ok dtype=c64' "$WORK_ROOT/logs/self-check-after.log"

(cd "$WORK_ROOT/bin" && sha256sum probe-before probe-after) > "$WORK_ROOT/results/binaries.sha256"
cat "$WORK_ROOT/results/binaries.sha256"
echo "passed job=${SLURM_JOB_ID} before=${BEFORE_SHA} after=${AFTER_SHA} utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  > "$WORK_ROOT/correctness-passed.stamp"
echo "=== build COMPLETE ==="

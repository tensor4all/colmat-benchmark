#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:15:00
set -euo pipefail

DRY=0
if [[ "${1:-}" == --dry-run ]]; then DRY=1; shift; fi

WORK_ROOT="${1:?usage: cell.sbatch [--dry-run] WORK_ROOT REV DTYPE THREADS [TAG]}"
REV="${2:?usage: cell.sbatch [--dry-run] WORK_ROOT REV DTYPE THREADS [TAG]}"
DTYPE="${3:?usage: cell.sbatch [--dry-run] WORK_ROOT REV DTYPE THREADS [TAG]}"
THREADS="${4:?usage: cell.sbatch [--dry-run] WORK_ROOT REV DTYPE THREADS [TAG]}"
TAG="${5:-}"
PREFIX=""
if [[ -n "$TAG" ]]; then PREFIX="${TAG}-"; fi

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES

case "$REV" in
  before) SHA="f1c1946126f400d4120e4d78eba4329fefdadaec" ;;
  after)  SHA="d6470bc905db4d3c76bcd39b4d3f7654052cb7d2" ;;
  *) echo "unknown revision: $REV" >&2; exit 2 ;;
esac
case "$THREADS" in
  1)  CPUS="0" ;;
  4)  CPUS="0-3" ;;
  8)  CPUS="0-7" ;;
  16) CPUS="0-15" ;;
  *) echo "unsupported threads: $THREADS" >&2; exit 2 ;;
esac

check_host() {
  hostname | grep -qx 'EVO-X2'
  grep -qi 'ryzen ai max+ 395' /proc/cpuinfo
  test "$(nproc --all)" = 16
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
  python3 -I -c 'import ast, sys; ast.parse(open(sys.argv[1]).read())' "$WORK_ROOT/harness/idle_cpus.py"
  echo "dry-run ok: kind=cell rev=$REV dtype=$DTYPE threads=$THREADS tag=${TAG:-none} cpus=$CPUS host=$(hostname)"
  exit 0
fi

test "${SLURM_JOB_PARTITION:-}" = perf
check_host
check_power
test -x "$WORK_ROOT/bin/probe-$REV"
test -s "$WORK_ROOT/correctness-passed.stamp"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

OUT="$WORK_ROOT/results/${PREFIX}${REV}-${DTYPE}-${THREADS}.tsv"
ERR="$WORK_ROOT/logs/${PREFIX}${REV}-${DTYPE}-${THREADS}.err"

echo "=== cell job=${SLURM_JOB_ID} host=$(hostname) rev=$REV dtype=$DTYPE threads=$THREADS cpus=$CPUS ==="
rc=0
python3 "$WORK_ROOT/harness/idle_cpus.py" check "$CPUS" --seconds 3 --max-busy 0.05 --own $$ \
  > "$WORK_ROOT/logs/idle-pre-${PREFIX}${REV}-${DTYPE}-${THREADS}.log" 2>&1 || rc=$?
if (( rc == 0 )); then
  rc=0
  srun --ntasks=1 --cpus-per-task="$THREADS" --exact \
    "$WORK_ROOT/bin/probe-$REV" \
    --dtype "$DTYPE" --threads "$THREADS" --revision "$REV" --sha "$SHA" \
    --placement allocated --reps 7 --min-sample-ms 50 \
    > "$OUT" 2> "$ERR" || rc=$?
fi
post_rc=0
actual_cpus=$(awk -F'\t' 'NR==2{print $18}' "$OUT" 2>/dev/null || true)
check_cpus="${actual_cpus:-$CPUS}"
python3 "$WORK_ROOT/harness/idle_cpus.py" check "$check_cpus" --seconds 3 --max-busy 0.05 --own $$ \
  > "$WORK_ROOT/logs/idle-post-${PREFIX}${REV}-${DTYPE}-${THREADS}.log" 2>&1 || post_rc=$?
check_power
if (( rc != 0 )); then
  echo "cell FAILED rc=$rc (see $ERR)" >&2
  exit "$rc"
fi
if (( post_rc != 0 )); then
  echo "cell FAILED post idle check rc=$post_rc" >&2
  exit "$post_rc"
fi
echo "=== cell COMPLETE ${REV}-${DTYPE}-${THREADS} ==="

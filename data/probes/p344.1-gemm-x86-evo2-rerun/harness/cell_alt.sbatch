#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:20:00
set -euo pipefail

DRY=0
if [[ "${1:-}" == --dry-run ]]; then DRY=1; shift; fi

WORK_ROOT="${1:?usage: cell_alt.sbatch [--dry-run] WORK_ROOT DTYPE THREADS SHAPE [STARTS_PER_SIDE] [TAG]}"
DTYPE="${2:?usage: cell_alt.sbatch [--dry-run] WORK_ROOT DTYPE THREADS SHAPE [STARTS_PER_SIDE] [TAG]}"
THREADS="${3:?usage: cell_alt.sbatch [--dry-run] WORK_ROOT DTYPE THREADS SHAPE [STARTS_PER_SIDE] [TAG]}"
SHAPE="${4:?usage: cell_alt.sbatch [--dry-run] WORK_ROOT DTYPE THREADS SHAPE [STARTS_PER_SIDE] [TAG]}"
STARTS="${5:-7}"
TAG="${6:-}"
PREFIX=""
if [[ -n "$TAG" ]]; then PREFIX="${TAG}-"; fi

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES

case "$DTYPE" in
  f64|c64) ;;
  *) echo "unsupported dtype: $DTYPE" >&2; exit 2 ;;
esac
case "$SHAPE" in
  64x64x64|256x256x256|1024x1024x1024|2048x2048x2048|2676x256x256|256x256x32) ;;
  *) echo "unsupported shape: $SHAPE" >&2; exit 2 ;;
esac
case "$THREADS" in
  1)  CPUS="0" ;;
  4)  CPUS="0-3" ;;
  8)  CPUS="0-7" ;;
  16) CPUS="0-15" ;;
  *) echo "unsupported threads: $THREADS" >&2; exit 2 ;;
esac
case "$STARTS" in
  ''|*[!0-9]*) echo "bad starts: $STARTS" >&2; exit 2 ;;
esac
test "$STARTS" -ge 5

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
  test -f "$WORK_ROOT/harness/probe/src/main.rs"
  python3 -I -c 'import ast, sys; ast.parse(open(sys.argv[1]).read())' "$WORK_ROOT/harness/idle_cpus.py"
  grep -q -- '"--shape"' "$WORK_ROOT/harness/probe/src/main.rs"
  echo "dry-run ok: kind=cell_alt dtype=$DTYPE threads=$THREADS shape=$SHAPE starts_per_side=$STARTS cpus=$CPUS host=$(hostname)"
  exit 0
fi

test "${SLURM_JOB_PARTITION:-}" = perf
check_host
check_power
test -x "$WORK_ROOT/bin/probe-before"
test -x "$WORK_ROOT/bin/probe-after"
test -s "$WORK_ROOT/correctness-passed.stamp"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results/starts"

CELL_ID="${DTYPE}-${THREADS}-${SHAPE}"
OUT="$WORK_ROOT/results/${PREFIX}cell-${CELL_ID}.tsv"
rm -f "$OUT"

echo "=== cell_alt job=${SLURM_JOB_ID} host=$(hostname) dtype=$DTYPE threads=$THREADS shape=$SHAPE starts_per_side=$STARTS cpus=$CPUS ==="
rc=0
python3 "$WORK_ROOT/harness/idle_cpus.py" check "$CPUS" --seconds 3 --max-busy 0.05 --own $$ \
  > "$WORK_ROOT/logs/idle-pre-${PREFIX}${CELL_ID}.log" 2>&1 || rc=$?

last_cpus=""
if (( rc == 0 )); then
  total=$((STARTS * 2))
  for seq in $(seq 1 "$total"); do
    if (( seq % 2 == 1 )); then
      REV="before"
      SHA="f1c1946126f400d4120e4d78eba4329fefdadaec"
    else
      REV="after"
      SHA="d6470bc905db4d3c76bcd39b4d3f7654052cb7d2"
    fi
    raw="$WORK_ROOT/results/starts/${PREFIX}${CELL_ID}-$(printf '%02d' "$seq")-${REV}.tsv"
    err="$WORK_ROOT/logs/${PREFIX}${CELL_ID}-$(printf '%02d' "$seq")-${REV}.err"
    srun --ntasks=1 --cpus-per-task="$THREADS" --exact \
      "$WORK_ROOT/bin/probe-$REV" \
      --dtype "$DTYPE" --threads "$THREADS" --shape "$SHAPE" \
      --revision "$REV" --sha "$SHA" \
      --placement allocated --reps 7 --min-sample-ms 50 \
      > "$raw" 2> "$err" || { rc=$?; break; }
    rows=$(wc -l < "$raw")
    if [[ "$rows" -ne 2 ]]; then
      echo "probe start $seq produced $rows lines (expected 2)" >&2
      rc=90
      break
    fi
    if (( seq == 1 )); then
      awk -v s="$seq" 'NR==1{print "start\t" $0} NR==2{print s "\t" $0}' "$raw" > "$OUT"
    else
      awk -v s="$seq" 'NR==2{print s "\t" $0}' "$raw" >> "$OUT"
    fi
    last_cpus=$(awk -F'\t' 'NR==2{print $18}' "$raw")
  done
fi

post_rc=0
check_cpus="${last_cpus:-$CPUS}"
python3 "$WORK_ROOT/harness/idle_cpus.py" check "$check_cpus" --seconds 3 --max-busy 0.05 --own $$ \
  > "$WORK_ROOT/logs/idle-post-${PREFIX}${CELL_ID}.log" 2>&1 || post_rc=$?
check_power
if (( rc != 0 )); then
  echo "cell_alt FAILED rc=$rc" >&2
  exit "$rc"
fi
if (( post_rc != 0 )); then
  echo "cell_alt FAILED post idle check rc=$post_rc" >&2
  exit "$post_rc"
fi
echo "=== cell_alt COMPLETE ${CELL_ID} ==="

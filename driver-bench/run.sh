#!/usr/bin/env bash
# driver-bench: build both candidates from their committed Cargo.lock, then time LLT and LU on one
# thread, the two candidates interleaved (next, rs, rs, next for each rep pair). See README.md.
#
#   driver-bench/run.sh [OUT_DIR]       default: driver-bench/target/runs/<UTC timestamp>
#
# Environment: BENCH_SIZES, BENCH_MS, BENCH_PRIME_MS, BENCH_MIN_SAMPLES, BENCH_MAX_SAMPLES
# (common.rs), BENCH_PRIMITIVES (default "llt lu"), BENCH_DTYPES (default "f64 c64"),
# BENCH_REPS (default 2: one ABBA pair), BENCH_CPU (Linux: a CPU list for `taskset -c`).
# BENCH_PREDICT=1 (#272): f64, n = 16..256, 3 sets, each set also timing the probe components of
# the prediction (F2 parts, the run time of every call the drivers make, the drivers' own time);
# see README.md.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
# macOS keeps `sysctl` (the host model, and the records' SME flag) off some shells' PATH
export PATH="$PATH:/usr/sbin:/sbin"
out=${1:-$here/target/runs/$(date -u +%Y%m%dT%H%M%SZ)}
mkdir -p -- "$out"
# Claim even an empty pre-created directory before inspecting it, so concurrent runs
# cannot both pass the emptiness check. Keep the claim for interrupted runs too.
refuse_output() {
  echo "driver-bench/run.sh: refusing non-empty output directory: $out" >&2
  exit 1
}
claim="$out/.driver-bench-run"
mkdir -- "$claim" 2>/dev/null || refuse_output
if ! (shopt -s dotglob nullglob; entries=("$out"/*); ((${#entries[@]} == 1))); then
  rmdir -- "$claim"
  refuse_output
fi

predict=${BENCH_PREDICT:-0}
if [ "$predict" = 1 ]; then
  export BENCH_SIZES=${BENCH_SIZES:-16,24,32,48,64,96,128,192,256}
  export BENCH_DTYPES=f64 BENCH_REPS=${BENCH_REPS:-3}
fi

for c in colmat-next colmat-rs; do
  (cd "$here/$c" && cargo build --release --locked --quiet)
done
next=$here/colmat-next/target/release/driver-bench-colmat-next
rs=$here/colmat-rs/target/release/driver-bench-colmat-rs

if [ "$predict" = 1 ]; then
  probes=$here/../next-probes
  rev=$(sed -n 's/^colmat-core = .*rev = "\([0-9a-f]*\)".*/\1/p' "$here/colmat-next/Cargo.toml")
  # the components must be of the revision that is measured
  grep -q "^colmat-core = .*rev = \"$rev\"" "$probes/Cargo.toml" ||
    { echo "next-probes is not pinned to driver-bench's colmat-next revision $rev" >&2; exit 1; }
  upstream=$here/target/colmat-next-rs-${rev:0:8}
  if [ ! -d "$upstream" ]; then
    git clone --quiet https://github.com/tensor4all/colmat-next-rs "$upstream"
    git -C "$upstream" checkout --quiet "$rev"
  fi
  [ "$(git -C "$upstream" rev-parse HEAD)" = "$rev" ] || { echo "$upstream is not at $rev" >&2; exit 1; }
  (cd "$upstream" && cargo build --release --quiet -p colmat-core --example f2_per_call)
  cargo build --release --locked --quiet --manifest-path "$probes/Cargo.toml" --features trace-plans --bin probe_v_calls
  mkdir -p "$out/components"
  "$probes/target/release/probe_v_calls" "$BENCH_SIZES" > "$out/components/calls.tsv"
  # without features: the timed build carries no trace or counter hooks
  cargo build --release --locked --quiet --manifest-path "$probes/Cargo.toml" --bin probe_v_time --bin probe_v_split
  # the driver's own time per call is taken from these orders (`OWN_RULE` in predict.py)
  own_orders=$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import predict
print(*predict.OWN_RULE["orders"], sep=",")' "$here"),$BENCH_SIZES
fi

# the manifest: what the records do not repeat
host_model() {
  local m=""
  case "$(uname -s)" in
    Darwin)
      m=$(sysctl -n machdep.cpu.brand_string 2>/dev/null || true)
      if [ -z "$m" ]; then
        m=$(sysctl -n hw.model 2>/dev/null || true)
      fi
      ;;
    *)
      if command -v lscpu >/dev/null 2>&1; then
        m=$(LC_ALL=C lscpu | awk -F': *' '!found && /^Model name:/ {print $2; found=1}')
      fi
      if [ -z "$m" ] && [ -r /proc/cpuinfo ]; then
        m=$(awk -F': *' '!found && /^model name[ \t]*:/ {print $2; found=1}' /proc/cpuinfo)
      fi
      ;;
  esac
  printf '%s\n' "$m"
}
export DB_HARNESS=$(git -C "$here" rev-parse HEAD)
# published runs under results/ do not make the harness dirty
changes=$(git -C "$here" status --porcelain -- . ":(exclude)results")
export DB_DIRTY=$([ -z "$changes" ] && echo 0 || echo 1)
# the binaries relative to the repository, and no hostname: a run directory can be published as
# written
root=$(cd "$here/.." && pwd)
export DB_LOAD=$(uptime | sed 's/.*load average[s]*: //')
reps=${BENCH_REPS:-2}
DB_MODEL=$(host_model)
[ -n "$DB_MODEL" ] || { echo "driver-bench/run.sh: could not determine host model" >&2; exit 1; }
export DB_MODEL DB_NEXT="${next#"$root"/}" DB_RS="${rs#"$root"/}" DB_REPS="$reps"
python3 - "$out/manifest.json" <<'PY'
import json, os, platform, sys
e = os.environ
reps = int(e["DB_REPS"])
json.dump({
    "schema": "driver-bench/1",
    "harness": {"commit": e["DB_HARNESS"], "dirty": e["DB_DIRTY"] == "1", "path": "driver-bench"},
    "host": {"model": e["DB_MODEL"].strip(), "os": platform.platform(),
             "machine": platform.machine(), "cpus": os.cpu_count()},
    "binaries": {"colmat-next": e["DB_NEXT"], "colmat-rs": e["DB_RS"]},
    "environment": {k: v for k, v in e.items() if k.startswith("BENCH_")},
    "placement": e.get("BENCH_CPU", "unpinned"),
    "load_average_at_start": e.get("DB_LOAD"),
    "provenance": {
        "width_requested": 1,
        "width_effective": 1,
        "layout_class": "col-major",
        "reps": reps,
        "order": "abba" if reps >= 2 else "fixed",
    },
}, open(sys.argv[1], "w"), indent=2)
PY

# the measured process gets no ambient thread budget
quiet_env() {
  if [ -n "${BENCH_CPU:-}" ]; then set -- taskset -c "$BENCH_CPU" "$@"; fi
  env -u RAYON_NUM_THREADS -u OMP_NUM_THREADS -u OPENBLAS_NUM_THREADS -u MKL_NUM_THREADS "$@"
}
launch() {
  local rep=$1; shift
  BENCH_REP="$rep" quiet_env "$@" >> "$out/samples.jsonl"
}
pair() {
  local r=$1 p=$2 t=$3
  if ((r % 2 == 0)); then order=("$next" "$rs"); else order=("$rs" "$next"); fi
  for bin in "${order[@]}"; do
    echo "rep $r: $(basename "$bin") $p $t" >&2
    launch "$r" "$bin" "$p" "$t"
  done
}

if [ "$predict" = 1 ]; then
  # one set holds every input of the prediction, so that a drift reaches all of them
  for ((r = 0; r < reps; r++)); do
    for p in ${BENCH_PRIMITIVES:-llt lu}; do pair "$r" "$p" f64; done
    echo "set $r: probe components" >&2
    F2_REVISION=$rev quiet_env "$upstream/target/release/examples/f2_per_call" > "$out/components/set$r.f2.jsonl"
    quiet_env "$probes/target/release/probe_v_time" "$out/components/calls.tsv" > "$out/components/set$r.kernels.jsonl"
    quiet_env "$probes/target/release/probe_v_split" --own --orders "$own_orders" > "$out/components/set$r.own.jsonl"
  done
else
  for p in ${BENCH_PRIMITIVES:-llt lu}; do
    for t in ${BENCH_DTYPES:-f64 c64}; do
      for ((r = 0; r < reps; r++)); do pair "$r" "$p" "$t"; done
    done
  done
fi
echo "load average at end: $(uptime | sed 's/.*load average[s]*: //')" >&2
python3 "$here/summarize.py" "$out" | tee "$out/summary.md"

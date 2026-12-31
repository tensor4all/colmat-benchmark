#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:45:00
# Build fbench for the three evo2 small cells (mkl, openblas, aocl) in one allocation.
set -euo pipefail
WORK=${1:?usage: build.sbatch WORK SLOT}
SLOT=${2:?usage: build.sbatch WORK SLOT}
export PATH="$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$SLOT/toolkits/pinned${PYTHONPATH:+:$PYTHONPATH}"
export EVO2_PYTHON=/usr/bin/python3
echo "p177.6 build init job=${SLURM_JOB_ID:-unset} host=$(hostname) nproc=$(nproc) start=$(date -Is)"
CHECKOUT="$SLOT/checkouts/small-mkl"
cd "$CHECKOUT"
# shellcheck disable=SC1091
source scripts/evo2/common.sh
evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu /
evo2_check_power_state / pre
profile=$(evo2_detect_profile /)
for v in mkl openblas aocl; do
  co="$SLOT/checkouts/small-$v"
  echo "== build vendor=$v checkout=$co"
  unset BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
  export CARGO_BUILD_JOBS
  CARGO_BUILD_JOBS=$(nproc)
  if [[ "$v" == "aocl" ]]; then
    export AOCL_ROOT="$(bash "$co/scripts/resolve_aocl_root.sh")"
  fi
  tb=$(date +%s)
  BENCH_VENDOR="$v" timeout 2400 "$co/scripts/build_for_faer_rev.sh" \
    --checkout "$co/extern/colmat" \
    --upstream "$co/extern/upstream-faer" \
    --vendor "$v" \
    --out "$co/target/pin-$v.env" \
    --bin fbench \
    --target-profile "$profile"
  rev=$(git -C "$co/extern/colmat" rev-parse HEAD)
  target="$co/target/faer-rev/${rev:0:12}-$v"
  bin="$target/release/fbench"
  [[ -x "$bin" ]] || { echo "ERROR: built binary missing: $bin" >&2; exit 1; }
  sha256sum "$bin" | awk "{print \$1}" > "$target/fbench.sha256"
  echo "built vendor=$v wall=$(( $(date +%s) - tb ))s bin=$bin sha256=$(cat "$target/fbench.sha256")"
done
evo2_check_power_state / post
echo "p177.6 build done job=${SLURM_JOB_ID:-unset} end=$(date -Is)"

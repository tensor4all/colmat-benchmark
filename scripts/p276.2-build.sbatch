#!/usr/bin/env bash
#SBATCH --partition=perf
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=29000M
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH --time=00:30:00
# Build fbench for one cell/vendor in a separate job, never inside a measured cell.
set -euo pipefail
CELL=${1:?usage: p276.2-build.sbatch <small|large> <openblas|mkl|aocl>}
VENDOR=${2:?usage: missing vendor}
ROOT=${P276_ROOT:-$HOME/work/tenferro-bench-weekly/p276.2}
CHECKOUT="$ROOT/checkouts/${CELL}-${VENDOR}"
PY="$ROOT/venv-python"
unset EVO2_RECORDER_TASKSET EVO2_CHECKOUT EVO2_FORK_CHECKOUT EVO2_UPSTREAM_CHECKOUT \
      EVO2_OUTPUT_ROOT EVO2_EVIDENCE_ROOT PINNED_EVIDENCE_DIR PINNED_PLACEMENT EVO2_PROFILE
export PATH="$HOME/.cargo/bin:$PATH"
export EVO2_PYTHON="$PY"
export EVO2_WORK_ROOT="$ROOT/checkouts"
export PYTHONPATH="$ROOT/toolkit${PYTHONPATH:+:$PYTHONPATH}"
echo "p276.2 build cell=$CELL vendor=$VENDOR job=${SLURM_JOB_ID:-unset} host=$(hostname) start=$(date -Is)"
cd "$CHECKOUT"
# shellcheck disable=SC1091
source scripts/evo2/common.sh
evo2_parse_args perf "$CELL" "$VENDOR"
evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu /
evo2_check_power_state / pre
profile=$(evo2_detect_profile /)
for bvar in BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM \
            FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS; do
    unset "$bvar" 2>/dev/null || true
done
if [[ "$VENDOR" == "aocl" ]]; then
    export AOCL_ROOT="$(bash "$CHECKOUT/scripts/resolve_aocl_root.sh")"
fi
export CARGO_BUILD_JOBS="$(nproc)"
timeout 1500 "$CHECKOUT/scripts/build_for_faer_rev.sh" \
    --checkout "$CHECKOUT/extern/colmat" \
    --upstream "$CHECKOUT/extern/upstream-faer" \
    --vendor "$VENDOR" \
    --out "$CHECKOUT/target/pin-${VENDOR}.env" \
    --bin fbench \
    --target-profile "$profile"
fork_rev=$(git -C "$CHECKOUT/extern/colmat" rev-parse HEAD)
target="$CHECKOUT/target/faer-rev/${fork_rev:0:12}-${VENDOR}"
bin="$target/release/fbench"
[[ -x "$bin" ]] || { echo "ERROR: built binary missing: $bin" >&2; exit 1; }
sha=$(sha256sum "$bin" | awk '{print $1}')
printf '%s\n' "$sha" > "$target/fbench.sha256"
echo "p276.2 build done cell=$CELL vendor=$VENDOR job=$SLURM_JOB_ID bin=$bin sha256=$sha end=$(date -Is)"

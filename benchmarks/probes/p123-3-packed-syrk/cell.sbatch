#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:15:00
#SBATCH --output=/dev/null
set -euo pipefail

work="$HOME/work/colmat-p123-3-2026-12-18"
repo="$work/colmat-rs"
out="$work/out/${SLURM_JOB_ID:?}"
mkdir -p "$out"
exec >"$out/job.log" 2>&1
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export EVO2_ROOT=/ PINNED_EVIDENCE_DIR="$out/failed-evidence"
unset CARGO_TARGET_DIR CARGO_BUILD_TARGET
source scripts/evo2/common.sh
# The offline tests' fake host root. An ambient EVO2_ROOT never reaches the gates or the profile
# detection (overwritten above), and this knob is refused on a real evo2 host.
if [[ -n ${EVO2_TEST_ROOT:-} ]]; then
    ! grep -Eiq "$EVO2_EXPECTED_CPU_REGEX" /proc/cpuinfo || evo2_die "EVO2_TEST_ROOT is test-only and is refused on an evo2 host"
    EVO2_ROOT=$EVO2_TEST_ROOT
fi

evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu "$EVO2_ROOT"
trap 'rc=$?; if ! (evo2_check_power_state "$EVO2_ROOT" after); then rc=2; fi; exit "$rc"' EXIT
evo2_check_power_state "$EVO2_ROOT" before
pin=3fff0bda064557466ca8e38bf901a6806bb5a54a
[[ $(git -C "$repo" rev-parse HEAD) == "$pin" && -z $(git -C "$repo" status --porcelain) ]] || {
    echo "Expected clean colmat-rs at $pin" >&2
    exit 2
}
profile=$(evo2_detect_profile "$EVO2_ROOT")
evo2_resolve_placement "$PWD" "$profile" python3
allocated_cpus=$(evo2_read_allocated_cpus "$EVO2_ROOT")
evo2_idle_gate "$PWD" "$allocated_cpus" python3
python3 scripts/p100/measure.py colmat-llt-281 --repo "$repo" --out "$out" --profile "$profile" \
    --n "$1" --bs "$2" --threads "$3" --reps 15 --warmup 3

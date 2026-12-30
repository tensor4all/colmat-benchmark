#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 00:30:00
# p100 evo2 Slurm job: one measurement campaign, requests 30 minutes on perf.
# Sources scripts/evo2/common.sh for the host/power/idle gates and calls
# evo2_check_power_state "$EVO2_ROOT" before|after with two arguments.
set -euo pipefail

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export EVO2_ROOT=${EVO2_ROOT:-/}

evo2_locate_common() {
    local dir
    for dir in \
        "${EVO2_SCRIPTS_DIR:-}" \
        "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" \
        "$PWD/scripts/evo2" \
        "${SLURM_SUBMIT_DIR:+$SLURM_SUBMIT_DIR/scripts/evo2}"; do
        if [[ -n "$dir" && -r "$dir/common.sh" ]]; then
            printf '%s\n' "$dir/common.sh"
            return 0
        fi
    done
    echo "ERROR: cannot locate scripts/evo2/common.sh" >&2
    exit 2
}

EVO2_COMMON_SH=$(evo2_locate_common)
# shellcheck source=scripts/evo2/common.sh
source "$EVO2_COMMON_SH"

host_root="$EVO2_ROOT"
python_bin=${EVO2_PYTHON:-python3}

echo "p100 job init: common_sh=$EVO2_COMMON_SH host_root=$host_root job=${SLURM_JOB_ID:-unset} partition=${SLURM_JOB_PARTITION:-unset} args=$*"

evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu "$host_root"
evo2_check_power_state "$host_root" "before"

profile=$(evo2_detect_profile "$host_root")
allocated_cpus=$(evo2_read_allocated_cpus "$host_root")
evo2_resolve_placement "$PWD" "$profile" "$python_bin"
export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-$PWD/failed-evidence/$SLURM_JOB_ID}"
mkdir -p "$PINNED_EVIDENCE_DIR"

evo2_idle_gate "$PWD" "$allocated_cpus" "$python_bin"

echo "p100 job: job=$SLURM_JOB_ID profile=$profile allocated_cpus=$allocated_cpus nproc=$(nproc)"

rc=0
"$python_bin" "$PWD/scripts/p100/measure.py" "$@" || rc=$?
echo "p100 measure: rc=$rc wall_job=$(date +%s)"

if ! (evo2_check_power_state "$host_root" "after"); then
    echo "ERROR: post-measurement power drift detected after p100 job=$SLURM_JOB_ID" >&2
    exit 2
fi
exit "$rc"

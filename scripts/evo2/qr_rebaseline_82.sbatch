#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 00:30:00
# Exclusive evo2 perf Slurm job for tensor4all/colmat-rs#82 QR re-baseline
# (4096x256 f64 F, 1/4/8T, MKL arm).
# Runs either `build-verify` or exactly ONE thread-count cell (`cell <cell_id>`).
# Enforces fail-closed host, partition, perf walltime, governor=performance,
# boost=0, scaling_max_freq=3000000, and idle gates before and after via common.sh.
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
harness_dir=${QR82_HARNESS_DIR:-$PWD}

echo "qr-rebaseline-82 job init: common_sh=$EVO2_COMMON_SH host_root=$host_root job=${SLURM_JOB_ID:-unset} partition=${SLURM_JOB_PARTITION:-unset} harness=$harness_dir python=$python_bin args=$*"

evo2_check_slurm_and_partition perf ""
evo2_check_forbidden_overrides
evo2_check_host_cpu "$host_root"
evo2_check_power_state "$host_root" "before"

profile=$(evo2_detect_profile "$host_root")
allocated_cpus=$(evo2_read_allocated_cpus "$host_root")
evo2_resolve_placement "$harness_dir" "$profile" "$python_bin"
export PINNED_RETRIES=${PINNED_RETRIES:-8}
export PINNED_WAIT=${PINNED_WAIT:-30}
export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-${QR82_WORK_DIR:-$PWD}/failed-evidence/$SLURM_JOB_ID}"
mkdir -p "$PINNED_EVIDENCE_DIR"

evo2_idle_gate "$harness_dir" "$allocated_cpus" "$python_bin"

echo "qr-rebaseline-82 job: job=$SLURM_JOB_ID host=$(hostname) profile=$profile allocated_cpus=$allocated_cpus nproc=$(nproc) PINNED_RETRIES=$PINNED_RETRIES"

rc=0
"$python_bin" "$harness_dir/scripts/qr_rebaseline_82.py" --harness "$harness_dir" --profile "$profile" "$@" || rc=$?
echo "qr-rebaseline-82 runner: rc=$rc wall_epoch=$(date +%s)"

if ! (evo2_check_power_state "$host_root" "after"); then
    echo "ERROR: post-measurement power drift detected after qr-rebaseline-82 job=$SLURM_JOB_ID" >&2
    exit 2
fi
exit "$rc"

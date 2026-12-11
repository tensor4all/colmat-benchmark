#!/usr/bin/env bash
#SBATCH -p bench
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 32
#SBATCH --exclusive
#SBATCH -t 12:00:00
# evo2 bench job: one cell (small|large) x one vendor (mkl|openblas|aocl) per Slurm job.
# Never submit more than one cell in a single job. Example (from an evo worker):
#   ssh evo2 "sbatch --parsable --chdir=\$HOME/work/colmat-evo2/small-mkl scripts/evo2/run.sbatch small mkl"
set -euo pipefail

evo2_locate_common() {
    local dir
    for dir in \
        "${EVO2_SCRIPTS_DIR:-}" \
        "$PWD/scripts/evo2" \
        "${SLURM_SUBMIT_DIR:-}/scripts/evo2" \
        "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; do
        if [[ -n "$dir" && -r "$dir/common.sh" ]]; then
            printf '%s\n' "$dir/common.sh"
            return 0
        fi
    done
    echo "ERROR: cannot locate scripts/evo2/common.sh (submit with --chdir=<checkout> or set EVO2_SCRIPTS_DIR)" >&2
    exit 2
}

# shellcheck source=scripts/evo2/common.sh
source "$(evo2_locate_common)"
evo2_run_job bench "$@"

#!/bin/bash
#SBATCH -p i8cpu
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 128
#SBATCH -t 00:30:00
#SBATCH -J ohk-smoke-1
# ohtaka campaign, queue smoke-1: the 30-minute proof that an ohtaka-cpu job can start at all --
# profile/host check, placement (srun), in-job build, OpenBLAS link, one 1T cell.
#
# It is NOT evidence: one process set, --no-publish, a timing budget below the frozen v2 settings
# (`--allow-sub-frozen` says so; the campaign refuses a sub-frozen run otherwise, #151). Its verdict
# is read back with `sacct -j <id> --format=JobID,State,ExitCode`, never with `scontrol show job`:
# slurmctld purges a completed job and the batch jobs' `afterok` on it would then be refused.
#
# Run it first: `scripts/ohtaka/campaign/submit.sh --queue smoke-1`.
set -u
OHK_REPO=${SLURM_SUBMIT_DIR:-$(cd "$(dirname "$0")/../../.." && pwd)}
. "$OHK_REPO/scripts/ohtaka/campaign/common.sh"
ohk_args "${1:-}"
ohk_init smoke-1 ohtaka-cpu
OHK_RECORDER=("$OHK_PYTHON")
OHK_SMOKE=(--reps 1 --prime-ms 50 --no-publish --allow-sub-frozen)

if [ "$OHK_DRY" = 1 ]; then
    echo "queue smoke-1: profile ohtaka-cpu partition i8cpu cpus 128 walltime 00:30:00"
    OHK_REPS=1 OHK_PRIME_MS=50 ohk_combo faer-kernels-ohtaka-small 1 openblas --no-publish --allow-sub-frozen
    exit 0
fi

ohk_prepare
lscpu | grep -q 'EPYC 7702' || { echo "ERROR: not an ohtaka F1cpu node" >&2; exit 2; }
ohk_power
echo "smoke: one 1T cell, no publication, timing budget NOT the frozen v2 one (--allow-sub-frozen)"
OHK_REPS=1 OHK_PRIME_MS=50
ohk_combo faer-kernels-ohtaka-small 1 openblas "${OHK_SMOKE[@]}"; ohk_note_rc $?
ohk_finish "$OHK_WORST"

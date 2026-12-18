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
# slurmctld purges a completed job and a batch job's `afterok` on it would then be refused.
#
# The 30 minutes include the cold in-job build (the repository's estimate for the fat node is 15-30
# minutes, benchmarks/profiles.yaml); if the build alone eats the allocation the smoke reports
# TIMEOUT, which is a real answer -- "the queue cannot hold this job" -- not a false pass.
#
# The recorder is pinned to the 1T row's declared observer set (4-127): a run whose only row is 1T
# does not include the profile's unobserved 128T row, so an unpinned recorder would be refused for
# "may run on CPUs 0-3, inside the measured L3 domain". This is the one place the pin is used on
# ohtaka-cpu; if #192's mask inheritance then moves the row off CPU 0, the smoke says so.
#
# Run it first: `scripts/ohtaka/campaign/submit.sh --queue smoke-1`.
set -u
OHK_REPO=${SLURM_SUBMIT_DIR:-$(cd "$(dirname "$0")/../../.." && pwd)}
. "$OHK_REPO/scripts/ohtaka/campaign/common.sh"
ohk_args "${1:-}"
ohk_init smoke-1 ohtaka-cpu
OHK_RECORDER=(taskset -c 4-127 "$OHK_PYTHON")
[ "$OHK_DRY" = 1 ] && echo "plan: $OHK_QUEUE ($OHK_PROFILE)"

if [ "$OHK_DRY" != 1 ]; then
    ohk_prepare
    ohk_power
    echo "smoke: one 1T cell, no publication, timing budget NOT the frozen v2 one (--allow-sub-frozen)"
fi
ohk_combo faer-kernels-ohtaka-small 1 openblas --reps 1 --prime-ms 50 --no-publish --allow-sub-frozen
ohk_note_rc $?
[ "$OHK_DRY" = 1 ] && exit 0
ohk_finish "$OHK_WORST"

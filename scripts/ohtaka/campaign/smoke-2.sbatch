#!/bin/bash
#SBATCH -p i1fat
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 112
#SBATCH -t 00:30:00
#SBATCH -J ohk-smoke-2
# ohtaka campaign, queue smoke-2: the 30-minute proof that an ohtaka-fat job can start at all --
# profile/host check, the MKL module, in-job build, MKL link, one 16T cell (not 112T: the smoke must
# leave an observer CPU, and an i1fat job that measures every core proves less in 30 minutes).
#
# It is NOT evidence: --no-publish and a timing budget below the frozen v2 settings
# (`--allow-sub-frozen`, #151). Its verdict is read back with `sacct -j <id> --format=JobID,State,ExitCode`,
# never with `scontrol show job` (slurmctld purges a completed job).
#
# The 30 minutes include the cold in-job build; benchmarks/profiles.yaml estimates 15-30 minutes for
# it on this node, so a TIMEOUT here is a real answer about the debug queue, not a false pass.
#
# Run it first: `scripts/ohtaka/campaign/submit.sh --queue smoke-2`.
set -u
OHK_REPO=${SLURM_SUBMIT_DIR:-$(cd "$(dirname "$0")/../../.." && pwd)}
. "$OHK_REPO/scripts/ohtaka/campaign/common.sh"
ohk_args "${1:-}"
ohk_init smoke-2 ohtaka-fat
OHK_RECORDER=(taskset -c "$OHK_FAT_OBS" "$OHK_PYTHON")
OHK_BUILD_JOBS=28
[ "$OHK_DRY" = 1 ] && echo "plan: $OHK_QUEUE ($OHK_PROFILE)"

if [ "$OHK_DRY" != 1 ]; then
    ohk_prepare
    ohk_power
    echo "smoke: one 16T cell, no publication, timing budget NOT the frozen v2 one (--allow-sub-frozen)"
fi
ohk_combo faer-kernels-ohtaka-fat-small 16 mkl --reps 1 --prime-ms 50 --no-publish --allow-sub-frozen
ohk_note_rc $?
[ "$OHK_DRY" = 1 ] && exit 0
ohk_finish "$OHK_WORST"

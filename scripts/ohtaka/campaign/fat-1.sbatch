#!/bin/bash
#SBATCH -p F2fat
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 112
#SBATCH -t 24:00:00
#SBATCH -J ohk-fat-1
# ohtaka campaign, queue fat-1: the 112T row of all three ohtaka-fat suites, MKL only.
#
#   ohtaka-fat-small -> ohtaka-fat-c64 -> ohtaka-fat-large, MKL at 112T
#
# MKL is the only arm on this profile (an Intel host is compared with the library an Intel user
# links, #156). The 112T row is the whole machine: it leaves no CPU for the observing side and the
# recorder records "observer unavailable" for the whole invocation (the per-row declaration in
# benchmarks/profiles.yaml). The recorder is pinned to NUMA node 3 (the observer CPUs of the 16-64T
# rows) so that its own work and the build stay off every core the row measures.
#
# The walltime is 24:00:00, the F2fat queue limit. The 2026-12-16 fat job (3257241) did not reach
# it: it ended after 15 h 37 min with a validation error. The three suites run small -> c64 -> large
# for the same reason cpu-1 and cpu-2 order theirs: what fits is finished first.
#
# Run one queue per job: `scripts/ohtaka/campaign/submit.sh --queue fat-1`.
set -u
OHK_REPO=${SLURM_SUBMIT_DIR:-$(cd "$(dirname "$0")/../../.." && pwd)}
. "$OHK_REPO/scripts/ohtaka/campaign/common.sh"
ohk_args "${1:-}"
ohk_init fat-1 ohtaka-fat
# ohtaka-fat declares placement: declared: pinned.sh taskset-pins each row, so the recorder may be
# pinned to the observer CPUs (it never measures on them). The in-job build is a child of the pinned
# recorder, so it gets the 28 CPUs of that pin, not 112 (see ohk_prepare).
OHK_RECORDER=(taskset -c "$OHK_FAT_OBS" "$OHK_PYTHON")
OHK_BUILD_JOBS=28
[ "$OHK_DRY" = 1 ] && echo "plan: $OHK_QUEUE ($OHK_PROFILE)"

if [ "$OHK_DRY" != 1 ]; then
    ohk_prepare
    ohk_power
fi
ohk_combo faer-kernels-ohtaka-fat-small 112 mkl; ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-fat-c64 112 mkl;   ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-fat-large 112 mkl; ohk_note_rc $?
[ "$OHK_DRY" = 1 ] && exit 0
ohk_finish "$OHK_WORST"

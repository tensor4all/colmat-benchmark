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
# benchmarks/profiles.yaml), which is why the recorder itself is pinned to NUMA node 3 here (the
# 16-64T rows' observer set) and the 112T row simply shares it.
#
# The walltime is 24:00:00 and it is measured, not estimated: the 2026-12-15 fat job (3257241) hit
# TimeLimit at 24:00. The three suites are run small -> c64 -> large for the same reason cpu-1 and
# cpu-2 order theirs: what fits is finished first.
#
# Run one queue per job: `scripts/ohtaka/campaign/submit.sh --queue fat-1`.
set -u
OHK_REPO=${SLURM_SUBMIT_DIR:-$(cd "$(dirname "$0")/../../.." && pwd)}
. "$OHK_REPO/scripts/ohtaka/campaign/common.sh"
ohk_args "${1:-}"
ohk_init fat-1 ohtaka-fat
# ohtaka-fat declares placement: declared: pinned.sh taskset-pins each row, so the recorder may be
# pinned to the observer CPUs (it never measures on them).
OHK_RECORDER=(taskset -c "$OHK_FAT_OBS" "$OHK_PYTHON")

if [ "$OHK_DRY" = 1 ]; then
    echo "queue fat-1: profile ohtaka-fat partition F2fat cpus 112"
    ohk_combo faer-kernels-ohtaka-fat-small 112 mkl
    ohk_combo faer-kernels-ohtaka-fat-c64 112 mkl
    ohk_combo faer-kernels-ohtaka-fat-large 112 mkl
    exit 0
fi

ohk_prepare
lscpu | grep -q 'Xeon.*8280' || { echo "ERROR: not a fat node" >&2; exit 2; }
ohk_power
ohk_combo faer-kernels-ohtaka-fat-small 112 mkl; ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-fat-c64 112 mkl;   ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-fat-large 112 mkl; ohk_note_rc $?
ohk_finish "$OHK_WORST"

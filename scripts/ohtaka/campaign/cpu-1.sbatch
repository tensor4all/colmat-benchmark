#!/bin/bash
#SBATCH -p F1cpu
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 128
#SBATCH -t 24:00:00
#SBATCH -J ohk-cpu-1
# ohtaka campaign, queue cpu-1: the ohtaka-cpu small tier in all three arms, then the c64 spot on
# the two arms the AOCL job (cpu-2) does not carry.
#
#   ohtaka-small x {openblas, mkl, aocl} at 1/16/32/64/128T (f64)
#     -> ohtaka-c64 x {openblas, mkl} at 64/128T
#
# The arrow is the order, not a promise: the cheap small grid is finished before the c64 tier starts,
# so a job that runs out of walltime still leaves a complete suite behind. This is the fix for
# 2026-12-15 (job 3257239 hit TimeLimit 24:00 with nothing split by cost).
#
# Run one queue per job: `scripts/ohtaka/campaign/submit.sh --queue cpu-1`. The walltime comes from
# submit.sh (-t at submit time, raised afterwards with a single `scontrol update`), not from the
# header; the header value is what a bare `sbatch` would get.
#
# One checkout per queue: record_run.py holds a non-blocking exclusive lock at
# <checkout>/target/campaign.lock, so cpu-1 and cpu-2 (which run at the same time) must not share one.
set -u
OHK_REPO=${SLURM_SUBMIT_DIR:-$(cd "$(dirname "$0")/../../.." && pwd)}
. "$OHK_REPO/scripts/ohtaka/campaign/common.sh"
ohk_args "${1:-}"
ohk_init cpu-1 ohtaka-cpu
# ohtaka-cpu declares placement: allocated: each row is launched by the recorder as `srun -c <T>`,
# so the recorder itself is NOT wrapped in taskset (colmat-benchmark#192, AGENTS.md).
OHK_RECORDER=("$OHK_PYTHON")

if [ "$OHK_DRY" = 1 ]; then
    echo "queue cpu-1: profile ohtaka-cpu partition F1cpu cpus 128"
    ohk_combo faer-kernels-ohtaka-small 1,16,32,64,128 openblas
    ohk_combo faer-kernels-ohtaka-small 1,16,32,64,128 mkl
    ohk_combo faer-kernels-ohtaka-small 1,16,32,64,128 aocl
    ohk_combo faer-kernels-ohtaka-c64 64,128 openblas
    ohk_combo faer-kernels-ohtaka-c64 64,128 mkl
    exit 0
fi

ohk_prepare
lscpu | grep -q 'EPYC 7702' || { echo "ERROR: not an ohtaka F1cpu node" >&2; exit 2; }
ohk_power
ohk_combo faer-kernels-ohtaka-small 1,16,32,64,128 openblas; ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-small 1,16,32,64,128 mkl;      ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-small 1,16,32,64,128 aocl;     ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-c64 64,128 openblas;           ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-c64 64,128 mkl;                ohk_note_rc $?
ohk_finish "$OHK_WORST"

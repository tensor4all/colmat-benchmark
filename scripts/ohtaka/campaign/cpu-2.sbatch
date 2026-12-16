#!/bin/bash
#SBATCH -p F1cpu
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 128
#SBATCH -t 24:00:00
#SBATCH -J ohk-cpu-2
# ohtaka campaign, queue cpu-2: the c64 spot on the AOCL arm, then the large tier on MKL.
#
#   ohtaka-c64 x aocl at 64/128T
#     -> ohtaka-large x mkl at 16/32/64/128T
#
# Same ordering rule as cpu-1 (cheap first) and the same fix for the 2026-12-15 TimeLimit (job
# 3257240): the two suites are split across two jobs by cost, and each job names its rows.
#
# Run one queue per job: `scripts/ohtaka/campaign/submit.sh --queue cpu-2`.
set -u
OHK_REPO=${SLURM_SUBMIT_DIR:-$(cd "$(dirname "$0")/../../.." && pwd)}
. "$OHK_REPO/scripts/ohtaka/campaign/common.sh"
ohk_args "${1:-}"
ohk_init cpu-2 ohtaka-cpu
# placement: allocated -- no outer taskset (#192).
OHK_RECORDER=("$OHK_PYTHON")

if [ "$OHK_DRY" = 1 ]; then
    echo "queue cpu-2: profile ohtaka-cpu partition F1cpu cpus 128"
    ohk_combo faer-kernels-ohtaka-c64 64,128 aocl
    ohk_combo faer-kernels-ohtaka-large 16,32,64,128 mkl
    exit 0
fi

ohk_prepare
lscpu | grep -q 'EPYC 7702' || { echo "ERROR: not an ohtaka F1cpu node" >&2; exit 2; }
ohk_power
ohk_combo faer-kernels-ohtaka-c64 64,128 aocl;      ohk_note_rc $?
ohk_combo faer-kernels-ohtaka-large 16,32,64,128 mkl; ohk_note_rc $?
ohk_finish "$OHK_WORST"

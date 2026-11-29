#!/bin/bash
#SBATCH -p F2fat
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 112
#SBATCH -t 24:00:00
#SBATCH -o /home/k0156/k015600/work/cb101-logs/%x.%j.log
# colmat-benchmark#101: one campaign suite on one whole ohtaka-fat node, MKL arm only, frozen v2 timing
# (reps 5, --aa 2, prime 250 ms). Submit one suite per job:
#   sbatch -J cb101-small ~/work/cb101-ops/run.sbatch small
# The recorder (and the tunnel) run on the observer CPUs (node 3); the 112T row has none and the recorder
# records "observer unavailable" for the run, as for the 128T row of #143.
# The job BUILDS ITS OWN fbench (record_run builds before it times; the build is outside every timing).
set -u
SHORT=${1:?small|large|c64}; SUITE=faer-kernels-ohtaka-$SHORT; LABEL=ohtaka-101-$SHORT-mkl-v2
source $HOME/work/cb101-ops/env-mkl.sh
source $HOME/work/cb101-ops/tunnel.sh
cd "$CB101" || exit 1
echo "job=$SLURM_JOB_ID host=$(hostname) start=$(date -Is) suite=$SUITE head=$(git rev-parse HEAD) dirty=$(git status --porcelain | wc -l) colmat=$(git -C extern/colmat rev-parse HEAD)"
echo "timing-policy: reps=5 aa=2 prime-ms=250 (frozen v2)"
lscpu | grep -q 'Xeon.*8280' || { echo "ERROR: not a fat node" >&2; exit 2; }
export PINNED_EVIDENCE_DIR=$HOME/work/cb101-evidence/$SLURM_JOB_ID; mkdir -p "$PINNED_EVIDENCE_DIR"
t0=$(date +%s)
PINNED_RETRIES=8 PINNED_WAIT=30 taskset -c "$CB101_OBS" python scripts/record_run.py ohtaka-fat "$SUITE" --vendor mkl \
    --checkout "$CB101/extern/colmat" --upstream "$CB101/extern/upstream-faer" --label "$LABEL" \
    --reps 5 --aa 2 --prime-ms 250
rc=$?
RUN=$(ls -dt data/results/ohtaka-fat/$SUITE/*-$LABEL 2>/dev/null | head -1)
echo "rc=$rc wall=$(( $(date +%s)-t0 ))s run=$RUN"
[ -n "$RUN" ] && echo "POLICY LINE: $(grep -m1 'timing policy:' "$RUN/report.md")"
exit $rc

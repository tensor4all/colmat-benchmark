#!/usr/bin/env bash
# Submit p284.3-colmat80 build/verify + 10 per-cell exclusive Slurm jobs on evo2, chained with afterany.
set -euo pipefail

WORK_ROOT="${1:-$HOME/work/p284.3-colmat80}"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

JOBS_TSV="$WORK_ROOT/results/jobs.tsv"
printf 'step\tdtype\tn\tjob_id\tdependency\n' > "$JOBS_TSV"

prev=$(sbatch --parsable \
  --job-name=p284.3-build-verify \
  --output="$WORK_ROOT/logs/slurm-%j-build-verify.out" \
  "$WORK_ROOT/harness/build_and_verify.sbatch" "$WORK_ROOT")
printf 'build-verify\t-\t-\t%s\tnone\n' "$prev" | tee -a "$JOBS_TSV"

for dtype in f64 c64; do
  for n in 64 128 256 512 1024; do
    dep="afterany:${prev}"
    jid=$(sbatch --parsable \
      --dependency="$dep" \
      --job-name="p284.3-${dtype}-${n}" \
      --output="$WORK_ROOT/logs/slurm-%j-${dtype}-${n}.out" \
      "$WORK_ROOT/harness/cell.sbatch" "$WORK_ROOT" "$dtype" "$n")
    printf 'cell\t%s\t%s\t%s\t%s\n' "$dtype" "$n" "$jid" "$dep" | tee -a "$JOBS_TSV"
    prev="$jid"
  done
done

#!/usr/bin/env bash
# Submit the four 16T cells cleanly (no ssh activity while they run) after START_DEP.
# Usage: bash submit_16t.sh START_DEP [WORK_ROOT] [TAG]
set -euo pipefail

START_DEP="${1:?usage: submit_16t.sh START_DEP [WORK_ROOT] [TAG]}"
WORK_ROOT="${2:-$HOME/work/gemm-x86}"
TAG="${3:-clean}"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

CELL_SCRIPT="$WORK_ROOT/harness/cell.sbatch"

echo "== Dry-run checks for 16T $TAG ==" | tee "$WORK_ROOT/logs/dryrun-${TAG}.log"
for dtype in f64 c64; do
  for rev in before after; do
    bash "$CELL_SCRIPT" --dry-run "$WORK_ROOT" "$rev" "$dtype" 16 "$TAG" | tee -a "$WORK_ROOT/logs/dryrun-${TAG}.log"
  done
done
echo "== sbatch --test-only dry run ==" | tee "$WORK_ROOT/logs/test-only-${TAG}.log"
sbatch --test-only --partition=perf --dependency="afterany:${START_DEP}" "$CELL_SCRIPT" "$WORK_ROOT" before f64 16 "$TAG" 2>&1 | tee -a "$WORK_ROOT/logs/test-only-${TAG}.log"

JOBS_TSV="$WORK_ROOT/results/jobs-${TAG}.tsv"
printf 'step\trevision\tdtype\tthreads\tjob_id\tdependency\n' > "$JOBS_TSV"
prev="$START_DEP"
for dtype in f64 c64; do
  for rev in before after; do
    dep="afterany:${prev}"
    jid=$(sbatch --parsable --partition=perf --dependency="$dep" \
      --job-name="p340.2-${TAG}-${rev}-${dtype}-16" \
      --output="$WORK_ROOT/logs/slurm-%j-${TAG}-${rev}-${dtype}-16.out" \
      "$CELL_SCRIPT" "$WORK_ROOT" "$rev" "$dtype" 16 "$TAG")
    printf 'cell\t%s\t%s\t16\t%s\t%s\n' "$rev" "$dtype" "$jid" "$dep" | tee -a "$JOBS_TSV"
    prev="$jid"
  done
done
echo "== Last submitted job: $prev =="

#!/usr/bin/env bash
# Submit a repeat of the 16 p340.2 cells (no rebuild) chained after START_DEP with afterany only.
# Usage: bash submit_repeat.sh START_DEP TAG [WORK_ROOT]
set -euo pipefail

START_DEP="${1:?usage: submit_repeat.sh START_DEP TAG [WORK_ROOT]}"
TAG="${2:?usage: submit_repeat.sh START_DEP TAG [WORK_ROOT]}"
WORK_ROOT="${3:-$HOME/work/gemm-x86}"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

CELL_SCRIPT="$WORK_ROOT/harness/cell.sbatch"

echo "== Dry-run checks for repeat $TAG ==" | tee "$WORK_ROOT/logs/dryrun-${TAG}.log"
for rev in before after; do
  for dtype in f64 c64; do
    for t in 1 4 8 16; do
      bash "$CELL_SCRIPT" --dry-run "$WORK_ROOT" "$rev" "$dtype" "$t" "$TAG" | tee -a "$WORK_ROOT/logs/dryrun-${TAG}.log"
    done
  done
done
for rev in before after; do
  for dtype in f64 c64; do
    for t in 1 4 8 16; do
      grep -q "dry-run ok: kind=cell rev=$rev dtype=$dtype threads=$t tag=$TAG" "$WORK_ROOT/logs/dryrun-${TAG}.log"
    done
  done
done
echo "dry-run verdict: ok" | tee -a "$WORK_ROOT/logs/dryrun-${TAG}.log"

echo "== sbatch --test-only dry run ==" | tee "$WORK_ROOT/logs/test-only-${TAG}.log"
sbatch --test-only --partition=perf --dependency="afterany:${START_DEP}" "$CELL_SCRIPT" "$WORK_ROOT" before f64 1 "$TAG" 2>&1 | tee -a "$WORK_ROOT/logs/test-only-${TAG}.log"

JOBS_TSV="$WORK_ROOT/results/jobs-${TAG}.tsv"
printf 'step\trevision\tdtype\tthreads\tjob_id\tdependency\n' > "$JOBS_TSV"
prev="$START_DEP"
for dtype in f64 c64; do
  for t in 1 4 8 16; do
    for rev in before after; do
      dep="afterany:${prev}"
      jid=$(sbatch --parsable --partition=perf --dependency="$dep" \
        --job-name="p340.2-${TAG}-${rev}-${dtype}-${t}" \
        --output="$WORK_ROOT/logs/slurm-%j-${TAG}-${rev}-${dtype}-${t}.out" \
        "$CELL_SCRIPT" "$WORK_ROOT" "$rev" "$dtype" "$t" "$TAG")
      printf 'cell\t%s\t%s\t%s\t%s\t%s\n' "$rev" "$dtype" "$t" "$jid" "$dep" | tee -a "$JOBS_TSV"
      prev="$jid"
    done
  done
done
echo "== Last submitted job: $prev =="

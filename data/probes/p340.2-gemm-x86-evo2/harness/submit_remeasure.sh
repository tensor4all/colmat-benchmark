#!/usr/bin/env bash
# Submit the r5 rebuild and the 12 4T/8T/16T p340.2 cells on evo2.
# The build job gates every cell with afterok; cells chain with afterany.
# Usage: bash submit_remeasure.sh [WORK_ROOT]
set -euo pipefail

WORK_ROOT="${1:-$HOME/work/gemm-x86}"
TAG="${2:-r5}"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

BUILD_SCRIPT="$WORK_ROOT/harness/build.sbatch"
CELL_SCRIPT="$WORK_ROOT/harness/cell.sbatch"

echo "== Dry-run checks for remeasure $TAG ==" | tee "$WORK_ROOT/logs/dryrun-${TAG}.log"
bash "$BUILD_SCRIPT" --dry-run "$WORK_ROOT" | tee -a "$WORK_ROOT/logs/dryrun-${TAG}.log"
for rev in before after; do
  for dtype in f64 c64; do
    for t in 4 8 16; do
      bash "$CELL_SCRIPT" --dry-run "$WORK_ROOT" "$rev" "$dtype" "$t" "$TAG" | tee -a "$WORK_ROOT/logs/dryrun-${TAG}.log"
    done
  done
done
grep -q 'dry-run ok: kind=build' "$WORK_ROOT/logs/dryrun-${TAG}.log"
for rev in before after; do
  for dtype in f64 c64; do
    for t in 4 8 16; do
      grep -q "dry-run ok: kind=cell rev=$rev dtype=$dtype threads=$t tag=$TAG" "$WORK_ROOT/logs/dryrun-${TAG}.log"
    done
  done
done
echo "dry-run verdict: ok" | tee -a "$WORK_ROOT/logs/dryrun-${TAG}.log"

echo "== sbatch --test-only dry run ==" | tee "$WORK_ROOT/logs/test-only-${TAG}.log"
sbatch --test-only --partition=perf "$BUILD_SCRIPT" "$WORK_ROOT" 2>&1 | tee -a "$WORK_ROOT/logs/test-only-${TAG}.log"
sbatch --test-only --partition=perf "$CELL_SCRIPT" "$WORK_ROOT" before f64 4 "$TAG" 2>&1 | tee -a "$WORK_ROOT/logs/test-only-${TAG}.log"

JOBS_TSV="$WORK_ROOT/results/jobs-${TAG}.tsv"
printf 'step\trevision\tdtype\tthreads\tjob_id\tdependency\n' > "$JOBS_TSV"

build_id=$(sbatch --parsable --partition=perf \
  --job-name="p340.2-build-${TAG}" --output="$WORK_ROOT/logs/slurm-%j-build-${TAG}.out" \
  "$BUILD_SCRIPT" "$WORK_ROOT")
printf 'build\t-\t-\t-\t%s\tnone\n' "$build_id" | tee -a "$JOBS_TSV"

prev="$build_id"
first_cell=1
for dtype in f64 c64; do
  for t in 4 8 16; do
    for rev in before after; do
      if (( first_cell )); then
        dep="afterok:${build_id}"
        first_cell=0
      else
        dep="afterok:${build_id},afterany:${prev}"
      fi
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

#!/usr/bin/env bash
# Submit p284.3-colmat80 build/verify + 10 per-cell exclusive Slurm jobs on evo2,
# chained with afterany behind the item 3 chain. No Team32 cells.
#
# Usage: bash submit_chain.sh [initial_dep_job_id] [WORK_ROOT]
set -euo pipefail

START_DEP="${1:-8592}"
WORK_ROOT="${2:-$HOME/work/p284.3-colmat80}"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

BUILD_SCRIPT="$WORK_ROOT/harness/build_and_verify.sbatch"
CELL_SCRIPT="$WORK_ROOT/harness/cell.sbatch"

echo "== Dry-run checks (no build, no timing) ==" | tee "$WORK_ROOT/logs/dryrun-p305.log"
bash "$BUILD_SCRIPT" --dry-run "$WORK_ROOT" | tee -a "$WORK_ROOT/logs/dryrun-p305.log"
for dtype in f64 c64; do
  for n in 64 128 256 512 1024; do
    bash "$CELL_SCRIPT" --dry-run "$WORK_ROOT" "$dtype" "$n" | tee -a "$WORK_ROOT/logs/dryrun-p305.log"
  done
done
grep -q 'dry-run ok: kind=build-verify' "$WORK_ROOT/logs/dryrun-p305.log"
for dtype in f64 c64; do
  for n in 64 128 256 512 1024; do
    grep -q "dry-run ok: kind=cell dtype=$dtype n=$n" "$WORK_ROOT/logs/dryrun-p305.log"
  done
done
echo "dry-run verdict: ok" | tee -a "$WORK_ROOT/logs/dryrun-p305.log"

echo "== sbatch --test-only dry run ==" | tee "$WORK_ROOT/logs/test-only-p305.log"
sbatch --test-only --partition=perf "$BUILD_SCRIPT" "$WORK_ROOT" 2>&1 | tee -a "$WORK_ROOT/logs/test-only-p305.log"

JOBS_TSV="$WORK_ROOT/results/jobs.tsv"
printf 'step\tdtype\tn\tjob_id\tdependency\n' > "$JOBS_TSV"

prev=$(sbatch --parsable \
  --partition=perf \
  --dependency="afterany:${START_DEP}" \
  --job-name=p284.3-build-verify \
  --output="$WORK_ROOT/logs/slurm-%j-build-verify.out" \
  "$BUILD_SCRIPT" "$WORK_ROOT")
printf 'build-verify\t-\t-\t%s\tafterany:%s\n' "$prev" "$START_DEP" | tee -a "$JOBS_TSV"

for dtype in f64 c64; do
  for n in 64 128 256 512 1024; do
    dep="afterany:${prev}"
    jid=$(sbatch --parsable \
      --partition=perf \
      --dependency="$dep" \
      --job-name="p284.3-${dtype}-${n}" \
      --output="$WORK_ROOT/logs/slurm-%j-${dtype}-${n}.out" \
      "$CELL_SCRIPT" "$WORK_ROOT" "$dtype" "$n")
    printf 'cell\t%s\t%s\t%s\t%s\n' "$dtype" "$n" "$jid" "$dep" | tee -a "$JOBS_TSV"
    prev="$jid"
  done
done

echo "== Last submitted job: $prev =="

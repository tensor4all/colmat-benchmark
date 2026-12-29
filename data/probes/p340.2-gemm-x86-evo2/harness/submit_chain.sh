#!/usr/bin/env bash
# Submit the p340.2 build job and 16 exclusive cell jobs on evo2, chained with afterany only.
# Usage: bash submit_chain.sh [START_DEP_JOB_ID] [WORK_ROOT]
set -euo pipefail

START_DEP="${1:-}"
WORK_ROOT="${2:-$HOME/work/gemm-x86}"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

BUILD_SCRIPT="$WORK_ROOT/harness/build.sbatch"
CELL_SCRIPT="$WORK_ROOT/harness/cell.sbatch"

echo "== Dry-run checks (no build, no timing) ==" | tee "$WORK_ROOT/logs/dryrun.log"
bash "$BUILD_SCRIPT" --dry-run "$WORK_ROOT" | tee -a "$WORK_ROOT/logs/dryrun.log"
for rev in before after; do
  for dtype in f64 c64; do
    for t in 1 4 8 16; do
      bash "$CELL_SCRIPT" --dry-run "$WORK_ROOT" "$rev" "$dtype" "$t" | tee -a "$WORK_ROOT/logs/dryrun.log"
    done
  done
done
grep -q 'dry-run ok: kind=build' "$WORK_ROOT/logs/dryrun.log"
for rev in before after; do
  for dtype in f64 c64; do
    for t in 1 4 8 16; do
      grep -q "dry-run ok: kind=cell rev=$rev dtype=$dtype threads=$t" "$WORK_ROOT/logs/dryrun.log"
    done
  done
done
echo "dry-run verdict: ok" | tee -a "$WORK_ROOT/logs/dryrun.log"

echo "== sbatch --test-only dry run ==" | tee "$WORK_ROOT/logs/test-only.log"
if [[ -n "$START_DEP" ]]; then
  sbatch --test-only --partition=perf --dependency="afterany:${START_DEP}" "$BUILD_SCRIPT" "$WORK_ROOT" 2>&1 | tee -a "$WORK_ROOT/logs/test-only.log"
else
  sbatch --test-only --partition=perf "$BUILD_SCRIPT" "$WORK_ROOT" 2>&1 | tee -a "$WORK_ROOT/logs/test-only.log"
fi

JOBS_TSV="$WORK_ROOT/results/jobs.tsv"
printf 'step\trevision\tdtype\tthreads\tjob_id\tdependency\n' > "$JOBS_TSV"

if [[ -n "$START_DEP" ]]; then
  prev=$(sbatch --parsable --partition=perf --dependency="afterany:${START_DEP}" \
    --job-name=p340.2-build --output="$WORK_ROOT/logs/slurm-%j-build.out" \
    "$BUILD_SCRIPT" "$WORK_ROOT")
  printf 'build\t-\t-\t-\t%s\tafterany:%s\n' "$prev" "$START_DEP" | tee -a "$JOBS_TSV"
else
  prev=$(sbatch --parsable --partition=perf \
    --job-name=p340.2-build --output="$WORK_ROOT/logs/slurm-%j-build.out" \
    "$BUILD_SCRIPT" "$WORK_ROOT")
  printf 'build\t-\t-\t-\t%s\tnone\n' "$prev" | tee -a "$JOBS_TSV"
fi

BUILD_ID="$prev"
first_cell=1
for dtype in f64 c64; do
  for t in 1 4 8 16; do
    for rev in before after; do
      if (( first_cell )); then
        dep="afterok:${BUILD_ID}"
        first_cell=0
      else
        dep="afterok:${BUILD_ID},afterany:${prev}"
      fi
      jid=$(sbatch --parsable --partition=perf --dependency="$dep" \
        --job-name="p340.2-${rev}-${dtype}-${t}" \
        --output="$WORK_ROOT/logs/slurm-%j-${rev}-${dtype}-${t}.out" \
        "$CELL_SCRIPT" "$WORK_ROOT" "$rev" "$dtype" "$t")
      printf 'cell\t%s\t%s\t%s\t%s\t%s\n' "$rev" "$dtype" "$t" "$jid" "$dep" | tee -a "$JOBS_TSV"
      prev="$jid"
    done
  done
done

echo "== Last submitted job: $prev =="

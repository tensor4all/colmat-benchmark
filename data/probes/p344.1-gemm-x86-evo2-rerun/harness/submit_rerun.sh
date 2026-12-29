#!/usr/bin/env bash
# Submit the p344.1 build job and the 7 alternating-start cell jobs on evo2.
# The build job gates every cell with afterok; cells chain with afterany.
# Usage: bash submit_rerun.sh [WORK_ROOT] [STARTS_PER_SIDE]
set -euo pipefail

WORK_ROOT="${1:-$HOME/work/gemm-x86-rerun-p344.1}"
STARTS="${2:-7}"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

BUILD_SCRIPT="$WORK_ROOT/harness/build.sbatch"
CELL_SCRIPT="$WORK_ROOT/harness/cell_alt.sbatch"

# cell list: dtype threads shape (16T cells last)
CELLS=(
  "c64 1 256x256x32"
  "c64 4 256x256x32"
  "c64 8 256x256x32"
  "c64 8 256x256x256"
  "c64 8 2676x256x256"
  "f64 16 2676x256x256"
  "c64 16 256x256x256"
)

echo "== Dry-run checks for rerun ==" | tee "$WORK_ROOT/logs/dryrun.log"
bash "$BUILD_SCRIPT" --dry-run "$WORK_ROOT" | tee -a "$WORK_ROOT/logs/dryrun.log"
for cell in "${CELLS[@]}"; do
  read -r dtype threads shape <<< "$cell"
  bash "$CELL_SCRIPT" --dry-run "$WORK_ROOT" "$dtype" "$threads" "$shape" "$STARTS" | tee -a "$WORK_ROOT/logs/dryrun.log"
done
grep -q 'dry-run ok: kind=build' "$WORK_ROOT/logs/dryrun.log"
for cell in "${CELLS[@]}"; do
  read -r dtype threads shape <<< "$cell"
  grep -q "dry-run ok: kind=cell_alt dtype=$dtype threads=$threads shape=$shape starts_per_side=$STARTS" "$WORK_ROOT/logs/dryrun.log"
done
echo "dry-run verdict: ok" | tee -a "$WORK_ROOT/logs/dryrun.log"

echo "== sbatch --test-only dry run ==" | tee "$WORK_ROOT/logs/test-only.log"
sbatch --test-only --partition=perf "$BUILD_SCRIPT" "$WORK_ROOT" 2>&1 | tee -a "$WORK_ROOT/logs/test-only.log"
sbatch --test-only --partition=perf "$CELL_SCRIPT" "$WORK_ROOT" c64 8 256x256x32 "$STARTS" 2>&1 | tee -a "$WORK_ROOT/logs/test-only.log"

JOBS_TSV="$WORK_ROOT/results/jobs.tsv"
printf 'step\trevision\tdtype\tthreads\tshape\tstarts_per_side\tjob_id\tdependency\n' > "$JOBS_TSV"

build_id=$(sbatch --parsable --partition=perf \
  --job-name=p344.1-build --output="$WORK_ROOT/logs/slurm-%j-build.out" \
  "$BUILD_SCRIPT" "$WORK_ROOT")
printf 'build\t-\t-\t-\t-\t-\t%s\tnone\n' "$build_id" | tee -a "$JOBS_TSV"

prev="$build_id"
first_cell=1
for cell in "${CELLS[@]}"; do
  read -r dtype threads shape <<< "$cell"
  if (( first_cell )); then
    dep="afterok:${build_id}"
    first_cell=0
  else
    dep="afterok:${build_id},afterany:${prev}"
  fi
  jid=$(sbatch --parsable --partition=perf --dependency="$dep" \
    --job-name="p344.1-${dtype}-${threads}-${shape}" \
    --output="$WORK_ROOT/logs/slurm-%j-${dtype}-${threads}-${shape}.out" \
    "$CELL_SCRIPT" "$WORK_ROOT" "$dtype" "$threads" "$shape" "$STARTS")
  printf 'cell\t-\t%s\t%s\t%s\t%s\t%s\t%s\n' "$dtype" "$threads" "$shape" "$STARTS" "$jid" "$dep" | tee -a "$JOBS_TSV"
  prev="$jid"
done

echo "== Build job: $build_id, last cell: $prev =="

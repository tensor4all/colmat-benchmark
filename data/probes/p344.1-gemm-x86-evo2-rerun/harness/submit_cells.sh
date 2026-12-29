#!/usr/bin/env bash
# Submit the 7 p344.1 alternating-start cell jobs on evo2, gated by an existing build job.
# The build job gates every cell with afterok; cells chain with afterany.
# Usage: bash submit_cells.sh BUILD_JOB WORK_ROOT STARTS_PER_SIDE TAG
set -euo pipefail

BUILD_JOB="${1:?usage: submit_cells.sh BUILD_JOB WORK_ROOT STARTS_PER_SIDE TAG}"
WORK_ROOT="${2:?usage: submit_cells.sh BUILD_JOB WORK_ROOT STARTS_PER_SIDE TAG}"
STARTS="${3:?usage: submit_cells.sh BUILD_JOB WORK_ROOT STARTS_PER_SIDE TAG}"
TAG="${4:?usage: submit_cells.sh BUILD_JOB WORK_ROOT STARTS_PER_SIDE TAG}"
mkdir -p "$WORK_ROOT/logs" "$WORK_ROOT/results"

CELL_SCRIPT="$WORK_ROOT/harness/cell_alt.sbatch"

CELLS=(
  "c64 1 256x256x32"
  "c64 4 256x256x32"
  "c64 8 256x256x32"
  "c64 8 256x256x256"
  "c64 8 2676x256x256"
  "f64 16 2676x256x256"
  "c64 16 256x256x256"
)

echo "== Dry-run checks for cells $TAG ==" | tee "$WORK_ROOT/logs/dryrun-${TAG}.log"
for cell in "${CELLS[@]}"; do
  read -r dtype threads shape <<< "$cell"
  bash "$CELL_SCRIPT" --dry-run "$WORK_ROOT" "$dtype" "$threads" "$shape" "$STARTS" "$TAG" | tee -a "$WORK_ROOT/logs/dryrun-${TAG}.log"
done
for cell in "${CELLS[@]}"; do
  read -r dtype threads shape <<< "$cell"
  grep -q "dry-run ok: kind=cell_alt dtype=$dtype threads=$threads shape=$shape starts_per_side=$STARTS" "$WORK_ROOT/logs/dryrun-${TAG}.log"
done
echo "dry-run verdict: ok" | tee -a "$WORK_ROOT/logs/dryrun-${TAG}.log"

echo "== sbatch --test-only dry run ==" | tee "$WORK_ROOT/logs/test-only-${TAG}.log"
sbatch --test-only --partition=perf --dependency="afterok:${BUILD_JOB}" "$CELL_SCRIPT" "$WORK_ROOT" c64 8 256x256x32 "$STARTS" "$TAG" 2>&1 | tee -a "$WORK_ROOT/logs/test-only-${TAG}.log"

JOBS_TSV="$WORK_ROOT/results/jobs-${TAG}.tsv"
printf 'step\trevision\tdtype\tthreads\tshape\tstarts_per_side\tjob_id\tdependency\n' > "$JOBS_TSV"
prev="$BUILD_JOB"
first_cell=1
for cell in "${CELLS[@]}"; do
  read -r dtype threads shape <<< "$cell"
  if (( first_cell )); then
    dep="afterok:${BUILD_JOB}"
    first_cell=0
  else
    dep="afterok:${BUILD_JOB},afterany:${prev}"
  fi
  jid=$(sbatch --parsable --partition=perf --dependency="$dep" \
    --job-name="p344.1-${TAG}-${dtype}-${threads}-${shape}" \
    --output="$WORK_ROOT/logs/slurm-%j-${TAG}-${dtype}-${threads}-${shape}.out" \
    "$CELL_SCRIPT" "$WORK_ROOT" "$dtype" "$threads" "$shape" "$STARTS" "$TAG")
  printf 'cell\t-\t%s\t%s\t%s\t%s\t%s\t%s\n' "$dtype" "$threads" "$shape" "$STARTS" "$jid" "$dep" | tee -a "$JOBS_TSV"
  prev="$jid"
done
echo "== Last cell: $prev =="

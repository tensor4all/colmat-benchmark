#!/usr/bin/env bash
set -euo pipefail
# Fetch results of p467-1-colmat532 from keyaki back to primerose.
# Run ONLY when keyaki is idle and the Slurm job is COMPLETED (check with `squeue -w keyaki -u $USER`).
DEST="${P467_WORK_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)}"
REMOTE="${P467_REMOTE_REL:-lab-jobs-local/p467-1-colmat532}"
mkdir -p "$DEST/harvested"
srun --quiet -D /tmp -p cpu -w keyaki -n1 -c1 -t 15 -J p467-1-fetch \
  bash -c "tar -C ~/$REMOTE --exclude=./src --exclude=./bin --exclude=./build --exclude=./target -czf - ." \
  | tar -C "$DEST/harvested" -xzf -
echo "Fetched to $DEST/harvested"
ls -la "$DEST/harvested" "$DEST/harvested/results" "$DEST/harvested/logs"

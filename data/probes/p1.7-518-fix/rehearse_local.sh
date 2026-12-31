#!/usr/bin/env bash
set -euo pipefail
L=/home/shinaoka/projects/workers/evo-w8/p1.7-518-fix
H=$L/harness
T=$L/toolkit
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export PYTHONPATH="$T${PYTHONPATH:+:$PYTHONPATH}"
export CARGO_BUILD_JOBS=8
export PINNED_RETRIES=4
export PINNED_EVIDENCE_DIR=$L/rehearsal/failed-evidence
export TMPDIR=$L/tmp
export PINNED_MAX_BUSY=${PINNED_MAX_BUSY:-1.0}
export FBENCH_ALLOW_BOOST=${FBENCH_ALLOW_BOOST:-1}
mkdir -p "$PINNED_EVIDENCE_DIR" "$TMPDIR"
cd "$H"
python3 "$L/rehearse_record.py" evo2-zen5-16c-smt-off p17-518-rehearse-f \
  --vendor openblas --checkout "$L/colmat-before" --upstream "$L/upstream-faer" \
  --cells target/householder_apply/1024x64/f64/f/4 \
  --cells target/qr/1024x64/f64/f/4 \
  --cells target/lu/2048/f64/f/4 \
  --cells target/lu/4096/f64/f/4 \
  --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
  --label p1.7-518-rehearsal-before-f-4t --job-id manual \
  --no-publish --allow-local-commits
python3 "$L/rehearse_record.py" evo2-zen5-16c-smt-off p17-518-rehearse-c \
  --vendor openblas --checkout "$L/colmat-before" --upstream "$L/upstream-faer" \
  --cells target/householder_apply/1024x64/f64/c/4 \
  --cells target/qr/1024x64/f64/c/4 \
  --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 \
  --label p1.7-518-rehearsal-before-c-4t --job-id manual \
  --no-publish --allow-local-commits

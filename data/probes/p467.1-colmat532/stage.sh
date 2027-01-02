#!/usr/bin/env bash
set -euo pipefail
WORK="${P467_WORK_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)}"
P463="${P463_WORK_DIR:-$(dirname "$WORK")/p463-1-colmat40-scaling-1e5771e6}"
EXP_BASE_BIN_SHA="9a79a254716d499b7dad1cfe3cbca4f30ee976b74546fb130cb57a2956531d42"
EXP_MAIN_BIN_SHA="3fc2c1d6101d44c8b027da7a644a48b4f3a53bbcd9dc95b11dc84376b5e629e4"
EXP_BRANCH_SHA="4f3bd8da57a2558d0593d9066ec1eba14343ad4e"
EXP_FAER_SHA="0539947ffb757a739d7e703a7d2fa0c792a909c1"
EXP_HARNESS_SHA="bcc3c8086d659fb5485741ed7e9e37ce4ba03b2e"
EXP_TOOLKIT_SHA="6ec21845029aa16175571ac07501bbb1abbbc5e3"

# Verify clean toolkit and harness copies locally before staging
PYTHONPATH="$WORK/src/toolkit" python3 -B -c "import pathlib, sys; from campaign_toolkit import descriptor, record_run; d = descriptor.set_root(sys.argv[1]); tk = record_run.toolkit_identity(pathlib.Path(record_run.__file__).resolve().parent.parent); hs = {'commit': record_run.git(d.root, 'rev-parse', 'HEAD'), **record_run.harness_source_state(d)}; sys.exit('ERROR: v2 requires clean, committed toolkit and harness source') if (tk['dirty'] or hs['dirty']) else print(f\"LOCAL_SOURCE_CHECK_OK toolkit={tk['commit']} dirty={tk['dirty']} harness={hs['commit']} dirty={hs['dirty']}\")" "$WORK/src/harness"

EXP_HARNESS_LOCK_SHA="$(sha256sum "$WORK/src/harness/Cargo.lock" | awk '{print $1}')"
EXP_BUILD_SCRIPT_SHA="$(sha256sum "$WORK/src/harness/scripts/build_for_faer_rev.sh" | awk '{print $1}')"

echo "Staging $WORK to keyaki:$WORK ..."
tar -C "$WORK" \
    --exclude='./harvested*' \
    --exclude=./src/colmat-branch/target \
    --exclude=./src/harness \
    --exclude=./src/toolkit/campaign_toolkit/__pycache__ \
    --exclude=./bin \
    --exclude=./build \
    --exclude=./logs \
    --exclude=./results \
    -cf - . \
  | srun --quiet -D /tmp -p cpu -w keyaki -n1 -c1 -t 15 -J p467-1-stage \
    bash -c "set -euo pipefail
      rm -rf '$WORK'
      mkdir -p '$WORK/logs' '$WORK/results' '$WORK/build' '$WORK/bin' '$WORK/src'
      tar -C '$WORK' -xf -
      chmod +x '$WORK/guard.sh' '$WORK/driver.py' '$WORK/harvest.py' '$WORK/run.sh' '$WORK/job.sbatch' '$WORK/submit.sh' '$WORK/fetch.sh'

      # Copy harness (without target/) and upstream-faer from p463.1 on keyaki so job uses only SLURM_SUBMIT_DIR paths
      tar -C '$P463/src' --exclude='harness/target' --exclude='upstream-faer/target' -cf - harness upstream-faer | tar -C '$WORK/src' -xf -

      # Copy and verify reused 19149 binaries into bin/
      cp -f '$P463/bin/fbench-baseline' '$WORK/bin/fbench-baseline'
      cp -f '$P463/bin/fbench-candidate' '$WORK/bin/fbench-main'
      chmod +x '$WORK/bin/fbench-baseline' '$WORK/bin/fbench-main'

      got_base_bin=\$(sha256sum '$WORK/bin/fbench-baseline' | awk '{print \$1}')
      got_main_bin=\$(sha256sum '$WORK/bin/fbench-main' | awk '{print \$1}')
      [[ \"\$got_base_bin\" == '$EXP_BASE_BIN_SHA' ]] || { echo \"ERROR: baseline bin sha mismatch: \$got_base_bin\" >&2; exit 3; }
      [[ \"\$got_main_bin\" == '$EXP_MAIN_BIN_SHA' ]] || { echo \"ERROR: main bin sha mismatch: \$got_main_bin\" >&2; exit 3; }

      got_branch=\$(git -C '$WORK/src/colmat-branch' rev-parse HEAD)
      got_faer=\$(git -C '$WORK/src/upstream-faer' rev-parse HEAD)
      got_toolkit=\$(git -C '$WORK/src/toolkit' rev-parse HEAD)
      [[ \"\$got_branch\" == '$EXP_BRANCH_SHA' ]] || { echo \"ERROR: branch sha mismatch: \$got_branch\" >&2; exit 3; }
      [[ \"\$got_faer\" == '$EXP_FAER_SHA' ]] || { echo \"ERROR: faer sha mismatch: \$got_faer\" >&2; exit 3; }
      [[ \"\$got_toolkit\" == '$EXP_TOOLKIT_SHA' ]] || { echo \"ERROR: toolkit sha mismatch: \$got_toolkit\" >&2; exit 3; }

      # Verify staged harness files match the verified clean harness copy at $EXP_HARNESS_SHA
      got_lock=\$(sha256sum '$WORK/src/harness/Cargo.lock' | awk '{print \$1}')
      got_bscript=\$(sha256sum '$WORK/src/harness/scripts/build_for_faer_rev.sh' | awk '{print \$1}')
      [[ \"\$got_lock\" == '$EXP_HARNESS_LOCK_SHA' ]] || { echo \"ERROR: harness Cargo.lock mismatch: \$got_lock\" >&2; exit 3; }
      [[ \"\$got_bscript\" == '$EXP_BUILD_SCRIPT_SHA' ]] || { echo \"ERROR: harness build_for_faer_rev.sh mismatch: \$got_bscript\" >&2; exit 3; }

      echo \"STAGED_OK branch=\$got_branch faer=\$got_faer toolkit=\$got_toolkit base_bin=\$got_base_bin main_bin=\$got_main_bin\"
      ls -la '$WORK' '$WORK/bin' '$WORK/src'
    "
echo "STAGE_OK"

#!/usr/bin/env bash
set -euo pipefail
WORK="${P467_WORK_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)}"
cd "$WORK"

# Pre-submit source check (recorder's own v2 clean-source check on toolkit and harness copies)
PYTHONPATH="$WORK/src/toolkit" python3 -B -c "import pathlib, sys; from campaign_toolkit import descriptor, record_run; d = descriptor.set_root(sys.argv[1]); tk = record_run.toolkit_identity(pathlib.Path(record_run.__file__).resolve().parent.parent); hs = {'commit': record_run.git(d.root, 'rev-parse', 'HEAD'), **record_run.harness_source_state(d)}; sys.exit('ERROR: v2 requires clean, committed toolkit and harness source') if (tk['dirty'] or hs['dirty']) else print(f\"SOURCE_CHECK_OK toolkit={tk['commit']} dirty={tk['dirty']} harness={hs['commit']} dirty={hs['dirty']}\")" "$WORK/src/harness"

JOB_ID="$(sbatch --parsable job.sbatch)"
NOW="$(date -Is)"

cat > submitted_jobs.tsv <<EOF
job_id	name	limit_min	nice	dependency	submitted_at
${JOB_ID}	A-p467-1-colmat532	45	14500	-	${NOW}
EOF

cat submitted_jobs.tsv

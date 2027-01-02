#!/usr/bin/env bash
# Submit the p454.6 four-cell repeat job on evo2 (class A, 20 min, nice 12000).
set -euo pipefail
W=$(cd "$(dirname "$0")" && pwd)
if [[ -f "$W/pins.env" ]]; then
    set -a
    # shellcheck disable=SC1091
    . "$W/pins.env"
    set +a
fi
: "${P454_SLOT_DIR:?P454_SLOT_DIR missing}"
: "${P454_BEFORE_REPO:?P454_BEFORE_REPO missing}"
: "${P454_AFTER_REPO:?P454_AFTER_REPO missing}"
: "${P454_HARNESS_DIR:?P454_HARNESS_DIR missing}"

mkdir -p "$W/repeat/logs"
name=A-p454.6-repeat-4cells
cmd=(
    sbatch --parsable -p perf -N 1 -n 1 -c 16 --exclusive
    --time=00:20:00 --nice=12000
    --chdir="$W" --job-name="$name"
    --output="$W/repeat/logs/%j.out" --error="$W/repeat/logs/%j.err"
    --export="ALL,P454_WORK_DIR=$W,P454_SLOT_DIR=$P454_SLOT_DIR,P454_BEFORE_REPO=$P454_BEFORE_REPO,P454_AFTER_REPO=$P454_AFTER_REPO,P454_HARNESS_DIR=$P454_HARNESS_DIR,P454_REHEARSE=0"
    "$W/run.sbatch" repeat
)
res=$("${cmd[@]}")
printf '$ %s\nrc=0\n%s\n' "${cmd[*]}" "$res" > "$W/repeat/logs/submit-${name}.log"
printf 'job_id\tjob_name\targs\ttime_limit\tnice\tsubmitted_at\n' > "$W/repeat/jobs.tsv"
printf '%s\t%s\trepeat\t00:20:00\t12000\t%s\n' "$res" "$name" "$(date -Iseconds)" >> "$W/repeat/jobs.tsv"
echo "$res"

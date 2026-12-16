#!/bin/bash
# ohtaka campaign: submit one queue, or show what submitting it would do.
#
#   scripts/ohtaka/campaign/submit.sh --dry-run                     # every queue, nothing submitted
#   scripts/ohtaka/campaign/submit.sh --queue smoke-1 --queue smoke-2
#   scripts/ohtaka/campaign/submit.sh --queue cpu-1 --queue cpu-2 --queue fat-1 \
#       --smoke-job 3257237 --smoke-job 3257238
#
# `--queue` names one of the five jobs in this directory (cpu-1, cpu-2, fat-1, smoke-1, smoke-2);
# its partition, CPU count, walltime and script are the table below, not a second copy in the job.
#
# Two things this script does NOT do, on purpose:
#
#   * It never submits a job whose dry run has not passed. The dry run is `sbatch --dry-run`'s
#     equivalent here: the job script is executed with `--dry-run`, which prints the exact
#     `record_run.py` command line of every arm and touches nothing (no build, no mkdir, no
#     recorder). The one that fails is reported and not submitted.
#   * It never polls. A smoke job is judged ONCE, with `sacct -j <id> --format=JobID,State,ExitCode`
#     (Slurm accounting), because `scontrol show job <id>` is already empty once slurmctld has purged
#     a completed job -- which is what the 2026-12-15 submission ran into. A smoke still queued or
#     running is not waited for: the batch jobs then get `--dependency=afterok:<their ids>` at submit
#     time, which is where a dependency belongs.
#
# The TimeLimit trap of 2026-12-15 is the same rule in one line: `scontrol update JobId=<id>
# TimeLimit=... Dependency=afterok:A:B` is refused ("Job dependency problem") because Dependency is
# not an updatable field. So every TimeLimit update here is ONE scontrol command that names the job
# and the time and nothing else, run right after sbatch; the dependency is never sent with it.
set -u
OHK_HERE=$(cd "$(dirname "$0")" && pwd)
OHK_CAMPAIGN=${OHK_CAMPAIGN:-ohtaka-campaign}
OHK_ROOT=${OHK_ROOT:-$HOME/work/$OHK_CAMPAIGN}
# The tree being submitted: the campaign repo this script belongs to. Its HEAD commit is what each
# queue's checkout is set to, so a job runs committed code, not a working tree.
OHK_SRC=${OHK_SRC:-$(cd "$OHK_HERE/../../.." && pwd)}
OHK_PYTHON=${OHK_PYTHON:-$HOME/venv-ohtaka/bin/python3}
# What --export passes to the job: the campaign's own variables, plus PATH. Everything else in the
# submitting shell (PINNED_PLACEMENT, RUSTFLAGS, CARGO_*, FBENCH_*) stays out of the measured job.
OHK_EXPORT="OHK_CAMPAIGN,OHK_ROOT,OHK_PYTHON,OHK_SRC,OHK_BUILD_JOBS,PATH"

# Smoke first: a batch queue is only submitted behind a judged smoke.
QUEUES="smoke-1 smoke-2 cpu-1 cpu-2 fat-1"
BATCH_QUEUES="cpu-1 cpu-2 fat-1"

DRY=0
WANTED=()
SMOKE_IDS=()
# A batch job is submitted with this walltime and raised to the queue walltime right after
# (`scontrol update`, its own command). Kept at 4 h so that the window between the two -- an
# interrupted submit.sh -- still covers the cold in-job build instead of killing the job at 10 min.
INITIAL_TIME=04:00:00

usage() { sed -n '2,/^set -u/p' "$0" | sed 's/^# \{0,1\}//'; }
die() { echo "ERROR: $*" >&2; exit 2; }

queue_partition() { case $1 in cpu-1|cpu-2) echo F1cpu ;; fat-1) echo F2fat ;;
                                 smoke-1) echo i8cpu ;; smoke-2) echo i1fat ;; esac; }
queue_profile()   { case $1 in cpu-1|cpu-2|smoke-1) echo ohtaka-cpu ;; *) echo ohtaka-fat ;; esac; }
queue_walltime()  { case $1 in smoke-*) echo 00:30:00 ;; *) echo 24:00:00 ;; esac; }

while [ $# -gt 0 ]; do
    case $1 in
    --dry-run) DRY=1 ;;
    --queue)   shift; [ $# -gt 0 ] || die "--queue needs a name"; WANTED+=("$1") ;;
    --queue=*) WANTED+=("${1#*=}") ;;
    --smoke-job) shift; [ $# -gt 0 ] || die "--smoke-job needs a job id"; SMOKE_IDS+=("$1") ;;
    --smoke-job=*) SMOKE_IDS+=("${1#*=}") ;;
    --initial-time) shift; [ $# -gt 0 ] || die "--initial-time needs HH:MM:SS"; INITIAL_TIME=$1 ;;
    --initial-time=*) INITIAL_TIME=${1#*=} ;;
    --campaign) shift; [ $# -gt 0 ] || die "--campaign needs a name"; OHK_CAMPAIGN=$1; OHK_ROOT=${OHK_ROOT:-$HOME/work/$OHK_CAMPAIGN} ;;
    --root) shift; [ $# -gt 0 ] || die "--root needs a path"; OHK_ROOT=$1 ;;
    -h|--help) usage; exit 0 ;;
    *) die "unknown argument '$1' (see --help)" ;;
    esac
    shift
done

# `--queue all` and no `--queue` both mean the five, smoke first.
if [ ${#WANTED[@]} -eq 0 ]; then set -- $QUEUES; WANTED=("$@"); fi
for q in "${WANTED[@]}"; do
    case $q in all) ;;
             *-*) printf '%s\n' $QUEUES | grep -qx -- "$q" || die "unknown queue '$q' (one of: $QUEUES)" ;;
             *) die "unknown queue '$q' (one of: $QUEUES)" ;;
    esac
done
if printf '%s\n' "${WANTED[@]}" | grep -qx all; then set -- $QUEUES; WANTED=("$@"); fi

is_batch() { printf '%s\n' $BATCH_QUEUES | grep -qx -- "$1"; }

# checkout_of <queue> -- the one checkout that queue measures in. One per queue, because
# record_run.py holds a non-blocking exclusive lock at <checkout>/target/campaign.lock and cpu-1 and
# cpu-2 run at the same time.
checkout_of() { echo "$OHK_ROOT/checkout-$1"; }

# prepare <queue> -- materialise that queue's checkout at this repository's HEAD and refresh the two
# library checkouts from the pins. Clone/fetch only: no build and no measurement on the login node.
prepare() {
    local q=$1 co head
    co=$(checkout_of "$q")
    head=$(git -C "$OHK_SRC" rev-parse HEAD) || die "cannot read HEAD of $OHK_SRC"
    if [ -d "$co/.git" ]; then
        git -C "$co" fetch -q --no-tags "$OHK_SRC" "+refs/heads/*:refs/remotes/ohk/*" \
            || die "cannot fetch $OHK_SRC into $co"
        git -C "$co" cat-file -e "$head^{commit}" 2>/dev/null \
            || die "$co has no commit $head (unpushed branch? push it, then submit)"
        git -C "$co" checkout -q --detach "$head" || die "cannot check out $head in $co"
    else
        mkdir -p "$OHK_ROOT" || die "cannot create $OHK_ROOT"
        git clone -q --no-hardlinks "$OHK_SRC" "$co" || die "cannot clone $OHK_SRC into $co"
        git -C "$co" checkout -q --detach "$head" || die "cannot check out $head in $co"
    fi
    # extern/colmat + extern/upstream-faer at the pins, from the network the login node has and the
    # compute node does not.
    ( cd "$co" && ./scripts/setup_extern_deps.sh ) || die "setup_extern_deps.sh failed in $co"
    echo "checkout $q: $co at $head"
}

# judge_smoke -- ONE sacct call over every --smoke-job id; prints "ok <id>" / "wait <id>" /
# "failed <id> <state> <exit>" per id. `scontrol show job` cannot answer this: a completed job is gone.
judge_smoke() {
    local ids csv out id line state exitcode verdict=0
    csv=$(IFS=,; echo "${SMOKE_IDS[*]}")
    out=$(sacct -j "$csv" --format=JobID,State,ExitCode -P -X -n 2>&1) || {
        echo "ERROR: sacct -j $csv failed: $out" >&2; return 2; }
    for id in "${SMOKE_IDS[@]}"; do
        line=$(printf '%s\n' "$out" | awk -F'|' -v id="$id" '$1 == id { print; exit }')
        if [ -z "$line" ]; then
            # Accounting has not written the row yet (the job was submitted a moment ago) -- that is
            # "not finished", never "passed".
            echo "wait $id"; continue
        fi
        state=$(printf '%s' "$line" | cut -d'|' -f2)
        exitcode=$(printf '%s' "$line" | cut -d'|' -f3)
        case $state in
        COMPLETED) if [ "$exitcode" = 0:0 ]; then echo "ok $id"
                   else echo "failed $id $state $exitcode"; verdict=1; fi ;;
        PENDING|RUNNING|CONFIGURING|COMPLETING|SUSPENDED|REQUEUED|RESIZING) echo "wait $id" ;;
        *) echo "failed $id $state $exitcode"; verdict=1 ;;
        esac
    done
    return $verdict
}

# submit <queue> [dependency] -- one sbatch, then the TimeLimit as its own scontrol command.
submit() {
    local q=$1 dep=${2:-} co id part wall
    co=$(checkout_of "$q")
    part=$(queue_partition "$q")
    wall=$(queue_walltime "$q")
    # A smoke job's queue MaxTime is 30 minutes: it is submitted with its own walltime and nothing is
    # raised afterwards. A batch job is submitted with a short initial time and given the campaign
    # walltime in a single scontrol command right after (never combined with Dependency=).
    if is_batch "$q"; then
        set -- -p "$part" -t "$INITIAL_TIME"
    else
        set -- -p "$part" -t "$wall"
    fi
    [ -n "$dep" ] && set -- "$@" --dependency="$dep"
    id=$( cd "$co" && sbatch --parsable "$@" \
            --chdir="$co" -J "ohk-$q" -o "$OHK_ROOT/logs/%x.%j.out" -e "$OHK_ROOT/logs/%x.%j.err" \
            --export="$OHK_EXPORT" "scripts/ohtaka/campaign/$q.sbatch" ) || die "sbatch $q failed"
    id=${id%%;*}
    echo "submitted $q: job $id (partition $part, $([ -n "$dep" ] && echo "dependency $dep" || echo 'no dependency'))"
    if is_batch "$q"; then
        if scontrol update JobId="$id" TimeLimit="$wall"; then
            echo "timelimit $q: job $id raised to $wall (one scontrol update, no Dependency=)"
        else
            # Left alone it would die at the initial time and read like a slow suite: cancel it.
            scancel "$id" 2>/dev/null
            die "scontrol update TimeLimit=$wall for job $id failed; the job was cancelled rather than left to die at $INITIAL_TIME"
        fi
    fi
    echo "  judge it once, when it ends: sacct -j $id --format=JobID,State,Elapsed,ExitCode"
}

# --- dry run ---------------------------------------------------------------------------------------
if [ "$DRY" = 1 ]; then
    echo "campaign: $OHK_CAMPAIGN root=$OHK_ROOT src=$OHK_SRC head=$(git -C "$OHK_SRC" rev-parse --short HEAD)"
    echo "dry run: nothing is prepared, submitted or read from Slurm"
    failed=0
    for q in "${WANTED[@]}"; do
        part=$(queue_partition "$q"); wall=$(queue_walltime "$q")
        co=$(checkout_of "$q")
        if is_batch "$q"; then tline="-t $INITIAL_TIME"; else tline="-t $wall"; fi
        echo
        echo "== queue $q: profile $(queue_profile "$q") partition $part walltime $wall"
        echo "  prepare: $OHK_SRC -> $co at HEAD, then ./scripts/setup_extern_deps.sh"
        echo "  sbatch: cd $co && sbatch --parsable -p $part $tline --chdir=$co -J ohk-$q" \
             "-o $OHK_ROOT/logs/%x.%j.out -e $OHK_ROOT/logs/%x.%j.err --export=$OHK_EXPORT scripts/ohtaka/campaign/$q.sbatch"
        if is_batch "$q"; then
            echo "  then, as its own command: scontrol update JobId=<id> TimeLimit=$wall"
        else
            echo "  no scontrol update: $wall is the queue's MaxTime"
        fi
        echo "  plan ($q.sbatch --dry-run):"
        if ! ( cd "$OHK_SRC" && bash "scripts/ohtaka/campaign/$q.sbatch" --dry-run ); then
            echo "  DRY RUN FAILED for $q: it would not be submitted"
            failed=1
        fi
    done
    echo
    if [ ${#SMOKE_IDS[@]} -gt 0 ]; then
        echo "smoke ids to judge (one sacct call, no polling): sacct -j $(IFS=,; echo "${SMOKE_IDS[*]}") --format=JobID,State,ExitCode -P -X -n"
    else
        echo "no --smoke-job given: a batch queue would be refused (its smoke must be judged with sacct first)"
    fi
    [ "$failed" = 0 ] || exit 2
    exit 0
fi

# --- real submission --------------------------------------------------------------------------------
# Order matters: the smoke verdict is judged FIRST, before any checkout is cloned or anything else is
# written. A batch queue without a judged smoke is refused here, not after preparing three checkouts.
#
# A batch queue is submitted only on a judged smoke (sacct); with a smoke still running it gets the
# afterok dependency at submit time, which is the only place a dependency can be given.
DEP=""
if printf '%s\n' "${WANTED[@]}" | grep -qx -e cpu-1 -e cpu-2 -e fat-1; then
    [ ${#SMOKE_IDS[@]} -gt 0 ] || die "a batch queue needs --smoke-job <id> for each smoke (judged with sacct), or submit only the smokes first"
    verdicts=$(judge_smoke) || {
        printf '%s\n' "$verdicts"
        die "a smoke job did not complete successfully: not submitting the batch queues"; }
    printf '%s\n' "$verdicts"
    wait=""
    for id in "${SMOKE_IDS[@]}"; do
        case $(printf '%s\n' "$verdicts" | awk -v id="$id" '$2 == id { print $1 }') in
        ok) ;;
        wait) wait="$wait:$id" ;;
        *) die "no verdict for smoke job $id" ;;
        esac
    done
    if [ -n "$wait" ]; then DEP="afterok${wait}"; fi
fi

# Prepare (a pure clone/fetch on the login node), so the dry run below executes the very code the job
# will run -- the queue's checkout at this repository's HEAD, not this working tree.
for q in "${WANTED[@]}"; do prepare "$q"; done

# Every queue is dry-run in its own checkout before anything is submitted: the dry run is the gate,
# not a formality. A job whose plan does not print is not submitted, and nothing else is either.
for q in "${WANTED[@]}"; do
    co=$(checkout_of "$q")
    out=$( cd "$co" && bash "scripts/ohtaka/campaign/$q.sbatch" --dry-run 2>&1 ) || {
        printf '%s\n' "$out" >&2; die "dry run of $q failed: not submitting anything"; }
    printf '%s\n' "$out"
done

for q in "${WANTED[@]}"; do
    mkdir -p "$OHK_ROOT/logs" || die "cannot create $OHK_ROOT/logs"
    if is_batch "$q"; then submit "$q" "$DEP"; else submit "$q"; fi
done
echo
echo "next: no polling from here. Read each job once when it ends:"
echo "  sacct -j <id> --format=JobID,State,Elapsed,ExitCode"
exit 0

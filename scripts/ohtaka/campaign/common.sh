#!/bin/bash
# ohtaka campaign (System B), shared by the five job scripts in this directory and by submit.sh.
#
# This directory is the ONE place an ohtaka job is defined (colmat-benchmark#97, #101, #143).
# `scripts/ohtaka-cpu/` and `scripts/ohtaka-fat/` are the old, hand-run recipes; see their headers.
#
# Everything a job writes lives under `$OHK_ROOT` (default `$HOME/work/<campaign>`): the one
# checkout per queue (`checkout-<queue>`), the run data (`checkout-<queue>/data/results`, written by
# `scripts/record_run.py` as it always does) and the logs (`logs/`). Nothing is computed on the login
# node: submit.sh only clones/fetches there, and every recorder invocation is inside an allocation.
#
# Two Slurm traps this file and submit.sh are built around, both hit on 2026-12-15 (cpu-1/cpu-2/fat-1
# all died at TimeLimit 24:00 and the smoke jobs could not be read back):
#
#   1. `scontrol update JobId=<id> TimeLimit=... Dependency=afterok:A:B` is refused with
#      "Job dependency problem": `Dependency` is a submit-time field, not an updatable one. The
#      dependency is therefore given to `sbatch --dependency=afterok:...` at submit time, and
#      `TimeLimit` is raised afterwards with a separate `scontrol update` that names nothing else.
#   2. `scontrol show job <id>` is empty once slurmctld has purged a completed job, so "did the smoke
#      pass?" cannot be asked that way, and an `afterok` on a job that has already completed is
#      refused (the job record is gone). submit.sh judges a finished smoke with
#      `sacct -j <id> --format=JobID,State,ExitCode` and submits the batch jobs without a dependency
#      when it already ended.
set -u

OHK_HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
OHK_CAMPAIGN=${OHK_CAMPAIGN:-ohtaka-campaign}
OHK_ROOT=${OHK_ROOT:-$HOME/work/$OHK_CAMPAIGN}
# The interpreter that has PyYAML and the pinned campaign-toolkit. It is also what record_run.py
# passes to the in-job build as $FBENCH_PYTHON (scripts/build_target.py needs PyYAML, #153).
OHK_PYTHON=${OHK_PYTHON:-$HOME/venv-ohtaka/bin/python3}
# The campaign repo this job runs: the campaign checkout when Slurm starts the copy in its spool
# directory ($SLURM_SUBMIT_DIR is where submit.sh cd'd), otherwise the tree this file sits in.
OHK_REPO=${OHK_REPO:-${SLURM_SUBMIT_DIR:-$(cd "$OHK_HERE/../../.." && pwd)}}
OHK_DRY=${OHK_DRY:-0}

# The frozen v2 timing budget (docs/protocol-v2-baseline.md, benchmarks/campaign.yaml timing.baseline).
# Passed EXPLICITLY, not left to the recorder: the toolkit's own default for `--prime-ms` is 500 and
# for `--aa` is 1, and pages recorded at 500 ms of priming are not comparable with the published ones.
OHK_REPS=5
OHK_AA=2
OHK_PRIME_MS=250

# The observing side of an ohtaka-fat row below 112T: NUMA node 3 (CPUs 3,7,...,111), which no row
# below 112T measures (benchmarks/profiles.yaml). ohtaka-fat declares placement: declared, so the
# recorder itself is pinned off the measured CPUs; ohtaka-cpu declares placement: allocated and its
# recorder must NOT be wrapped in taskset (colmat-benchmark#192), so its jobs leave this empty.
OHK_FAT_OBS="3,7,11,15,19,23,27,31,35,39,43,47,51,55,59,63,67,71,75,79,83,87,91,95,99,103,107,111"

# The recorder command prefix a job sets: ("$OHK_PYTHON") for ohtaka-cpu, (taskset -c <obs> python)
# for ohtaka-fat. Defaulted here so a job that forgets it fails loudly rather than measuring unpinned.
OHK_RECORDER=()

# ohk_init <queue> <profile> -- names the checkout, the log directory and the label prefix.
ohk_init() {
    OHK_QUEUE=$1
    OHK_PROFILE=$2
    OHK_CHECKOUT=$OHK_ROOT/checkout-$OHK_QUEUE
    OHK_LOGS=$OHK_ROOT/logs
    OHK_LABEL_PREFIX=$OHK_CAMPAIGN-$OHK_QUEUE
}

# ohk_plan <what> ... -- one line of a dry run.
ohk_plan() { printf '  %s\n' "$*"; }

# ohk_args "$@" -- the one flag a job script takes: --dry-run (submit.sh always runs it first).
OHK_WORST=0
ohk_args() {
    case "${1:-}" in
    '') ;;
    --dry-run) OHK_DRY=1 ;;
    *) echo "usage: $0 [--dry-run]" >&2; exit 2 ;;
    esac
}

# ohk_note_rc <rc> -- keep the worst arm status for the job's own summary line.
ohk_note_rc() { [ "$1" -gt "$OHK_WORST" ] && OHK_WORST=$1; return 0; }

# ohk_prepare -- print the job's own facts and prove it is on the node the profile describes.
# Fails closed (exit 2) instead of recording another machine's numbers.
ohk_prepare() {
    mkdir -p "$OHK_LOGS" || exit 2
    cd "$OHK_CHECKOUT" || { echo "ERROR: no checkout at $OHK_CHECKOUT (run submit.sh, which prepares it)" >&2; exit 2; }
    [ -x "$OHK_PYTHON" ] || [ -n "$(command -v "$OHK_PYTHON")" ] || {
        echo "ERROR: $OHK_PYTHON is not an interpreter (PyYAML + campaign-toolkit); set OHK_PYTHON" >&2; exit 2; }
    [ "${#OHK_RECORDER[@]}" -gt 0 ] || { echo "ERROR: OHK_RECORDER is empty in $0" >&2; exit 2; }
    export PATH=$HOME/venv-ohtaka/bin:$HOME/.local/bin:$HOME/.cargo/bin:/usr/bin:/bin:$PATH
    # `module` is a shell function in the site's profile; a batch script does not necessarily have it
    # (both legacy ohtaka env files source this same init line).
    type module >/dev/null 2>&1 || source /usr/share/Modules/init/bash 2>/dev/null || true
    # The compute nodes have no DNS: crates must already be in ~/.cargo/registry (fetched on the
    # login node), which is what the old ohtaka-cpu recipe says too.
    export CARGO_NET_OFFLINE=true
    # A recorder pinned to the observing side (ohtaka-fat) builds on those CPUs only; the default
    # `nproc` would oversubscribe them 4x on a fat node.
    export CARGO_BUILD_JOBS=${OHK_BUILD_JOBS:-$(nproc)}
    export PINNED_EVIDENCE_DIR=$OHK_ROOT/evidence/$SLURM_JOB_ID
    mkdir -p "$PINNED_EVIDENCE_DIR"
    echo "job=$SLURM_JOB_ID host=$(hostname) queue=$OHK_QUEUE profile=$OHK_PROFILE"
    echo "root=$OHK_ROOT checkout=$OHK_CHECKOUT head=$(git rev-parse HEAD) dirty=$(git status --porcelain | wc -l)"
    echo "colmat=$(git -C extern/colmat rev-parse HEAD) upstream=$(git -C extern/upstream-faer rev-parse HEAD)"
    echo "build: CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS nproc=$(nproc) python=$OHK_PYTHON start=$(date -Is)"
}

# ohk_power -- record the power state the way each profile can report it (see benchmarks/profiles.yaml).
ohk_power() {
    case $OHK_PROFILE in
    ohtaka-cpu)
        # The F1cpu node exposes no cpufreq sysfs (no boost, no scaling_governor), so boost and
        # governor are NOT verifiable from inside the job and are deliberately not declared; the
        # recorder records the power state as unrecorded and every page says so.
        echo "power: no cpufreq sysfs on this profile; boost/governor recorded as unrecorded"
        ;;
    ohtaka-fat)
        # The fat node exposes intel_pstate/no_turbo (=0, turbo on) and an unprivileged job cannot
        # switch it off, so the recorder would refuse. FBENCH_ALLOW_BOOST=1 records the deviation
        # instead (raw switch kept in host.power) -- the precedent the 2026-11-22 fat pages were
        # produced under, which keeps new pages comparable with them. Such a page is NOT comparable
        # with a boost-off run; the suites say so in known_blind_spots.
        export FBENCH_ALLOW_BOOST=1
        echo "power: no_turbo=$(cat /sys/devices/system/cpu/intel_pstate/no_turbo 2>/dev/null || echo n/a)" \
             "governor=$(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || echo n/a)" \
             "FBENCH_ALLOW_BOOST=$FBENCH_ALLOW_BOOST"
        ;;
    *) echo "ERROR: no power check for profile $OHK_PROFILE" >&2; exit 2 ;;
    esac
}

# ohk_vendor <vendor> [plan] -- the one vendor environment for an arm, or its description for a dry run.
ohk_vendor() {
    local vendor=$1 plan=${2:-}
    case $vendor in
    openblas)
        # The EL8 package `openblas-threads` (0.3.15, DYNAMIC_ARCH) at /usr/lib64. It is
        # libopenblasp.so.0 that is wanted, not libopenblas.so.0: the latter is the SINGLE_THREADED
        # build, which would run every multi-thread row on one thread (build_for_faer_rev.sh refuses it).
        if [ -n "$plan" ]; then ohk_plan "env: FBENCH_OPENBLAS_SYSTEM=/usr/lib64/libopenblasp.so.0 (no module)"; return 0; fi
        module purge >/dev/null 2>&1
        export FBENCH_OPENBLAS_SYSTEM=/usr/lib64/libopenblasp.so.0
        ;;
    mkl)
        if [ -n "$plan" ]; then ohk_plan "env: module load oneapi_mkl/2025.2.0"; return 0; fi
        type module >/dev/null 2>&1 || source /usr/share/Modules/init/bash 2>/dev/null || true
        type module >/dev/null 2>&1 || { echo "ERROR: no module system (/usr/share/Modules/init/bash)" >&2; return 2; }
        module purge >/dev/null 2>&1
        module load oneapi_mkl/2025.2.0 || { echo "ERROR: no oneapi_mkl/2025.2.0 module" >&2; return 1; }
        ;;
    aocl)
        if [ -n "$plan" ]; then ohk_plan "env: AOCL_ROOT=\$(scripts/resolve_aocl_root.sh)"; return 0; fi
        type module >/dev/null 2>&1 || source /usr/share/Modules/init/bash 2>/dev/null || true
        module purge >/dev/null 2>&1
        AOCL_ROOT=$(scripts/resolve_aocl_root.sh) || return 1
        export AOCL_ROOT
        ;;
    *) echo "ERROR: unknown vendor arm '$vendor'" >&2; return 2 ;;
    esac
    return 0
}

# ohk_combo <suite> <threads> <vendor> [extra recorder args...] -- one arm of one suite.
# Builds the argv, runs it (or prints it) and returns the recorder's status. A failing arm is logged
# and the job goes on: the allocation is 24 h and one broken arm must not lose the others.
ohk_combo() {
    local suite=$1 threads=$2 vendor=$3
    shift 3
    local -a argv=("${OHK_RECORDER[@]}" scripts/record_run.py "$OHK_PROFILE" "$suite"
        --vendor "$vendor" --threads "$threads" --label "$OHK_LABEL_PREFIX-$vendor"
        --checkout "$OHK_CHECKOUT/extern/colmat" --upstream "$OHK_CHECKOUT/extern/upstream-faer"
        --reps "$OHK_REPS" --aa "$OHK_AA" --prime-ms "$OHK_PRIME_MS")
    if [ "$OHK_DRY" = 1 ]; then
        ohk_vendor "$vendor" plan || return 2
        # Plain words, not `printf %q`: every value is a controlled token (suite id, vendor, thread
        # list, path) with no space in it, and the plan is meant to be read, not pasted.
        local line
        line=${argv[*]}
        [ $# -gt 0 ] && line="$line $*"
        ohk_plan "cd $OHK_CHECKOUT && $line"
        return 0
    fi
    ohk_vendor "$vendor" || return $?
    cd "$OHK_CHECKOUT" || return 2
    local log=$OHK_LOGS/$suite-$vendor.$SLURM_JOB_ID.log t0 rc
    t0=$(date +%s)
    echo "arm: suite=$suite vendor=$vendor threads=$threads start=$(date -Is) log=${log##*/}"
    "${argv[@]}" "$@" >"$log" 2>&1
    rc=$?
    echo "arm: suite=$suite vendor=$vendor rc=$rc wall=$(( $(date +%s) - t0 ))s"
    [ "$rc" = 0 ] || echo "arm: last lines of ${log##*/}: $(tail -3 "$log" | tr '\n' ' ')" >&2
    return "$rc"
}

# ohk_finish <status> -- the job's own summary line; the worst arm status wins.
ohk_finish() {
    echo "SUMMARY job=$SLURM_JOB_ID queue=$OHK_QUEUE status=$1 end=$(date -Is)"
    exit "$1"
}

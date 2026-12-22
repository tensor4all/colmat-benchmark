#!/usr/bin/env bash
# Shared fail-closed verification and runner for evo2 Slurm jobs (bench / perf).
# Sourced by scripts/evo2/run.sbatch and scripts/evo2/perf.sbatch.
#
# Design contract:
#   - One cell (small|large, mkl|openblas|aocl) per job; multi-cell requests fail closed (exit 2).
#   - Requires SLURM_JOB_ID; refuses runs outside Slurm (exit 2).
#   - Enforces the 30-minute walltime ceiling for partition `perf` (exit 2).
#   - Verifies host CPU (Ryzen AI MAX+ 395, matched case-insensitively because the live host prints
#     the model name in capitals), boost=0 (same rule as pinned campaign_toolkit
#     hostinfo.boost_decision: per-CPU decides when present on every online CPU, else whole-host;
#     under global boost=1, scripts/record_run.py adds an additional per-CPU CPPC feedback check
#     on top, so passing this wrapper check is a strict subset of record_run.py's gate),
#     scaling_max_freq=3000000 and scaling_governor=performance on every online CPU before build,
#     before record_run.py, and after measurement (exit 2 on any mismatch).
#   - Takes the placement from the profile the job records under (`benchmarks/profiles.yaml`, resolved
#     through the toolkit descriptor exactly as scripts/record_run.py resolves it) and exports that
#     value as PINNED_PLACEMENT: the wrapper holds no copy of its own. An ambient PINNED_PLACEMENT
#     that contradicts the profile is refused (exit 2) before the build.
#   - Exports SLURM_TIMELIMIT from the scheduler's own job record (scontrol) when Slurm did not put it
#     in the batch environment, so the perf 30-minute ceiling is judged on the allocation's stated
#     limit and not only on the squeue fallback.
#   - Runs an idle gate equivalent to pinned.sh against allocated CPUs (Cpus_allowed_list):
#     exits 75 when busy, refuses BENCHMARK_ALLOW_BUSY_HOST=1 (exit 2).
#   - Builds inside the allocation with CARGO_BUILD_JOBS derived from nproc, isolates one checkout
#     per cell (campaign.lock), and creates a per-job PINNED_EVIDENCE_DIR.
#
# Offline test hooks (all default to the real host / repo paths):
#   EVO2_HOST_ROOT        filesystem root for /proc and /sys (default: "/")
#   EVO2_CHECKOUT         explicit per-cell checkout path
#   EVO2_WORK_ROOT        parent directory of per-cell checkouts (<root>/<cell>-<vendor>)
#   EVO2_EVIDENCE_ROOT    parent directory of per-job PINNED_EVIDENCE_DIR
#   EVO2_IDLE_CPUS_SCRIPT path to idle_cpus.py (default: <checkout>/benchmarks/scripts/idle_cpus.py)
#   EVO2_PYTHON           Python interpreter (default: python3)
#   EVO2_PROFILE          hardware profile override (default: inferred from online CPUs / SMT)
#   EVO2_TIME_LIMIT       walltime override checked against perf's 30-minute ceiling
#   EVO2_DISABLE_SQUEUE   set to 1 in offline tests to avoid invoking squeue
#   EVO2_OUTPUT_ROOT      optional output root (e.g. /bench-ram); stages outside results tree and promotes on success to <root>/<job id>/data/results/...
#   EVO2_RECORDER_TASKSET optional CPU list to pin the recorder (smoke observer pin)

EVO2_PERF_MAX_WALLTIME_SEC=1800
# Matched with `grep -Eqi`: the live evo2 prints `AMD RYZEN AI MAX+ 395 w/ Radeon 8060S` (step
# p62.1, 2026-12-16), while other boots print the mixed-case form, so the case must not decide.
EVO2_EXPECTED_CPU_REGEX='^model name[[:space:]]*:.*Ryzen AI MAX\+ 395'
# 3000000 kHz cap observed on evo2-zen5-16c-smt-off (benchmarks/profiles.yaml:64-78);
# re-verify on live evo2 once Slurm is configured (docs/evo2-slurm.md).
EVO2_EXPECTED_MAX_FREQ="3000000"
EVO2_EXPECTED_GOVERNOR="performance"

evo2_die() {
    echo "ERROR: $*" >&2
    exit 2
}

evo2_trim() {
    local s=$1
    s=${s#"${s%%[![:space:]]*}"}
    s=${s%"${s##*[![:space:]]}"}
    printf '%s' "$s"
}

# Parse Slurm walltime string into positive integer seconds; return 1 on invalid / UNLIMITED.
# Supports: M, M:S, H:M:S, D-H, D-H:M, D-H:M:S.
evo2_parse_slurm_time_sec() {
    local raw upper d h m s total
    raw=$(evo2_trim "${1:-}")
    [[ -n "$raw" ]] || return 1
    upper=$(printf '%s' "$raw" | LC_ALL=C tr 'a-z' 'A-Z')
    case "$upper" in
        UNLIMITED|INFINITE|NOT_SET|PARTITION_LIMIT) return 1 ;;
    esac

    if [[ "$raw" =~ ^([0-9]+)$ ]]; then
        m=${BASH_REMATCH[1]}
        total=$(( 10#$m * 60 ))
    elif [[ "$raw" =~ ^([0-9]+):([0-9]{1,2})$ ]]; then
        m=${BASH_REMATCH[1]}
        s=${BASH_REMATCH[2]}
        (( 10#$s < 60 )) || return 1
        total=$(( 10#$m * 60 + 10#$s ))
    elif [[ "$raw" =~ ^([0-9]+):([0-9]{1,2}):([0-9]{1,2})$ ]]; then
        h=${BASH_REMATCH[1]}
        m=${BASH_REMATCH[2]}
        s=${BASH_REMATCH[3]}
        (( 10#$m < 60 && 10#$s < 60 )) || return 1
        total=$(( 10#$h * 3600 + 10#$m * 60 + 10#$s ))
    elif [[ "$raw" =~ ^([0-9]+)-([0-9]{1,2})$ ]]; then
        d=${BASH_REMATCH[1]}
        h=${BASH_REMATCH[2]}
        (( 10#$h < 24 )) || return 1
        total=$(( 10#$d * 86400 + 10#$h * 3600 ))
    elif [[ "$raw" =~ ^([0-9]+)-([0-9]{1,2}):([0-9]{1,2})$ ]]; then
        d=${BASH_REMATCH[1]}
        h=${BASH_REMATCH[2]}
        m=${BASH_REMATCH[3]}
        (( 10#$h < 24 && 10#$m < 60 )) || return 1
        total=$(( 10#$d * 86400 + 10#$h * 3600 + 10#$m * 60 ))
    elif [[ "$raw" =~ ^([0-9]+)-([0-9]{1,2}):([0-9]{1,2}):([0-9]{1,2})$ ]]; then
        d=${BASH_REMATCH[1]}
        h=${BASH_REMATCH[2]}
        m=${BASH_REMATCH[3]}
        s=${BASH_REMATCH[4]}
        (( 10#$h < 24 && 10#$m < 60 && 10#$s < 60 )) || return 1
        total=$(( 10#$d * 86400 + 10#$h * 3600 + 10#$m * 60 + 10#$s ))
    else
        return 1
    fi

    (( total > 0 )) || return 1
    printf '%s\n' "$total"
}

# Expand a Linux CPU list ("0-3,8,10-11") into sorted unique integers printed one per line.
# Validates every token in the current shell before piping to sort, so malformed tokens (e.g.
# "0-15,foo" or "5-3") return 1 immediately with no partial output.
evo2_expand_cpu_list() {
    local spec part lo hi i
    local -a parts=()
    local -a nums=()
    spec=$(evo2_trim "${1:-}")
    [[ -n "$spec" ]] || return 1
    IFS=',' read -r -a parts <<< "$spec"
    [[ ${#parts[@]} -gt 0 ]] || return 1
    for part in "${parts[@]}"; do
        part=$(evo2_trim "$part")
        [[ -n "$part" ]] || return 1
        if [[ "$part" =~ ^([0-9]+)-([0-9]+)$ ]]; then
            lo=$(( 10#${BASH_REMATCH[1]} ))
            hi=$(( 10#${BASH_REMATCH[2]} ))
            (( lo <= hi )) || return 1
            for (( i = lo; i <= hi; i++ )); do
                nums+=("$i")
            done
        elif [[ "$part" =~ ^([0-9]+)$ ]]; then
            nums+=("$(( 10#${BASH_REMATCH[1]} ))")
        else
            return 1
        fi
    done
    [[ ${#nums[@]} -gt 0 ]] || return 1
    printf '%d\n' "${nums[@]}" | sort -n -u
}

# Every long option of the recorder's argparse parser: campaign_toolkit.record_run at the commit
# pinned in requirements.txt, plus the SHIM_FLAGS that scripts/record_run.py adds to it (they
# take part in argparse's ambiguity rule too). tests/test_evo2_sbatch.py fails if either changes.
EVO2_RECORDER_LONG_OPTS=(
    --help --checkout --upstream --reps --aa --prime-ms --regimes --families --shapes --threads
    --dtypes --engines --vendor --collector --external-provider-json --verify-arm --label
    --no-publish --pre-release --allow-local-commits --bench-ram --ram-root --job-id
    --quiet-services
    --allow-sub-frozen --target-cpu --target-features
)

# argparse accepts any unambiguous abbreviation (`--no-pub`), while the wrapper matches exact
# tokens. Rewrite EVO2_EXTRA_ARGS to full option names so the two cannot disagree, and refuse an
# ambiguous abbreviation. Tokens that match no recorder option (the shim's own flags) are kept.
evo2_expand_recorder_opts() {
    local i tok name opt
    local -a hits
    for i in "${!EVO2_EXTRA_ARGS[@]}"; do
        tok=${EVO2_EXTRA_ARGS[i]}
        [[ "$tok" != "--" ]] || break
        [[ "$tok" == --* ]] || continue
        name=${tok%%=*}
        hits=()
        for opt in "${EVO2_RECORDER_LONG_OPTS[@]}"; do
            if [[ "$opt" == "$name" ]]; then
                hits=("$opt")
                break
            fi
            if [[ "$opt" == "$name"* ]]; then
                hits+=("$opt")
            fi
        done
        if [[ ${#hits[@]} -gt 1 ]]; then
            evo2_die "ambiguous option '$name' after '--' (could be ${hits[*]}); spell it in full"
        fi
        if [[ ${#hits[@]} -eq 1 ]]; then
            EVO2_EXTRA_ARGS[i]=${hits[0]}${tok#"$name"}
        fi
    done
}

evo2_parse_args() {
    local mode=$1
    shift
    EVO2_CELL=""
    EVO2_VENDOR=""
    EVO2_SUITE=""
    EVO2_CLI_TIME=""
    EVO2_EXTRA_ARGS=()

    local -a pos=()
    local in_extra=0 prev_flag=0 tok
    while [[ $# -gt 0 ]]; do
        tok=$1
        shift
        if [[ $in_extra -eq 1 ]]; then
            EVO2_EXTRA_ARGS+=("$tok")
            continue
        fi
        case "$tok" in
            --)
                in_extra=1
                ;;
            --time)
                [[ $# -gt 0 && -n "${1:-}" ]] || evo2_die "--time requires a Slurm duration value"
                EVO2_CLI_TIME=$1
                shift
                ;;
            --time=*)
                EVO2_CLI_TIME=${tok#--time=}
                [[ -n "$EVO2_CLI_TIME" ]] || evo2_die "--time requires a non-empty Slurm duration value"
                ;;
            -*)
                evo2_die "unknown option '$tok'; usage: <run|perf>.sbatch [--time SPEC] <small|large> <mkl|openblas|aocl> [-- <record_run flags>]"
                ;;
            *)
                pos+=("$tok")
                ;;
        esac
    done

    if [[ ${#pos[@]} -lt 2 ]]; then
        evo2_die "expected exactly 2 positional arguments: <small|large> <mkl|openblas|aocl> (got ${#pos[@]})"
    fi
    if [[ ${#pos[@]} -gt 2 ]]; then
        evo2_die "one cell per job: refusing ${#pos[@]} positional arguments (${pos[*]}); submit one Slurm job per (cell, vendor)"
    fi

    EVO2_CELL=${pos[0]}
    EVO2_VENDOR=${pos[1]}

    case "$EVO2_CELL" in
        small) EVO2_SUITE="colmat-kernels" ;;
        large) EVO2_SUITE="colmat-kernels-large" ;;
        *) evo2_die "invalid cell '$EVO2_CELL': must be exactly one of 'small' or 'large' (multi-cell specifications are refused)" ;;
    esac

    case "$EVO2_VENDOR" in
        mkl|openblas|aocl) ;;
        *) evo2_die "invalid vendor '$EVO2_VENDOR': must be exactly one of 'mkl', 'openblas', or 'aocl' (multi-vendor specifications are refused)" ;;
    esac

    # Prevent smuggling a second cell, suite, vendor, or checkout override after `--`.
    if [[ ${#EVO2_EXTRA_ARGS[@]} -gt 0 ]]; then
        evo2_expand_recorder_opts
        prev_flag=0
        for tok in "${EVO2_EXTRA_ARGS[@]}"; do
            case "$tok" in
                --vendor|--vendor=*)
                    evo2_die "cannot pass --vendor after '--': vendor is fixed to '$EVO2_VENDOR' (one cell per job)"
                    ;;
                --checkout|--checkout=*|--upstream|--upstream=*)
                    evo2_die "cannot pass $tok after '--': checkout paths are managed per cell by the wrapper (campaign.lock isolation)"
                    ;;
                colmat-kernels|colmat-kernels-large|faer-kernels*)
                    evo2_die "cannot pass suite token '$tok' after '--': suite is fixed to '$EVO2_SUITE' (one cell per job)"
                    ;;
                --no-publish|--allow-sub-frozen|--allow-dirty|--dry-run|--skip-verify)
                    prev_flag=0
                    ;;
                -*)
                    if [[ "$tok" == *=* ]]; then
                        prev_flag=0
                    else
                        prev_flag=1
                    fi
                    ;;
                *)
                    if [[ $prev_flag -eq 0 ]]; then
                        evo2_die "unexpected positional argument '$tok' after '--' (one cell per job)"
                    fi
                    prev_flag=0
                    ;;
            esac
        done
    fi

    if [[ "$mode" == "bench" && -n "$EVO2_CLI_TIME" ]]; then
        evo2_parse_slurm_time_sec "$EVO2_CLI_TIME" >/dev/null || evo2_die "invalid --time value '$EVO2_CLI_TIME'"
    fi
}

evo2_check_perf_walltime() {
    local cli_time=$1
    local checked=0 sec start end duration sq_limit

    if [[ -n "$cli_time" ]]; then
        sec=$(evo2_parse_slurm_time_sec "$cli_time") || evo2_die "perf partition rejects invalid/unlimited --time '$cli_time' (max 30m / 1800s)"
        (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but --time='$cli_time' is ${sec}s"
        checked=1
    fi

    if [[ -n "${EVO2_TIME_LIMIT:-}" ]]; then
        sec=$(evo2_parse_slurm_time_sec "$EVO2_TIME_LIMIT") || evo2_die "perf partition rejects invalid/unlimited EVO2_TIME_LIMIT='$EVO2_TIME_LIMIT' (max 30m / 1800s)"
        (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but EVO2_TIME_LIMIT='$EVO2_TIME_LIMIT' is ${sec}s"
        checked=1
    fi

    if [[ -n "${SLURM_TIMELIMIT:-}" ]]; then
        sec=$(evo2_parse_slurm_time_sec "$SLURM_TIMELIMIT") || evo2_die "perf partition rejects invalid/unlimited SLURM_TIMELIMIT='$SLURM_TIMELIMIT' (max 30m / 1800s)"
        (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but SLURM_TIMELIMIT='$SLURM_TIMELIMIT' is ${sec}s"
        checked=1
    fi

    if [[ $checked -eq 0 && -n "${SLURM_JOB_START_TIME:-}" && -n "${SLURM_JOB_END_TIME:-}" ]]; then
        start=${SLURM_JOB_START_TIME}
        end=${SLURM_JOB_END_TIME}
        [[ "$start" =~ ^[0-9]+$ && "$end" =~ ^[0-9]+$ ]] || evo2_die "perf partition requires integer SLURM_JOB_START_TIME/SLURM_JOB_END_TIME (got '$start' / '$end')"
        duration=$(( 10#$end - 10#$start ))
        (( duration > 0 )) || evo2_die "perf partition got non-positive Slurm job duration (${duration}s)"
        (( duration <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but job allocation is ${duration}s"
        checked=1
    fi

    if [[ $checked -eq 0 && "${EVO2_DISABLE_SQUEUE:-0}" != "1" ]] && command -v squeue >/dev/null 2>&1; then
        sq_limit=$(squeue -h -j "$SLURM_JOB_ID" -o %l 2>/dev/null | head -n 1 || true)
        sq_limit=$(evo2_trim "$sq_limit")
        if [[ -n "$sq_limit" ]]; then
            sec=$(evo2_parse_slurm_time_sec "$sq_limit") || evo2_die "perf partition rejects invalid/unlimited Slurm time limit '$sq_limit' (max 30m / 1800s)"
            (( sec <= EVO2_PERF_MAX_WALLTIME_SEC )) || evo2_die "perf partition walltime limit is 30m (1800s), but Slurm time limit '$sq_limit' is ${sec}s"
            checked=1
        fi
    fi

    if [[ $checked -eq 0 ]]; then
        evo2_die "perf partition cannot verify walltime <= 30m (1800s): none of --time, EVO2_TIME_LIMIT, SLURM_TIMELIMIT, SLURM_JOB_START_TIME/SLURM_JOB_END_TIME, or squeue provided a limit"
    fi
}

evo2_check_slurm_and_partition() {
    local mode=$1
    local cli_time=$2
    local part=${SLURM_JOB_PARTITION:-}

    [[ -n "${SLURM_JOB_ID:-}" ]] || evo2_die "SLURM_JOB_ID is unset: evo2 jobs must run inside a Slurm allocation (never outside Slurm)"
    [[ "$SLURM_JOB_ID" =~ ^[0-9A-Za-z_.-]+$ ]] || evo2_die "SLURM_JOB_ID='$SLURM_JOB_ID' contains invalid characters"
    # The job id is validated above before it is handed to scontrol, and the read happens here (not in
    # the .sbatch templates) so the job's own log line 1 stays `evo2 job init: ...`.
    evo2_export_timelimit

    EVO2_EFFECTIVE_MODE=$mode
    if [[ "$mode" == "perf" ]]; then
        if [[ -n "$part" && "$part" != "perf" ]]; then
            evo2_die "perf.sbatch requires partition 'perf', but SLURM_JOB_PARTITION='$part'"
        fi
        EVO2_EFFECTIVE_MODE="perf"
    else
        if [[ -n "$part" && "$part" != "bench" && "$part" != "perf" ]]; then
            evo2_die "run.sbatch expects partition 'bench' (or 'perf' override), but SLURM_JOB_PARTITION='$part'"
        fi
        if [[ "$part" == "perf" ]]; then
            EVO2_EFFECTIVE_MODE="perf"
        fi
    fi

    if [[ "$EVO2_EFFECTIVE_MODE" == "perf" ]]; then
        evo2_check_perf_walltime "$cli_time"
    fi
}

evo2_check_forbidden_overrides() {
    if [[ -n "${BENCHMARK_ALLOW_BUSY_HOST:-}" && "${BENCHMARK_ALLOW_BUSY_HOST}" != "0" ]]; then
        evo2_die "BENCHMARK_ALLOW_BUSY_HOST=${BENCHMARK_ALLOW_BUSY_HOST} is refused on evo2: a busy host must exit 75, never bypass the idle gate"
    fi
    if [[ -n "${FBENCH_ALLOW_BOOST:-}" && "${FBENCH_ALLOW_BOOST}" != "0" ]]; then
        evo2_die "FBENCH_ALLOW_BOOST=${FBENCH_ALLOW_BOOST} is refused on evo2: boost must be 0"
    fi
}

# Export the job's own time limit as SLURM_TIMELIMIT when Slurm did not put it in the batch environment.
# `sbatch --time` overrides the script's `#SBATCH -t`, so the limit is read from the scheduler's record
# for THIS job (scontrol) instead of from the template's default or a copy kept here. When it cannot be
# read (no scontrol, no such job), the variable stays unset and evo2_check_perf_walltime's existing
# fail-closed chain (SLURM_JOB_START_TIME/SLURM_JOB_END_TIME, then squeue) decides.
evo2_export_timelimit() {
    local limit
    if [[ -n "${SLURM_TIMELIMIT:-}" ]]; then
        return 0
    fi
    [[ -n "${SLURM_JOB_ID:-}" ]] || return 0
    command -v scontrol >/dev/null 2>&1 || return 0
    # `|| true`: a failing scontrol (no such job, slurmctld error, stale record) must leave the
    # variable unset so the fail-closed chain below (SLURM_JOB_START_TIME/END_TIME, then squeue)
    # decides, instead of taking the whole job down with a bare exit 1 and empty stderr.
    limit=$(scontrol show job -o "$SLURM_JOB_ID" 2>/dev/null | tr ' ' '\n' | sed -n 's/^TimeLimit=//p' | head -n 1) || true
    limit=$(evo2_trim "$limit")
    [[ -n "$limit" ]] || return 0
    export SLURM_TIMELIMIT="$limit"
    echo "evo2 walltime: SLURM_TIMELIMIT=$SLURM_TIMELIMIT (from scontrol job $SLURM_JOB_ID)"
}

evo2_check_host_cpu() {
    local root=${1%/}
    local cpuinfo="$root/proc/cpuinfo"
    [[ -r "$cpuinfo" ]] || evo2_die "cannot read $cpuinfo to verify host CPU"
    if ! grep -Eiq "$EVO2_EXPECTED_CPU_REGEX" "$cpuinfo"; then
        local seen
        seen=$(grep -m1 '^model name' "$cpuinfo" 2>/dev/null || echo "<none>")
        evo2_die "this host is not evo2 (expected 'Ryzen AI MAX+ 395' in $cpuinfo; saw: $seen)"
    fi
}

# Verify boost=0, scaling_max_freq=3000000, and scaling_governor=performance on all online CPUs.
# Boost decision mirrors pinned campaign_toolkit.hostinfo.boost_decision:
#   - When every online CPU exposes cpuN/cpufreq/boost, the per-CPU values decide (all must be 0,
#     even when whole-host cpufreq/boost reads 1 under amd-pstate-epp).
#   - Otherwise (any online CPU lacks cpuN/cpufreq/boost), whole-host cpufreq/boost decides (must be 0).
evo2_check_power_state() {
    local root=${1%/}
    local phase=$2
    local cpu_dir="$root/sys/devices/system/cpu"
    local online_file="$cpu_dir/online"
    local online_raw c val p

    [[ -r "$online_file" ]] || evo2_die "power check ($phase): cannot read $online_file"
    online_raw=$(evo2_trim "$(cat "$online_file")")
    local expanded_online
    expanded_online=$(evo2_expand_cpu_list "$online_raw") || evo2_die "power check ($phase): invalid online CPU list '$online_raw'"
    local -a online_cpus=()
    mapfile -t online_cpus <<< "$expanded_online"
    [[ ${#online_cpus[@]} -gt 0 ]] || evo2_die "power check ($phase): empty online CPU list in $online_file"

    # 1. Boost decision (whole-host + per-CPU)
    local whole_boost_file="$cpu_dir/cpufreq/boost"
    local whole_boost=""
    if [[ -r "$whole_boost_file" ]]; then
        whole_boost=$(evo2_trim "$(cat "$whole_boost_file")")
    fi

    local per_cpu_present=0
    local -a per_cpu_bad=()
    local -a per_cpu_missing=()
    for c in "${online_cpus[@]}"; do
        p="$cpu_dir/cpu${c}/cpufreq/boost"
        if [[ -r "$p" ]]; then
            per_cpu_present=$(( per_cpu_present + 1 ))
            val=$(evo2_trim "$(cat "$p")")
            if [[ "$val" != "0" ]]; then
                per_cpu_bad+=("cpu${c}=${val:-<empty>}")
            fi
        else
            per_cpu_missing+=("cpu${c}")
        fi
    done

    local boost_decided_by=""
    if [[ $per_cpu_present -eq ${#online_cpus[@]} ]]; then
        boost_decided_by="per_cpu"
        if [[ ${#per_cpu_bad[@]} -gt 0 ]]; then
            evo2_die "power check ($phase): per-CPU boost must be 0 on every online CPU (decided_by=per_cpu); non-zero/invalid: ${per_cpu_bad[*]}"
        fi
    else
        boost_decided_by="whole_host"
        if [[ ! -r "$whole_boost_file" ]]; then
            evo2_die "power check ($phase): cannot verify boost=0: per-CPU boost missing on (${per_cpu_missing[*]}) and $whole_boost_file is unreadable"
        fi
        if [[ "$whole_boost" != "0" ]]; then
            evo2_die "power check ($phase): boost must be 0 (decided_by=whole_host, whole-host cpufreq/boost=${whole_boost:-<empty>}; per-CPU missing on: ${per_cpu_missing[*]})"
        fi
    fi

    # 2. scaling_max_freq=3000000 on every online CPU
    local -a bad_freq=()
    for c in "${online_cpus[@]}"; do
        p="$cpu_dir/cpu${c}/cpufreq/scaling_max_freq"
        if [[ ! -r "$p" ]]; then
            bad_freq+=("cpu${c}=<missing>")
        else
            val=$(evo2_trim "$(cat "$p")")
            if [[ "$val" != "$EVO2_EXPECTED_MAX_FREQ" ]]; then
                bad_freq+=("cpu${c}=${val:-<empty>}")
            fi
        fi
    done
    if [[ ${#bad_freq[@]} -gt 0 ]]; then
        evo2_die "power check ($phase): scaling_max_freq must be $EVO2_EXPECTED_MAX_FREQ on every online CPU; mismatches: ${bad_freq[*]}"
    fi

    # 3. scaling_governor=performance on every online CPU
    local -a bad_gov=()
    for c in "${online_cpus[@]}"; do
        p="$cpu_dir/cpu${c}/cpufreq/scaling_governor"
        if [[ ! -r "$p" ]]; then
            bad_gov+=("cpu${c}=<missing>")
        else
            val=$(evo2_trim "$(cat "$p")")
            if [[ "$val" != "$EVO2_EXPECTED_GOVERNOR" ]]; then
                bad_gov+=("cpu${c}=${val:-<empty>}")
            fi
        fi
    done
    if [[ ${#bad_gov[@]} -gt 0 ]]; then
        evo2_die "power check ($phase): scaling_governor must be $EVO2_EXPECTED_GOVERNOR on every online CPU; mismatches: ${bad_gov[*]}"
    fi

    echo "evo2 power check ($phase): ok online=$online_raw boost=0 (decided_by=$boost_decided_by whole_host=${whole_boost:-n/a}) scaling_max_freq=$EVO2_EXPECTED_MAX_FREQ scaling_governor=$EVO2_EXPECTED_GOVERNOR"
}

evo2_read_allocated_cpus() {
    local root=${1%/}
    local status_file="$root/proc/self/status"
    local line cpus

    [[ -r "$status_file" ]] || evo2_die "cannot read $status_file to determine allocated CPUs (Cpus_allowed_list)"
    line=$(grep -m1 '^Cpus_allowed_list:' "$status_file" || true)
    [[ -n "$line" ]] || evo2_die "Cpus_allowed_list not found in $status_file"
    cpus=$(evo2_trim "${line#Cpus_allowed_list:}")
    evo2_expand_cpu_list "$cpus" >/dev/null || evo2_die "invalid Cpus_allowed_list '$cpus' in $status_file"
    printf '%s\n' "$cpus"
}

# Canonical comma-separated sorted list of CPU IDs ("0-3,8" -> "0,1,2,3,8").
evo2_cpu_set_key() {
    local expanded
    expanded=$(evo2_expand_cpu_list "${1:-}") || return 1
    printf '%s' "$expanded" | paste -sd ',' -
}

# Count unique CPUs in a Linux CPU list spec ("0-3,8" -> 5).
evo2_cpu_list_count() {
    local expanded
    expanded=$(evo2_expand_cpu_list "${1:-}") || return 1
    printf '%s\n' "$expanded" | wc -l | tr -d '[:space:]'
}

# Verify that /proc/self/status Cpus_allowed_list agrees with SLURM_CPUS_PER_TASK when set.
# Fail-closed: never silently passes on unreadable or mismatched affinity.
evo2_check_allocation_cpus() {
    local root=${1%/}
    local phase=$2
    local actual_cpus actual_count expected
    actual_cpus=$(evo2_read_allocated_cpus "$root") || return $?
    actual_count=$(evo2_cpu_list_count "$actual_cpus") || evo2_die "CPU affinity check ($phase): cannot count Cpus_allowed_list '$actual_cpus'"
    if [[ -n "${SLURM_CPUS_PER_TASK:-}" ]]; then
        expected=$(evo2_trim "$SLURM_CPUS_PER_TASK")
        [[ "$expected" =~ ^[1-9][0-9]*$ ]] || evo2_die "CPU affinity check ($phase): invalid SLURM_CPUS_PER_TASK='$SLURM_CPUS_PER_TASK'"
        if (( actual_count != expected )); then
            evo2_die "CPU affinity mismatch ($phase): SLURM_CPUS_PER_TASK=$expected but /proc/self/status Cpus_allowed_list is '$actual_cpus' ($actual_count CPUs)"
        fi
    fi
    printf '%s\n' "$actual_cpus"
}

# Resolve the declared `<threads> <cpu_set>` rows for (profile, suite), honoring any `--threads`
# filter passed in EVO2_EXTRA_ARGS. Fails closed if the suite/profile rows cannot be resolved.
evo2_resolve_suite_cpu_sets() {
    local checkout=$1
    local profile=$2
    local suite=$3
    local python_bin=$4
    shift 4
    local threads_filter="" tok prev_threads=0
    for tok in "$@"; do
        if [[ $prev_threads -eq 1 ]]; then
            threads_filter=$tok
            prev_threads=0
            continue
        fi
        case "$tok" in
            --threads) prev_threads=1 ;;
            --threads=*) threads_filter=${tok#--threads=} ;;
        esac
    done
    [[ $prev_threads -eq 0 ]] || evo2_die "pre-measure CPU check: --threads requires a value"

    local rows
    rows=$("$python_bin" - "$checkout" "$profile" "$suite" "$threads_filter" <<'PY'
import sys

from campaign_toolkit import campaign, descriptor

checkout, profile_name, suite_id, threads_filter = sys.argv[1:5]
d = descriptor.set_root(checkout)
profiles = d.profiles()
profile = next((p for p in profiles if p.get("name") == profile_name), None)
if profile is None:
    raise SystemExit(f"profile {profile_name!r} is not declared under {checkout}")
suite = campaign.load(d.suite_path(suite_id))
all_threads = list(campaign.threads_for(suite, profile_name))
if threads_filter:
    wanted = []
    for part in threads_filter.split(","):
        part = part.strip()
        if not part or not part.isdigit():
            raise SystemExit(f"invalid --threads filter {threads_filter!r}")
        t = int(part)
        if t not in all_threads:
            raise SystemExit(f"requested --threads {t} is not in suite {suite_id!r} for {profile_name!r} ({all_threads})")
        if t not in wanted:
            wanted.append(t)
    threads = wanted
else:
    threads = all_threads
if not threads:
    raise SystemExit(f"suite {suite_id!r} declares no thread rows for {profile_name!r}")

spec = campaign.run_spec(suite)
suite_sets = spec.get("cpu_sets")
if isinstance(suite_sets, dict):
    suite_sets = suite_sets.get(profile_name)
by_threads = {}
if suite_sets:
    if len(suite_sets) != len(all_threads):
        raise SystemExit(f"suite {suite_id!r} cpu_sets length ({len(suite_sets)}) != threads length ({len(all_threads)})")
    by_threads = dict(zip(all_threads, suite_sets))
else:
    for row in profile.get("thread_rows") or []:
        by_threads[int(row["threads"])] = str(row["measured"])
for t in threads:
    cpus = by_threads.get(t)
    if not cpus:
        raise SystemExit(f"no declared CPU set for {t}T in {profile_name!r}/{suite_id!r}")
    print(f"{t} {cpus}")
PY
) || evo2_die "pre-measure CPU check: cannot resolve declared CPU sets for profile='$profile' suite='$suite' under $checkout"
    rows=$(evo2_trim "$rows")
    [[ -n "$rows" ]] || evo2_die "pre-measure CPU check: resolved zero declared CPU sets for profile='$profile' suite='$suite'"
    printf '%s\n' "$rows"
}

# Fail-fast pre-build / pre-record probe verifying that each declared thread row's bound
# Cpus_allowed_list equals the declared CPU set before spending time on builds or setup.
# Because this probes a separate Slurm step, benchmarks/scripts/pinned.sh also verifies
# /proc/self/status Cpus_allowed_list inside each actual measurement step right before exec
# (exiting 74 on an unreadable/malformed status file, or archiving a failed cell with exit 76
# on an affinity mismatch per #163 so earlier measured cells are kept).
evo2_check_row_cpu_binding() {
    local root=${1%/}
    local phase=$2
    local checkout=$3
    local profile=$4
    local suite=$5
    local python_bin=$6
    shift 6

    local batch_cpus
    batch_cpus=$(evo2_check_allocation_cpus "$root" "$phase") || return $?

    local rows_text
    rows_text=$(evo2_resolve_suite_cpu_sets "$checkout" "$profile" "$suite" "$python_bin" "$@") || return $?

    local placement=${PINNED_PLACEMENT:-}
    case "$placement" in
        allocated)
            command -v srun >/dev/null 2>&1 || evo2_die "pre-measure CPU check ($phase): placement=allocated requires srun on PATH"
            ;;
        declared)
            ;;
        *)
            evo2_die "pre-measure CPU check ($phase): invalid PINNED_PLACEMENT='${placement:-<unset>}'"
            ;;
    esac

    local -A allowed_map=()
    local c
    while IFS= read -r c; do
        [[ -n "$c" ]] && allowed_map["$c"]=1
    done < <(evo2_expand_cpu_list "$batch_cpus")

    local status_path="$root/proc/self/status"
    local threads declared_cpus decl_key decl_count actual_line actual_cpus actual_key actual_count
    local -a verified=()
    local -a missing=()

    while IFS=' ' read -r threads declared_cpus; do
        [[ -n "$threads" ]] || continue
        [[ "$threads" =~ ^[1-9][0-9]*$ ]] || evo2_die "pre-measure CPU check ($phase): invalid thread count '$threads'"
        decl_key=$(evo2_cpu_set_key "$declared_cpus") || evo2_die "pre-measure CPU check ($phase): invalid declared CPU set '$declared_cpus' for ${threads}T"
        decl_count=$(evo2_cpu_list_count "$declared_cpus") || evo2_die "pre-measure CPU check ($phase): cannot count declared CPU set '$declared_cpus' for ${threads}T"
        if (( decl_count != threads )); then
            evo2_die "pre-measure CPU affinity mismatch ($phase, ${threads}T): declared '$declared_cpus' has $decl_count CPUs, expected $threads"
        fi

        if [[ "$placement" == "allocated" ]]; then
            actual_line=$(srun --ntasks=1 --cpus-per-task="$threads" --exact \
                bash -c 'grep -m1 "^Cpus_allowed_list:" "$1"' _ "$status_path") \
                || evo2_die "pre-measure CPU check ($phase, ${threads}T): srun --ntasks=1 --cpus-per-task=$threads --exact failed to read Cpus_allowed_list from $status_path"
            [[ -n "$actual_line" ]] || evo2_die "pre-measure CPU check ($phase, ${threads}T): Cpus_allowed_list missing from $status_path inside srun step"
            actual_cpus=$(evo2_trim "${actual_line#Cpus_allowed_list:}")
            actual_key=$(evo2_cpu_set_key "$actual_cpus") || evo2_die "pre-measure CPU check ($phase, ${threads}T): invalid Cpus_allowed_list '$actual_cpus' inside srun step"
            actual_count=$(evo2_cpu_list_count "$actual_cpus") || evo2_die "pre-measure CPU check ($phase, ${threads}T): cannot count Cpus_allowed_list '$actual_cpus'"
            if [[ "$actual_key" != "$decl_key" ]]; then
                evo2_die "pre-measure CPU affinity mismatch ($phase, ${threads}T, placement=allocated): declared '$declared_cpus' ($decl_count CPUs) but bound Cpus_allowed_list is '$actual_cpus' ($actual_count CPUs)"
            fi
            verified+=("${threads}T:${actual_cpus}")
        else
            missing=()
            while IFS= read -r c; do
                [[ -n "$c" && -z "${allowed_map[$c]:-}" ]] && missing+=("$c")
            done < <(evo2_expand_cpu_list "$declared_cpus")
            if [[ ${#missing[@]} -gt 0 ]]; then
                evo2_die "pre-measure CPU affinity mismatch ($phase, ${threads}T, placement=declared): declared '$declared_cpus' ($decl_count CPUs) requires CPU(s) (${missing[*]}) outside Cpus_allowed_list '$batch_cpus'"
            fi
            verified+=("${threads}T:${declared_cpus}")
        fi
    done <<< "$rows_text"

    [[ ${#verified[@]} -gt 0 ]] || evo2_die "pre-measure CPU check ($phase): verified zero thread rows"
    echo "evo2 cpu binding check ($phase): ok placement=$placement batch=$batch_cpus rows=${verified[*]}"
}

evo2_detect_profile() {
    local root=${1%/}
    local cpu_dir="$root/sys/devices/system/cpu"
    local online_raw smt_active expanded_online inferred=""
    local -a online_cpus=()
    online_raw=$(evo2_trim "$(cat "$cpu_dir/online")")
    expanded_online=$(evo2_expand_cpu_list "$online_raw") || evo2_die "cannot parse online CPUs '$online_raw'"
    mapfile -t online_cpus <<< "$expanded_online"
    smt_active=""
    if [[ -r "$cpu_dir/smt/active" ]]; then
        smt_active=$(evo2_trim "$(cat "$cpu_dir/smt/active")")
    fi
    if [[ ${#online_cpus[@]} -eq 16 && ( -z "$smt_active" || "$smt_active" == "0" ) ]]; then
        inferred="evo2-zen5-16c-smt-off"
    elif [[ ${#online_cpus[@]} -eq 32 && ( -z "$smt_active" || "$smt_active" == "1" ) ]]; then
        inferred="evo2-zen5-16c"
    else
        evo2_die "cannot infer evo2 profile from online=${online_raw} (${#online_cpus[@]} CPUs) smt/active=${smt_active:-n/a}"
    fi

    if [[ -n "${EVO2_PROFILE:-}" ]]; then
        case "$EVO2_PROFILE" in
            evo2-zen5-16c-smt-off|evo2-zen5-16c) ;;
            *)
                evo2_die "EVO2_PROFILE='$EVO2_PROFILE' is not a declared evo2 profile (allowed: evo2-zen5-16c-smt-off, evo2-zen5-16c)"
                ;;
        esac
        if [[ "$EVO2_PROFILE" != "$inferred" ]]; then
            evo2_die "EVO2_PROFILE='$EVO2_PROFILE' disagrees with host topology (inferred '$inferred' from online=${online_raw}, smt/active=${smt_active:-n/a})"
        fi
        printf '%s\n' "$EVO2_PROFILE"
        return 0
    fi
    printf '%s\n' "$inferred"
}

# Print the `placement` of `profile`, resolved through the toolkit descriptor exactly as
# scripts/record_run.py resolves it (a profile may be listed in profiles.yaml by bare name and declared
# by the pinned toolkit, so the raw YAML is not enough). Dies (exit 2) when it cannot be read. Callers
# that only report a plan (the p269 dry runs) use this directly; evo2_resolve_placement exports it.
evo2_placement_value() {
    local checkout=$1
    local profile=$2
    local python_bin=$3
    local declared

    declared=$("$python_bin" - "$checkout" "$profile" <<'PY'
import sys

from campaign_toolkit import allocation, descriptor

descriptor.set_root(sys.argv[1])
for declared in descriptor.current().profiles():
    if declared.get("name") == sys.argv[2]:
        value = declared.get("placement", "allocated")
        print(value if value in allocation.PLACEMENTS else f"BAD:{value}")
        break
else:
    raise SystemExit(f"profile {sys.argv[2]!r} is not declared by {sys.argv[1]}")
PY
) || evo2_die "cannot read the placement of profile '$profile' from $checkout/benchmarks/profiles.yaml"
    declared=$(evo2_trim "$declared")
    [[ -n "$declared" ]] || evo2_die "cannot read the placement of profile '$profile' from $checkout/benchmarks/profiles.yaml"
    if [[ "$declared" == "BAD:"* ]]; then
        evo2_die "profile '$profile' declares placement '${declared#BAD:}' in $checkout/benchmarks/profiles.yaml, which is not in campaign_toolkit.allocation.PLACEMENTS"
    fi
    printf '%s\n' "$declared"
}

evo2_resolve_placement() {
    local declared

    declared=$(evo2_placement_value "$@") || exit 2
    local profile=${2}
    if [[ -n "${PINNED_PLACEMENT:-}" && "$PINNED_PLACEMENT" != "$declared" ]]; then
        evo2_die "PINNED_PLACEMENT=$PINNED_PLACEMENT is refused on evo2 Slurm jobs: profile '$profile' declares placement: $declared (benchmarks/profiles.yaml decides the placement, the wrapper only reads it)"
    fi
    export PINNED_PLACEMENT="$declared"
    echo "evo2 placement: profile=$profile placement=$PINNED_PLACEMENT (from benchmarks/profiles.yaml)"
}

evo2_resolve_checkout() {
    local cell=$1
    local vendor=$2
    local cell_key="${cell}-${vendor}"
    local candidate="" pwd_base resolved=""

    pwd_base=$(basename "$PWD")
    if [[ -n "${EVO2_CHECKOUT:-}" ]]; then
        candidate=$EVO2_CHECKOUT
    elif [[ -n "${EVO2_WORK_ROOT:-}" ]]; then
        candidate="${EVO2_WORK_ROOT%/}/${cell_key}"
    elif [[ -f "$PWD/scripts/record_run.py" && -f "$PWD/scripts/build_for_faer_rev.sh" ]] \
            && [[ "$pwd_base" == "$cell_key" || "$pwd_base" == *"-${cell_key}" || "$pwd_base" == *"_${cell_key}" ]]; then
        candidate="$PWD"
    elif [[ -d "$HOME/work/colmat-evo2/${cell_key}" ]]; then
        candidate="$HOME/work/colmat-evo2/${cell_key}"
    else
        evo2_die "per-cell checkout not found: set EVO2_CHECKOUT or EVO2_WORK_ROOT, or submit with --chdir=<checkout ending in ${cell_key}> (expected e.g. \$HOME/work/colmat-evo2/${cell_key})"
    fi

    [[ -d "$candidate" ]] || evo2_die "per-cell checkout directory does not exist: $candidate"
    [[ -f "$candidate/scripts/record_run.py" ]] || evo2_die "checkout $candidate is missing scripts/record_run.py"
    [[ -f "$candidate/scripts/build_for_faer_rev.sh" ]] || evo2_die "checkout $candidate is missing scripts/build_for_faer_rev.sh"
    resolved=$(cd "$candidate" 2>/dev/null && pwd -P) || evo2_die "cannot resolve physical path of checkout: $candidate"
    printf '%s\n' "$resolved"
}

evo2_idle_gate() {
    local checkout=$1
    local allocated_cpus=$2
    local python_bin=$3
    local idle_script=${EVO2_IDLE_CPUS_SCRIPT:-$checkout/benchmarks/scripts/idle_cpus.py}
    local seconds=${PINNED_IDLE_SECONDS:-3}
    local max_busy=${PINNED_MAX_BUSY:-0.05}
    local retries=${EVO2_IDLE_RETRIES:-${PINNED_RETRIES:-3}}
    local wait_s=${PINNED_WAIT:-30}
    local attempt rc who

    evo2_check_forbidden_overrides
    [[ -r "$idle_script" ]] || evo2_die "idle gate script not found: $idle_script"
    [[ "$retries" =~ ^[1-9][0-9]*$ ]] || evo2_die "invalid idle gate retry count: '$retries'"

    for (( attempt = 1; attempt <= retries; attempt++ )); do
        rc=0
        "$python_bin" "$idle_script" check "$allocated_cpus" \
            --seconds "$seconds" --max-busy "$max_busy" \
            --own "$$" --own "$PPID" || rc=$?
        if [[ $rc -eq 0 ]]; then
            echo "evo2 idle gate: cpus=$allocated_cpus idle (attempt $attempt/$retries, window=${seconds}s max_busy=$max_busy)"
            return 0
        fi
        if [[ $rc -ne 1 ]]; then
            evo2_die "idle gate failed with unexpected status $rc on cpus=$allocated_cpus (fail closed)"
        fi
        echo "evo2 idle gate: cpus=$allocated_cpus busy (attempt $attempt/$retries)" >&2
        if (( attempt < retries )); then
            sleep "$wait_s"
        fi
    done

    who=$("$python_bin" "$idle_script" who "$allocated_cpus" --own "$$" --own "$PPID" 2>&1) || who="idle_cpus: who unavailable"
    echo "evo2 idle gate: host busy on allocated cpus $allocated_cpus after $retries attempt(s) (exit 75); $who" >&2
    exit 75
}

evo2_extra_has_flag() {
    local flag=$1
    shift
    local tok
    for tok in "$@"; do
        if [[ "$tok" == "$flag" || "$tok" == "${flag}="* ]]; then
            return 0
        fi
    done
    return 1
}

# evo2_run_job always stages recorder outputs (EVO2_STAGE_DATA_DIR), which scripts/record_run.py
# cannot combine with the recorder's quiet-cell tmpfs staging. Refuse those modes here, before the
# build, instead of after it. Run after evo2_parse_args, which expands `--bench` to `--bench-ram`.
# The truthy values are those of campaign_toolkit.quiet_cell.env_flag. scripts/submit/hosts/evo2.json
# (`sbatch.refuse_env_flags`) refuses the same variables before submission.
evo2_check_staging_modes() {
    local name value
    if evo2_extra_has_flag "--bench-ram" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        evo2_die "--bench-ram is refused on evo2 Slurm jobs: the wrapper stages recorder outputs itself (for a tmpfs output root set EVO2_OUTPUT_ROOT=/bench-ram)"
    fi
    for name in CAMPAIGN_BENCH_RAM CAMPAIGN_QUIET_CELL; do
        value=$(evo2_trim "${!name:-}")
        case "${value,,}" in
            1|true|yes|on)
                evo2_die "$name=$value is refused on evo2 Slurm jobs: the wrapper stages recorder outputs itself (unset it; for a tmpfs output root set EVO2_OUTPUT_ROOT=/bench-ram)"
                ;;
        esac
    done
}

evo2_run_job() {
    local mode=$1
    shift

    local host_root=${EVO2_HOST_ROOT:-/}
    local python_bin=${EVO2_PYTHON:-python3}

    # Log the sourced common.sh path and every effective override/test hook on line 1 so any
    # non-default setting is always visible in the job log (pass or fail).
    echo "evo2 job init: common_sh=${EVO2_COMMON_SH:-${BASH_SOURCE[0]}} EVO2_SCRIPTS_DIR=${EVO2_SCRIPTS_DIR:-<unset>} EVO2_HOST_ROOT=$host_root EVO2_IDLE_CPUS_SCRIPT=${EVO2_IDLE_CPUS_SCRIPT:-<default>} EVO2_IDLE_RETRIES=${EVO2_IDLE_RETRIES:-<default>} EVO2_PROFILE=${EVO2_PROFILE:-<auto>} EVO2_TIME_LIMIT=${EVO2_TIME_LIMIT:-<unset>} EVO2_DISABLE_SQUEUE=${EVO2_DISABLE_SQUEUE:-0} EVO2_PYTHON=$python_bin EVO2_BUILD_TIMEOUT=${EVO2_BUILD_TIMEOUT:-<default>} EVO2_CHECKOUT=${EVO2_CHECKOUT:-<auto>} EVO2_WORK_ROOT=${EVO2_WORK_ROOT:-<unset>} EVO2_EVIDENCE_ROOT=${EVO2_EVIDENCE_ROOT:-<default>} EVO2_OUTPUT_ROOT=${EVO2_OUTPUT_ROOT:-<unset>} EVO2_FORK_CHECKOUT=${EVO2_FORK_CHECKOUT:-<default>} EVO2_UPSTREAM_CHECKOUT=${EVO2_UPSTREAM_CHECKOUT:-<default>} EVO2_RECORDER_TASKSET=${EVO2_RECORDER_TASKSET:-<unset>}"

    echo "evo2 walltime estimate: ${EVO2_WALLTIME_ESTIMATE:-<not supplied>}"

    # Non-login Slurm shells on evo2 may omit ~/.cargo/bin from PATH.
    if ! command -v cargo >/dev/null 2>&1 && [[ -d "$HOME/.cargo/bin" ]]; then
        export PATH="$HOME/.cargo/bin:$PATH"
    fi

    # 1. Fail-closed preflight checks before touching build or recorder.
    evo2_parse_args "$mode" "$@"
    evo2_check_staging_modes
    evo2_check_slurm_and_partition "$mode" "$EVO2_CLI_TIME"
    evo2_check_forbidden_overrides
    evo2_check_host_cpu "$host_root"
    evo2_check_power_state "$host_root" "pre"

    local profile
    profile=$(evo2_detect_profile "$host_root")

    local allocated_cpus
    allocated_cpus=$(evo2_check_allocation_cpus "$host_root" "pre") || return $?

    # Per-cell checkout isolation (campaign.lock is exclusive per checkout).
    local checkout
    checkout=$(evo2_resolve_checkout "$EVO2_CELL" "$EVO2_VENDOR")
    cd "$checkout" || evo2_die "cannot cd to checkout $checkout"

    # Placement: read from the profile this job records under, so the wrapper never holds a second
    # copy of it (an ambient contradiction is refused here, before the build).
    evo2_resolve_placement "$checkout" "$profile" "$python_bin"

    local fork_checkout=${EVO2_FORK_CHECKOUT:-$checkout/extern/colmat}
    local upstream_checkout=${EVO2_UPSTREAM_CHECKOUT:-$checkout/extern/upstream-faer}
    [[ -d "$fork_checkout" ]] || evo2_die "fork checkout not found: $fork_checkout"
    [[ -d "$upstream_checkout" ]] || evo2_die "upstream checkout not found: $upstream_checkout"

    # Retry defaults follow docs/protocol-v2-baseline.md (small: 8x30s, large: 40x60s).
    # In perf mode (max 30m walltime), keep a short default retry budget so the idle gate cannot
    # outlast the allocation.
    if [[ "$EVO2_EFFECTIVE_MODE" == "perf" ]]; then
        export PINNED_RETRIES=${PINNED_RETRIES:-3}
        export PINNED_WAIT=${PINNED_WAIT:-30}
    elif [[ "$EVO2_CELL" == "large" ]]; then
        export PINNED_RETRIES=${PINNED_RETRIES:-40}
        export PINNED_WAIT=${PINNED_WAIT:-60}
    else
        export PINNED_RETRIES=${PINNED_RETRIES:-8}
        export PINNED_WAIT=${PINNED_WAIT:-30}
    fi

    # Check placement before host load can mask a binding mismatch as an idle refusal.
    evo2_check_row_cpu_binding "$host_root" "pre-build" "$checkout" "$profile" "$EVO2_SUITE" "$python_bin" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}

    # 2. Idle gate against allocated CPUs (busy -> exit 75 before wasting build time).
    evo2_idle_gate "$checkout" "$allocated_cpus" "$python_bin"

    # 3. Per-job evidence directory (#192 allocated-chain evidence).
    local default_evidence_root="${EVO2_EVIDENCE_ROOT:-$checkout/failed-evidence}"
    if [[ -z "${EVO2_EVIDENCE_ROOT:-}" && -n "${EVO2_OUTPUT_ROOT:-}" ]]; then
        default_evidence_root="${EVO2_OUTPUT_ROOT%/}/$SLURM_JOB_ID/failed-evidence"
        export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-$default_evidence_root}"
    else
        export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-$default_evidence_root/$SLURM_JOB_ID}"
    fi
    mkdir -p "$PINNED_EVIDENCE_DIR" || evo2_die "cannot create PINNED_EVIDENCE_DIR=$PINNED_EVIDENCE_DIR"

    # 4. Build parallelism derived from nproc of the allocation (never hardcoded 112).
    local nproc_val
    nproc_val=$(nproc) || evo2_die "nproc failed"
    nproc_val=$(evo2_trim "$nproc_val")
    [[ "$nproc_val" =~ ^[1-9][0-9]*$ ]] || evo2_die "invalid nproc output '$nproc_val'"
    export CARGO_BUILD_JOBS="$nproc_val"

    # Scrub ambient build-affecting variables so the warm-up build and record_run.py's own build
    # resolve identical target/profile/feature settings from benchmarks/profiles.yaml.
    local -a scrubbed_build_env=()
    local bvar
    for bvar in BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM \
                FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS; do
        if [[ -n "${!bvar+x}" ]]; then
            scrubbed_build_env+=("$bvar")
            unset "$bvar"
        fi
    done
    if [[ ${#scrubbed_build_env[@]} -gt 0 ]]; then
        echo "evo2 build env: cleared ambient variables: ${scrubbed_build_env[*]}"
    fi

    # 5. Vendor environment setup (build_for_faer_rev.sh selects link features from --vendor).
    case "$EVO2_VENDOR" in
        mkl|openblas)
            ;;
        aocl)
            local aocl_resolver="$checkout/scripts/resolve_aocl_root.sh"
            [[ -r "$aocl_resolver" ]] || evo2_die "missing AOCL resolver: $aocl_resolver"
            local resolved_aocl
            resolved_aocl=$(bash "$aocl_resolver") || evo2_die "failed to resolve AOCL_ROOT via $aocl_resolver"
            export AOCL_ROOT="$resolved_aocl"
            ;;
    esac

    local build_timeout
    if [[ "$EVO2_EFFECTIVE_MODE" == "perf" ]]; then
        build_timeout=${EVO2_BUILD_TIMEOUT:-900}
    else
        build_timeout=${EVO2_BUILD_TIMEOUT:-3600}
    fi

    echo "job=$SLURM_JOB_ID mode=$EVO2_EFFECTIVE_MODE partition=${SLURM_JOB_PARTITION:-unset} cell=$EVO2_CELL vendor=$EVO2_VENDOR suite=$EVO2_SUITE profile=$profile allocated_cpus=$allocated_cpus placement=$PINNED_PLACEMENT checkout=$checkout evidence=$PINNED_EVIDENCE_DIR CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS"

    # 6. Build inside allocation before timing.
    mkdir -p "$checkout/target"
    local tb brc=0
    tb=$(date +%s)
    BENCH_VENDOR="$EVO2_VENDOR" \
        timeout "$build_timeout" "$checkout/scripts/build_for_faer_rev.sh" \
        --checkout "$fork_checkout" \
        --upstream "$upstream_checkout" \
        --vendor "$EVO2_VENDOR" \
        --out "$checkout/target/pin-${EVO2_VENDOR}.env" \
        --bin fbench \
        --target-profile "$profile" || brc=$?
    echo "build: rc=$brc wall=$(( $(date +%s) - tb ))s CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS"
    [[ $brc -eq 0 ]] || { echo "ERROR: in-job build failed or timed out (rc=$brc)" >&2; exit "$brc"; }

    # Re-verify power state and bound CPU sets immediately before record_run.py so drift during
    # the build or any affinity mismatch stops before any run directory or CSV is written.
    evo2_check_power_state "$host_root" "pre-record"
    evo2_check_row_cpu_binding "$host_root" "pre-record" "$checkout" "$profile" "$EVO2_SUITE" "$python_bin" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}

    # 7. Run recorder directly inside Slurm allocation (no outer taskset).
    local -a record_args=(
        "$profile"
        "$EVO2_SUITE"
        --vendor "$EVO2_VENDOR"
        --checkout "$fork_checkout"
        --upstream "$upstream_checkout"
    )
    if ! evo2_extra_has_flag "--label" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        record_args+=(--label "evo2-${EVO2_CELL}-${EVO2_VENDOR}-j${SLURM_JOB_ID}")
    fi
    if ! evo2_extra_has_flag "--reps" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        record_args+=(--reps 5)
    fi
    if ! evo2_extra_has_flag "--aa" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        record_args+=(--aa 3)
    fi
    if ! evo2_extra_has_flag "--prime-ms" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"}; then
        record_args+=(--prime-ms 250)
    fi
    if [[ ${#EVO2_EXTRA_ARGS[@]} -gt 0 ]]; then
        record_args+=("${EVO2_EXTRA_ARGS[@]}")
    fi

    local t0 rc=0 stage_root=""
    local -a recorder_prefix=()
    if [[ -n "${EVO2_RECORDER_TASKSET:-}" ]]; then
        recorder_prefix=(taskset -c "$EVO2_RECORDER_TASKSET")
    fi

    # Stage measurement outputs outside both results trees ($checkout/data/results and
    # $EVO2_OUTPUT_ROOT/$SLURM_JOB_ID/data/results); promote per job only after post-measurement
    # power verification passes and either record_run.py exited 0 or it exited 1 after writing a
    # validated `run.yaml` (e.g. a kept run with `failed_cells` per #163).
    if [[ -n "${EVO2_OUTPUT_ROOT:-}" ]]; then
        mkdir -p "${EVO2_OUTPUT_ROOT%/}/$SLURM_JOB_ID" || evo2_die "cannot create ${EVO2_OUTPUT_ROOT%/}/$SLURM_JOB_ID"
        stage_root=$(mktemp -d "${EVO2_OUTPUT_ROOT%/}/$SLURM_JOB_ID/.record-stage.XXXXXX") \
            || evo2_die "cannot create staging directory under ${EVO2_OUTPUT_ROOT%/}/$SLURM_JOB_ID"
    else
        stage_root=$(mktemp -d "$checkout/target/evo2-record-stage-${SLURM_JOB_ID}.XXXXXX") \
            || evo2_die "cannot create staging directory under $checkout/target"
    fi

    local suite_dir="$checkout/data/results/$profile/$EVO2_SUITE"
    local -A pre_existing_runs=()
    local existing_dir
    if [[ -d "$suite_dir" ]]; then
        while IFS= read -r existing_dir; do
            [[ -n "$existing_dir" ]] && pre_existing_runs["$(basename "$existing_dir")"]=1
        done < <(find "$suite_dir" -mindepth 1 -maxdepth 1 -type d | sort)
    fi

    t0=$(date +%s)
    EVO2_STAGE_DATA_DIR="$stage_root" \
        ${recorder_prefix[@]+"${recorder_prefix[@]}"} "$python_bin" "$checkout/scripts/record_run.py" "${record_args[@]}" || rc=$?
    echo "record_run: rc=$rc wall=$(( $(date +%s) - t0 ))s"

    # 8. Post-measurement verification of boost, scaling_max_freq, and scaling_governor.
    # Runs BEFORE promoting staged outputs so neither a power-drifted nor a refused/aborted
    # recording can place untrusted CSVs into the results tree.
    if ! (evo2_check_power_state "$host_root" "post"); then
        rm -rf "$stage_root"
        echo "ERROR: post-measurement power drift detected after record_run.py (job=$SLURM_JOB_ID); staged output automatically discarded without promotion" >&2
        exit 2
    fi

    # Determine whether staged output holds a completed, validated run (`run.yaml`).
    # `record_run.py` deliberately exits 1 after writing and validating `run.yaml` when one or
    # more cells failed (#163 `failed_cells`) or another kept-but-unpublished check failed; those
    # runs must be promoted and kept (with `report.md` generated, not published, and exit 1
    # preserved). Genuine run refusals, protocol failures, or aborts leave no validated `run.yaml`
    # and are discarded without promotion.
    local stage_suite_dir="$stage_root/$profile/$EVO2_SUITE"
    local has_completed_run=0
    local rdir rname promoted_dir tmp_dest tmp_copy
    if [[ -d "$stage_suite_dir" ]]; then
        while IFS= read -r rdir; do
            [[ -n "$rdir" ]] || continue
            rname=$(basename "$rdir")
            [[ "$rname" != .* ]] || continue
            if [[ -f "$rdir/run.yaml" && -f "$rdir/.evo2-validated" ]]; then
                has_completed_run=1
                break
            fi
        done < <(find "$stage_suite_dir" -mindepth 1 -maxdepth 1 -type d | sort)
    fi

    if [[ $has_completed_run -eq 0 || ( $rc -ne 0 && $rc -ne 1 ) ]]; then
        rm -rf "$stage_root"
        [[ $rc -ne 0 ]] || evo2_die "recorder exited 0 without a validated staged run; nothing promoted"
        echo "evo2 output staged: discarded on record_run refusal/abort (rc=$rc); nothing promoted to results tree" >&2
        exit "$rc"
    fi

    # 9. Promote staged run directories into the results tree(s).
    if [[ -d "$stage_suite_dir" ]]; then
        mkdir -p "$suite_dir" || { rm -rf "$stage_root"; evo2_die "cannot create results directory $suite_dir"; }
        while IFS= read -r rdir; do
            [[ -n "$rdir" ]] || continue
            rname=$(basename "$rdir")
            [[ "$rname" != .* ]] || continue
            [[ -f "$rdir/run.yaml" && -f "$rdir/.evo2-validated" ]] || continue
            rm "$rdir/.evo2-validated" || evo2_die "cannot remove staging marker from $rdir"
            promoted_dir="$suite_dir/$rname"
            [[ ! -e "$promoted_dir" ]] || { rm -rf "$stage_root"; evo2_die "refusing to overwrite existing results directory $promoted_dir"; }
            tmp_dest="$suite_dir/.promoting-${SLURM_JOB_ID}-${rname}"
            rm -rf "$tmp_dest"
            cp -a "$rdir" "$tmp_dest" || { rm -rf "$tmp_dest" "$stage_root"; evo2_die "failed to promote staged run $rdir into $promoted_dir"; }
            mv "$tmp_dest" "$promoted_dir" || { rm -rf "$tmp_dest" "$stage_root"; evo2_die "failed to move promoted run $tmp_dest into $promoted_dir"; }
            if [[ $rc -eq 0 ]]; then
                echo "evo2 output promoted: $promoted_dir"
            else
                echo "evo2 output promoted (kept on record_run rc=$rc; not published): $promoted_dir"
            fi
            if [[ -f "$promoted_dir/run.yaml" ]]; then
                if [[ ! -f "$promoted_dir/report.md" ]]; then
                    CAMPAIGN_ROOT="$checkout" "$python_bin" -m campaign_toolkit.report_run --run-dir "$promoted_dir" \
                        || { rm -rf "$stage_root"; evo2_die "report_run failed on promoted run $promoted_dir"; }
                fi
                if [[ $rc -eq 0 ]] \
                        && ! evo2_extra_has_flag "--no-publish" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"} \
                        && ! evo2_extra_has_flag "--allow-local-commits" ${EVO2_EXTRA_ARGS[@]+"${EVO2_EXTRA_ARGS[@]}"} \
                        && [[ -f "$checkout/scripts/publish_report.py" ]]; then
                    "$python_bin" "$checkout/scripts/publish_report.py" "$promoted_dir" \
                        || { rm -rf "$stage_root"; evo2_die "publish_report failed on promoted run $promoted_dir"; }
                fi
            fi
        done < <(find "$stage_suite_dir" -mindepth 1 -maxdepth 1 -type d | sort)
    fi
    rm -rf "$stage_root"

    # Mirror newly promoted run directories into $EVO2_OUTPUT_ROOT/$SLURM_JOB_ID/data/results/...
    if [[ -n "${EVO2_OUTPUT_ROOT:-}" && -d "$suite_dir" ]]; then
        local dest_suite="${EVO2_OUTPUT_ROOT%/}/$SLURM_JOB_ID/data/results/$profile/$EVO2_SUITE"
        while IFS= read -r rdir; do
            [[ -n "$rdir" ]] || continue
            rname=$(basename "$rdir")
            [[ "$rname" != .* ]] || continue
            [[ -z "${pre_existing_runs[$rname]:-}" ]] || continue
            mkdir -p "$dest_suite"
            tmp_copy="$dest_suite/.promoting-${SLURM_JOB_ID}-${rname}"
            rm -rf "$tmp_copy"
            cp -a "$rdir" "$tmp_copy" || { rm -rf "$tmp_copy"; evo2_die "failed to copy promoted run $rdir into $dest_suite/$rname"; }
            mv "$tmp_copy" "$dest_suite/$rname" || { rm -rf "$tmp_copy"; evo2_die "failed to move copied run into $dest_suite/$rname"; }
            echo "evo2 output copied: $dest_suite/$rname"
        done < <(find "$suite_dir" -mindepth 1 -maxdepth 1 -type d | sort)
    fi

    exit "$rc"
}

# Stage 1 tuning-harness Slurm runner (colmat-benchmark#152): reuses the same fail-closed
# Slurm/host/power/idle/allocated-placement gates as evo2_run_job and writes output to
# ${EVO2_OUTPUT_ROOT:-/bench-ram}/$SLURM_JOB_ID/tuning/<grid-id> (or --out override).
evo2_run_tune_job() {
    local host_root=${EVO2_HOST_ROOT:-/}
    local python_bin=${EVO2_PYTHON:-python3}
    local grid_arg=${1:-benchmarks/tuning/gemm-f64.yaml}
    if [[ $# -gt 0 ]]; then
        shift
    fi

    echo "evo2 tune init: common_sh=${EVO2_COMMON_SH:-${BASH_SOURCE[0]}} EVO2_HOST_ROOT=$host_root EVO2_PYTHON=$python_bin EVO2_OUTPUT_ROOT=${EVO2_OUTPUT_ROOT:-/bench-ram} grid=$grid_arg"

    if ! command -v cargo >/dev/null 2>&1 && [[ -d "$HOME/.cargo/bin" ]]; then
        export PATH="$HOME/.cargo/bin:$PATH"
    fi

    evo2_check_slurm_and_partition "bench" ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu "$host_root"
    evo2_check_power_state "$host_root" "pre"

    local profile
    profile=$(evo2_detect_profile "$host_root")
    local allocated_cpus
    allocated_cpus=$(evo2_check_allocation_cpus "$host_root" "pre") || return $?

    local checkout=${EVO2_CHECKOUT:-$PWD}
    [[ -f "$checkout/scripts/tune_sweep.py" ]] || evo2_die "checkout $checkout is missing scripts/tune_sweep.py"
    checkout=$(cd "$checkout" && pwd -P)
    cd "$checkout" || evo2_die "cannot cd to checkout $checkout"

    local fork_checkout=${EVO2_FORK_CHECKOUT:-$checkout/extern/colmat}
    local upstream_checkout=${EVO2_UPSTREAM_CHECKOUT:-$checkout/extern/upstream-faer}
    [[ -d "$fork_checkout" ]] || evo2_die "fork checkout not found: $fork_checkout"
    [[ -d "$upstream_checkout" ]] || evo2_die "upstream checkout not found: $upstream_checkout"

    # The tuning runner validates and records any explicit batch-taskset override.
    evo2_resolve_placement "$checkout" "$profile" "$python_bin"
    if [[ ${EVO2_TUNE_BATCH_TASKSET:-0} == 1 ]]; then
        grep '^Cpus_allowed_list:' /proc/self/status
    fi

    export PINNED_RETRIES=${PINNED_RETRIES:-8}
    export PINNED_WAIT=${PINNED_WAIT:-30}
    evo2_idle_gate "$checkout" "$allocated_cpus" "$python_bin"

    local out_root=${EVO2_OUTPUT_ROOT:-/bench-ram}
    local job_out="${out_root%/}/$SLURM_JOB_ID"
    local tune_out="$job_out/tuning/gemm-f64"
    export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-$job_out/failed-evidence}"
    mkdir -p "$tune_out" "$PINNED_EVIDENCE_DIR" || evo2_die "cannot create output directories under $job_out"

    local nproc_val
    nproc_val=$(evo2_trim "$(nproc)")
    export CARGO_BUILD_JOBS=$((nproc_val < 4 ? nproc_val : 4))

    local bvar
    for bvar in BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM \
                FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS; do
        unset "$bvar" 2>/dev/null || true
    done

    echo "job=$SLURM_JOB_ID mode=tune partition=${SLURM_JOB_PARTITION:-unset} profile=$profile allocated_cpus=$allocated_cpus placement=$PINNED_PLACEMENT checkout=$checkout out=$tune_out CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS"

    local -a sweep_args=(
        --grid "$grid_arg"
        --profile "$profile"
        --checkout "$fork_checkout"
        --upstream "$upstream_checkout"
        --out "$tune_out"
    )
    if [[ $# -gt 0 ]]; then
        sweep_args+=("$@")
    fi

    evo2_check_power_state "$host_root" "pre-record"
    local t0 rc=0
    t0=$(date +%s)
    "$python_bin" "$checkout/scripts/tune_sweep.py" "${sweep_args[@]}" || rc=$?
    echo "tune_sweep: rc=$rc wall=$(( $(date +%s) - t0 ))s out=$tune_out"

    if ! (evo2_check_power_state "$host_root" "post"); then
        echo "ERROR: post-measurement power drift detected after tune_sweep.py (job=$SLURM_JOB_ID); discard $tune_out" >&2
        exit 2
    fi

    if [[ $rc -eq 0 ]]; then
        "$python_bin" "$checkout/scripts/tune_analyze.py" "$tune_out" --json "$tune_out/analysis.json" > "$tune_out/analysis.txt"
        echo "tune_analyze: wrote $tune_out/analysis.txt and $tune_out/analysis.json"
    fi

    exit "$rc"
}

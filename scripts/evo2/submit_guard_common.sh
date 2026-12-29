#!/usr/bin/env bash
# Shared cell-planning, preflight guard and runtime chain-stop helper for evo2 submit scripts.
# Sourced by:
#   - scripts/evo2/submit_gemm_nano_gate_438.sh
#   - scripts/evo2/submit_qr_rebaseline_82.sh
#   - scripts/evo2/submit_svd_thin_271.sh
#   - scripts/evo2/submit_p281_438.sh
#   - scripts/evo2/submit_gevd.sh
#   - scripts/evo2/submit_p239_2_gevd.sh
#   - scripts/evo2/common.sh (and therefore every per-cell sbatch wrapper)

# Populate PLANNED_CELLS and EXISTING_BUILD_JID from the caller's CELL_IDS array and jobs.tsv.
# Applies identically to --dry-run and --submit so the guard and sbatch --test-only see the
# exact same planned cells.
evo2_plan_cells() {
    local jobs_tsv=$1
    local cell_arg=$2
    local submit_all=$3
    local allow_batch=$4
    local plan_tsv=$5

    PLANNED_CELLS=()
    EXISTING_BUILD_JID=""
    if [[ -f "$jobs_tsv" ]]; then
        EXISTING_BUILD_JID=$(awk -F'\t' '$1=="build-verify" {jid=$3} END {print jid}' "$jobs_tsv")
    fi

    if [[ -n "$cell_arg" ]]; then
        local found_cell=0
        local cid
        for cid in "${CELL_IDS[@]}"; do
            if [[ "$cid" == "$cell_arg" ]]; then
                found_cell=1
                break
            fi
        done
        [[ $found_cell -eq 1 ]] || { echo "ERROR: unknown --cell '$cell_arg'" >&2; exit 2; }
        PLANNED_CELLS=("$cell_arg")
    else
        local cid
        for cid in "${CELL_IDS[@]}"; do
            if [[ -f "$jobs_tsv" ]] && awk -F'\t' -v c="$cid" '$1=="cell" && $2==c {found=1} END {exit !found}' "$jobs_tsv"; then
                continue
            fi
            PLANNED_CELLS+=("$cid")
            if [[ $allow_batch -eq 0 && $submit_all -eq 0 ]]; then
                break
            fi
        done
    fi
    [[ ${#PLANNED_CELLS[@]} -gt 0 ]] || {
        echo "ERROR: no remaining unsubmitted cells in $plan_tsv" >&2
        exit 2
    }
}

# Unconditionally invoke scripts/submit/evo2_submit_guard.py check before ANY sbatch
# (including sbatch --test-only) with the real planned-cell count and jobs.tsv ledger.
evo2_run_submit_guard() {
    local python_bin=$1
    local guard_script=$2
    local partition=$3
    local walltime=$4
    local job_count=$5
    local jobs_tsv=$6
    local partition_time_limit=$7
    local scontrol_output=$8
    local after_row=$9
    local allow_batch=${10}
    local init_campaign=${11}

    local -a guard_args=(
        check
        --partition "$partition"
        --time "$walltime"
        --job-count "$job_count"
        --jobs-tsv "$jobs_tsv"
    )
    [[ -n "$partition_time_limit" ]] && guard_args+=(--partition-time-limit "$partition_time_limit")
    [[ -n "$scontrol_output" ]] && guard_args+=(--scontrol-output "$scontrol_output")
    [[ -n "$after_row" ]] && guard_args+=(--after-row "$after_row")
    [[ "$allow_batch" -eq 1 ]] && guard_args+=(--allow-batch)
    [[ "$init_campaign" -eq 1 ]] && guard_args+=(--init-campaign)

    "$python_bin" "$guard_script" "${guard_args[@]}"
}

# Print the `--export` fragment that points a per-cell sbatch job at its campaign jobs.tsv.
evo2_chain_export_fragment() {
    local jobs_tsv=$1
    [[ -n "$jobs_tsv" ]] || return 0
    case "$jobs_tsv" in
        *,*|*[[:space:]]*)
            echo "ERROR: jobs.tsv path must not contain commas or whitespace: $jobs_tsv" >&2
            return 2
            ;;
    esac
    printf 'EVO2_CHAIN_JOBS_TSV=%s' "$jobs_tsv"
}

# Runtime chain-stop guard (owner instruction 2026-12-29 10:15 JST).
#
# Cells are submitted up front as an afterany chain, so the "a cell that fails twice for
# the same reason stops the chain" rule has to act when a cell finishes, not at submit time.
# Each per-cell sbatch wrapper sources common.sh, which calls evo2_chain_guard_init. On a
# non-zero exit the trap records `<exit code> + normalized one-line reason` in
# `<jobs.tsv>.failures.tsv` next to jobs.tsv. If the immediately preceding cell in jobs.tsv
# failed with the same signature, it scancels every remaining downstream job id recorded in
# jobs.tsv and appends `# chain stopped: repeat failure ...` to jobs.tsv. A clean exit 0
# records nothing and never cancels anything; a different failure only records its own
# signature.

evo2_chain_failures_tsv() {
    printf '%s.failures.tsv' "$1"
}

evo2_chain_normalize_reason() {
    local raw=${1:-}
    raw=$(printf '%s\n' "$raw" | sed -E 's/\x1B\[[0-9;]*[A-Za-z]//g' | tr -s '[:space:]' ' ' | sed -E 's/^ //; s/ $//')
    raw=$(printf '%s' "$raw" | sed -E 's/(job|job_id|jobid|j)=?[0-9]+/\1=<id>/g; s/-j[0-9]+/-j<id>/g; s#/[^[:space:]]+#<path>#g; s/[0-9]+/<N>/g')
    [[ -n "$raw" ]] || return 0
    printf '%s' "${raw:0:240}"
}

# Install the runtime guard once per wrapper. With no EVO2_CHAIN_JOBS_TSV (manual sbatch,
# dry-run, or a non-campaign job) this is a no-op. Stderr is teed live to the original stream
# while a copy is kept for extracting the last error line at exit.
evo2_chain_guard_init() {
    [[ -n "${EVO2_CHAIN_JOBS_TSV:-}" ]] || return 0
    [[ "${EVO2_CHAIN_GUARD_INSTALLED:-0}" == "1" ]] && return 0
    EVO2_CHAIN_GUARD_INSTALLED=1
    local tmpdir=${TMPDIR:-/tmp}
    EVO2_CHAIN_STDERR_FILE=$(mktemp "$tmpdir/evo2-chain-stderr.XXXXXX") || {
        EVO2_CHAIN_GUARD_INSTALLED=0
        return 0
    }
    exec 3>&2
    exec 2> >(tee "$EVO2_CHAIN_STDERR_FILE" >&3)
    EVO2_CHAIN_TEE_PID=$!
    trap 'evo2_chain_guard_exit $?' EXIT
}

# Emit prev=<job id> followed by next=<job id> for every remaining downstream row in jobs.tsv.
# Fails (non-zero) when jobs.tsv has no job-id column or does not contain the current job id.
evo2_chain_jobs_neighbors() {
    local jobs_tsv=$1 current_jid=$2
    awk -F'\t' -v cur="$current_jid" '
        function trim(s) { gsub(/^[ \t\r]+|[ \t\r]+$/, "", s); return s }
        BEGIN { header_seen=0; job_col=0; found=0; n=0 }
        /^[[:space:]]*#/ { next }
        /^[[:space:]]*$/ { next }
        {
            if (!header_seen) {
                header_seen=1
                for (i=1; i<=NF; i++) {
                    h=tolower(trim($i))
                    if (h=="job_id" || h=="sbatch_job_id" || h=="slurm_job_id") { job_col=i; break }
                }
                if (!job_col) exit 3
                next
            }
            n++
            jid=trim($job_col)
            row_jid[n]=jid
            if (jid==cur && !found) { found=1; cur_idx=n }
        }
        END {
            if (!found) exit 4
            print "prev=" ((cur_idx>1) ? row_jid[cur_idx-1] : "")
            for (i=cur_idx+1; i<=n; i++) {
                if (row_jid[i] != "" && row_jid[i] != "-" && row_jid[i] != "none") {
                    print "next=" row_jid[i]
                }
            }
        }
    ' "$jobs_tsv"
}

evo2_chain_record_failure() {
    local failures=$1 jid=$2 rc=$3 reason=$4
    if [[ ! -s "$failures" ]]; then
        printf 'job_id\texit_code\treason\n' > "$failures" || return 1
    fi
    if awk -F'\t' -v j="$jid" '$1==j {found=1} END {exit !found}' "$failures"; then
        return 0
    fi
    local one_line=${reason//$'\t'/ }
    one_line=${one_line//$'\n'/ }
    printf '%s\t%s\t%s\n' "$jid" "$rc" "$one_line" >> "$failures"
}

evo2_chain_lookup_failure() {
    local failures=$1 jid=$2
    [[ -n "$jid" && -s "$failures" ]] || return 1
    awk -F'\t' -v j="$jid" '
        $1==j { rc=$2; reason=$3; found=1 }
        END { if (found) { print rc "\t" reason; exit 0 } exit 1 }
    ' "$failures"
}

evo2_chain_note_stopped() {
    local jobs_tsv=$1 jid=$2 prev=$3 reason=$4
    shift 4
    local next_list="$*"
    local failed_list=${EVO2_CHAIN_SCANCEL_FAILED:-}
    if [[ -s "$jobs_tsv" && -n "$(tail -c 1 "$jobs_tsv")" ]]; then
        printf '\n' >> "$jobs_tsv"
    fi
    if [[ -n "$failed_list" ]]; then
        printf '# chain stopped: repeat failure job=%s prev=%s next=%s scancel_failed=%s reason=%s\n' \
            "$jid" "$prev" "${next_list:-none}" "$failed_list" "$reason" >> "$jobs_tsv"
    else
        printf '# chain stopped: repeat failure job=%s prev=%s next=%s reason=%s\n' \
            "$jid" "$prev" "${next_list:-none}" "$reason" >> "$jobs_tsv"
    fi
}

evo2_chain_handle_failure() {
    local rc=$1 reason=$2
    local jobs_tsv=${EVO2_CHAIN_JOBS_TSV:-}
    [[ -n "$jobs_tsv" && -f "$jobs_tsv" ]] || return 0
    local jid=${SLURM_JOB_ID:-}
    [[ -n "$jid" ]] || return 0

    local neighbors
    if ! neighbors=$(evo2_chain_jobs_neighbors "$jobs_tsv" "$jid" 2>/dev/null); then
        echo "evo2 chain: cannot locate job $jid in $jobs_tsv; chain stop skipped" >&2
        return 0
    fi
    local prev="" line
    local -a next_jids=()
    while IFS= read -r line; do
        case "$line" in
            prev=*) prev=${line#prev=} ;;
            next=*) next_jids+=("${line#next=}") ;;
        esac
    done <<< "$neighbors"

    local failures
    failures=$(evo2_chain_failures_tsv "$jobs_tsv")
    evo2_chain_record_failure "$failures" "$jid" "$rc" "$reason" || true

    local prev_sig="" prev_rc="" prev_reason=""
    if [[ -n "$prev" ]]; then
        if prev_sig=$(evo2_chain_lookup_failure "$failures" "$prev"); then
            prev_rc=${prev_sig%%$'\t'*}
            prev_reason=${prev_sig#*$'\t'}
        fi
    fi
    if [[ -n "$prev" && "$prev_rc" == "$rc" && "$prev_reason" == "$reason" && "$reason" != "(no error output)" ]]; then
        local -a cancelled=()
        local -a scancel_failed=()
        local next_jid
        for next_jid in ${next_jids[@]+"${next_jids[@]}"}; do
            if "${EVO2_CHAIN_SCANCEL:-scancel}" "$next_jid" >/dev/null 2>&1; then
                cancelled+=("$next_jid")
            else
                scancel_failed+=("$next_jid")
            fi
        done
        EVO2_CHAIN_SCANCEL_FAILED="${scancel_failed[*]:-}"
        evo2_chain_note_stopped "$jobs_tsv" "$jid" "$prev" "$reason" ${cancelled[@]+"${cancelled[@]}"}
        unset EVO2_CHAIN_SCANCEL_FAILED
        echo "evo2 chain: chain stopped: repeat failure job=$jid prev=$prev reason=$reason" >&2
    fi
    return 0
}

evo2_chain_guard_exit() {
    local rc=$1
    trap - EXIT
    if [[ -n "${EVO2_CHAIN_TEE_PID:-}" ]]; then
        exec 2>&3
        exec 3>&-
        local i
        for i in $(seq 1 20); do
            kill -0 "$EVO2_CHAIN_TEE_PID" 2>/dev/null || break
            sleep 0.05
        done
    fi
    if [[ $rc -ne 0 ]]; then
        local reason=""
        if [[ -n "${EVO2_CHAIN_STDERR_FILE:-}" && -r "$EVO2_CHAIN_STDERR_FILE" ]]; then
            reason=$(awk 'NF { line=$0 } END { print line }' "$EVO2_CHAIN_STDERR_FILE" 2>/dev/null || true)
        fi
        reason=$(evo2_chain_normalize_reason "$reason")
        [[ -n "$reason" ]] || reason="(no error output)"
        evo2_chain_handle_failure "$rc" "$reason"
    fi
    rm -f "${EVO2_CHAIN_STDERR_FILE:-}" 2>/dev/null || true
    return 0
}

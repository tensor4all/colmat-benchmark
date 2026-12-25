#!/usr/bin/env bash
# Shared cell-planning and preflight guard helper for per-cell evo2 submit shell scripts.
# Sourced by:
#   - scripts/evo2/submit_gemm_nano_gate_438.sh
#   - scripts/evo2/submit_qr_rebaseline_82.sh
#   - scripts/evo2/submit_svd_thin_271.sh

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

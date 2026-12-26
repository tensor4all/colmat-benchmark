#!/usr/bin/env bash
# Submit p281.5 full-matmul before/after cells on evo2.
# Usage: bash submit_p281_5.sh --work-root "$HOME/work/p281.5" [--dry-run|--submit]
# Every cell is one sbatch --exclusive perf job. --dry-run only runs sbatch --test-only.
set -euo pipefail

MODE="dry-run"
ROOT="${HOME}/work/p281.5"
while [[ $# -gt 0 ]]; do
    case "$1" in
        --work-root) ROOT="$2"; shift 2 ;;
        --dry-run) MODE="dry-run"; shift ;;
        --submit) MODE="submit"; shift ;;
        *) echo "ERROR: unknown option $1" >&2; exit 2 ;;
    esac
done

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SCRIPT="$SCRIPT_DIR/run.sbatch"
HARNESS="$ROOT/harness"
[[ -x "$SCRIPT" ]] || chmod +x "$SCRIPT"
[[ -d "$HARNESS" ]] || { echo "ERROR: harness not found: $HARNESS" >&2; exit 2; }
mkdir -p "$ROOT/logs"
JOBS_TSV="$ROOT/jobs.tsv"
if [[ "$MODE" == "submit" && ! -s "$JOBS_TSV" ]]; then
    printf 'cell\tsuite\tvendor\tthreads\tdtypes\tregimes\tbefore_sha\tafter_sha\tsbatch_job_id\tdependency\ttime_limit\n' > "$JOBS_TSV"
fi

BEFORE_SHA=7b9ad9af145a9ee61eff22def10fdc9453562398
AFTER_SHA=8b04bff659eb62fd895f97126b6db6ca30f26ef3
# docs/benchmark-set.md puts only `small` (colmat-kernels) in the evo2 set; the suite
# declares all four dtypes at 1/4/8/16T and the three AMD vendor arms.
DTYPES=f64,c64,f32,c32

prev=""
for spec in \
    "colmat-kernels gemm-small,gemm-mid,gemm-tall,gemm-wide 00:55:00 mkl 1 4 8 16" \
    "colmat-kernels gemm-small,gemm-mid,gemm-tall,gemm-wide 00:55:00 openblas 1 4 8 16" \
    "colmat-kernels gemm-small,gemm-mid,gemm-tall,gemm-wide 00:55:00 aocl 1 4 8 16"; do
    read -r suite regimes tlimit vendor threads_list <<< "$spec"
    if [[ "$suite" == "colmat-kernels" ]]; then short=small; else short=large; fi
    [[ "$suite" == "colmat-kernels" ]] || { echo "ERROR: unsupported suite $suite" >&2; exit 2; }
    for threads in $threads_list; do
        cell="${short}-${vendor}-${threads}t"
        # Slurm splits --export on commas, so encode comma-separated lists with '+'.
        dtypes_env=${DTYPES//,/+}
        regimes_env=${regimes//,/+}
        opts=(
            --parsable -p perf -t "$tlimit"
            --job-name="p281.5-${cell}"
            --chdir="$HARNESS"
            --output="$ROOT/logs/${cell}-%j.out"
            --export="ALL,P281_WORK_ROOT=${ROOT},P281_SUITE=${suite},P281_VENDOR=${vendor},P281_THREADS=${threads},P281_DTYPES=${dtypes_env},P281_REGIMES=${regimes_env},P281_BEFORE_SHA=${BEFORE_SHA},P281_AFTER_SHA=${AFTER_SHA}"
        )
        if [[ "$MODE" == "dry-run" ]]; then
            out=$(sbatch --test-only "${opts[@]}" "$SCRIPT" 2>&1) || { echo "ERROR: dry run failed for $cell: $out" >&2; exit 2; }
            echo "dry_run cell=$cell $out"
            continue
        fi
        out=$(sbatch --test-only "${opts[@]}" "$SCRIPT" 2>&1) || { echo "ERROR: dry run failed for $cell: $out" >&2; exit 2; }
        echo "dry_run cell=$cell $out"
        dep=""
        submit_opts=("${opts[@]}")
        if [[ -n "$prev" ]]; then
            submit_opts+=(--dependency="afterany:${prev}")
            dep="afterany:${prev}"
        fi
        jid=$(sbatch "${submit_opts[@]}" "$SCRIPT")
        jid=${jid%%;*}
        [[ "$jid" =~ ^[0-9]+$ ]] || { echo "ERROR: invalid job id '$jid' for $cell" >&2; exit 2; }
        printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
            "$cell" "$suite" "$vendor" "$threads" "$DTYPES" "$regimes" "$BEFORE_SHA" "$AFTER_SHA" "$jid" "${dep:-none}" "$tlimit" >> "$JOBS_TSV"
        echo "submitted cell=$cell job_id=$jid dependency=${dep:-none}"
        prev="$jid"
    done
done

#!/usr/bin/env bash
#SBATCH --partition=perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --mem=29000M
#SBATCH -t 00:20:00
# p465.3 / p1180.1 short-section probe on evo2: two colmat-rs bisect branches
# differing only in the threadteam pin (165e24d two-level sections from 12T vs
# 1454351 all flat), 9 process sets alternating the two branches. Each process
# set runs 12T pinned to 0-11 and 16T pinned to 0-15; the cpus line must show
# exactly 12/16 distinct CPUs (repeated = oversubscribed, discard).
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-${P465_WORK_ROOT:-$HOME/work/p465.3-colmat531-sections}}"

ROOT=${P465_WORK_ROOT:-$PWD}
HARNESS=${P465_HARNESS:-$ROOT/harness}
ARMS="$ROOT/arms.tsv"
OUT_ROOT="$ROOT/results"
RUNS_TSV="$OUT_ROOT/runs-${SLURM_JOB_ID:-manual}.tsv"

source "$HARNESS/scripts/evo2/common.sh"
evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / before
allocated_cpus=$(evo2_read_allocated_cpus /)
echo "p465.3-sections job init: job=${SLURM_JOB_ID:-unset} host=$(hostname) nproc=$(nproc) allocated_cpus=$allocated_cpus"

declare -A BIN=()
while IFS=$'\t' read -r arm branch commit tt ver bin sha; do
    [[ "$arm" == "arm" ]] && continue
    [[ -n "$arm" ]] || continue
    [[ -x "$ROOT/$bin" ]] || { echo "ERROR: binary missing: $ROOT/$bin" >&2; exit 2; }
    got=$(sha256sum "$ROOT/$bin" | cut -d' ' -f1)
    [[ "$got" == "$sha" ]] || { echo "ERROR: $arm binary sha256 $got != $sha" >&2; exit 2; }
    BIN[$arm]="$ROOT/$bin"
done < "$ARMS"
[[ ${#BIN[@]} -eq 2 ]] || { echo "ERROR: expected 2 arms, got ${#BIN[@]}" >&2; exit 2; }

mkdir -p "$OUT_ROOT"
printf 'set\tarm\tthreads\tcpus\tstatus\n' > "$RUNS_TSV"
discards=0
for set in $(seq 1 9); do
    evo2_check_power_state / before
    evo2_idle_gate "$HARNESS" "$allocated_cpus" python3
    if (( set % 2 == 1 )); then
        order=(165e24d 1454351)
    else
        order=(1454351 165e24d)
    fi
    echo "p465.3-sections set=$set order: ${order[*]}"
    for arm in "${order[@]}"; do
        for t in 12 16; do
            if [[ "$t" == "12" ]]; then cpus="0-11"; else cpus="0-15"; fi
            out="$OUT_ROOT/$arm/set${set}-threads${t}.txt"
            mkdir -p "$OUT_ROOT/$arm"
            taskset -c "$cpus" timeout 180 "${BIN[$arm]}" --threads "$t" > "$out" 2>&1 || {
                rc=$?
                echo "ERROR: $arm set=$set threads=$t failed rc=$rc (see $out)" >&2
                exit "$rc"
            }
            line=$(grep -m1 '^cpus threads=' "$out" || true)
            if msg=$(python3 "$ROOT/check_cpus.py" "$t" "$cpus" "$line"); then
                status=ok
                echo "p465.3-sections arm=$arm set=$set threads=$t cpus=${msg#ok }"
            else
                status=discard
                discards=$((discards + 1))
                echo "WARNING: p465.3-sections arm=$arm set=$set threads=$t $msg" >&2
            fi
            printf '%s\t%s\t%s\t%s\t%s\n' "$set" "$arm" "$t" "$line" "$status" >> "$RUNS_TSV"
        done
    done
    evo2_check_power_state / after
done
evo2_idle_gate "$HARNESS" "$allocated_cpus" python3
evo2_check_power_state / after
echo "p465.3-sections job done: job=${SLURM_JOB_ID:-unset} discards=$discards"
if [[ "$discards" -ne 0 ]]; then
    echo "ERROR: $discards oversubscribed/discarded process-set invocation(s)" >&2
    exit 3
fi

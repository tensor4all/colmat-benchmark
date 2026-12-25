#!/bin/bash
#SBATCH --job-name=gemm-x86-37-n1536
#SBATCH --partition=F2fat
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --exclusive
#SBATCH --time=0:12:00
#SBATCH --cpus-per-task=112
#SBATCH --output=/home/k0156/k015600/work/gemm-multinode-20261221/logs/gemm-x86-37-n1536.%j.out
#
# ohtaka submission for t4a-private-gemm-x86#37, repeat of job 3270965
# (rev 13bb8a37824e28347d40e826bce24b8f451f689d): one F2fat node, AVX-512 only,
# --exclusive, the same binary and flags, and only the N=1536 pair (one-node per-node
# and shared, 28 threads = all threads of one node). No 2048, no 112T sweep.
# The owner approved at most 0.2 node-h (0:12 on one node).
# --cpus-per-task from `sinfo -p F2fat -o '%c' -h` = 112 (same as job 3270965's -c 112).

grep -q avx512f /proc/cpuinfo || { echo "no avx512f on this node"; exit 2; }

set -u

export PATH="$HOME/venv-cb143/bin:$HOME/.cargo/bin:/usr/bin:/bin:$PATH"
PY="$HOME/venv-cb143/bin/python3"
ROOT="$HOME/work/gemm-multinode-20261221"
CO="$ROOT/checkout"
export CARGO_TARGET_DIR="$ROOT/target"
BIN="$CARGO_TARGET_DIR/release/examples/multi_node_gemm"
OUT="$ROOT/measurement-${SLURM_JOB_ID:-nojob}"
EXPECTED_SHA="13bb8a37824e28347d40e826bce24b8f451f689d"

mkdir -p "$OUT" "$ROOT/logs"

echo "=== JOB FACTS ==="
echo "job_id=${SLURM_JOB_ID:-none} partition=${SLURM_JOB_PARTITION:-none} host=$(hostname) start=$(date -Is)"
echo "nproc=$(nproc) nproc_all=$(nproc --all)"
grep '^Cpus_allowed_list:' /proc/self/status || true
echo "python=$PY ($("$PY" --version 2>&1))"
echo "rustc=$(command -v rustc) ($(rustc --version 2>&1))"

echo "=== CHECKOUT & BINARY INTEGRITY ==="
ACTUAL_SHA=$(git -C "$CO" rev-parse HEAD)
DIRTY_COUNT=$(git -C "$CO" status --porcelain | wc -l)
echo "checkout_sha=$ACTUAL_SHA expected_sha=$EXPECTED_SHA dirty=$DIRTY_COUNT"
if [ "$ACTUAL_SHA" != "$EXPECTED_SHA" ] || [ "$DIRTY_COUNT" -ne 0 ]; then
    echo "ERROR: checkout SHA or cleanliness mismatch" >&2
    exit 2
fi
if [ ! -x "$BIN" ]; then
    echo "ERROR: pre-built binary missing at $BIN" >&2
    exit 2
fi
sha256sum "$BIN"

wait_load_gate() {
    local budget=${1:-600} deadline load1
    deadline=$(( $(date +%s) + budget ))
    while :; do
        load1=$(awk '{print $1}' /proc/loadavg)
        echo "load1=$load1 at $(date -Is)"
        if awk -v l="$load1" 'BEGIN { exit !(l < 0.5) }'; then
            return 0
        fi
        if [ "$(date +%s)" -ge "$deadline" ]; then
            echo "GUARD_REFUSED: 1-minute loadavg $load1 >= 0.5 after ${budget}s wait on exclusive node" >&2
            return 2
        fi
        sleep 10
    done
}

echo "=== LOAD GATE BEFORE ==="
wait_load_gate 600 || exit 2

echo "=== REPEAT #37: one-node per-node+shared N=1536, 7 INTERLEAVED TRIALS ==="
# Same binary, flags and result layout as job 3270965; run_gemm_cells_rerun1536.py keeps only
# the one-node per-node/shared pair, and --sizes 1536 keeps only N=1536.
# Note: c18fat nodes expose intel_pstate/no_turbo=0 (turbo on, root-owned; unprivileged Slurm
# jobs cannot disable it, matching ohtaka-fat precedent in cb170-ops/run.sbatch). We record the
# full power_state, mark diagnostic_only=true, and report MHz=unrecorded alongside observed cur_freq_mhz.
"$PY" "$ROOT/ops/run_gemm_cells_rerun1536.py" \
    --binary "$BIN" \
    --sha "$ACTUAL_SHA" \
    --out "$OUT" \
    --sizes 1536 \
    --trials 7 \
    --allow-power-refusal
meas_rc=$?
echo "meas_rc=$meas_rc end=$(date -Is)"
exit "$meas_rc"

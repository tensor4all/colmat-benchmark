#!/bin/bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:10:00
set -euo pipefail

DRY=0
if [[ "${1:-}" == --dry-run ]]; then DRY=1; shift; fi

WORK_ROOT="${1:?usage: cell.sbatch [--dry-run] WORK_ROOT DTYPE N}"
DTYPE="${2:?usage: cell.sbatch [--dry-run] WORK_ROOT DTYPE N}"
N="${3:?usage: cell.sbatch [--dry-run] WORK_ROOT DTYPE N}"
COLMAT_SHA="54ab1f080431b31f670b0c3ee62e0d9bdc46dee3"

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES

source "$WORK_ROOT/scripts/common.sh"

if (( DRY )); then
    evo2_check_host_cpu /
    evo2_check_power_state / pre
    test "$(git -C "$WORK_ROOT/colmat-rs" rev-parse HEAD)" = "$COLMAT_SHA"
    grep -q "colmat_sha=${COLMAT_SHA}" "$WORK_ROOT/correctness-passed.stamp"
    for b in pfaffian-colmat-probe-default pfaffian-colmat-probe-x86v4 pfaffian-mvmc-probe fortran-runner; do
        test -x "$WORK_ROOT/bin/$b"
    done
    test -s "$WORK_ROOT/matrices/n${N}-${DTYPE}.bin"
    python3 -I -c 'import ast, sys; ast.parse(open(sys.argv[1]).read())' "$WORK_ROOT/harness/run_cell.py"
    python3 -I -c 'import ast, sys; ast.parse(open(sys.argv[1]).read())' "$WORK_ROOT/scripts/idle_cpus.py"
    echo "dry-run ok: kind=cell dtype=$DTYPE n=$N colmat_sha=$COLMAT_SHA host=$(hostname)"
    exit 0
fi

evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / pre

echo "=== cell job=${SLURM_JOB_ID} host=$(hostname) nproc=$(nproc) dtype=${DTYPE} n=${N} ==="
rc=0
python3 "$WORK_ROOT/harness/run_cell.py" "$WORK_ROOT" "$WORK_ROOT/scripts/idle_cpus.py" "$DTYPE" "$N" || rc=$?

evo2_check_power_state / post
exit "$rc"

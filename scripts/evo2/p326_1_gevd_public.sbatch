#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:30:00
# One p326.1 public-API GEVD action per exclusive evo2 perf job: either the
# release builds of driver-bench/gevd at the base and head revisions of
# colmat-rs#503 (followed by verify-only checks), or one (dtype, n, threads)
# cell recorded by driver-bench/gevd/record_public.py.
set -euo pipefail

export PATH="$HOME/.cargo/bin:$HOME/.local/bin:$PATH"
export CARGO_BUILD_JOBS=4

ACTION=${GEVD_ACTION:?GEVD_ACTION is required}
WORK_DIR=${GEVD_WORK_DIR:?GEVD_WORK_DIR is required}
HARNESS_DIR=${GEVD_HARNESS_DIR:?GEVD_HARNESS_DIR is required}

source "$HARNESS_DIR/scripts/evo2/common.sh"

evo2_check_slurm_and_partition perf ""
evo2_check_host_cpu /
evo2_check_power_state / before

profile=$(evo2_detect_profile /)
allocated_cpus=$(evo2_read_allocated_cpus /)
harness_rev=$(git -C "$HARNESS_DIR" rev-parse HEAD 2>/dev/null || echo unknown)
echo "p326.1 gevd public job init: job=${SLURM_JOB_ID:-unset} action=$ACTION profile=$profile allocated_cpus=$allocated_cpus nproc=$(nproc) host=$(hostname) harness_rev=$harness_rev"

mkdir -p "$WORK_DIR/bin" "$WORK_DIR/results" "$WORK_DIR/logs" "$WORK_DIR/failed-evidence"

if [[ "$ACTION" == "build" ]]; then
    BASE_SHA=${GEVD_BASE_SHA:?GEVD_BASE_SHA is required}
    HEAD_SHA=${GEVD_HEAD_SHA:?GEVD_HEAD_SHA is required}
    for role in base head; do
        if [[ "$role" == "base" ]]; then
            sha=$BASE_SHA
        else
            sha=$HEAD_SHA
        fi
        build_dir="$WORK_DIR/build-$role"
        target_dir="$WORK_DIR/target-$role"
        rm -rf "$build_dir"
        mkdir -p "$build_dir/driver-bench"
        cp -a "$HARNESS_DIR/driver-bench/gevd" "$build_dir/driver-bench/gevd"
        cp "$HARNESS_DIR/driver-bench/build.rs" "$HARNESS_DIR/driver-bench/common.rs" "$build_dir/driver-bench/"
        cp -a "$HARNESS_DIR/next-probes" "$build_dir/next-probes"
        python3 - "$build_dir/driver-bench/gevd/Cargo.toml" "$sha" <<'PY'
import pathlib, re, sys
path = pathlib.Path(sys.argv[1])
sha = sys.argv[2]
text = path.read_text()
new, n = re.subn(r'(?m)^(colmat = \{ git = "https://github.com/tensor4all/colmat-rs", rev = ")[0-9a-f]{40}(")', r'\g<1>' + sha + r'\g<2>', text)
if n != 1:
    raise SystemExit(f"expected one colmat git rev in {path}, patched {n}")
path.write_text(new)
PY
        cargo build --release \
            --manifest-path "$build_dir/driver-bench/gevd/Cargo.toml" \
            --target-dir "$target_dir"
        bin="$target_dir/release/driver-bench-gevd"
        version=$("$bin" --version)
        echo "built $role: $version"
        case "$version" in
            *"$sha"*) ;;
            *) echo "ERROR: $role binary reports '$version', expected sha $sha" >&2; exit 2 ;;
        esac
        grep -E 'source = "git\+https://github.com/tensor4all/colmat-rs' "$build_dir/driver-bench/gevd/Cargo.lock"
        for check in "f64 384 1 64" "f64 512 1 64" "f64 384 16 64"; do
            # shellcheck disable=SC2086
            "$bin" $check --verify-only > "$WORK_DIR/logs/verify-$role-${check// /-}.jsonl"
        done
        cp "$bin" "$WORK_DIR/bin/gevd-$role"
        sha256sum "$WORK_DIR/bin/gevd-$role"
    done
    exit 0
fi

[[ "$ACTION" == "cell" ]] || { echo "ERROR: unknown GEVD_ACTION=$ACTION" >&2; exit 2; }
FMT=${GEVD_FMT:?GEVD_FMT is required}
N=${GEVD_N:?GEVD_N is required}
THREADS=${GEVD_THREADS:?GEVD_THREADS is required}
BASE_SHA=${GEVD_BASE_SHA:?GEVD_BASE_SHA is required}
HEAD_SHA=${GEVD_HEAD_SHA:?GEVD_HEAD_SHA is required}
BASE_BIN="$WORK_DIR/bin/gevd-base"
HEAD_BIN="$WORK_DIR/bin/gevd-head"
[[ -x "$BASE_BIN" && -x "$HEAD_BIN" ]] || { echo "ERROR: base/head binary missing" >&2; exit 2; }
PYTHON_BIN=/home/shinaoka/work/colmat-evo2-weekly-20261221/venv/bin/python
export PYTHONPATH=/home/shinaoka/work/colmat-evo2-weekly-20261221/toolkit${PYTHONPATH:+:$PYTHONPATH}

evo2_idle_gate "$HARNESS_DIR" "$allocated_cpus" python3

rc=0
"$PYTHON_BIN" "$HARNESS_DIR/driver-bench/gevd/record_public.py" \
    "$BASE_BIN" "$HEAD_BIN" "$BASE_SHA" "$HEAD_SHA" \
    "$WORK_DIR/results" "$FMT" "$N" "$THREADS" 64 || rc=$?
echo "p326.1 gevd public cell: job=${SLURM_JOB_ID:-unset} fmt=$FMT n=$N threads=$THREADS rc=$rc"

post_ok=1
if ! (evo2_idle_gate "$HARNESS_DIR" "$allocated_cpus" python3); then
    post_ok=0
fi
if ! (evo2_check_power_state / after); then
    post_ok=0
fi
if [[ "$post_ok" -ne 1 ]]; then
    fail_dir="$WORK_DIR/failed-evidence/${SLURM_JOB_ID:-nojob}"
    mkdir -p "$fail_dir"
    if [[ -d "$WORK_DIR/results/${SLURM_JOB_ID:-nojob}" ]]; then
        mv "$WORK_DIR/results/${SLURM_JOB_ID:-nojob}" "$fail_dir/result"
    fi
    echo "ERROR: post-measurement idle/power drift after p326.1 gevd public job=${SLURM_JOB_ID:-unset}" >&2
    exit 2
fi
exit "$rc"

#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH --nice=10000
#SBATCH -t 00:30:00
# evo2 Slurm runner for one declared colmat-probe-grid/1 probe grid per job (#269, #271).
#
# Reuses scripts/evo2/common.sh fail-closed gates:
#   - SLURM_JOB_ID required (refuses runs outside Slurm, exit 2)
#   - Partition walltime ceiling enforced for `perf` (<= 60m, exit 2); pass `--partition=bench -t ...`
#     for longer sweeps (e.g. full T3-width-choice).
#   - Host CPU identity (Ryzen AI MAX+ 395), boost=0, scaling_max_freq=3000000, and
#     scaling_governor=performance checked via `evo2_check_power_state "$host_root" <phase>`
#     (TWO arguments: root, phase) at `pre`, `pre-probe`, and `post`.
#   - Idle gate on allocated CPUs runs when the declared grid has `idle_gate: required` (busy -> 75)
#     and is skipped ONLY when the declared grid explicitly sets `idle_gate: skip` (e.g. T1c).
#   - Results are written under `$HOME/work/<campaign>/` (default `$HOME/work/colmat-probes-evo2/`)
#     and never inside a worker slot directory (`*/projects/workers/*`).
#   - Captures allocated-CPU MHz snapshots (`evo2_cpu_freq_pre.json`, `evo2_cpu_freq_post.json`).
#
# Usage (from an evo host with SSH access to evo2; one grid per Slurm job):
#   ssh evo2 "cd \$HOME/work/colmat-probes/checkout && sbatch --parsable --chdir=\$HOME/work/colmat-probes/checkout scripts/evo2/probe.sbatch T3-width-choice"
#   ssh evo2 "cd \$HOME/work/colmat-probes/checkout && sbatch --parsable --partition=bench -t 04:00:00 --chdir=\$HOME/work/colmat-probes/checkout scripts/evo2/probe.sbatch benchmarks/probes/T1-team-sync.yaml"
# Legacy B2 usage: probe.sbatch scripts/probe_b2_stride.py benchmarks/probes/b2-stride/B2-trsm-upanel-234.yaml <out_dir>
set -euo pipefail

evo2_locate_common() {
    local dir
    for dir in \
        "${EVO2_SCRIPTS_DIR:-}" \
        "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)" \
        "$PWD/scripts/evo2" \
        "${SLURM_SUBMIT_DIR:+$SLURM_SUBMIT_DIR/scripts/evo2}"; do
        if [[ -n "$dir" && -r "$dir/common.sh" ]]; then
            printf '%s\n' "$dir/common.sh"
            return 0
        fi
    done
    echo "ERROR: cannot locate scripts/evo2/common.sh (submit with --chdir=<checkout> or set EVO2_SCRIPTS_DIR)" >&2
    exit 2
}

EVO2_COMMON_SH=$(evo2_locate_common)
# shellcheck source=scripts/evo2/common.sh
source "$EVO2_COMMON_SH"

evo2_run_probe_job() {
    if [[ $# -lt 3 ]]; then
        evo2_die "usage: probe.sbatch <probe_script> <grid_yaml> <out_dir> [-- <extra probe args>]"
    fi
    local probe_script=$1
    local grid_yaml=$2
    local out_dir=$3
    shift 3
    local -a extra_args=()
    if [[ $# -gt 0 ]]; then
        if [[ "$1" == "--" ]]; then
            shift
        fi
        extra_args=("$@")
    fi

    local arg
    for arg in "${extra_args[@]}"; do
        case "$arg" in
            --o|--o=*|--ou|--ou=*|--out|--out=*) evo2_die "pass out_dir positionally, not via --out" ;;
        esac
    done

    local checkout=${EVO2_CHECKOUT:-$PWD}
    [[ -d "$checkout" ]] || evo2_die "checkout directory does not exist: $checkout"
    checkout=$(realpath -- "$checkout")
    local home_real workers_real
    [[ "$out_dir" == /* ]] || out_dir="$checkout/$out_dir"
    out_dir=$(realpath -m -- "$out_dir")
    home_real=$(realpath -m -- "${HOME:-/nonexistent}")
    workers_real=$(realpath -m -- "$home_real/projects/workers")
    if [[ "$out_dir" == "$workers_real" || "$out_dir" == "$workers_real"/* ]]; then
        evo2_die "refusing out_dir inside a worker slot: $out_dir (workers root $workers_real)"
    fi
    if [[ "$out_dir" == */target/probes || "$out_dir" == */target/probes/* ]]; then
        evo2_die "refusing out_dir inside target/probes: $out_dir; pass a campaign result directory outside the checkout"
    fi

    local host_root=${EVO2_HOST_ROOT:-/}
    local python_bin=${EVO2_PYTHON:-python3}
    local mode="bench"
    if [[ "${SLURM_JOB_PARTITION:-}" == "perf" ]]; then
        mode="perf"
    fi

    echo "evo2 probe init: common_sh=$EVO2_COMMON_SH host_root=$host_root python=$python_bin script=$probe_script grid=$grid_yaml out=$out_dir"

    # 1. Fail-closed preflight checks (exact same guards as run.sbatch / perf.sbatch).
    evo2_check_slurm_and_partition "$mode" ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu "$host_root"
    evo2_check_power_state "$host_root" "pre"

    local profile
    profile=$(evo2_detect_profile "$host_root")
    local allocated_cpus
    allocated_cpus=$(evo2_read_allocated_cpus "$host_root")

    cd "$checkout" || evo2_die "cannot cd to checkout $checkout"
    [[ -r "$probe_script" ]] || evo2_die "probe script not found: $probe_script"
    [[ -r "$grid_yaml" ]] || evo2_die "probe grid YAML not found: $grid_yaml"

    evo2_resolve_placement "$checkout" "$profile" "$python_bin"
    export PINNED_RETRIES=${PINNED_RETRIES:-3}
    export PINNED_WAIT=${PINNED_WAIT:-30}
    export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-${EVO2_EVIDENCE_ROOT:-$checkout/failed-evidence}/$SLURM_JOB_ID}"
    mkdir -p "$PINNED_EVIDENCE_DIR" "$out_dir"

    # 2. Idle gate against allocated CPUs before building or timing.
    evo2_idle_gate "$checkout" "$allocated_cpus" "$python_bin"

    # 3. Build parallelism derived from allocation and clean build env (no -C target-cpu=native).
    local nproc_val
    nproc_val=$(evo2_trim "$(nproc)")
    [[ "$nproc_val" =~ ^[1-9][0-9]*$ ]] || evo2_die "invalid nproc output '$nproc_val'"
    export CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-$nproc_val}"
    unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES

    # 4. Re-verify power state immediately before running the probe.
    evo2_check_power_state "$host_root" "pre-run"

    echo "job=$SLURM_JOB_ID partition=${SLURM_JOB_PARTITION:-unset} profile=$profile allocated_cpus=$allocated_cpus placement=$PINNED_PLACEMENT checkout=$checkout out=$out_dir"

    local t0 rc=0
    t0=$(date +%s)
    "$python_bin" "$probe_script" \
        --grid "$grid_yaml" \
        --profile "$profile" \
        --out "$out_dir" \
        --slurm-job-id "$SLURM_JOB_ID" \
        "${extra_args[@]}" || rc=$?
    echo "probe: rc=$rc wall=$(( $(date +%s) - t0 ))s"

    # 5. Post-measurement power-state verification.
    if ! (evo2_check_power_state "$host_root" "post"); then
        echo "ERROR: post-measurement power drift detected after probe (job=$SLURM_JOB_ID); discard $out_dir" >&2
        exit 2
    fi

    exit "$rc"
}

evo2_probe_snapshot_cpu_mhz() {
    local host_root=$1
    local allocated_cpus=$2
    local phase=$3
    local out_json=$4
    local python_bin=$5

    "$python_bin" - "$host_root" "$allocated_cpus" "$phase" "$out_json" <<'PY'
import datetime as dt
import json
import pathlib
import sys

root = pathlib.Path(sys.argv[1])
alloc_spec = sys.argv[2]
phase = sys.argv[3]
out_path = pathlib.Path(sys.argv[4])

cpus = []
for part in alloc_spec.split(","):
    part = part.strip()
    if not part:
        continue
    if "-" in part:
        lo, hi = part.split("-", 1)
        cpus.extend(range(int(lo), int(hi) + 1))
    else:
        cpus.append(int(part))
cpus = sorted(set(cpus))

cpu_base = root / "sys" / "devices" / "system" / "cpu"
per_cpu = {}
cur_khz_vals = []
max_khz_vals = []

def _read_text(path: pathlib.Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8").strip()
    except OSError:
        return None

for c in cpus:
    cf = cpu_base / f"cpu{c}" / "cpufreq"
    cur_raw = _read_text(cf / "scaling_cur_freq") or _read_text(cf / "cpuinfo_cur_freq")
    max_raw = _read_text(cf / "scaling_max_freq")
    gov = _read_text(cf / "scaling_governor")
    boost = _read_text(cf / "boost")
    cur_khz = int(cur_raw) if cur_raw and cur_raw.isdigit() else None
    max_khz = int(max_raw) if max_raw and max_raw.isdigit() else None
    if cur_khz is not None:
        cur_khz_vals.append(cur_khz)
    if max_khz is not None:
        max_khz_vals.append(max_khz)
    per_cpu[str(c)] = {
        "cur_khz": cur_khz,
        "cur_mhz": round(cur_khz / 1000.0, 3) if cur_khz is not None else None,
        "max_khz": max_khz,
        "max_mhz": round(max_khz / 1000.0, 3) if max_khz is not None else None,
        "governor": gov,
        "boost": boost,
    }

payload = {
    "phase": phase,
    "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
    "allocated_cpus": cpus,
    "cur_mhz_min": round(min(cur_khz_vals) / 1000.0, 3) if cur_khz_vals else None,
    "cur_mhz_max": round(max(cur_khz_vals) / 1000.0, 3) if cur_khz_vals else None,
    "max_mhz_min": round(min(max_khz_vals) / 1000.0, 3) if max_khz_vals else None,
    "max_mhz_max": round(max(max_khz_vals) / 1000.0, 3) if max_khz_vals else None,
    "per_cpu": per_cpu,
}
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
print(
    f"evo2 cpu mhz ({phase}): cpus={alloc_spec} "
    f"cur_mhz={payload['cur_mhz_min']}..{payload['cur_mhz_max']} "
    f"max_mhz={payload['max_mhz_min']}..{payload['max_mhz_max']} file={out_path}"
)
PY
}

evo2_probe_inspect_grid() {
    local grid_path=$1
    local python_bin=$2

    "$python_bin" - "$grid_path" <<'PY'
import json
import pathlib
import sys
import yaml

path = pathlib.Path(sys.argv[1])
data = yaml.safe_load(path.read_text(encoding="utf-8"))
if not isinstance(data, dict):
    print("ERROR: probe grid YAML root must be a mapping", file=sys.stderr)
    sys.exit(2)
if data.get("schema") != "colmat-probe-grid/1":
    print(f"ERROR: unsupported schema {data.get('schema')!r} in {path}", file=sys.stderr)
    sys.exit(2)
producer = data.get("producer")
if not isinstance(producer, dict):
    print(f"ERROR: missing producer mapping in {path}", file=sys.stderr)
    sys.exit(2)
out = {
    "id": str(data.get("id") or "").strip(),
    "class": str(data.get("class") or "").strip(),
    "idle_gate": str(data.get("idle_gate") or "").strip(),
    "producer_status": str(producer.get("status") or "").strip(),
    "entrypoint": str(producer.get("entrypoint") or "").strip(),
    "producer_grid": str(producer.get("grid") or "").strip(),
    "needed": str(producer.get("needed") or "").strip(),
}
if not out["id"] or not out["class"]:
    print(f"ERROR: grid id/class missing in {path}", file=sys.stderr)
    sys.exit(2)
if out["idle_gate"] not in ("required", "skip"):
    print(f"ERROR: invalid idle_gate {out['idle_gate']!r} in {path}", file=sys.stderr)
    sys.exit(2)
print(json.dumps(out))
PY
}

evo2_probe_run() {
    local host_root=${EVO2_HOST_ROOT:-/}
    local python_bin=${EVO2_PYTHON:-python3}
    local cli_time=""
    local cli_out_dir=""
    local -a pos=()
    local -a extra_args=()
    local in_extra=0 tok

    while [[ $# -gt 0 ]]; do
        tok=$1
        shift
        if [[ $in_extra -eq 1 ]]; then
            extra_args+=("$tok")
            continue
        fi
        case "$tok" in
            --)
                in_extra=1
                ;;
            --time)
                [[ $# -gt 0 && -n "${1:-}" ]] || evo2_die "--time requires a Slurm duration value"
                cli_time=$1
                shift
                ;;
            --time=*)
                cli_time=${tok#--time=}
                [[ -n "$cli_time" ]] || evo2_die "--time requires a non-empty Slurm duration value"
                ;;
            --out-dir)
                [[ $# -gt 0 && -n "${1:-}" ]] || evo2_die "--out-dir requires a directory path"
                cli_out_dir=$1
                shift
                ;;
            --out-dir=*)
                cli_out_dir=${tok#--out-dir=}
                [[ -n "$cli_out_dir" ]] || evo2_die "--out-dir requires a non-empty directory path"
                ;;
            -*)
                evo2_die "unknown option '$tok'; usage: probe.sbatch [--time SPEC] [--out-dir DIR] <grid-id-or-yaml> [-- <producer flags>]"
                ;;
            *)
                pos+=("$tok")
                ;;
        esac
    done

    if [[ ${#pos[@]} -eq 0 ]]; then
        evo2_die "expected exactly 1 probe grid argument (<grid-id-or-yaml>), got 0"
    fi
    if [[ ${#pos[@]} -gt 1 ]]; then
        evo2_die "one probe grid per Slurm job: refusing ${#pos[@]} grid arguments (${pos[*]})"
    fi

    # Prevent smuggling a second grid, fake job id, output override, or safety-bypass flags after '--'.
    local is_dry_run=0
    if [[ ${#extra_args[@]} -gt 0 ]]; then
        local prev_target_cpu=0
        for tok in "${extra_args[@]}"; do
            if [[ $prev_target_cpu -eq 1 ]]; then
                if [[ "${tok,,}" == "native" ]]; then
                    evo2_die "cannot pass '--target-cpu native' after '--': forbidden for probe builds"
                fi
                prev_target_cpu=0
                continue
            fi
            case "$tok" in
                --dry-run)
                    is_dry_run=1
                    ;;
                --grid|--grid=*|--slurm-job-id|--slurm-job-id=*|--out|--out=*|--out-dir|--out-dir=*)
                    evo2_die "cannot pass '$tok' after '--': managed by probe.sbatch (one grid per job)"
                    ;;
                --allow-boost|--allow-host-mismatch|--unpinned|--allow-dirty)
                    evo2_die "cannot pass '$tok' after '--': safety bypass flags are refused on evo2 Slurm jobs"
                    ;;
                --target-cpu)
                    prev_target_cpu=1
                    ;;
                --target-cpu=*)
                    local tc_val=${tok#--target-cpu=}
                    if [[ "${tc_val,,}" == "native" ]]; then
                        evo2_die "cannot pass '$tok' after '--': forbidden for probe builds"
                    fi
                    ;;
            esac
        done
    fi

    local part=${SLURM_JOB_PARTITION:-perf}
    local mode="perf"
    if [[ "$part" == "bench" ]]; then
        mode="bench"
    fi

    echo "evo2 probe init: common_sh=${EVO2_COMMON_SH:-${BASH_SOURCE[0]}} EVO2_HOST_ROOT=$host_root EVO2_PROFILE=${EVO2_PROFILE:-<auto>} EVO2_CHECKOUT=${EVO2_CHECKOUT:-<auto>} EVO2_PROBE_WORK_ROOT=${EVO2_PROBE_WORK_ROOT:-<default>} EVO2_PYTHON=$python_bin"

    # 1. Fail-closed Slurm, partition, override, host CPU, and power-state checks.
    evo2_check_slurm_and_partition "$mode" "$cli_time"
    evo2_check_forbidden_overrides
    evo2_check_host_cpu "$host_root"
    evo2_check_power_state "$host_root" "pre"

    local profile allocated_cpus
    profile=$(evo2_detect_profile "$host_root")
    allocated_cpus=$(evo2_read_allocated_cpus "$host_root")

    # 2. Resolve checkout directory.
    local checkout=""
    if [[ -n "${EVO2_CHECKOUT:-}" ]]; then
        checkout=$EVO2_CHECKOUT
    elif [[ -f "$PWD/scripts/probe_grid.py" && -d "$PWD/benchmarks/probes" ]]; then
        checkout=$PWD
    elif [[ -n "${SLURM_SUBMIT_DIR:-}" && -f "$SLURM_SUBMIT_DIR/scripts/probe_grid.py" ]]; then
        checkout=$SLURM_SUBMIT_DIR
    else
        evo2_die "cannot locate colmat-benchmark checkout: set EVO2_CHECKOUT or submit with --chdir=<checkout>"
    fi
    checkout=$(cd "$checkout" 2>/dev/null && pwd -P) || evo2_die "cannot resolve checkout path: $checkout"
    cd "$checkout" || evo2_die "cannot cd to checkout: $checkout"
    evo2_resolve_placement "$checkout" "$profile" "$python_bin"

    # 3. Resolve declared grid YAML (accept grid ID or path).
    local grid_arg=${pos[0]}
    local grid_path=""
    if [[ -f "$grid_arg" ]]; then
        grid_path=$grid_arg
    elif [[ -f "$checkout/$grid_arg" ]]; then
        grid_path="$checkout/$grid_arg"
    elif [[ -f "$checkout/benchmarks/probes/${grid_arg}.yaml" ]]; then
        grid_path="$checkout/benchmarks/probes/${grid_arg}.yaml"
    else
        evo2_die "declared probe grid not found: '$grid_arg'"
    fi
    grid_path=$(cd "$(dirname "$grid_path")" && printf '%s/%s\n' "$(pwd -P)" "$(basename "$grid_path")")

    local grid_meta
    grid_meta=$(evo2_probe_inspect_grid "$grid_path" "$python_bin") || exit 2

    local grid_id grid_class idle_gate producer_status entrypoint producer_grid needed
    grid_id=$("$python_bin" -c 'import json,sys; print(json.loads(sys.argv[1])["id"])' "$grid_meta")
    grid_class=$("$python_bin" -c 'import json,sys; print(json.loads(sys.argv[1])["class"])' "$grid_meta")
    idle_gate=$("$python_bin" -c 'import json,sys; print(json.loads(sys.argv[1])["idle_gate"])' "$grid_meta")
    producer_status=$("$python_bin" -c 'import json,sys; print(json.loads(sys.argv[1])["producer_status"])' "$grid_meta")
    entrypoint=$("$python_bin" -c 'import json,sys; print(json.loads(sys.argv[1])["entrypoint"])' "$grid_meta")
    producer_grid=$("$python_bin" -c 'import json,sys; print(json.loads(sys.argv[1])["producer_grid"])' "$grid_meta")
    needed=$("$python_bin" -c 'import json,sys; print(json.loads(sys.argv[1])["needed"])' "$grid_meta")

    if [[ "$producer_status" != "wired" ]]; then
        evo2_die "grid '$grid_id' (class $grid_class) has producer.status='$producer_status' (not wired); needed: ${needed:-<unspecified>}"
    fi
    [[ -n "$entrypoint" ]] || evo2_die "grid '$grid_id' is wired but has empty producer.entrypoint"
    [[ -f "$checkout/$entrypoint" ]] || evo2_die "producer entrypoint not found: $checkout/$entrypoint"
    if [[ "$entrypoint" != *.py ]]; then
        evo2_die "grid '$grid_id' uses non-Python entrypoint '$entrypoint' (not supported by evo2/probe.sbatch; run its dedicated wrapper instead)"
    fi

    # 4. Output directory under ~/work/<campaign>/ (never inside a worker slot directory).
    local out_dir out_dir_real
    if [[ -n "$cli_out_dir" ]]; then
        out_dir=$cli_out_dir
    else
        local work_root=${EVO2_PROBE_WORK_ROOT:-$HOME/work/colmat-probes-evo2}
        out_dir="${work_root%/}/${grid_id}-job-${SLURM_JOB_ID}"
    fi
    out_dir=$("$python_bin" -c 'import os,sys; print(os.path.abspath(sys.argv[1]))' "$out_dir")
    out_dir_real=$("$python_bin" -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$out_dir")
    if [[ "$out_dir" == *"/projects/workers/"* || "$out_dir" == *"/projects/workers" \
       || "$out_dir_real" == *"/projects/workers/"* || "$out_dir_real" == *"/projects/workers" ]]; then
        evo2_die "refusing output path inside a worker slot directory: '$out_dir' (resolved: '$out_dir_real'; results must live under ~/work/<campaign>/)"
    fi
    mkdir -p "$out_dir" || evo2_die "cannot create output directory: $out_dir"

    # 5. Idle gate: required for normal timing probes; skipped ONLY when grid declares idle_gate: skip.
    if [[ "$idle_gate" == "required" ]]; then
        if [[ "$EVO2_EFFECTIVE_MODE" == "perf" ]]; then
            export PINNED_RETRIES=${PINNED_RETRIES:-3}
            export PINNED_WAIT=${PINNED_WAIT:-30}
        else
            export PINNED_RETRIES=${PINNED_RETRIES:-8}
            export PINNED_WAIT=${PINNED_WAIT:-30}
        fi
        evo2_idle_gate "$checkout" "$allocated_cpus" "$python_bin"
    else
        echo "evo2 idle gate: skipped by declared grid policy (grid=$grid_id class=$grid_class idle_gate=skip)"
    fi

    # 6. Per-job evidence dir + build parallelism + scrub forbidden/ambient build vars.
    export PINNED_EVIDENCE_DIR="${PINNED_EVIDENCE_DIR:-${EVO2_EVIDENCE_ROOT:-$out_dir/failed-evidence}/$SLURM_JOB_ID}"
    mkdir -p "$PINNED_EVIDENCE_DIR" || evo2_die "cannot create PINNED_EVIDENCE_DIR=$PINNED_EVIDENCE_DIR"

    local nproc_val
    nproc_val=$(nproc) || evo2_die "nproc failed"
    nproc_val=$(evo2_trim "$nproc_val")
    [[ "$nproc_val" =~ ^[1-9][0-9]*$ ]] || evo2_die "invalid nproc output '$nproc_val'"
    export CARGO_BUILD_JOBS="$nproc_val"

    local bvar
    for bvar in BENCH_BUILD_PROFILE FBENCH_FORK_EXTRA_FEATURES FBENCH_OPENBLAS_SYSTEM \
                FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES RUSTFLAGS CARGO_ENCODED_RUSTFLAGS; do
        if [[ -n "${!bvar+x}" ]]; then
            unset "$bvar"
        fi
    done

    # 7. Capture in-cell CPU MHz snapshot and re-verify power state immediately before timing.
    evo2_probe_snapshot_cpu_mhz "$host_root" "$allocated_cpus" "pre-probe" "$out_dir/evo2_cpu_freq_pre.json" "$python_bin"
    evo2_check_power_state "$host_root" "pre-probe"

    echo "job=$SLURM_JOB_ID mode=$EVO2_EFFECTIVE_MODE partition=$part grid=$grid_id class=$grid_class entrypoint=$entrypoint profile=$profile allocated_cpus=$allocated_cpus placement=$PINNED_PLACEMENT out_dir=$out_dir"

    # 8. Dispatch producer.
    local -a cmd=()
    if [[ "$entrypoint" == "scripts/tune_sweep.py" ]]; then
        local sweep_grid="$checkout/${producer_grid:-benchmarks/tuning/gemm-f64.yaml}"
        cmd=(
            "$python_bin" "$checkout/$entrypoint"
            --grid "$sweep_grid"
            --profile "$profile"
            --out "$out_dir"
        )
    elif [[ "$grid_class" == "S1" || "$grid_class" == "F1" || "$grid_class" == "C" ]]; then
        cmd=(
            "$python_bin" "$checkout/$entrypoint"
            --grid "$grid_path"
            --out "$out_dir"
        )
    else
        cmd=(
            "$python_bin" "$checkout/$entrypoint"
            --grid "$grid_path"
            --profile "$profile"
            --slurm-job-id "$SLURM_JOB_ID"
            --out "$out_dir"
        )
    fi
    if [[ ${#extra_args[@]} -gt 0 ]]; then
        cmd+=("${extra_args[@]}")
    fi

    local t0 rc=0
    t0=$(date +%s)
    "${cmd[@]}" || rc=$?
    echo "probe_run: grid=$grid_id rc=$rc wall=$(( $(date +%s) - t0 ))s out_dir=$out_dir"

    # 9. Post-measurement CPU MHz snapshot and power-state drift guard.
    evo2_probe_snapshot_cpu_mhz "$host_root" "$allocated_cpus" "post" "$out_dir/evo2_cpu_freq_post.json" "$python_bin"
    if ! (evo2_check_power_state "$host_root" "post"); then
        echo "ERROR: post-measurement power drift detected after probe '$grid_id' (job=$SLURM_JOB_ID); discard tainted outputs in $out_dir" >&2
        exit 2
    fi

    if [[ $rc -ne 0 ]]; then
        exit "$rc"
    fi

    # 10. Post-validate produced records against schema and declared grid.
    if [[ "${EVO2_SKIP_POST_VALIDATE:-0}" != "1" && $is_dry_run -eq 0 ]]; then
        if [[ -f "$out_dir/records.jsonl" ]]; then
            "$python_bin" "$checkout/scripts/probe_record.py" validate "$out_dir/records.jsonl"
            "$python_bin" "$checkout/scripts/probe_grid.py" check-records --grid "$grid_path" "$out_dir/records.jsonl"
        elif [[ -f "$out_dir/samples.jsonl" ]]; then
            "$python_bin" "$checkout/scripts/probe_record.py" validate --class "$grid_class" "$out_dir"
            "$python_bin" "$checkout/scripts/probe_grid.py" check-records --grid "$grid_path" --class "$grid_class" "$out_dir"
        else
            evo2_die "producer exited 0 but wrote neither records.jsonl nor samples.jsonl under $out_dir"
        fi
    fi

    exit 0
}

if [[ $# -ge 3 && "$1" == *.py && "$1" != -* && "$2" != -* && "$3" != -* ]]; then
    evo2_run_probe_job "$@"
else
    evo2_probe_run "$@"
fi

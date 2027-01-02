#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:30:00
# p454.6 colmat-rs#530 evo2 probe: tridiagonal reduction (tridiag_in_place)
# and self-adjoint eigenvalues/eigenvectors (self_adjoint_evd), f64/c64,
# 1/4/8/16T, n = 64..4096, residual recorded per row.
#
# before = 1e5771e63b0e86a581743ff19c12836ff6454781 (merge-base with main)
# after  = a5a58fdc059143cc5fc64716150ed733facbaa65 (colmat-rs#530 head per order)
#
# Modes:
#   build                          build before/after probe binaries + sanity
#   cell <threads> <tier>          run the tier's cells ABBA 3 rounds
#       tier: small | n4096-f64 | n4096-c64-tridiag | n4096-c64-evd
#   repeat                         repeat the 4 flagged tridiag cells, 7 launches/arm alternating
#   rehearse-build                 build both arms without Slurm gates (evo dry run)
#   rehearse                       one cell of each kind to its record (evo dry run)
#
# Results stay in the work folder ($SLURM_SUBMIT_DIR); checkouts and probe build
# trees stay in $P454_SLOT_DIR.
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"

W=${P454_WORK_DIR:-${SLURM_SUBMIT_DIR:-$PWD}}
S=${P454_SLOT_DIR:?P454_SLOT_DIR must point to the worker slot directory}
H=${P454_HARNESS_DIR:-$S/harness}
BEFORE=${P454_BEFORE_REPO:-$S/colmat-before}
AFTER=${P454_AFTER_REPO:-$S/colmat-after}
BEFORE_SHA=1e5771e63b0e86a581743ff19c12836ff6454781
AFTER_SHA=a5a58fdc059143cc5fc64716150ed733facbaa65
REHEARSE=${P454_REHEARSE:-0}

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
unset OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS RAYON_NUM_THREADS NUMEXPR_NUM_THREADS VECLIB_MAXIMUM_THREADS
mkdir -p "$W/logs" "$W/build" "$W/cells" "$W/probe" "$W/rehearsal"

check_revs() {
    local got
    got=$(git -C "$BEFORE" rev-parse HEAD) || { echo "ERROR: cannot read $BEFORE" >&2; exit 2; }
    [[ "$got" == "$BEFORE_SHA" ]] || { echo "ERROR: before $got != $BEFORE_SHA" >&2; exit 2; }
    got=$(git -C "$AFTER" rev-parse HEAD) || { echo "ERROR: cannot read $AFTER" >&2; exit 2; }
    [[ "$got" == "$AFTER_SHA" ]] || { echo "ERROR: after $got != $AFTER_SHA" >&2; exit 2; }
    [[ $(git -C "$AFTER" merge-base "$BEFORE_SHA" "$AFTER_SHA") == "$BEFORE_SHA" ]] || {
        echo "ERROR: before is not the merge-base of before and after" >&2; exit 2;
    }
    for repo in "$BEFORE" "$AFTER"; do
        [[ -z "$(git -C "$repo" status --porcelain --untracked-files=no)" ]] || {
            echo "ERROR: $repo has tracked modifications" >&2; exit 2;
        }
        [[ -d "$repo/faer" ]] || { echo "ERROR: $repo/faer missing" >&2; exit 2; }
    done
    [[ -f "$H/scripts/evo2/common.sh" ]] || { echo "ERROR: harness missing $H/scripts/evo2/common.sh" >&2; exit 2; }
    [[ -f "$H/benchmarks/scripts/idle_cpus.py" ]] || { echo "ERROR: harness missing idle_cpus.py" >&2; exit 2; }
}

cpu_sets_for() {
    local threads=$1
    python3 - "$threads" <<'PY'
import pathlib, sys
threads = int(sys.argv[1])

def expand(spec):
    out = []
    for part in spec.strip().split(','):
        if not part:
            continue
        if '-' in part:
            lo, hi = part.split('-', 1)
            out.extend(range(int(lo), int(hi) + 1))
        else:
            out.append(int(part))
    return sorted(set(out))

def compress(nums):
    nums = sorted(set(nums))
    if not nums:
        return ''
    out, start, prev = [], nums[0], nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
            continue
        out.append(f"{start}-{prev}" if start != prev else f"{start}")
        start = prev = n
    out.append(f"{start}-{prev}" if start != prev else f"{start}")
    return ','.join(out)

status = pathlib.Path('/proc/self/status').read_text()
allowed = []
for line in status.splitlines():
    if line.startswith('Cpus_allowed_list:'):
        allowed = expand(line.split(':', 1)[1])
        break
if not allowed:
    raise SystemExit('cannot read Cpus_allowed_list')
domains = {}
for cpu in allowed:
    p = pathlib.Path(f'/sys/devices/system/cpu/cpu{cpu}/cache/index3/shared_cpu_list')
    if not p.exists():
        raise SystemExit(f'missing L3 topology for cpu {cpu}')
    key = tuple(sorted(set(expand(p.read_text())) & set(allowed)))
    domains.setdefault(key, []).append(cpu)
if threads == 16:
    measured = list(allowed)
    observer = []
else:
    candidates = [d for d in domains if len(d) >= threads]
    if not candidates:
        raise SystemExit(f'no L3 domain with >= {threads} allowed CPUs (allowed={allowed})')
    domain = min(candidates, key=lambda d: (min(d), len(d)))
    measured = list(domain[:threads])
    observer = [c for c in allowed if c not in domain]
print(compress(measured), compress(observer) if observer else '-')
PY
}

build_probe_arm() {
    local arm=$1 repo=$2
    local dir="$S/probe-build-${arm}"
    local target="$S/probe-target-${arm}"
    mkdir -p "$dir/src"
    cp "$W/probe/main.rs" "$dir/src/main.rs"
    cat > "$dir/Cargo.toml" <<TOML
[package]
name = "probe_evd"
version = "0.1.0"
edition = "2021"

[dependencies]
colmat = { path = "$repo/faer", default-features = false, features = ["std", "rayon", "threadteam"] }
num-complex = "0.4.6"
TOML
    echo "build probe: arm=$arm repo=$repo target=$target"
    (
        cd "$dir"
        RUSTC_WRAPPER= CARGO_TARGET_DIR="$target" CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-8}" \
            env -u RUSTFLAGS -u CARGO_ENCODED_RUSTFLAGS \
            cargo build --release
    )
    echo "build probe: arm=$arm binary=$target/release/probe_evd sha256=$(sha256sum "$target/release/probe_evd" | awk '{print $1}')"
}

probe_bin() {
    local arm=$1
    printf '%s\n' "$S/probe-target-${arm}/release/probe_evd"
}

sanity_check() {
    local path=$1
    python3 - "$path" <<'PY'
import json, math, pathlib, sys
rows = [json.loads(l) for l in pathlib.Path(sys.argv[1]).read_text().splitlines() if l.strip()]
if not rows:
    raise SystemExit(f'ERROR: no sanity probe records in {sys.argv[1]}')
for r in rows:
    res = r['residual']
    if not math.isfinite(res) or res <= 0 or res >= 1000:
        raise SystemExit(f"ERROR: bad residual {res} in {r['label']}")
    if not r['samples_ns']:
        raise SystemExit(f"ERROR: no samples in {r['label']}")
    if r['nproc'] < r['threads']:
        raise SystemExit(f"ERROR: nproc {r['nproc']} < threads {r['threads']} in {r['label']}")
print(f'sanity ok: {len(rows)} records in {sys.argv[1]}')
PY
}

# cell list for a tier: "op|dtype|n"
cell_specs() {
    local tier=$1
    local op dt n
    case "$tier" in
        small)
            for dt in f64 c64; do
                for op in tridiag evd; do
                    for n in 64 128 256 512 1024 2048; do
                        echo "$op|$dt|$n"
                    done
                done
            done
            ;;
        pilot)
            for dt in f64 c64; do
                for op in tridiag evd; do
                    for n in 64 128 256; do
                        echo "$op|$dt|$n"
                    done
                done
            done
            ;;
        small-rest)
            for dt in f64 c64; do
                for op in tridiag evd; do
                    for n in 512 1024 2048; do
                        echo "$op|$dt|$n"
                    done
                done
            done
            ;;
        n4096-f64)
            for op in tridiag evd; do echo "$op|f64|4096"; done
            ;;
        n4096-c64-tridiag)
            echo "tridiag|c64|4096"
            ;;
        n4096-c64-evd)
            echo "evd|c64|4096"
            ;;
        *) echo "ERROR: unknown tier $tier" >&2; exit 2 ;;
    esac
}

reps_for_n() {
    case "$1" in
        64|128|256|512|1024) echo 5 ;;
        2048) echo 2 ;;
        4096) echo 1 ;;
        *) echo 5 ;;
    esac
}

mode=${1:?mode required}
shift || true

if [[ "$mode" == "build" || "$mode" == "rehearse-build" || "$mode" == "cell" || "$mode" == "repeat" || "$mode" == "rehearse" ]]; then
    check_revs
fi

if [[ "$REHEARSE" == "1" ]]; then
    echo "p454.6 rehearsal init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) before=${BEFORE_SHA:0:12} after=${AFTER_SHA:0:12} rehearse=1"
else
    source "$H/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu /
    evo2_check_power_state / before
    profile=$(evo2_detect_profile /)
    allocated_cpus=$(evo2_read_allocated_cpus /)
    echo "p454.6 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus before=${BEFORE_SHA:0:12} after=${AFTER_SHA:0:12}"
fi

rc=0
if [[ "$mode" == "build" || "$mode" == "rehearse-build" ]]; then
    if [[ "$REHEARSE" != "1" ]]; then
        evo2_idle_gate "$H" "$allocated_cpus" python3
    fi
    build_probe_arm before "$BEFORE"
    build_probe_arm after "$AFTER"
    for arm in before after; do
        out="$W/build/sanity-probe-${arm}.jsonl"
        : > "$out"
        bin=$(probe_bin "$arm")
        for op in tridiag evd; do
            for dt in f64 c64; do
                label="p454.6-build-sanity-${arm}-${op}-${dt}-n64-t1"
                taskset -c 0 "$bin" --op "$op" --dtype "$dt" --n 64 --threads 1 \
                    --reps 2 --prime-ms 50 --arm "$arm" --round 1 \
                    --job-id "${SLURM_JOB_ID:-manual}" --label "$label" >> "$out"
            done
        done
        sanity_check "$out"
    done
    python3 - "$W" "$S" "$BEFORE" "$AFTER" "$BEFORE_SHA" "$AFTER_SHA" "$H" <<'PY'
import hashlib, json, os, pathlib, subprocess, sys
w, s, before_repo, after_repo, before_sha, after_sha, h = sys.argv[1:]
def sha(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
def git(p, *a):
    return subprocess.check_output(['git', '-C', p, *a], text=True).strip()
out = {
    'campaign': 'p454.6-colmat530',
    'colmat_before': before_sha,
    'colmat_after': after_sha,
    'before_repo': str(pathlib.Path(before_repo).resolve()),
    'after_repo': str(pathlib.Path(after_repo).resolve()),
    'harness': git(h, 'rev-parse', 'HEAD'),
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'probe_source_sha256': sha(f'{w}/probe/main.rs'),
    'probe_before_sha256': sha(f'{s}/probe-target-before/release/probe_evd'),
    'probe_after_sha256': sha(f'{s}/probe-target-after/release/probe_evd'),
    'before_tree': git(before_repo, 'rev-parse', 'HEAD^{tree}'),
    'after_tree': git(after_repo, 'rev-parse', 'HEAD^{tree}'),
    'ops': ['tridiag', 'evd'],
    'dtypes': ['f64', 'c64'],
    'sizes': [64, 128, 256, 512, 1024, 2048, 4096],
    'threads': [1, 4, 8, 16],
    'rounds': 3,
    'arms': ['before', 'after'],
    'reps': {'64': 5, '128': 5, '256': 5, '512': 5, '1024': 5, '2048': 2, '4096': 1},
    'prime_ms': 250,
    'cells_expected': 112,
    'probe_records_expected': 112 * 6,
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json')
PY
    echo "p454.6 $mode done: job=${SLURM_JOB_ID:-unset}"
elif [[ "$mode" == "cell" ]]; then
    threads=${1:?threads required}
    tier=${2:?tier required}
    case "$threads" in 1|4|8|16) ;; *) echo "ERROR: threads must be 1, 4, 8 or 16, got $threads" >&2; exit 2 ;; esac
    read -r MEASURED_CPUS OBSERVER_CPUS < <(cpu_sets_for "$threads")
    if [[ "$REHEARSE" != "1" ]]; then
        python3 - "$allocated_cpus" "$MEASURED_CPUS" <<'PY'
import sys
def expand(spec):
    out = []
    for p in spec.split(','):
        if '-' in p:
            a, b = p.split('-', 1); out.extend(range(int(a), int(b)+1))
        else:
            out.append(int(p))
    return set(out)
if not expand(sys.argv[2]) <= expand(sys.argv[1]):
    raise SystemExit(f'ERROR: measured CPUs {sys.argv[2]} not inside allocated CPUs {sys.argv[1]}')
PY
    fi
    if [[ "$REHEARSE" != "1" && "$OBSERVER_CPUS" == "-" && "$threads" != "16" ]]; then
        echo "ERROR: no observer CPUs outside measured domain for ${threads}T" >&2; exit 2
    fi
    echo "p454.6 cell init: threads=$threads tier=$tier measured_cpus=$MEASURED_CPUS observer_cpus=$OBSERVER_CPUS job=${SLURM_JOB_ID:-unset}"
    if [[ "$OBSERVER_CPUS" != "-" ]]; then
        taskset -pc "$OBSERVER_CPUS" $$ >/dev/null
    fi
    mapfile -t specs < <(cell_specs "$tier")
    [[ ${#specs[@]} -gt 0 ]] || { echo "ERROR: empty cell list for tier $tier" >&2; exit 2; }
    job=${SLURM_JOB_ID:-manual}
    probe_out="$W/probe/${job}.jsonl"
    : > "$probe_out"
    cells_log="$W/cells/${job}.tsv"
    printf 'step\tcell_id\tthreads\tarm\tround\tlabel\tstarted_at\tended_at\trc\n' > "$cells_log"
    for item in before:1 after:1 after:2 before:2 before:3 after:3; do
        arm=${item%%:*}; ROUND_NO=${item##*:}
        if [[ "$REHEARSE" != "1" ]]; then
            evo2_check_power_state / before
            evo2_idle_gate "$H" "$allocated_cpus" python3
        fi
        if (( ROUND_NO % 2 == 0 )); then
            mapfile -t ordered < <(printf '%s\n' "${specs[@]}" | tac)
        else
            ordered=("${specs[@]}")
        fi
        for spec in "${ordered[@]}"; do
            IFS='|' read -r op dt n <<< "$spec"
            reps=$(reps_for_n "$n")
            label="p454.6-530-${arm}-${op}-${dt}-n${n}-t${threads}-r${ROUND_NO}-j${job}"
            bin=$(probe_bin "$arm")
            started=$(date -Iseconds)
            echo "measure: label=$label threads=$threads measured=$MEASURED_CPUS reps=$reps"
            local_rc=0
            if [[ "$threads" == "16" ]]; then
                "$bin" --op "$op" --dtype "$dt" --n "$n" --threads "$threads" \
                    --reps "$reps" --prime-ms 250 --arm "$arm" --round "$ROUND_NO" \
                    --job-id "$job" --label "$label" >> "$probe_out" || local_rc=$?
            else
                taskset -c "$MEASURED_CPUS" "$bin" --op "$op" --dtype "$dt" --n "$n" \
                    --threads "$threads" --reps "$reps" --prime-ms 250 \
                    --arm "$arm" --round "$ROUND_NO" --job-id "$job" --label "$label" \
                    >> "$probe_out" || local_rc=$?
            fi
            ended=$(date -Iseconds)
            printf 'measure\t%s-%s-n%s-t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                "$op" "$dt" "$n" "$threads" "$threads" "$arm" "$ROUND_NO" "$label" \
                "$started" "$ended" "$local_rc" >> "$cells_log"
            if [[ "$local_rc" -ne 0 ]]; then
                rc=$local_rc
                break 2
            fi
        done
        if [[ "$REHEARSE" != "1" ]]; then
            evo2_check_power_state / after
        fi
    done
    echo "p454.6 cell done: threads=$threads tier=$tier job=${SLURM_JOB_ID:-unset} records=$(wc -l < "$probe_out") rc=$rc"
elif [[ "$mode" == "repeat" ]]; then
    # Repeat the four flagged tridiag cells with 7 launches per arm, alternating
    # before/after (ABABABA...), reusing the already-built probe binaries.
    expect_before_sha256=b025c4c9210e1a1a2745045ce3834ba4884276555fd57556bb6cb6aad273662a
    expect_after_sha256=9ad7679a546d3f2693e172206f611c5f5deca6dc8881326257795ab439c42d71
    expect_probe_source_sha256=8369d197c049dc871d676da7315155f410bfc8bcd31028de23766da58fcb89fd
    src_got=$(sha256sum "$W/probe/main.rs" | awk '{print $1}')
    [[ "$src_got" == "$expect_probe_source_sha256" ]] || {
        echo "ERROR: probe source sha256 $src_got != $expect_probe_source_sha256" >&2; exit 2;
    }
    for arm in before after; do
        bin=$(probe_bin "$arm")
        [[ -x "$bin" ]] || { echo "ERROR: missing probe binary $bin" >&2; exit 2; }
        got=$(sha256sum "$bin" | awk '{print $1}')
        if [[ "$arm" == "before" ]]; then expect=$expect_before_sha256; else expect=$expect_after_sha256; fi
        [[ "$got" == "$expect" ]] || {
            echo "ERROR: $arm binary sha256 $got != $expect" >&2; exit 2;
        }
        echo "repeat binary: arm=$arm path=$bin sha256=$got"
    done

    job=${SLURM_JOB_ID:-manual}
    mkdir -p "$W/repeat/probe" "$W/repeat/cells"
    probe_out="$W/repeat/probe/${job}.jsonl"
    : > "$probe_out"
    cells_log="$W/repeat/cells/${job}.tsv"
    printf 'step\tcell_id\tthreads\tarm\tlaunch\tlabel\tstarted_at\tended_at\trc\n' > "$cells_log"
    specs=(
        "tridiag|f64|1024|8"
        "tridiag|f64|2048|16"
        "tridiag|c64|4096|16"
        "tridiag|f64|4096|16"
    )
    for spec in "${specs[@]}"; do
        IFS='|' read -r op dt n threads <<< "$spec"
        read -r MEASURED_CPUS OBSERVER_CPUS < <(cpu_sets_for "$threads")
        python3 - "$allocated_cpus" "$MEASURED_CPUS" <<'PY'
import sys
def expand(spec):
    out = []
    for p in spec.split(','):
        if '-' in p:
            a, b = p.split('-', 1); out.extend(range(int(a), int(b)+1))
        else:
            out.append(int(p))
    return set(out)
if not expand(sys.argv[2]) <= expand(sys.argv[1]):
    raise SystemExit(f'ERROR: measured CPUs {sys.argv[2]} not inside allocated CPUs {sys.argv[1]}')
PY
        if [[ "$OBSERVER_CPUS" == "-" && "$threads" != "16" ]]; then
            echo "ERROR: no observer CPUs outside measured domain for ${threads}T" >&2; exit 2
        fi
        echo "p454.6 repeat cell init: op=$op dtype=$dt n=$n threads=$threads measured_cpus=$MEASURED_CPUS observer_cpus=$OBSERVER_CPUS job=$job"
        if [[ "$OBSERVER_CPUS" != "-" ]]; then
            taskset -pc "$OBSERVER_CPUS" $$ >/dev/null
        else
            taskset -pc "$allocated_cpus" $$ >/dev/null
        fi
        reps=$(reps_for_n "$n")
        for launch in 1 2 3 4 5 6 7; do
            for arm in before after; do
                evo2_check_power_state / before
                evo2_idle_gate "$H" "$allocated_cpus" python3
                label="p454.6-530-repeat-${arm}-${op}-${dt}-n${n}-t${threads}-l${launch}-j${job}"
                bin=$(probe_bin "$arm")
                started=$(date -Iseconds)
                echo "measure: label=$label threads=$threads measured=$MEASURED_CPUS reps=$reps"
                local_rc=0
                tmp_out=$(mktemp "$W/repeat/.probe.XXXXXX")
                if [[ "$threads" == "16" ]]; then
                    "$bin" --op "$op" --dtype "$dt" --n "$n" --threads "$threads" \
                        --reps "$reps" --prime-ms 250 --arm "$arm" --round "$launch" \
                        --job-id "$job" --label "$label" > "$tmp_out" || local_rc=$?
                else
                    taskset -c "$MEASURED_CPUS" "$bin" --op "$op" --dtype "$dt" --n "$n" \
                        --threads "$threads" --reps "$reps" --prime-ms 250 \
                        --arm "$arm" --round "$launch" --job-id "$job" --label "$label" \
                        > "$tmp_out" || local_rc=$?
                fi
                cat "$tmp_out" >> "$probe_out"
                rm -f "$tmp_out"
                sync "$probe_out" 2>/dev/null || true
                ended=$(date -Iseconds)
                printf 'measure\t%s-%s-n%s-t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                    "$op" "$dt" "$n" "$threads" "$threads" "$arm" "$launch" "$label" \
                    "$started" "$ended" "$local_rc" >> "$cells_log"
                if [[ "$local_rc" -ne 0 ]]; then
                    rc=$local_rc
                    break 3
                fi
                evo2_check_power_state / after
            done
        done
    done
    echo "p454.6 repeat done: job=$job records=$(wc -l < "$probe_out") rc=$rc"
elif [[ "$mode" == "rehearse" ]]; then
    # One cell of each kind (tridiag and evd) really runs to its record on the
    # rehearsal host, both arms, n=64 f64 1T.
    read -r MEASURED_CPUS OBSERVER_CPUS < <(cpu_sets_for 1)
    probe_out="$W/rehearsal/rehearsal.jsonl"
    : > "$probe_out"
    cells_log="$W/rehearsal/rehearsal.tsv"
    printf 'step\tcell_id\tthreads\tarm\tround\tlabel\tstarted_at\tended_at\trc\n' > "$cells_log"
    for item in before:1 after:1; do
        arm=${item%%:*}; ROUND_NO=${item##*:}
        for op in tridiag evd; do
            dt=f64; n=64; threads=1; reps=2
            label="p454.6-rehearse-${arm}-${op}-${dt}-n${n}-t${threads}-r${ROUND_NO}-jmanual"
            bin=$(probe_bin "$arm")
            started=$(date -Iseconds)
            local_rc=0
            taskset -c "$MEASURED_CPUS" "$bin" --op "$op" --dtype "$dt" --n "$n" \
                --threads "$threads" --reps "$reps" --prime-ms 50 --arm "$arm" \
                --round "$ROUND_NO" --job-id manual --label "$label" >> "$probe_out" || local_rc=$?
            ended=$(date -Iseconds)
            printf 'measure\t%s-%s-n%s-t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                "$op" "$dt" "$n" "$threads" "$threads" "$arm" "$ROUND_NO" "$label" \
                "$started" "$ended" "$local_rc" >> "$cells_log"
            if [[ "$local_rc" -ne 0 ]]; then
                rc=$local_rc
                break 2
            fi
        done
    done
    sanity_check "$probe_out"
    echo "p454.6 rehearse done: records=$(wc -l < "$probe_out") rc=$rc"
else
    echo "ERROR: unknown mode $mode" >&2
    exit 2
fi

if [[ "$REHEARSE" != "1" ]]; then
    if ! (source "$H/scripts/evo2/common.sh"; evo2_check_power_state / after); then
        echo "ERROR: post-measurement power drift job=${SLURM_JOB_ID:-unset}" >&2
        exit 2
    fi
fi
exit "$rc"

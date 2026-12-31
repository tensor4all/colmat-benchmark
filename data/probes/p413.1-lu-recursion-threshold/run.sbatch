#!/usr/bin/env bash
#SBATCH -p perf
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 16
#SBATCH --exclusive
#SBATCH -t 00:20:00
# p413.1 wider LU recursion-threshold sweep (colmat-rs, hz-xiaxz pin; see README).
#
# Modes:
#   build                                   build before/after probe binaries + sanity checks
#   cell <1|8>                              run every cells.tsv row for that thread count
#   rehearse-build                          build before/after probes without Slurm checks
#   rehearse <m> <n> <thr,thr,...>          one shape, 1T and 8T, before+after (local rehearsal)
#
# Results stay under $SLURM_SUBMIT_DIR (the work folder) on evo2; checkouts and probe
# build trees stay in $P413_SLOT_DIR.  Nothing is submitted until hz-xiaxz's colmat-rs
# change is pushed and core/owner names the pin.
set -euo pipefail
cd "${SLURM_SUBMIT_DIR:-$PWD}"

W=${P413_WORK_DIR:-${SLURM_SUBMIT_DIR:-$PWD}}
S=${P413_SLOT_DIR:?P413_SLOT_DIR must point to the worker slot probe directory}
H=${P413_HARNESS_DIR:-$W/harness}
BEFORE=${P413_BEFORE_REPO:-$S/colmat-before}
AFTER=${P413_AFTER_REPO:-$S/colmat-after}
BEFORE_SHA=${P413_BEFORE_SHA:-}
AFTER_SHA=${P413_AFTER_SHA:-}
REHEARSE=${P413_REHEARSE:-0}

export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export CARGO_BUILD_JOBS=${CARGO_BUILD_JOBS:-8}
export PINNED_RETRIES=${PINNED_RETRIES:-8}
mkdir -p "$W/logs" "$W/build" "$W/cells" "$W/probe" "$W/rehearsal"

check_revs() {
    [[ "$BEFORE_SHA" =~ ^[0-9a-f]{40}$ ]] || { echo "ERROR: P413_BEFORE_SHA is not a 40-hex commit" >&2; exit 2; }
    [[ "$AFTER_SHA" =~ ^[0-9a-f]{40}$ ]] || { echo "ERROR: P413_AFTER_SHA is not a 40-hex commit" >&2; exit 2; }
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
if threads == 1:
    measured = [allowed[0]]
    domain = next(d for d in domains if measured[0] in d)
    observer = [c for c in allowed if c not in domain]
elif threads == 8:
    candidates = [d for d in domains if len(d) >= 8]
    if not candidates:
        raise SystemExit(f'no L3 domain with >= 8 allowed CPUs (allowed={allowed})')
    domain = min(candidates, key=lambda d: (min(d), len(d)))
    measured = list(domain[:8])
    observer = [c for c in allowed if c not in domain]
else:
    raise SystemExit(f'unsupported threads={threads}')
if not observer:
    print(compress(measured), '-')
else:
    print(compress(measured), compress(observer))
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
name = "probe_lu"
version = "0.1.0"
edition = "2021"

[dependencies]
colmat = { path = "$repo/faer", default-features = false, features = ["std", "rayon", "threadteam"] }
TOML
    echo "build probe: arm=$arm repo=$repo target=$target"
    (
        cd "$dir"
        RUSTC_WRAPPER= CARGO_TARGET_DIR="$target" CARGO_BUILD_JOBS="${CARGO_BUILD_JOBS:-8}" \
            env -u RUSTFLAGS -u CARGO_ENCODED_RUSTFLAGS \
            cargo build --release
    )
    echo "build probe: arm=$arm binary=$target/release/probe_lu sha256=$(sha256sum "$target/release/probe_lu" | awk '{print $1}')"
}

probe_bin() {
    local arm=$1
    printf '%s\n' "$S/probe-target-${arm}/release/probe_lu"
}

run_probe() {
    local arm=$1 threads=$2 m=$3 n=$4 threshold=$5 reps=$6 prime_ms=$7 label=$8 out=$9
    local bin
    bin=$(probe_bin "$arm")
    local -a env_args=()
    if [[ "$threads" == "1" ]]; then
        :
    fi
    taskset -c "$MEASURED_CPUS" "$bin" \
        --m "$m" --n "$n" --threshold "$threshold" --threads "$threads" \
        --reps "$reps" --prime-ms "$prime_ms" --alignment page_start \
        --arm "$arm" --round "${ROUND_NO:-1}" --job-id "${SLURM_JOB_ID:-manual}" \
        --label "$label" >> "$out"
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
    if not math.isfinite(res) or res >= 1e-8:
        raise SystemExit(f"ERROR: bad residual {res} in {r['label']}")
    if r['start_mod_4096'] != 0:
        raise SystemExit(f"ERROR: page_start alignment failed in {r['label']}")
    if not r['samples_ns']:
        raise SystemExit(f"ERROR: no samples in {r['label']}")
print(f'sanity ok: {len(rows)} records in {sys.argv[1]}')
PY
}

mode=${1:?mode required}
shift || true

if [[ "$mode" == "build" || "$mode" == "cell" || "$mode" == "rehearse-build" ]]; then
    check_revs
fi

if [[ "$REHEARSE" == "1" ]]; then
    echo "p413.1 rehearsal init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) before=${BEFORE_SHA:0:12} after=${AFTER_SHA:0:12} rehearse=1"
else
    source "$H/scripts/evo2/common.sh"
    evo2_check_slurm_and_partition perf ""
    evo2_check_forbidden_overrides
    evo2_check_host_cpu /
    evo2_check_power_state / before
    profile=$(evo2_detect_profile /)
    allocated_cpus=$(evo2_read_allocated_cpus /)
    echo "p413.1 job init: job=${SLURM_JOB_ID:-unset} mode=$mode host=$(hostname) nproc=$(nproc) profile=$profile allocated_cpus=$allocated_cpus before=${BEFORE_SHA:0:12} after=${AFTER_SHA:0:12}"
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
        for threads in 1 8; do
            read -r MEASURED_CPUS OBSERVER_CPUS < <(cpu_sets_for "$threads")
            for spec in 24,24,8 24,24,default; do
                IFS=, read -r m n thr <<< "$spec"
                label="p413.1-build-sanity-${arm}-${threads}t-${m}x${n}-t${thr}"
                run_probe "$arm" "$threads" "$m" "$n" "$thr" 1 20 "$label" "$out"
            done
        done
        sanity_check "$out"
    done
    python3 - "$W" "$S" "$BEFORE" "$AFTER" "$BEFORE_SHA" "$AFTER_SHA" <<'PY'
import hashlib, json, os, pathlib, subprocess, sys
w, s, before_repo, after_repo, before_sha, after_sha = sys.argv[1:]
def sha(p):
    p = pathlib.Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
def git(p, *a):
    return subprocess.check_output(['git', '-C', p, *a], text=True).strip()
out = {
    'campaign': 'p413.1-lu-recursion-threshold',
    'colmat_before': before_sha,
    'colmat_after': after_sha,
    'before_repo': str(pathlib.Path(before_repo).resolve()),
    'after_repo': str(pathlib.Path(after_repo).resolve()),
    'host': subprocess.check_output(['hostname'], text=True).strip(),
    'nproc': int(subprocess.check_output(['nproc'], text=True)),
    'slurm_job_id': os.environ.get('SLURM_JOB_ID'),
    'probe_source_sha256': sha(f'{w}/probe/main.rs'),
    'probe_before_sha256': sha(f'{s}/probe-target-before/release/probe_lu'),
    'probe_after_sha256': sha(f'{s}/probe-target-after/release/probe_lu'),
    'before_tree': git(before_repo, 'rev-parse', 'HEAD^{tree}'),
    'after_tree': git(after_repo, 'rev-parse', 'HEAD^{tree}'),
    'shapes': ['24x24','40x40','48x48','56x56','96x96','256x256','1024x64','4096x64','4096x128','4096x256'],
    'thresholds': ['8','16','24','default'],
    'threads': [1, 8],
    'rounds': 3,
    'arms': ['before','after'],
    'cells_tsv_rows': 80,
    'probe_records_expected': 480,
}
pathlib.Path(w, 'build', 'build-provenance.json').write_text(json.dumps(out, indent=2) + '\n')
print('wrote build-provenance.json')
PY
    echo "p413.1 $mode done: job=${SLURM_JOB_ID:-unset}"
elif [[ "$mode" == "cell" ]]; then
    threads=${1:?threads required}
    [[ "$threads" == "1" || "$threads" == "8" ]] || { echo "ERROR: cell threads must be 1 or 8" >&2; exit 2; }
    [[ -f "$W/cells.tsv" ]] || { echo "ERROR: missing $W/cells.tsv" >&2; exit 2; }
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
allocated, measured = expand(sys.argv[1]), expand(sys.argv[2])
if not measured <= allocated:
    raise SystemExit(f'ERROR: measured CPUs {sorted(measured)} are not inside allocated CPUs {sorted(allocated)}')
PY
    fi
    if [[ "$REHEARSE" != "1" && "$OBSERVER_CPUS" == "-" ]]; then
        echo "ERROR: no observer CPUs outside the measured L3 domain" >&2
        exit 2
    fi
    echo "p413.1 cell init: threads=$threads measured_cpus=$MEASURED_CPUS observer_cpus=$OBSERVER_CPUS job=${SLURM_JOB_ID:-unset}"
    if [[ "$OBSERVER_CPUS" != "-" ]]; then
        taskset -pc "$OBSERVER_CPUS" $$ >/dev/null
    fi
    job=${SLURM_JOB_ID:-manual}
    probe_out="$W/probe/${job}.jsonl"
    : > "$probe_out"
    cells_log="$W/cells/${job}.tsv"
    printf 'step\tcell_id\tthreads\tarm\tround\tlabel\tstarted_at\tended_at\trc\n' > "$cells_log"
    mapfile -t rows < <(awk -F'\t' -v t="$threads" 'NR>1 && $2==t' "$W/cells.tsv")
    [[ ${#rows[@]} -gt 0 ]] || { echo "ERROR: no cells.tsv rows for threads=$threads" >&2; exit 2; }
    for item in before:1 after:1 after:2 before:2 before:3 after:3; do
        arm=${item%%:*}; ROUND_NO=${item##*:}
        if [[ "$REHEARSE" != "1" ]]; then
            evo2_check_power_state / before
            evo2_idle_gate "$H" "$allocated_cpus" python3
        fi
        if (( ROUND_NO % 2 == 0 )); then
            mapfile -t ordered < <(printf '%s\n' "${rows[@]}" | tac)
        else
            ordered=("${rows[@]}")
        fi
        for row in "${ordered[@]}"; do
            IFS=$'\t' read -r cid _ m n shape mode label threshold <<< "$row"
            run_label="p413.1-lu-${arm}-${threads}t-${m}x${n}-t${label}-r${ROUND_NO}-j${job}"
            started=$(date -Iseconds)
            echo "measure: label=$run_label threads=$threads measured=$MEASURED_CPUS threshold=$threshold"
            local_rc=0
            run_probe "$arm" "$threads" "$m" "$n" "$threshold" 5 250 "$run_label" "$probe_out" || local_rc=$?
            ended=$(date -Iseconds)
            printf 'measure\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                "$cid" "$threads" "$arm" "$ROUND_NO" "$run_label" "$started" "$ended" "$local_rc" >> "$cells_log"
            if [[ "$local_rc" -ne 0 ]]; then
                rc=$local_rc
                break 2
            fi
        done
        if [[ "$REHEARSE" != "1" ]]; then
            evo2_check_power_state / after
        fi
    done
    echo "p413.1 cell done: threads=$threads job=${SLURM_JOB_ID:-unset} records=$(wc -l < "$probe_out") rc=$rc"
elif [[ "$mode" == "rehearse" ]]; then
    m=${1:?m required}; n=${2:?n required}; thresholds=${3:?thresholds required}
    IFS=',' read -r -a thr_list <<< "$thresholds"
    probe_out="$W/rehearsal/rehearsal.jsonl"
    : > "$probe_out"
    cells_log="$W/rehearsal/rehearsal.tsv"
    printf 'step\tcell_id\tthreads\tarm\tround\tlabel\tstarted_at\tended_at\trc\n' > "$cells_log"
    declare -A MEASURED_BY_THREADS OBSERVER_BY_THREADS
    for threads in 1 8; do
        read -r MEASURED_BY_THREADS[$threads] OBSERVER_BY_THREADS[$threads] < <(cpu_sets_for "$threads")
    done
    for threads in 1 8; do
        MEASURED_CPUS=${MEASURED_BY_THREADS[$threads]}
        OBSERVER_CPUS=${OBSERVER_BY_THREADS[$threads]}
        echo "p413.1 rehearse: threads=$threads shape=${m}x${n} thresholds=$thresholds measured_cpus=$MEASURED_CPUS observer_cpus=$OBSERVER_CPUS"
        for arm in before after; do
            ROUND_NO=1
            for thr in "${thr_list[@]}"; do
                label="p413.1-lu-rehearse-${arm}-${threads}t-${m}x${n}-t${thr}-r1-jmanual"
                started=$(date -Iseconds)
                local_rc=0
                run_probe "$arm" "$threads" "$m" "$n" "$thr" 5 250 "$label" "$probe_out" || local_rc=$?
                ended=$(date -Iseconds)
                printf 'measure\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
                    "rehearse-t${threads}-${m}x${n}-${thr}" "$threads" "$arm" "1" "$label" "$started" "$ended" "$local_rc" >> "$cells_log"
                if [[ "$local_rc" -ne 0 ]]; then
                    rc=$local_rc
                    break 2
                fi
            done
        done
    done
    echo "p413.1 rehearse done: shape=${m}x${n} thresholds=$thresholds records=$(wc -l < "$probe_out") rc=$rc"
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

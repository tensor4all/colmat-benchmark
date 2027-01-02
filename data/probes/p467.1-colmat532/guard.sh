#!/usr/bin/env bash
# Host, power, idle guards and host-facts recorder for keyaki.
# Sourced by batch scripts after `cd "$SLURM_SUBMIT_DIR"`.

get_allocated_cpus() {
    python3 - <<'PY'
from pathlib import Path
spec = ""
for line in Path("/proc/self/status").read_text().splitlines():
    if line.startswith("Cpus_allowed_list:"):
        spec = line.split(":", 1)[1].strip()
        break
cpus = []
for part in spec.split(","):
    part = part.strip()
    if not part:
        continue
    if "-" in part:
        lo, hi = part.split("-", 1)
        cpus.extend(range(int(lo), int(hi) + 1))
    else:
        cpus.append(int(part))
print(" ".join(str(c) for c in sorted(cpus)))
PY
}

slice_cpus_from_alloc() {
    local count="$1"
    shift
    local -a arr=("$@")
    local out=""
    local i
    for (( i = 0; i < count; i++ )); do
        if [[ -n "$out" ]]; then out+=","; fi
        out+="${arr[$i]}"
    done
    echo "$out"
}

check_host_and_power() {
    local phase="$1"
    local host
    host="$(hostname -s)"
    if [[ "$host" != "keyaki" ]]; then
        echo "ERROR($phase): unexpected hostname '$host' (expected keyaki)" >&2
        exit 2
    fi
    local nproc_all
    nproc_all="$(nproc --all)"
    if [[ "$nproc_all" != "64" ]]; then
        echo "ERROR($phase): unexpected nproc --all '$nproc_all' (expected 64)" >&2
        exit 2
    fi
    local boost
    boost="$(tr -d '[:space:]' < /sys/devices/system/cpu/cpufreq/boost)"
    if [[ "$boost" != "0" ]]; then
        echo "ERROR($phase): cpufreq/boost='$boost', expected 0" >&2
        exit 2
    fi
    local cpu gov
    for cpu in $(get_allocated_cpus); do
        gov="$(tr -d '[:space:]' < "/sys/devices/system/cpu/cpu${cpu}/cpufreq/scaling_governor")"
        if [[ "$gov" != "performance" ]]; then
            echo "ERROR($phase): cpu${cpu} governor='$gov', expected performance" >&2
            exit 2
        fi
    done
    local thp load
    thp="$(cat /sys/kernel/mm/transparent_hugepage/enabled 2>/dev/null || echo unknown)"
    load="$(cut -d' ' -f1-3 /proc/loadavg)"
    echo "power_check($phase): OK host=$host nproc_all=$nproc_all nproc_alloc=$(nproc) governor=performance boost=0 thp='$thp' load='$load'"
}

check_idle_domain() {
    local phase="$1"
    local max_retries="${2:-3}"
    local attempt=1
    local prefix=()
    if [[ -n "${OBSERVER_PIN:-}" ]]; then
        prefix=(taskset -c "$OBSERVER_PIN")
    fi
    local watch_args=()
    local part lo hi
    local -a parts
    IFS=',' read -ra parts <<< "$WATCH_CPUS"
    for part in "${parts[@]}"; do
        if [[ "$part" == *-* ]]; then
            lo="${part%-*}"
            hi="${part#*-}"
            watch_args+=($(seq "$lo" "$hi"))
        else
            watch_args+=("$part")
        fi
    done
    while (( attempt <= max_retries )); do
        if "${prefix[@]}" python3 - "$phase" "${IDLE_SECS:-3}" "${MAX_BUSY_PCT:-5.0}" "${watch_args[@]}" <<'PY'
import sys, time

phase = sys.argv[1]
secs = float(sys.argv[2])
max_busy = float(sys.argv[3])
cpus = [int(x) for x in sys.argv[4:]]

def read_stat():
    res = {}
    with open("/proc/stat") as f:
        for line in f:
            if line.startswith("cpu") and len(line) > 3 and line[3].isdigit():
                parts = line.split()
                cid = int(parts[0][3:])
                vals = [int(x) for x in parts[1:]]
                idle = vals[3] + (vals[4] if len(vals) > 4 else 0)
                total = sum(vals)
                res[cid] = (idle, total)
    return res

s1 = read_stat()
time.sleep(secs)
s2 = read_stat()

worst_cpu = None
worst_busy = -1.0
for c in cpus:
    di = s2[c][0] - s1[c][0]
    dt = s2[c][1] - s1[c][1]
    busy = 0.0 if dt <= 0 else (1.0 - di / dt) * 100.0
    if busy > worst_busy:
        worst_busy = busy
        worst_cpu = c

print(f"idle_check({phase}): worst_cpu={worst_cpu} worst_busy_pct={worst_busy:.2f}% limit={max_busy:.2f}%")
if worst_busy > max_busy:
    sys.exit(75)
PY
        then
            return 0
        fi
        if (( attempt < max_retries )); then
            echo "idle_check($phase): busy on attempt $attempt/$max_retries, waiting 10s" >&2
            sleep 10
        fi
        attempt=$((attempt + 1))
    done
    echo "ERROR: idle_check($phase) exceeded ${MAX_BUSY_PCT:-5.0}% busy ceiling" >&2
    exit 75
}

dump_host_facts() {
    local out="$1"
    {
        echo "=== date_utc ==="
        date -u +%Y-%m-%dT%H:%M:%SZ
        echo "=== hostname ==="
        hostname
        echo "=== uname ==="
        uname -a
        echo "=== rustc ==="
        rustc --version
        echo "=== cargo ==="
        cargo --version
        echo "=== gfortran ==="
        gfortran --version | head -1
        echo "=== nproc ==="
        nproc
        echo "=== nproc_all ==="
        nproc --all
        echo "=== lscpu ==="
        lscpu
        echo "=== free_h ==="
        free -h
        echo "=== sysfs_and_proc ==="
        echo "boost: $(cat /sys/devices/system/cpu/cpufreq/boost 2>/dev/null || echo unknown)"
        echo "governor_cpu0: $(cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 2>/dev/null || echo unknown)"
        echo "thp_enabled: $(cat /sys/kernel/mm/transparent_hugepage/enabled 2>/dev/null || echo unknown)"
        echo "thp_defrag: $(cat /sys/kernel/mm/transparent_hugepage/defrag 2>/dev/null || echo unknown)"
        echo "loadavg: $(cat /proc/loadavg)"
        grep -E '^(Cpus_allowed|Mems_allowed)' /proc/self/status || true
        echo "=== manifest ==="
        cat manifest.json
    } > "$out"
}

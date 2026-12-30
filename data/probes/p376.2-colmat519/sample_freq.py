#!/usr/bin/env python3
"""Sample scaling_cur_freq for a CPU list until terminated (p376.2 stage probe)."""
import pathlib
import sys
import time


def expand(spec):
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            out.extend(range(int(a), int(b) + 1))
        elif part:
            out.append(int(part))
    return out


def main():
    if len(sys.argv) < 3:
        raise SystemExit("usage: sample_freq.py <cpus> <out.csv> [interval_s]")
    cpus = expand(sys.argv[1])
    out = pathlib.Path(sys.argv[2])
    interval = float(sys.argv[3]) if len(sys.argv) > 3 else 0.1
    with out.open("w") as fh:
        fh.write("ts_ns\tcpu\tfreq_khz\n")
        fh.flush()
        while True:
            ts = time.time_ns()
            for c in cpus:
                try:
                    v = int(
                        pathlib.Path(
                            f"/sys/devices/system/cpu/cpu{c}/cpufreq/scaling_cur_freq"
                        ).read_text().strip()
                    )
                except Exception:
                    v = -1
                fh.write(f"{ts}\t{c}\t{v}\n")
            fh.flush()
            time.sleep(interval)


if __name__ == "__main__":
    main()

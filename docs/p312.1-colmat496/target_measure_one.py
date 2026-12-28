#!/usr/bin/env python3
"""Run one tlinalg-rs#143 driver arm under taskset and record panel/whole medians."""
import argparse
import json
import os
import pathlib
import statistics
import subprocess
import time


def parse_cpus(spec):
    out = []
    for part in spec.split(','):
        if '-' in part:
            a, b = part.split('-')
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def freq_khz(cpus):
    vals = []
    for c in cpus:
        try:
            vals.append(int(pathlib.Path(f'/sys/devices/system/cpu/cpu{c}/cpufreq/scaling_cur_freq').read_text().strip()))
        except OSError:
            pass
    return vals


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--arm', required=True, choices=['baseline', 'candidate'])
    ap.add_argument('--binary', type=pathlib.Path, required=True)
    ap.add_argument('--rows', type=int, required=True)
    ap.add_argument('--cols', type=int, default=256)
    ap.add_argument('--dtype', default='f64')
    ap.add_argument('--threads', type=int, required=True)
    ap.add_argument('--repeats', type=int, default=7)
    ap.add_argument('--cpus', required=True)
    ap.add_argument('--out', type=pathlib.Path, required=True)
    args = ap.parse_args()
    cpus = parse_cpus(args.cpus)
    before = freq_khz(cpus)
    env = os.environ.copy()
    env.update(
        HH143_APPROACH='control',
        HH143_ROWS=str(args.rows),
        HH143_COLS=str(args.cols),
        HH143_TYPE=args.dtype,
        HH143_THREADS=str(args.threads),
        HH143_REPEATS=str(args.repeats),
        RAYON_NUM_THREADS='1',
        OPENBLAS_NUM_THREADS='1',
        OMP_NUM_THREADS='1',
        MKL_NUM_THREADS='1',
    )
    argv = ['taskset', '-c', args.cpus, str(args.binary),
            'householder::issue143::benchmark', '--ignored', '--exact', '--nocapture',
            '--test-threads=1']
    t0 = time.time()
    p = subprocess.run(argv, env=env, text=True, capture_output=True)
    wall = time.time() - t0
    after = freq_khz(cpus)
    record = {
        'arm': args.arm,
        'binary': str(args.binary),
        'rows': args.rows,
        'cols': args.cols,
        'dtype': args.dtype,
        'threads': args.threads,
        'repeats': args.repeats,
        'measured_cpus': args.cpus,
        'returncode': p.returncode,
        'wall_seconds': round(wall, 4),
        'mhz_before': round(statistics.median(before) / 1000.0, 4) if before else None,
        'mhz_after': round(statistics.median(after) / 1000.0, 4) if after else None,
        'mhz_after_min': round(min(after) / 1000.0, 4) if after else None,
        'stdout': p.stdout,
        'stderr': p.stderr,
    }
    samples = {'panel': [], 'whole': []}
    summaries = {}
    accuracy = None
    for line in p.stdout.splitlines():
        line = line.removeprefix('test householder::issue143::benchmark ... ')
        parts = line.split(',')
        if parts[0] == 'sample' and len(parts) >= 5 and parts[1] in samples:
            samples[parts[1]].append(int(parts[3]))
        elif parts[0] == 'summary' and len(parts) >= 9 and parts[1] in ('panel', 'whole'):
            summaries[parts[1]] = {
                'threads': int(parts[2]), 'degree': int(parts[3]), 'blocks': int(parts[4]),
                'median_ns': int(parts[5]), 'min_ns': int(parts[6]), 'max_ns': int(parts[7]),
            }
        elif parts[0] == 'accuracy' and len(parts) >= 3:
            accuracy = {'residual': float(parts[1]), 'orthogonality': float(parts[2])}
    record['samples'] = samples
    record['summaries'] = summaries
    record['accuracy'] = accuracy
    args.out.write_text(json.dumps(record, indent=2) + '\n')
    if p.returncode != 0:
        raise SystemExit(f'{args.arm} driver failed rc={p.returncode}\n{p.stderr}\n{p.stdout}')


if __name__ == '__main__':
    main()

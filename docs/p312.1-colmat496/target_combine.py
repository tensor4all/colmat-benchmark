#!/usr/bin/env python3
"""Combine the two arm records of one target cell into one result JSON."""
import argparse
import json
import os
import pathlib
import socket

FLOOR_KHZ = 2850000.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--job-id', required=True)
    ap.add_argument('--cell-id', required=True)
    ap.add_argument('--run', required=True)
    ap.add_argument('--family', required=True, choices=['panel', 'whole'])
    ap.add_argument('--shape', required=True)
    ap.add_argument('--dtype', required=True)
    ap.add_argument('--threads', required=True)
    ap.add_argument('--baseline', type=pathlib.Path, required=True)
    ap.add_argument('--candidate', type=pathlib.Path, required=True)
    ap.add_argument('--out', type=pathlib.Path, required=True)
    args = ap.parse_args()
    base = json.loads(args.baseline.read_text())
    cand = json.loads(args.candidate.read_text())
    for arm in (base, cand):
        if arm['returncode'] != 0 or args.family not in arm['summaries'] or arm['accuracy'] is None:
            raise SystemExit(f"incomplete arm {arm['arm']} for job {args.job_id}")
        if arm['summaries'][args.family]['degree'] != int(args.threads):
            raise SystemExit(f"degree mismatch in {arm['arm']} for job {args.job_id}")
    b_ns = base['summaries'][args.family]['median_ns']
    c_ns = cand['summaries'][args.family]['median_ns']
    mhz_after = cand['mhz_after']
    mhz_min = min(v for v in (base['mhz_after_min'], cand['mhz_after_min']) if v is not None)
    record = {
        'job_id': args.job_id,
        'cell_id': args.cell_id,
        'run': args.run,
        'family': args.family,
        'shape': args.shape,
        'dtype': args.dtype,
        'threads': int(args.threads),
        'host': socket.gethostname(),
        'nproc': os.cpu_count(),
        'mhz': mhz_after,
        'mhz_min': mhz_min,
        'frequency_below_floor': bool(mhz_min < FLOOR_KHZ / 1000.0),
        'baseline_ns': b_ns,
        'candidate_ns': c_ns,
        'baseline_median_ms': b_ns / 1e6,
        'candidate_median_ms': c_ns / 1e6,
        'candidate_over_baseline': c_ns / b_ns,
        'baseline_whole_ns': base['summaries']['whole']['median_ns'],
        'candidate_whole_ns': cand['summaries']['whole']['median_ns'],
        'baseline_panel_ns': base['summaries']['panel']['median_ns'],
        'candidate_panel_ns': cand['summaries']['panel']['median_ns'],
        'accuracy_baseline': base['accuracy'],
        'accuracy_candidate': cand['accuracy'],
        'measured_cpus': base['measured_cpus'],
        'repeats': base['repeats'],
    }
    args.out.write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps(record, indent=2))


if __name__ == '__main__':
    main()

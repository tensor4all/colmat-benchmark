# K3 `pack_b` on evo2 (#340)

**Status: submitted, no records yet.** Jobs are queued; this page has no measurements until their
records are added here.

The other 28 K3 cells are recorded in `../k3-copy-packing-2026-12-23/`.

## Jobs

One Slurm job per shape (`perf`, `--exclusive`), column-major and row-major in the same job.
Harness `b494f41c2d0360885636d8a48c30ab6a9a96557d`.

| shape | 16x16 | 32x32 | 64x64 | 256x256 | 512x512 | 1024x1024 |
|---|---|---|---|---|---|---|
| Slurm job | 1788 | 1789 | 1790 | 1791 | 1792 | 1793 |

```bash
sbatch -p perf -t 00:30:00 --chdir=<checkout> scripts/evo2/probe.sbatch K3-copy-packing -- \
    --targets pack_b --shapes <MxN>
```

with `EVO2_PROBE_WORK_ROOT` set to a directory outside any checkout. Each job writes
`K3-copy-packing-job-<id>/records.jsonl` there and validates it against the record schema and the
grid. To finish: check that all 6 jobs exited 0, concatenate the 12 records into
`records/K3-copy-packing.jsonl` here, and replace this status with the host, frequency and
foreign-load facts of the runs.

## Reading `pack_b`

- A shape `MxN` is an M-deep, N-column B. The strip width is the one gemm uses for an M-row product
  (8 for M <= 48 on AVX-512, else 4), recorded as `kernel`.
- The time is the sum of what the `bench-probe` hook reports for each call. It includes about one
  clock read per call, which matters for the 16x16 panel.
- gemm does not pack B in every call, so this is a cost per packed panel, not per product.
- The code is `pack_rhs` of `t4a-private-gemm-x86` at `92948239` (unreleased). That function is the
  same source as in the 0.1.34 release colmat-next-rs locks.

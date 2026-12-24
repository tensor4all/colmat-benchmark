# K3 `pack_b` on evo2 (#340)

**Status: complete.** All six jobs exited `0:0`; all 12 single-threaded records are in
[`records/K3-copy-packing.jsonl`](records/K3-copy-packing.jsonl).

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
grid. The file here concatenates the six outputs byte for byte.

The job manifests record `EVO-X2` (AMD Ryzen AI MAX+ 395, 16 logical CPUs, SMT and
boost off, performance governor, 3000000 kHz scaling cap). The 1T runs used CPU `0`
with observer CPUs `8-15`. All 30 guard logs report CPU `0` idle before and after on
attempt 1. Every row passed the active-core frequency check against the recorded
2850000 kHz floor; the per-row readings are in the JSONL.

## Reading `pack_b`

- A shape `MxN` is an M-deep, N-column B. The strip width is the one gemm uses for an M-row product
  (8 for M <= 48 on AVX-512, else 4), recorded as `kernel`.
- The published median is taken over per-sample mean times per packed panel: the producer divides
  the sum of the `bench-probe` hook timings by the number of calls in each sample (256 for 16x16;
  see [`k3-probe/src/main.rs:101–107`](../../../k3-probe/src/main.rs#L101-L107)). The timing includes
  about one clock read per call, which matters for the 16x16 panel.
- gemm does not pack B in every call, so this is a cost per packed panel, not per product.
- The code is `pack_rhs` of `t4a-private-gemm-x86` at `92948239` (unreleased). That function is the
  same source as in the 0.1.34 release colmat-next-rs locks.

# p123.3: packed SYRK versus generic fallback (WIP)

Refs tensor4all/colmat-rs#281.

Measurement pin: `3fff0bda064557466ca8e38bf901a6806bb5a54a` (verified as the remote default-branch HEAD at preflight). This probe does not use or change the publication pin in `pins/colmat.rev` (`7b9ad9af145a9ee61eff22def10fdc9453562398`).

Default-branch evidence: `git merge-base --is-ancestor 3fff0bda064557466ca8e38bf901a6806bb5a54a origin/main` → `rc=0` (no stdout).

Planned grid: f64 column-major, n = 512/1024/2048, block size = 32/64, 1/4 threads, trailing update and full factorization. Compare packed, generic and production in the same benchmark binary, keeping the existing correctness checks. Production dispatch is unchanged.

Official rows: evo2 only, performance governor and boost off, one exclusive Slurm job per cell. Record effective affinity, per-cell active MHz, median seconds, GFLOP/s and packed/generic time ratio. No root rows.

Any optional evo (gfx1150) comparison is a same-binary boost-on ratio, not an absolute value.

## Phase 1: Slurm dry run (EVO-X2)

One exclusive job per `(n, bs, threads)` cell: 12 jobs, each producing six rows (three routes × update/factor). The existing `measure.py colmat-llt-281` path verifies the routes and runs the three interleaved arms in one `llt_route_bench` binary. No dispatch changes. Each job writes to `~/work/colmat-p123-3-2026-12-18/out/<job-id>/`. Use `rows.csv`: `threads_req` is the thread budget, `f_median_ms / 1000` is median seconds, and `f_gflops` is throughput. The job ID is the directory name.

MHz min/median/max apply to the accepted guarded timing process (all six rows share that sample window), not to individual arms. Preserve the frequency source, sample counts and verdict: active APERF/MPERF if readable, otherwise `scaling_cur_freq`; null/UNMEASURED is not PASS. Do not interpret FAIL as a valid frequency-controlled result. The job checks boost/governor before and via an EXIT trap after.

```bash
cd ~/work/colmat-p123-3-2026-12-18/harness
for n in 512 1024 2048; do for bs in 32 64; do for t in 1 4; do
    printf 'n=%s bs=%s threads=%s: ' "$n" "$bs" "$t"
    sbatch --test-only benchmarks/probes/p123-3-packed-syrk/cell.sbatch "$n" "$bs" "$t" 2>&1
done; done; done
```

```text
n=512 bs=32 threads=1: sbatch: Job 294 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=512 bs=32 threads=4: sbatch: Job 295 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=512 bs=64 threads=1: sbatch: Job 296 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=512 bs=64 threads=4: sbatch: Job 297 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=1024 bs=32 threads=1: sbatch: Job 298 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=1024 bs=32 threads=4: sbatch: Job 299 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=1024 bs=64 threads=1: sbatch: Job 300 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=1024 bs=64 threads=4: sbatch: Job 301 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=2048 bs=32 threads=1: sbatch: Job 302 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=2048 bs=32 threads=4: sbatch: Job 303 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=2048 bs=64 threads=1: sbatch: Job 304 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
n=2048 bs=64 threads=4: sbatch: Job 305 to start at 2026-12-19T00:12:05 using 16 processors on nodes EVO-X2 in partition perf
```

Dry run passed 12/12; IDs above are scheduler estimates, not submitted jobs. No build or timings were run on EVO-X2. At 20:50 JST, check `squeue -u "$USER"` once; if any job is running or pending, report IDs/states and do not submit. If clear, use the same loop with `sbatch --parsable` instead of `sbatch --test-only` and record the actual IDs against the cells. No polling.

Submission budget: `--time=00:15:00` per cell (the staged template budget).
This is a provisional cap, not a measured estimate: each job runs an idle gate,
a release build (cold cache possible), correctness checks and a single 15-rep
timing pass at n ≤ 2048. The cap allows for build and guard overhead and is half
the perf partition maximum.

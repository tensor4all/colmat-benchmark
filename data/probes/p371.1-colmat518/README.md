# p371.1: colmat-rs#518 evo2 quiet-host before/after rows

Status: in progress — dry runs `9833`–`9885` all PASS; chain submitted: build `9886`, cells `9887`–`9938` (see [jobs.tsv](jobs.tsv), [dry-runs.tsv](dry-runs.tsv)). The evo2 queue is busy behind other exclusive jobs, so the chain is still pending.

- before: `f62ce33db86be6751e3e5af2af8f556543c341da` (colmat-rs PR #518 base / main at base)
- after: `7701004debc4cb07f4a84b6b1e54ab06057e4c37` (colmat-rs PR #518 head)
- upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- harness: `307a1145dfaae60219dbd0753673a5ae183da1f8` (colmat-benchmark main plus the
  `p371-518-f` / `p371-518-c` suite declarations)
- toolkit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- host: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off, boost 0,
  governor performance, 3.0 GHz cap; 4T measured CPUs 0-3, 16T 0-15.

Grid: 13 shapes x 2 threads (4T, 16T) x 2 revisions = 52 cells, one cell per
`sbatch -p perf --exclusive` job. Build job is the `afterok` parent; cells form one `afterany`
chain. Each cell uses `record_run.py --reps 5 --aa 3 --prime-ms 250 --no-publish
--allow-local-commits` (15 timed samples per row, median).

Results, host/frequency evidence, raw runs and the before/after table will be added after the
chain completes.

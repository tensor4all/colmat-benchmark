# p371.1: colmat-rs#518 evo2 quiet-host before/after rows

Before = `f62ce33db86be6751e3e5af2af8f556543c341da` (colmat-rs PR #518 base / `main` at the base),
after = `bbbb502a73a971fb2e49ab25a9d74abc1b4eb577` (colmat-rs#518 head, APPROVE + green CI at
that head; the rejected head `7701004d` is not used).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).

Status: in progress — dry runs `10025`–`10027` all PASS ([dry-runs.tsv](dry-runs.tsv)); chain submitted: build `10028`, cells `10029` (4T) and `10030` (16T) ([jobs.tsv](jobs.tsv)). Waiting for the jobs to run.

## Protocol

- Probe cells: the 13 cells of the PR's expected-improvement list (householder_apply, qr,
  qr_factor, lu, svd_values, eigh and tiny gemm; f64/c64; F and C order) at 4T and 16T.
- Two `sbatch -p perf --exclusive` cell jobs on evo2: one for 4T, one for 16T. Each cell job
  runs all 13 probe cells for its thread count, before/after alternating ABBA in the same job,
  three rounds per arm (`before, after, after, before, before, after`). Each arm-round invokes
  `record_run.py` once for the F-order suite and once for the C-order suite with the exact cells
  selected (`--cells`). One `build` job is the parent of both cell jobs with `afterok`; the 16T
  cell waits on the 4T cell with `afterany`.
- Each run uses `scripts/record_run.py ... --reps 5 --aa 3 --prime-ms 250 --no-publish
  --allow-local-commits`; the cell median is the median over all AA samples of the three runs
  of that arm (9 samples per arm per cell).
- Host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor performance, 3.0 GHz cap; 4T measured CPUs 0-3 (observer 8-15), 16T
  measured CPUs 0-15 (unobserved, as declared for the profile).

Jobs: build `10028` ([build-provenance.json](build-provenance.json)), measuring cells `10029`
(4T) and `10030` (16T) in [jobs.tsv](jobs.tsv). Results, host/frequency evidence, raw runs
and the before/after table will be added after the chain completes.

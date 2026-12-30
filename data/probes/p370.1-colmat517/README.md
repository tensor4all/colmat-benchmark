# p370.1: colmat-rs#517 triangular_solve f64 order f quiet-host before/after rows on evo2

Before = `f62ce33db86be6751e3e5af2af8f556543c341da` (merge-base of colmat-rs `main` with the
PR head), after = `59b6b404305c284c6a2437aa5077ad1e415dec61` (colmat-rs#517 head).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).

Status: measuring under the owner's ABBA rule (2026-12-30 10:27).

## Protocol

- Cells: `triangular_solve`, f64, F order, k=1, n in {1024, 1536}, threads 4 and 8.
- Two `sbatch -p perf --exclusive` cell jobs on evo2: one for 4T, one for 8T. Each cell job
  runs both shapes with before/after alternating ABBA in the same job, three rounds per arm
  (`before, after, after, before, before, after`). One `build` job is the parent of both cell
  jobs with `afterok`; the 8T cell waits on the 4T cell with `afterany`.
- Each run uses `scripts/record_run.py ... --reps 5 --aa 3 --prime-ms 250 --no-publish
  --allow-local-commits`; the cell median is the median over all AA samples of the three runs
  of that arm (9 samples per arm per cell).
- Each cell also runs `scripts/candidate_compare.py` for each ABBA round pair as a diagnostic
  faer-control record; a control refusal is recorded in `compare/<job>.status.tsv` and does not
  discard the ABBA rows.
- All jobs are `--exclusive`, boost off, governor performance, profile
  `evo2-zen5-16c-smt-off`, observer CPUs 8-15, measured CPUs 0-3 (4T) / 0-7 (8T). Host, nproc
  and MHz are recorded with every row.

## Earlier chain

The earlier 8-cell chain `9824`-`9832` failed before measuring because the pinned
campaign-toolkit `4d1ddd57` rejects a vendorless suite when `benchmarks/campaign.yaml` has a
`{vendor}` build template (`campaign-toolkit#193`).  The suite therefore declares the OpenBLAS
arm (`lapack-openblas`), and `run.sbatch` builds and records with `--vendor openblas` while
keeping the colmat/faer rows as the comparison of interest.  The chain `9956`-`9964` was
superseded by the ABBA design before it measured; its records are kept in
`jobs-9956.tsv` / `dry-runs-9956.tsv`.  No job of another user was touched.

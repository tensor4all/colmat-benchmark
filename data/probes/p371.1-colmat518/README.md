# p371.1: colmat-rs#518 evo2 quiet-host before/after rows

Before = `460d103b6dafff60850a99233decaecf7a1550cf` (colmat-rs#518 base on `main`, one commit
after `f62ce33d`: includes #517 triangular_solve).
After = `335fb5f76621695821f6636966025356c9e9d679` (colmat-rs#518 head: merge of `main` into the
branch, APPROVE + 13/13 green CI; the old head `bbbb502a` and rejected head `7701004d` are not used).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).

Status: resubmitted at `335fb5f7` (before `460d103b`, PR base on `main`). The first chain (build
`10028`, cells `10029` 4T and `10030` 16T) failed before measuring in the first `record_run` of
both cell jobs with `ERROR: suite 'p371-518-f': measured.build_argv requires a vendor, but
runs[0].engines has no vendor entry` (pinned campaign-toolkit `4d1ddd57` rejects a vendorless
suite when `benchmarks/campaign.yaml` has a `{vendor}` build template; the earlier
`sbatch --test-only` dry runs only checked scheduling). The suites now declare the OpenBLAS arm
(`lapack-openblas`) and `run.sbatch` builds/records with `--vendor openblas`, keeping
colmat/faer as the comparison of interest, as p370.1 did. After re-pinning, `record_run.py
--rehearse-only` passed on evo for both suites and both arms (before/after, 4T probe cells;
16T is not available on the 12-CPU evo worker), and the evo2 `--test-only` dry runs passed
(`dry-runs.tsv`). The replacement chain is build `10081` (COMPLETED, exit 0), cell `10082`
(4T, COMPLETED, exit 0, all six ABBA arm-rounds for both suites) and cell `10083` (16T,
TIMEOUT at the 01:00:00 limit). Job `10083` finished 16T rounds 1 and 2 for both suites
(eight runs) and was cut off during the C-order before-round-2 run, leaving that run
incomplete and round 3 unmeasured. A second evo2 job will run only the missing 16T work
(C-order before round 2, and both suites for before/after round 3).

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

Jobs: build `10081` ([build-provenance.json](build-provenance.json)), measuring cells `10082`
(4T) and `10083` (16T) in [jobs.tsv](jobs.tsv); the failed earlier chain was `10028`-`10030`.
Results, host/frequency evidence, raw runs and the before/after table will be added after the
chain completes.

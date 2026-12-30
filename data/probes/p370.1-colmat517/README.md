# p370.1: colmat-rs#517 triangular_solve f64 order f quiet-host before/after rows on evo2

Before = `f62ce33db86be6751e3e5af2af8f556543c341da` (merge-base of colmat-rs `main` with the
PR head), after = `59b6b404305c284c6a2437aa5077ad1e415dec61` (colmat-rs#517 head).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).

Status: complete — all four cells (n=1024 and 1536, f64, F order, 4T and 8T) measured under the
owner's ABBA rule (2026-12-30 10:27).

## Protocol

- Cells: `triangular_solve`, f64, F order, k=1, n in {1024, 1536}, threads 4 and 8.
- Two `sbatch -p perf --exclusive` cell jobs on evo2: one for 4T, one for 8T. Each cell job
  runs both shapes with before/after alternating ABBA in the same job, three rounds per arm
  (`before, after, after, before, before, after`). One `build` job is the parent of both cell
  jobs with `afterok`; the 8T cell waits on the 4T cell with `afterany`.
- Each run uses `scripts/record_run.py ... --reps 5 --aa 3 --prime-ms 250 --no-publish
  --allow-local-commits`; the cell median is the median over all AA samples of the three runs
  of that arm (9 samples per arm per cell).
- Host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor performance, 3.0 GHz cap. Observer CPUs 8-15; measured CPUs 0-3 (4T) /
  0-7 (8T). All 72 rows have `allocation_ok=true`, host `EVO-X2`, nproc 16.
- MHz per run is in [rows.tsv](rows.tsv); per-cell medians are 2964.5–2969.5 MHz (range
  2963.7–2971.5 across the 24 colmat runs). The 2,000,000 kHz idle P-state samples make
  `frequency_below_floor: true` on every run (recorded without failing the run, as in earlier
  evo2 probes).
- Vendor arm: OpenBLAS 0.3.32 (static, Cooperlake, MAX_THREADS=16).
- Jobs: dry run `9968`–`9970` (all PASS in [dry-runs.tsv](dry-runs.tsv)), build `9971`
  ([build-provenance.json](build-provenance.json)), measuring cells `9972` (4T) and `9973`
  (8T) in [jobs.tsv](jobs.tsv). Results and logs live under `~/work/p370.1-colmat517/` on
  evo2; the raw run directories, compare records and logs are archived here.
- Each cell also ran `scripts/candidate_compare.py` for each ABBA round pair as a diagnostic
  faer-control record ([compare/](compare/), `compare/*.status.tsv`). Nine of twelve round
  pairs were accepted; three were refused in the unchanged faer control (1024 4T r1,
  1536 4T r3, 1536 8T r2) and are kept in [logs/](logs/). The ABBA rows are not discarded by
  those diagnostic refusals.

## Per-cell results

`before` is `f62ce33d`, `after` is `59b6b404`; values are the median over the 9 AA samples
(three ABBA rounds × 3 AA repeats), spread is min–max of those 9 samples. Ratio is
`after / before` (<1 means the PR is faster).

| Shape | Threads | Before ms | Before spread | After ms | After spread | Ratio | Before/After MHz | Job |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | ---: |
| 1024 | 4 | 0.080147 | 0.078707–0.082098 | 0.069148 | 0.067418–0.070748 | 0.8628 | 2969.5 / 2969.5 | `9972` |
| 1024 | 8 | 0.064898 | 0.062998–0.068897 | 0.059298 | 0.056508–0.061168 | 0.9137 | 2966.9 / 2964.5 | `9973` |
| 1536 | 4 | 0.169125 | 0.161645–0.170836 | 0.120356 | 0.117716–0.126676 | 0.7116 | 2968.5 / 2967.0 | `9972` |
| 1536 | 8 | 0.149325 | 0.136866–0.151905 | 0.103726 | 0.102477–0.110686 | 0.6946 | 2964.9 / 2965.4 | `9973` |

Faer controls pooled over the same 9 samples per arm: 1024 4T 1.0194, 1024 8T 0.9912,
1536 4T 1.0591, 1536 8T 1.0002 (before → after medians in [summary.tsv](summary.tsv)).

## Earlier chain

The earlier 8-cell chain `9824`-`9832` failed before measuring because the pinned
campaign-toolkit `4d1ddd57` rejects a vendorless suite when `benchmarks/campaign.yaml` has a
`{vendor}` build template (`campaign-toolkit#193`).  The suite therefore declares the OpenBLAS
arm (`lapack-openblas`), and `run.sbatch` builds and records with `--vendor openblas` while
keeping the colmat/faer rows as the comparison of interest.  The chain `9956`-`9964` was
superseded by the ABBA design before it measured; its records are kept in
`jobs-9956.tsv` / `dry-runs-9956.tsv`.  No job of another user was touched.

## Files

- [rows.tsv](rows.tsv): 72 rows (24 runs × 3 backends), with arm, round, job, host, nproc,
  threads, shape, MHz (min/median/max), allocation/frequency flags and run directory.
- [summary.tsv](summary.tsv), [summary.json](summary.json): four cells with before/after
  medians, spreads, round medians, MHz, faer medians/ratio and job ids.
- [run.sbatch](run.sbatch), [submit.py](submit.py), [harvest.py](harvest.py), [suites/](suites/):
  harness scripts and suite declaration.
- [build-provenance.json](build-provenance.json), `fbench-info-openblas-*.txt`: build identity.
- [jobs.tsv](jobs.tsv), [dry-runs.tsv](dry-runs.tsv), [cells/](cells/), [dry/](dry/),
  [logs/](logs/), [compare/](compare/), [runs/p370-517-f/](runs/p370-517-f/): submission
  records, per-cell round manifests, dry runs, job logs, diagnostic compare records and raw
  run directories.

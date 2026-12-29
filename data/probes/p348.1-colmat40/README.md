# p348.1: colmat-rs#40 column-only vs row split on evo2

`f62ce33db86be6751e3e5af2af8f556543c341da` — colmat candidate (colmat-rs `origin/main`,
2026-12-29; contains `main`; row split for the deep targets).
`6a3d1a0b4e7421d7ce98393b365f69a30c4f912f` — colmat baseline (parent of the block-apply
row split `856089b5`; column-only; ancestor of the candidate).
`0539947ffb757a739d7e703a7d2fa0c792a909c1` — upstream faer (`faer-v0.24.4`).

Status: complete — all four cells (4096x256 and 16384x256, f64, F order, 4T and 8T) accepted
(`record_run.py` rc=0, `candidate_compare.py` accepted, `threads.allocation.ok=true`,
`host=EVO-X2`, `nproc=16`). Three 8T attempts were refused by the faer control and are
preserved in [rows.tsv](rows.tsv) with `compare_status=refused`; the accepted repeats are
listed below.

## Provenance

- harness: `03e6e6d52863496bfb0507500cf6e3ccac4261bc` — colmat-benchmark `main`, plus the
  `p348-40-openblas` suite declaration only ([suites/p348-40-openblas.yaml](suites/p348-40-openblas.yaml)).
  The record branch is based on `main` and contains it.
- colmat-benchmark has no `pins/colmat-rs.rev`; its `pins/colmat.rev` is
  `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, which is not the revision measured here.
- campaign-toolkit: `4d1ddd57e37a5748c0761515bbd9e92e73308748` (the `requirements.txt` pin at
  `03e6e6d5`).
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor performance, 3.0 GHz cap. Observer CPUs 8-15; measured CPUs 0-3 (4T) /
  0-7 (8T).
- measured MHz per run is in [rows.tsv](rows.tsv): medians 2974.4–2996.0 MHz for the 8 accepted
  runs, 2974.4–2997.0 MHz across all 14 runs (including the refused 9088 candidate at
  2996.977 MHz). The 2,000,000 kHz
  idle P-state samples make `frequency_below_floor: true` on the 9087 baseline run, both runs of
  9089, both runs of the refused 9090, and both runs of 9104 (recorded without failing the run,
  as in earlier evo2 probes).
- vendor arm: OpenBLAS 0.3.32 (static, Cooperlake, MAX_THREADS=16).

## Grid and protocol

- `householder_apply`, f64, F order, 4096x256 and 16384x256, 4 and 8 threads, OpenBLAS arm
  (`colmat`, `faer`, `lapack-openblas`), column-only baseline and row-split candidate in the
  same `sbatch -p perf --exclusive` job.
- One cell = one job. Build job `9086` is the parent of cells `9087`–`9090` with `afterok`;
  the cells form one `afterany` chain. One `sbatch --test-only` dry run preceded the chain
  (`9081`–`9085`, all PASS in [dry-runs.tsv](dry-runs.tsv)); [jobs.tsv](jobs.tsv) is the live
  chain.
- Refused 8T attempts were repeated with new dry runs:
  - `9088` (4096x256 8T) refused: faer control median ratio 1.165755 (block 1.1557,
    sequence 1.1758), "does NOT reproduce the baseline" / "refused: the machine is not in the
    baseline state".
  - `9090` (16384x256 8T) refused: faer control median ratio 1.344867 (block 1.0091,
    sequence 1.6806), same refusal.
  - Repeat chain `9103`–`9104` (dry runs `9101`–`9102` PASS, [dry-runs-repeats.tsv](dry-runs-repeats.tsv),
    [jobs-repeats.tsv](jobs-repeats.tsv)): `9104` (16384x256 8T) accepted; `9103`
    (4096x256 8T) refused again: faer control median ratio 1.074953 (block 1.0054,
    sequence 1.1445).
  - Second repeat `9106` (4096x256 8T, dry run `9105` PASS,
    [dry-runs-repeats2.tsv](dry-runs-repeats2.tsv), [jobs-repeats2.tsv](jobs-repeats2.tsv))
    accepted. The accepted cell's faer control ratios are 1.0062 / 1.0110.
- Each cell uses `record_run.py --reps 5 --aa 3 --prime-ms 250 --no-publish --allow-local-commits`;
  the raw run directories are under [runs/p348-40-openblas/](runs/p348-40-openblas/), and the
  accepted compare records are in [compare/](compare/).
- No SSH was sent to evo2 during the accepted repeat cell jobs; the three refused attempts
  include the first chain and one repeat. All 14 raw run directories (7 jobs × 2 arms; 4 accepted
  + 3 refused) are
  kept, and [rows.tsv](rows.tsv) marks refused jobs with `compare_status=refused` and the
  refusal text.

## Per-cell results (block variant)

`baseline` is column-only (`6a3d1a0b`), `candidate` is the row split (`f62ce33d`); values are
the median of the three AA repeats (ms), spread is min–max of the three AA repeats. Ratio is
`candidate / baseline` (<1 means the row split is faster). The sequence variant shows the same
direction (ratios 0.7746, 0.4832, 0.4776, 0.4761 for the cells below, in table order).

| Shape | Threads | Baseline ms | Baseline spread | Candidate ms | Candidate spread | Ratio | Faer control block/seq | Job |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | ---: |
| 4096x256 | 4 | 4.476588 | 4.422029–4.511286 | 3.439481 | 3.430941–3.466300 | 0.7683 | 0.9884 / 0.9875 | `9087` |
| 4096x256 | 8 | 3.870542 | 3.861472–4.222352 | 1.881884 | 1.880763–1.885323 | 0.4862 | 1.0062 / 1.0110 | `9106` |
| 16384x256 | 4 | 21.176472 | 21.010809–26.190699 | 14.990659 | 14.541992–15.184482 | 0.7079 | 0.9855 / 0.9950 | `9089` |
| 16384x256 | 8 | 19.359710 | 19.170215–19.815055 | 8.625613 | 8.535675–8.742149 | 0.4455 | 1.0062 / 0.9995 | `9104` |

**Reading:** at the requested `16384x256`, 8T cell the row split is 2.24× faster than
column-only (19.360 → 8.626 ms, ratio 0.4455, baseline spread 19.170–19.815 ms vs candidate
spread 8.536–8.742 ms), with the faer control reproducing within 0.7%. The gap is far beyond
the spread, so the issue #40 falsification condition (no gap beyond the spread at 16384x256,
8T) is **not** met. At `4096x256` 8T the row split is 2.06× faster (3.871 → 1.882 ms, ratio
0.4862); at 4T the ratios are 0.7683 (`4096x256`) and 0.7079 (`16384x256`). The refusals were
all in the unchanged faer control (not the colmat pair); the accepted pairs have the control
within 1.1%.

## Files

- [rows.tsv](rows.tsv): 84 measured rows (all 14 runs × 3 backends × 2 variants), full 40-hex
  `colmat_sha` first, with arm, job, host, nproc, MHz (min/median/max), frequency-floor and
  allocation flags, `compare_status`, refusal text and run directory.
- [summary.tsv](summary.tsv), [summary.json](summary.json): four accepted paired cells with
  spreads, MHz, faer/OpenBLAS controls and compare ratios.
- [run.sbatch](run.sbatch), [submit.py](submit.py), [submit_repeat.py](submit_repeat.py),
  [submit_repeat2.py](submit_repeat2.py), [harvest.py](harvest.py), [suites/](suites/):
  archived harness scripts and suite declaration.
- [build-provenance.json](build-provenance.json), `fbench-info-*.txt`: build identity and
  binary info.
- [jobs.tsv](jobs.tsv), [jobs-repeats.tsv](jobs-repeats.tsv), [jobs-repeats2.tsv](jobs-repeats2.tsv),
  [dry-runs.tsv](dry-runs.tsv), [dry-runs-repeats.tsv](dry-runs-repeats.tsv),
  [dry-runs-repeats2.tsv](dry-runs-repeats2.tsv), [dry/](dry/), [dry-repeats/](dry-repeats/),
  [dry-repeats2/](dry-repeats2/), [logs/](logs/), [compare/](compare/),
  [runs/p348-40-openblas/](runs/p348-40-openblas/): submission records, dry runs, job logs,
  accepted compare JSONs and raw run directories (each with its `report.md`).

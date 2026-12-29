# p223.1: colmat-rs#40 and #82 rows on evo2

`ab8af9df84e730a7fffcbe39fb53e5db096a528d` — colmat candidate (colmat-rs `origin/main`,
2026-12-27; contains `main`, and is the current `pins/colmat.rev` of colmat-benchmark).
`6a3d1a0b4e7421d7ce98393b365f69a30c4f912f` — colmat baseline (parent of the block-apply row
split; column-only; ancestor of the candidate).
`0539947ffb757a739d7e703a7d2fa0c792a909c1` — upstream faer (`faer-v0.24.4`).

Status: complete for the released 4096x256 and 16384x256 cells; all 20 recorded runs completed
`record_run.py` with `rc=0` and `threads.allocation.ok=true`, `host=EVO-X2`, `nproc=16`.

## Provenance

- harness: `9348b229b76d0b743f473a917e79791145d71409` = colmat-benchmark `eb5509c3`
  (p276.2 pinned-worker harness) plus the three suite declarations only
  ([suites/](suites/)); archived here.
- campaign-toolkit: `764e66540baf6577ccf2da340e620173637961b9`.
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor performance, 3.0 GHz cap. Measured MHz per run is in [rows.tsv](rows.tsv)
  (run medians 2968.9–2995.0 MHz; some runs record the 2,000,000 kHz idle P-state samples and
  carry `frequency_below_floor: true`, recorded without failing the run). Observer CPUs 8-15;
  measured CPUs 0, 0-3, 0-7, 0-15 for 1/4/8/16T.
- vendor arms: OpenBLAS 0.3.32 (static, Cooperlake, MAX_THREADS=16); MKL 2026.2 (shared,
  `libiomp5`). Vendor workers pinned by the harness (#380).

## Grid and protocol

- #40: `householder_apply`, f64, 4096x256 and 16384x256, C and F orders, 1/4/8/16T,
  OpenBLAS arm (`colmat`, `faer`, `lapack-openblas`), baseline and candidate in the same
  exclusive job. C-order vendor rows are `skipped` by the harness (LAPACKE row-major path).
- #82: `qr_factor` and `qr`, 4096x256, f64, F order, 1/4/8T, MKL arm
  (`colmat`, `faer`, `lapack-mkl`) at the candidate; plus 8T OpenBLAS arm.
- One cell = one `sbatch -p perf --exclusive` job. The build job (`8951`) is the parent of all
  cells with `afterok`; cells `8952`–`8963` are one `afterany` chain. One `sbatch --test-only`
  dry run preceded each chain ([dry-runs.tsv](dry-runs.tsv), [dry/](dry/)).
- Each cell uses `record_run.py --reps 5 --aa 3 --prime-ms 250 --no-publish
  --allow-local-commits`; [rows.tsv](rows.tsv) holds the median of the three AA repeats per
  backend/family/variant/order (plus min/max, host, nproc, MHz, allocation and run directory).

## Attempts and job states

| attempt | dry run | build job | cells | result |
| --- | --- | --- | --- | --- |
| 1 | [dry-runs-attempt1.tsv](dry-runs-attempt1.tsv) | `8899` FAILED ExitCode=1:0 | `8900`–`8911` cancelled (DependencyNeverSatisfied) | build failed: `ERROR: this build does not name its compiler target: no hardware profile was named ... Nothing was built.` (fixed with `--target-profile`) |
| 2 | [dry-runs-attempt2.tsv](dry-runs-attempt2.tsv) | `8925` FAILED ExitCode=101:0 | `8926`–`8937` cancelled (DependencyNeverSatisfied) | build failed after building all three binaries: `thread 'main' panicked ... failed printing to stdout: Broken pipe (os error 32)` from `fbench info | head -5` (fixed by redirecting info to a file) |
| 3 | [dry-runs.tsv](dry-runs.tsv) | `8951` COMPLETED 0:0 | `8952`–`8959` FAILED 1:0; `8960`–`8963` COMPLETED 0:0 | all `record_run.py` measurements `rc=0`; #40 cells exited 1 only in the optional `candidate_compare.py` step (`AttributeError: module 'campaign_toolkit.candidate' has no attribute 'two_run_classification'` — harness `candidate_compare.py` expects a newer toolkit than the pinned `764e665`); `8952` and `8955` also printed a faer-control refusal before that. Raw rows are recorded; no comparison JSON is claimed. |

## Results: #40 `householder_apply`, F order, block variant

Medians of three AA repeats (ms), baseline column-only (`6a3d1a0b`) → candidate row split
(`ab8af9df`). `ratio = candidate / baseline`; faer is the in-run unchanged control.

| shape | threads | colmat baseline | colmat candidate | ratio | faer control ratio | OpenBLAS baseline | OpenBLAS candidate |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096x256 | 1 | 12.795333 | 12.901749 | 1.0083 | 0.9985 | 16.510095 | 16.571553 |
| 4096x256 | 4 | 4.600258 | 3.444313 | 0.7487 | 1.0038 | 6.222475 | 6.120693 |
| 4096x256 | 8 | 4.146959 | 1.874836 | 0.4521 | 1.0002 | 4.330752 | 4.811341 |
| 4096x256 | 16 | 4.372090 | 1.641111 | 0.3754 | 0.9853 | 3.630062 | 3.610517 |
| 16384x256 | 1 | 54.327283 | 54.698268 | 1.0068 | 1.0054 | 62.744025 | 62.614074 |
| 16384x256 | 4 | 21.136136 | 14.561844 | 0.6890 | 0.9911 | 18.183744 | 18.495374 |
| 16384x256 | 8 | 19.353931 | 8.540173 | 0.4413 | 0.9952 | 13.618993 | 11.536364 |
| 16384x256 | 16 | 21.306997 | 5.342472 | 0.2507 | 1.0394 | 7.811708 | 7.851259 |

OpenBLAS is measured only in F order (C-order vendor row is `skipped`); its library is the same
in both arms, so its baseline/candidate variation (e.g. 1.11 at 4096x256 8T) is between-run
noise, not a code effect. Sequence variant
ratios for colmat F order: 4096x256 4T 0.7510, 8T 0.4855; 16384x256 4T 0.7073, 8T 0.4036.
C-order block ratios for colmat: 4096x256 4T 0.9974, 8T 0.9958; 16384x256 4T 0.9389,
8T 0.8687. All rows are in [rows.tsv](rows.tsv) and [summary.tsv](summary.tsv).

**Reading:** at the requested 16384x256 8T F cell the row split is 2.27× faster than
column-only (0.441×, 19.354 → 8.540 ms) with the faer control at 0.995; at 4096x256 8T it is
2.21× faster (0.452×). The 4T cells improve 1.45× and 1.31×. 1T is unchanged within spread.
The issue #40 falsification condition (“if no gap beyond the spread shows at 16384x256, 8T,
report before closing”) is therefore not met: the gap is large in the row-split direction.

## Results: #82 `qr_factor` / `qr`, 4096x256 f64 F

Candidate `ab8af9df` in the same binary as `faer` and the vendor; median of three AA repeats
(ms). `colmat/vendor` is the acceptance ratio.

| arm | threads | family | colmat | vendor | colmat/vendor | faer |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| MKL | 1 | qr_factor | 10.272972 | 18.566949 | 0.5533 | 11.126983 |
| MKL | 1 | qr | 24.664649 | 49.268508 | 0.5006 | 23.970673 |
| MKL | 4 | qr_factor | 4.779793 | 6.769506 | 0.7061 | 8.157410 |
| MKL | 4 | qr | 8.813520 | 15.333065 | 0.5748 | 11.828518 |
| MKL | 8 | qr_factor | 3.965689 | 3.788535 | 1.0468 | 9.160746 |
| MKL | 8 | qr | 6.432157 | 9.469236 | 0.6793 | 13.322529 |
| OpenBLAS | 8 | qr_factor | 3.918740 | 10.808013 | 0.3626 | 9.152267 |
| OpenBLAS | 8 | qr | 6.345350 | 17.128203 | 0.3705 | 13.377347 |

The `qr` table row is the primary (non-api-inclusive) row; the api-inclusive row is kept in
[rows.tsv](rows.tsv). The #82 acceptance bar (`colmat/MKL <= 1.00` at 8T on 4096x256 f64 F
`qr_factor`) is **not met** by this recording: 1.0468 (3.966 vs 3.789 ms), 4.7% slower.

## Files

- [rows.tsv](rows.tsv): 208 measured/skipped rows, full 40-hex `colmat_sha` first, with arm,
  job, host, nproc, MHz (min/median/max), frequency-floor flag, allocation flag and run dir.
- [summary.tsv](summary.tsv): 88 paired #40 ratios and #82 vendor ratios (full 40-hex first).
- [summary.json](summary.json), [harvest.py](harvest.py), [run.sbatch](run.sbatch),
  [submit.py](submit.py), [suites/](suites/): harvest and harness scripts/declarations.
- [jobs.tsv](jobs.tsv), [dry-runs.tsv](dry-runs.tsv), attempts `-attempt1`/`-attempt2`,
  [logs/](logs/), [dry/](dry/), [build-provenance.json](build-provenance.json),
  [runs/](runs/): submission records, job logs, build provenance and the raw run directories.

# p223.3: colmat-rs#82 `qr_factor` / `qr` rows on evo2

`ab8af9df84e730a7fffcbe39fb53e5db096a528d` — colmat candidate (colmat-rs `origin/main`,
2026-12-28; current `pins/colmat.rev` of colmat-benchmark).
`0539947ffb757a739d7e703a7d2fa0c792a909c1` — upstream faer (`faer-v0.24.4`).

Status: complete for colmat-rs#82 only; all four cells completed `record_run.py` with `rc=0`
and `threads.allocation.ok=true`, `host=EVO-X2`, `nproc=16`. No colmat-rs#40 cells were run.

## Fix from p223.1 (one log, one line)

- p223.1 cell `8952` (`~/work/colmat40/logs/8952.out`, line 19) failed with
  `refused: the machine is not in the baseline state`; its optional `candidate_compare.py`
  step also expected `campaign_toolkit.candidate.two_run_classification`, which is absent at
  the accidentally pinned toolkit `764e66540baf6577ccf2da340e620173637961b9`.
- `two_run_classification` was added in campaign-toolkit
  `cdbe6febaeecc363dfd4d95be544605a28571e2e`, which is already the pin in the harness
  `requirements.txt`; this run pins the toolkit to that commit. The #82 chain does not invoke
  `candidate_compare.py`, but the toolkit is the harness pin and the compare step can now run.

## Provenance

- harness: `9348b229b76d0b743f473a917e79791145d71409` = colmat-benchmark `eb5509c3`
  (p276.2 pinned-worker harness) plus the three p223 suite declarations only
  ([suites/](suites/)); archived here.
- campaign-toolkit: `cdbe6febaeecc363dfd4d95be544605a28571e2e`.
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor performance, 3.0 GHz cap. Measured MHz per run is in [rows.tsv](rows.tsv):
  MKL 1T 2961.9/2976.1/2987.4 MHz (min/median/max), MKL 4T 2951.0/2972.5/2999.3 MHz, MKL 8T
  2925.9/2983.0/3008.4 MHz, OpenBLAS 8T 2000.0/2977.4/3007.4 MHz. The OpenBLAS 8T run records
  the 2,000,000 kHz idle P-state samples and carries `frequency_below_floor: true`, recorded
  without failing the run; all four cells have `allocation_ok: true`. Observer CPUs 8-15;
  measured CPUs 0, 0-3, 0-7 for 1/4/8T.
- vendor arms: OpenBLAS 0.3.32 (static, Cooperlake, MAX_THREADS=16); MKL 2026.2 (shared,
  `libiomp5`).

## Grid and protocol

- colmat-rs#82: `qr_factor` and `qr`, 4096x256, f64, F order, 1/4/8T, MKL arm
  (`colmat`, `faer`, `lapack-mkl`) at the candidate; plus 8T OpenBLAS arm
  (`colmat`, `faer`, `lapack-openblas`).
- One cell = one `sbatch -p perf --exclusive` job. The build job (`8973`) is the parent of all
  cells with `afterok`; cells `8974`–`8977` are one `afterany` chain. One `sbatch --test-only`
  dry run preceded the chain: all five steps PASS ([dry-runs.tsv](dry-runs.tsv), [dry/](dry/)).
  The chain queued behind another EVO-X2 job and ran 11:32:52–11:44:20 JST.
- Each cell uses `record_run.py --reps 5 --aa 3 --prime-ms 250 --no-publish
  --allow-local-commits`; [rows.tsv](rows.tsv) holds the median of the three AA repeats per
  backend/family/variant/order (plus min/max, host, nproc, MHz, allocation and run directory).

## Results: #82 `qr_factor` / `qr`, 4096x256 f64 F

Candidate `ab8af9df` in the same binary as `faer` and the vendor; median of three AA repeats
(ms). `colmat/vendor` is the acceptance ratio.

| arm | threads | family | colmat | vendor | colmat/vendor | faer |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| MKL | 1 | qr_factor | 10.262583 | 18.486461 | 0.5551 | 11.127785 |
| MKL | 1 | qr | 24.797699 | 49.058276 | 0.5055 | 23.995005 |
| MKL | 4 | qr_factor | 4.789980 | 6.755834 | 0.7090 | 8.194511 |
| MKL | 4 | qr | 8.819399 | 15.296957 | 0.5765 | 11.887630 |
| MKL | 8 | qr_factor | 3.951088 | 3.792089 | 1.0419 | 9.303334 |
| MKL | 8 | qr | 6.416031 | 9.441708 | 0.6795 | 13.353305 |
| OpenBLAS | 8 | qr_factor | 3.918317 | 10.980477 | 0.3568 | 9.211332 |
| OpenBLAS | 8 | qr | 6.339482 | 17.270500 | 0.3671 | 13.421731 |

The `qr` table row is the primary (non-api-inclusive) row; the api-inclusive row is kept in
[rows.tsv](rows.tsv). The #82 acceptance bar (`colmat/MKL <= 1.00` at 8T on 4096x256 f64 F
`qr_factor`) is **not met** by this recording: 1.0419 (3.951 vs 3.792 ms), 4.2% slower.

## Files

- [rows.tsv](rows.tsv): 32 measured rows, full 40-hex `colmat_sha` first, with arm, job, host,
  nproc, MHz (min/median/max), frequency-floor flag, allocation flag and run dir.
- [summary.tsv](summary.tsv), [summary.json](summary.json): #82 colmat/vendor ratios (full
  40-hex first).
- [harvest.py](harvest.py), [run.sbatch](run.sbatch), [submit.py](submit.py), [suites/](suites/):
  harvest and harness scripts/declarations.
- [jobs.tsv](jobs.tsv), [dry-runs.tsv](dry-runs.tsv), [logs/](logs/), [dry/](dry/),
  [build-provenance.json](build-provenance.json), `fbench-info-*.txt`, [runs/](runs/):
  submission records, job logs, build provenance and the raw run directories.

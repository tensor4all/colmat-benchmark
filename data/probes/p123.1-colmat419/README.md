# p123.1: colmat-rs#419 B2 stride-aliasing and LU/Cholesky guard rows on evo2

colmat candidate = `f62ce33db86be6751e3e5af2af8f556543c341da` (colmat-rs `main`, 2026-12-29);
upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
Head under acceptance in colmat-rs#419 is `268d7f26`; this campaign measures the current
`main` candidate against the upstream baseline.

Status: complete — build job `10062`, 1T cellset `10063` and 4T cellset `10064` all
COMPLETED with exit code 0 on EVO-X2, and the harvest validates with zero errors
([summary.json](summary.json): 28 B2 rows, 36 guard rows, 12 guard cells).

## Protocol

- One `sbatch -p perf --exclusive` build job (`10062`) parents two sequential cellset jobs:
  `10063` (1T cells, then the 1T guards) and `10064` (4T guards, `afterany:10063`). All cells
  of one thread count run in the same job; results stay under `~/work/p123.1-colmat419/` on
  evo2. Chain submitted 2026-12-30 14:33:49, ran 15:53:11–16:19:32 after the higher-priority
  queue cleared.
- Host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor performance, 3.0 GHz cap. Observer CPUs 8–15; measured CPUs 0 (1T) and
  0–3 (4T). Every cell passed the idle gate and the pre/post power checks; active-core peak
  MHz stayed in 2978.6–2996.1 MHz across the B2 cells and 2963.7–2979.8 MHz across the guards.
- B2 cells (1T): `B2-trsm-upanel-234` (unit-lower trsm, b=16, f64, F and C order, ld =
  512/520/1023/1024/1025/1032) and `B2-stride-270` (`trsm`/`syrk`, f64, F and C order,
  512³ and 1024³, pad-0 vs pad-8 = ld 512/520 and 1024/1032). Each cell is one
  `scripts/probe_b2_stride.py` run (`--reps`/grid ABBA rules), validated per record.
- Guard cells (1T and 4T): `lu` and `cholesky` at n = 255/256/257, f64, F order, engines
  `colmat`, `faer`, `lapack-openblas`; `scripts/record_run.py --reps 5 --aa 3 --prime-ms 250
  --no-publish --allow-local-commits`. The cell median is the median over the three run
  medians of that engine.
- Vendor arm: OpenBLAS 0.3.32 (static, Cooperlake, MAX_THREADS=16).

## B2 results

`rows_b2.tsv` has the full record fields (host, nproc, MHz, rep spread, residual, binary sha,
placement); the columns below are the timing result. `median_ns` is the record's ABBA median.

### B2-trsm-upanel-234 (f64, trsm_unit_lower, 16x16x16, 1T)

| order | candidate | ld | layout_class | median_ns | iqr_ns | samples |
|---|---|---:|---|---:|---:|---:|
| c | ld-1023 | 1023 | row-major-padded | 350.0 | 20.0 | 1005 |
| c | ld-1024 | 1024 | row-major-padded | 430.0 | 80.0 | 1005 |
| c | ld-1025 | 1025 | row-major-padded | 370.0 | 30.0 | 1005 |
| c | ld-1032 | 1032 | row-major-padded | 320.0 | 10.0 | 1005 |
| c | ld-512 | 512 | row-major-padded | 420.0 | 30.0 | 1005 |
| c | ld-520 | 520 | row-major-padded | 320.0 | 10.0 | 1005 |
| f | ld-1023 | 1023 | col-major-padded | 380.0 | 20.0 | 1005 |
| f | ld-1024 | 1024 | col-major-padded | 550.0 | 30.0 | 1005 |
| f | ld-1025 | 1025 | col-major-padded | 430.0 | 40.0 | 1005 |
| f | ld-1032 | 1032 | col-major-padded | 350.0 | 10.0 | 1005 |
| f | ld-512 | 512 | col-major-padded | 560.0 | 30.0 | 1005 |
| f | ld-520 | 520 | col-major-padded | 350.0 | 10.0 | 1005 |

### B2-stride-270 (f64, 1T)

| primitive | order | shape | candidate | ld | layout_class | median_ns | iqr_ns | samples |
|---|---|---|---|---|---:|---|---:|---:|---:|
| syrk | c | 1024x1024x1024 | pad-0 | 1024 | row-major-pow2 | 12830682.0 | 37022.5 | 55 |
| syrk | c | 1024x1024x1024 | pad-8 | 1032 | row-major-padded | 12499808.0 | 20691.5 | 55 |
| syrk | c | 512x512x512 | pad-0 | 512 | row-major-pow2 | 1711795.5 | 7760.0 | 150 |
| syrk | c | 512x512x512 | pad-8 | 520 | row-major-padded | 1637038.0 | 5399.5 | 155 |
| syrk | f | 1024x1024x1024 | pad-0 | 1024 | col-major-pow2 | 19813320.0 | 82962.0 | 55 |
| syrk | f | 1024x1024x1024 | pad-8 | 1032 | col-major-padded | 13062895.0 | 170894.0 | 55 |
| syrk | f | 512x512x512 | pad-0 | 512 | col-major-pow2 | 2578033.5 | 9869.25 | 100 |
| syrk | f | 512x512x512 | pad-8 | 520 | col-major-padded | 1701415.5 | 21932.0 | 150 |
| trsm | c | 1024x1024x1024 | pad-0 | 1024 | row-major-pow2 | 13777954.0 | 73928.5 | 55 |
| trsm | c | 1024x1024x1024 | pad-8 | 1032 | row-major-padded | 13476183.0 | 29598.5 | 55 |
| trsm | c | 512x512x512 | pad-0 | 512 | row-major-pow2 | 1936708.5 | 8569.25 | 130 |
| trsm | c | 512x512x512 | pad-8 | 520 | row-major-padded | 1873960.0 | 5765.0 | 135 |
| trsm | f | 1024x1024x1024 | pad-0 | 1024 | col-major-pow2 | 14030567.0 | 55869.5 | 55 |
| trsm | f | 1024x1024x1024 | pad-8 | 1032 | col-major-padded | 13333048.0 | 49708.0 | 55 |
| trsm | f | 512x512x512 | pad-0 | 512 | col-major-pow2 | 2030836.0 | 22069.0 | 125 |
| trsm | f | 512x512x512 | pad-8 | 520 | col-major-padded | 1851772.0 | 15029.0 | 137 |

## Guard results

`rows_guards.tsv` has the 36 engine rows (12 cells × 3 engines) with min/max spread, MHz,
frequency and allocation flags; `summary_guards.tsv` is the per-cell colmat/faer summary.

| cell | family | n | threads | colmat ms | faer ms | colmat/faer | MHz | job |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| guard-lu-255-1t | lu | 255 | 1 | 0.264402 | 0.280961 | 0.9411 | 2979.689 | 10063 |
| guard-lu-256-1t | lu | 256 | 1 | 0.280831 | 0.363178 | 0.7733 | 2979.555 | 10063 |
| guard-lu-257-1t | lu | 257 | 1 | 0.281561 | 0.304208 | 0.9256 | 2979.755 | 10063 |
| guard-cholesky-255-1t | cholesky | 255 | 1 | 0.136435 | 0.157725 | 0.8650 | 2973.315 | 10063 |
| guard-cholesky-256-1t | cholesky | 256 | 1 | 0.137026 | 0.148175 | 0.9248 | 2972.425 | 10063 |
| guard-cholesky-257-1t | cholesky | 257 | 1 | 0.142965 | 0.157445 | 0.9080 | 2972.407 | 10063 |
| guard-lu-255-4t | lu | 255 | 4 | 0.172054 | 0.317970 | 0.5411 | 2967.845 | 10064 |
| guard-lu-256-4t | lu | 256 | 4 | 0.189484 | 0.391448 | 0.4841 | 2964.354 | 10064 |
| guard-lu-257-4t | lu | 257 | 4 | 0.179415 | 0.328810 | 0.5456 | 2964.791 | 10064 |
| guard-cholesky-255-4t | cholesky | 255 | 4 | 0.088377 | 0.176515 | 0.5007 | 2970.461 | 10064 |
| guard-cholesky-256-4t | cholesky | 256 | 4 | 0.085578 | 0.169755 | 0.5041 | 2963.682 | 10064 |
| guard-cholesky-257-4t | cholesky | 257 | 4 | 0.083757 | 0.163465 | 0.5124 | 2965.847 | 10064 |

## Files

- [rows_b2.tsv](rows_b2.tsv), [rows_guards.tsv](rows_guards.tsv),
  [summary_guards.tsv](summary_guards.tsv), [summary.json](summary.json): harvest output.
- [harvest.py](harvest.py), [run.sbatch](run.sbatch), [submit.py](submit.py),
  [suites/](suites/): harness scripts and suite declaration.
- [jobs.tsv](jobs.tsv), [dry-runs.tsv](dry-runs.tsv), [dry/](dry/), [logs/](logs/): chain
  records, dry-run logs and job logs `10062`–`10064`.
- [build-provenance.json](build-provenance.json), [binaries.sha256](binaries.sha256),
  [fbench-info.txt](fbench-info.txt), [b2-upanel-plan.txt](b2-upanel-plan.txt),
  [b2-stride-plan.txt](b2-stride-plan.txt): build identity and dry-run plans.
- [results/](results/): raw B2 probe cell directories (`records.jsonl`, `manifest.json`,
  `summary.md`, attempts). [runs/p123-419-guards/](runs/p123-419-guards/): raw guard run
  directories (12 cells, 3 runs each, CSV/frequency/guard files and run.yaml).

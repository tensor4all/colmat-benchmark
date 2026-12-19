# Stage 1 `gemm-f64` tuning sweep on evo2 (2026-12-19)

Measured numbers for tensor4all/colmat-benchmark#152 (stage-1 sweep for tensor4all/colmat-rs#262), tracked by PR #309.

- Host / profile / placement: `evo2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 cores, SMT off), `evo2-zen5-16c-smt-off`, manifest `placement: declared`, measured CPU `8` / observer CPU `0` from the batch allocation.
- Harness: `e4e148411b9c2c6aec4b6e1b255ce047f288e88b`; `colmat`: `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0), matches pin, `dirty=false`.
- Declared grid: `benchmarks/tuning/gemm-f64.yaml` (sha256 `42e8e67faddd10e145090cbcdca78d8492f0c4537a01a90039c72bee1c45e92e`), 22 shapes x 2 orders x 4 widths = 176 cell-widths.
- This page records the **44 cell-widths** measured in jobs `343`-`345`: 22 `w1-c` cells in job `343` (1T C order, all declared shapes), 11 `w1-f-rest` cells in job `344` (1T F order: `square-cliff`, `skinny-m`, `skinny-n`), and 11 `w1-f-square-small` cells in job `345` (1T F order: `square-small`). These complete the missing 1T rows of the stage-1 sweep; earlier failed placement attempts `333`/`334` are preserved under `logs/` and the attempt TSVs.
- Raw `samples.jsonl` remain on `evo2` at `/home/shinaoka/work/colmat-bench-152-2026-12-19/out/<job>/tuning/gemm-f64/`; this page commits the per-job `manifest.json`, `analysis.json`, `analysis.txt`, `dropped.jsonl`, `freq-*.csv`, `guard-*.log`, `affinity-*.txt`, Slurm logs and `scontrol` records, plus `cells.csv`, `passes.csv` and this report.

## Slurm job states (from `logs/scontrol_tuning.txt`)

<!-- tune-report:jobs -->
| Job | Label | Width | Partition / state / wall | Cells | Samples | Raw min MHz | Raw median MHz | Raw mean MHz | Temp max C | Raw below-floor CPU readings | Verdict |
|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| `343` | `w1-c` | 1T | perf / COMPLETED 0:0 / 00:03:52 | 22 | 17540 | 2973.4 | 2980.8 | 2980.7 | 35.5 | 0 | PASS |
| `344` | `w1-f-rest` | 1T | perf / COMPLETED 0:0 / 00:01:58 | 11 | 6484 | 2972.2 | 2980.3 | 2979.9 | 34.75 | 0 | PASS |
| `345` | `w1-f-square-small` | 1T | perf / COMPLETED 0:0 / 00:00:59 | 11 | 13266 | 2973.1 | 2980.4 | 2979.9 | 34.5 | 0 | PASS |
<!-- /tune-report:jobs -->

## Frequency floor and the 2,000,000 kHz idle reading

<!-- tune-report:floor-verdict -->
**44 PASS / 0 FAIL / 0 no_mhz**. PASS requires a completed job (exit `0:0`) and active readings at or above the manifest floor. The identical 2,000,000 kHz reading is excluded only in multi-thread jobs. Raw and active statistics are retained in `passes.csv`; they are shared pass readings, not per-cell measurements.
<!-- /tune-report:floor-verdict -->

## Per-job pass evidence

<!-- tune-report:passes -->
| Job | Label | Width | Rep | Freq file | Sample rows | Min MHz | Median MHz | Mean MHz | Temp max C | Below-floor CPU readings |
|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `343` | `w1-c` | 1T | 0 | `freq-1T-rep0.csv` | 100 | 2977.6 | 2981.1 | 2981.2 | 35.25 | 0 |
| `343` | `w1-c` | 1T | 1 | `freq-1T-rep1.csv` | 101 | 2973.8 | 2980.3 | 2980.3 | 35.375 | 0 |
| `343` | `w1-c` | 1T | 2 | `freq-1T-rep2.csv` | 102 | 2975.4 | 2980.7 | 2980.5 | 35.375 | 0 |
| `343` | `w1-c` | 1T | 3 | `freq-1T-rep3.csv` | 101 | 2977.8 | 2980.9 | 2980.9 | 35.25 | 0 |
| `343` | `w1-c` | 1T | 4 | `freq-1T-rep4.csv` | 101 | 2973.4 | 2981.0 | 2980.8 | 35.5 | 0 |
| `344` | `w1-f-rest` | 1T | 0 | `freq-1T-rep0.csv` | 54 | 2975.3 | 2980.6 | 2980.7 | 34.75 | 0 |
| `344` | `w1-f-rest` | 1T | 1 | `freq-1T-rep1.csv` | 53 | 2974.4 | 2980.3 | 2980.0 | 34.375 | 0 |
| `344` | `w1-f-rest` | 1T | 2 | `freq-1T-rep2.csv` | 53 | 2974.6 | 2980.3 | 2979.6 | 34.375 | 0 |
| `344` | `w1-f-rest` | 1T | 3 | `freq-1T-rep3.csv` | 53 | 2972.2 | 2980.0 | 2979.7 | 34.5 | 0 |
| `344` | `w1-f-rest` | 1T | 4 | `freq-1T-rep4.csv` | 54 | 2974.4 | 2979.8 | 2979.5 | 34.25 | 0 |
| `345` | `w1-f-square-small` | 1T | 0 | `freq-1T-rep0.csv` | 46 | 2975.6 | 2980.4 | 2979.9 | 34.5 | 0 |
| `345` | `w1-f-square-small` | 1T | 1 | `freq-1T-rep1.csv` | 46 | 2975.4 | 2980.4 | 2980.1 | 34.5 | 0 |
| `345` | `w1-f-square-small` | 1T | 2 | `freq-1T-rep2.csv` | 46 | 2973.1 | 2980.3 | 2979.5 | 34.375 | 0 |
| `345` | `w1-f-square-small` | 1T | 3 | `freq-1T-rep3.csv` | 46 | 2975.9 | 2981.0 | 2980.3 | 34.5 | 0 |
| `345` | `w1-f-square-small` | 1T | 4 | `freq-1T-rep4.csv` | 46 | 2975.1 | 2980.4 | 2980.0 | 34.5 | 0 |
<!-- /tune-report:passes -->

## Per-cell timing and frequency

`cells.csv` includes the selected median in seconds and `gflops = 2*m*n*k / median_ns`. Flat cells retain all recorded per-pass statistics inline with the shared active minimum kHz, not cell-local readings. Raw inner timing samples are not preserved in this checkout.

<!-- tune-report:cells -->
| Job | Cell | Group | Status | Selected candidate | Selected median | Samples | Pass | Retained flat statistics (candidate / repetition) |
|---:|---|---|---|---|---:|---:|---|---|
| `343` | `4x512x512 c @1T` | skinny-m | single | `team-1` | 44.88 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `8x512x512 c @1T` | skinny-m | single | `team-1` | 89.35 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `16x512x512 c @1T` | skinny-m | single | `team-1` | 129.29 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `32x32x32 c @1T` | square-small | single | `team-1` | 0.93 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `48x48x48 c @1T` | square-small | single | `team-1` | 2.65 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `64x64x64 c @1T` | square-small | single | `team-1` | 6.29 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `80x80x80 c @1T` | square-small | single | `team-1` | 11.86 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `96x96x96 c @1T` | square-small | single | `team-1` | 19.71 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `112x112x112 c @1T` | square-small | single | `team-1` | 32.58 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `128x128x128 c @1T` | square-small | single | `team-1` | 47.12 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `144x144x144 c @1T` | square-small | single | `team-1` | 68.33 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `160x160x160 c @1T` | square-small | single | `team-1` | 95.01 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `176x176x176 c @1T` | square-small | single | `team-1` | 123.62 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `192x192x192 c @1T` | square-small | single | `team-1` | 159.44 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `448x448x448 c @1T` | square-cliff | single | `team-1` | 2005.85 us | 127 | `freq-1T-rep<R>.csv` | — |
| `343` | `480x480x480 c @1T` | square-cliff | single | `team-1` | 2415.26 us | 105 | `freq-1T-rep<R>.csv` | — |
| `343` | `512x4x512 c @1T` | skinny-n | single | `team-1` | 60.25 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `512x8x512 c @1T` | skinny-n | single | `team-1` | 60.47 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `512x16x512 c @1T` | skinny-n | single | `team-1` | 94.64 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `343` | `512x512x512 c @1T` | square-cliff | single | `team-1` | 2935.72 us | 88 | `freq-1T-rep<R>.csv` | — |
| `343` | `544x544x544 c @1T` | square-cliff | single | `team-1` | 3560.23 us | 75 | `freq-1T-rep<R>.csv` | — |
| `343` | `576x576x576 c @1T` | square-cliff | single | `team-1` | 4230.74 us | 60 | `freq-1T-rep<R>.csv` | — |
| `344` | `4x512x512 f @1T` | skinny-m | single | `team-1` | 60.74 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `344` | `8x512x512 f @1T` | skinny-m | single | `team-1` | 60.02 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `344` | `16x512x512 f @1T` | skinny-m | single | `team-1` | 94.82 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `344` | `448x448x448 f @1T` | square-cliff | single | `team-1` | 2004.63 us | 126 | `freq-1T-rep<R>.csv` | — |
| `344` | `480x480x480 f @1T` | square-cliff | single | `team-1` | 2414.78 us | 105 | `freq-1T-rep<R>.csv` | — |
| `344` | `512x4x512 f @1T` | skinny-n | single | `team-1` | 47.95 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `344` | `512x8x512 f @1T` | skinny-n | single | `team-1` | 110.49 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `344` | `512x16x512 f @1T` | skinny-n | single | `team-1` | 124.41 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `344` | `512x512x512 f @1T` | square-cliff | single | `team-1` | 2935.32 us | 89 | `freq-1T-rep<R>.csv` | — |
| `344` | `544x544x544 f @1T` | square-cliff | single | `team-1` | 3550.39 us | 74 | `freq-1T-rep<R>.csv` | — |
| `344` | `576x576x576 f @1T` | square-cliff | single | `team-1` | 4231.48 us | 60 | `freq-1T-rep<R>.csv` | — |
| `345` | `32x32x32 f @1T` | square-small | single | `team-1` | 0.95 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `48x48x48 f @1T` | square-small | single | `team-1` | 2.63 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `64x64x64 f @1T` | square-small | single | `team-1` | 6.22 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `80x80x80 f @1T` | square-small | single | `team-1` | 11.76 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `96x96x96 f @1T` | square-small | single | `team-1` | 19.71 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `112x112x112 f @1T` | square-small | single | `team-1` | 32.63 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `128x128x128 f @1T` | square-small | single | `team-1` | 47.17 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `144x144x144 f @1T` | square-small | single | `team-1` | 68.04 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `160x160x160 f @1T` | square-small | single | `team-1` | 94.89 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `176x176x176 f @1T` | square-small | single | `team-1` | 123.33 us | 1206 | `freq-1T-rep<R>.csv` | — |
| `345` | `192x192x192 f @1T` | square-small | single | `team-1` | 159.62 us | 1206 | `freq-1T-rep<R>.csv` | — |
<!-- /tune-report:cells -->

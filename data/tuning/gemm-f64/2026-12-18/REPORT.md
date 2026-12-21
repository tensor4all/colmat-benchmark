# Stage 1 `gemm-f64` tuning sweep on evo2 (2026-12-18)

Measured numbers for tensor4all/colmat-benchmark#152 (stage-1 sweep for tensor4all/colmat-rs#262), tracked by PR #306.

- `colmat`: `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0), matches pin, `dirty=false`; harness: `69fb4c754e4b8a9ac35416a6dfd3f3b45b2835eb`.
- Host / profile / placement: `evo2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 cores, SMT off), `evo2-zen5-16c-smt-off`, `allocated`.
- Declared grid: `benchmarks/tuning/gemm-f64.yaml` (sha256 `42e8e67faddd10e145090cbcdca78d8492f0c4537a01a90039c72bee1c45e92e`), 22 shapes x 2 orders x 4 widths = 176 cell-widths.
- This page records the **165 cell-widths** measured in jobs `286`-`293`: 154 cells in jobs `286`-`292` (22 each for 1T/c, 2T/f, 2T/c, 4T/f, 4T/c, 8T/f, 8T/c) plus 11 `w1-f-rest` cells in job `293`. The remaining 11 `w1-f-square-small` cell-widths are the reused Job `154` set in `../2026-12-16/`.
- Raw `samples.jsonl` remain on `evo2` at `/home/shinaoka/work/colmat-p38-2-2026-12-18/out/<job>/tuning/gemm-f64/`; this page commits the per-job `manifest.json`, `analysis.json`, `analysis.txt`, `dropped.jsonl`, `freq-*.csv`, `guard-*.log`, `affinity-*.txt`, Slurm logs and `scontrol` records, plus `cells.csv`, `passes.csv` and this report.

## Slurm job states (from `logs/scontrol_tuning.txt`)

<!-- tune-report:jobs -->
**Placement warning — 33 affected cells:** job `286` (1T: declared measured `8`, observed `0`, declared observer `0-7`; outside-measured, observer-overlap; 22 cells); job `293` (1T: declared measured `8`, observed `0`, declared observer `0-7`; outside-measured, observer-overlap; 11 cells). Placement flags are separate from the frequency verdict.

| rev | Job | Label | Width | Evidence / state / wall | Cells | Samples | Raw min MHz | Raw median MHz | Raw mean MHz | Temp max C | Raw below-floor CPU readings | Verdict | Observed CPUs | Host logical CPUs | Placement flag |
|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|---|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `gemm152-w1-c` | 1T | perf / COMPLETED 0:0 / 00:02:31 | 22 | 17532 | 2949.9 | 2970.2 | 2968.2 | 46.75 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `gemm152-w2-f` | 2T | perf / COMPLETED 0:0 / 00:01:39 | 22 | 35492 | 2000.0 | 2969.7 | 2764.6 | 45.625 | 417 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `gemm152-w2-c` | 2T | perf / COMPLETED 0:0 / 00:01:38 | 22 | 35487 | 2000.0 | 2969.7 | 2754.9 | 45.0 | 438 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `gemm152-w4-f` | 4T | perf / COMPLETED 0:0 / 00:02:10 | 22 | 54230 | 2000.0 | 2961.4 | 2607.4 | 47.625 | 2178 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `gemm152-w4-c` | 4T | perf / COMPLETED 0:0 / 00:02:11 | 22 | 54221 | 2000.0 | 2961.0 | 2608.6 | 47.625 | 2175 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `gemm152-w8-f` | 8T | perf / COMPLETED 0:0 / 00:02:41 | 22 | 74441 | 2000.0 | 2934.1 | 2496.9 | 51.5 | 7582 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `gemm152-w8-c` | 8T | perf / COMPLETED 0:0 / 00:02:41 | 22 | 74589 | 2000.0 | 2927.6 | 2491.9 | 51.75 | 7678 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `gemm152-w1-f-rest` | 1T | perf / COMPLETED 0:0 / 00:00:54 | 11 | 6483 | 2967.1 | 2974.9 | 2974.4 | 43.5 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
<!-- /tune-report:jobs -->

## Frequency floor and the 2,000,000 kHz idle reading

The [p172.2 re-judgement](../p172.2-frequency-floor/REPORT.md#2026-12-18) supersedes the original PASS labels below for jobs `287`–`292`: **CONDITIONAL PASS**, with raw `frequency.ok=false`. The generated tables remain the original snapshot.

<!-- tune-report:floor-verdict -->
**165 PASS / 0 FAIL / 0 no_mhz** across 8 jobs and 165 cells. PASS requires completed job evidence (`COMPLETED 0:0` scontrol evidence) and active readings at or above the manifest floor. The identical 2,000,000 kHz reading is retained in the committed raw sidecars and excluded only when computing active statistics for multi-thread jobs. Raw and active statistics are retained in `passes.csv`; they are shared pass readings, not per-cell measurements.
<!-- /tune-report:floor-verdict -->

## Per-job pass evidence

<!-- tune-report:passes -->
| rev | Job | Label | Width | Rep | Freq file | Sample rows | Min MHz | Median MHz | Mean MHz | Active min MHz | Active mean MHz | Temp max C | Below-floor CPU readings | Active below-floor | Verdict | Observed CPUs | Host logical CPUs | Placement flag |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---:|---|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `gemm152-w1-c` | 1T | 0 | `freq-1T-rep0.csv` | 104 | 2956.0 | 2962.6 | 2965.3 | 2956.0 | 2965.3 | 46.75 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `gemm152-w1-c` | 1T | 1 | `freq-1T-rep1.csv` | 104 | 2953.8 | 2964.3 | 2967.2 | 2953.8 | 2967.2 | 46.0 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `gemm152-w1-c` | 1T | 2 | `freq-1T-rep2.csv` | 103 | 2954.5 | 2963.0 | 2967.3 | 2954.5 | 2967.3 | 45.625 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `gemm152-w1-c` | 1T | 3 | `freq-1T-rep3.csv` | 104 | 2951.6 | 2972.1 | 2969.9 | 2951.6 | 2969.9 | 44.0 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `gemm152-w1-c` | 1T | 4 | `freq-1T-rep4.csv` | 103 | 2949.9 | 2972.6 | 2971.1 | 2949.9 | 2971.1 | 44.0 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `gemm152-w2-f` | 2T | 0 | `freq-2T-rep0.csv` | 394 | 2000.0 | 2969.5 | 2763.6 | 2950.7 | 2970.5 | 45.625 | 84 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `gemm152-w2-f` | 2T | 1 | `freq-2T-rep1.csv` | 394 | 2000.0 | 2969.7 | 2763.9 | 2951.5 | 2970.8 | 45.5 | 84 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `gemm152-w2-f` | 2T | 2 | `freq-2T-rep2.csv` | 392 | 2000.0 | 2970.5 | 2769.7 | 2947.6 | 2970.1 | 45.5 | 81 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `gemm152-w2-f` | 2T | 3 | `freq-2T-rep3.csv` | 396 | 2000.0 | 2970.0 | 2769.2 | 2948.6 | 2970.1 | 45.375 | 82 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `gemm152-w2-f` | 2T | 4 | `freq-2T-rep4.csv` | 392 | 2000.0 | 2968.9 | 2756.8 | 2951.7 | 2969.5 | 45.25 | 86 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `gemm152-w2-c` | 2T | 0 | `freq-2T-rep0.csv` | 394 | 2000.0 | 2970.0 | 2751.1 | 2947.0 | 2970.3 | 44.875 | 89 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `gemm152-w2-c` | 2T | 1 | `freq-2T-rep1.csv` | 396 | 2000.0 | 2969.9 | 2764.5 | 2949.1 | 2970.3 | 44.875 | 84 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `gemm152-w2-c` | 2T | 2 | `freq-2T-rep2.csv` | 394 | 2000.0 | 2968.5 | 2753.6 | 2952.0 | 2970.3 | 45.0 | 88 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `gemm152-w2-c` | 2T | 3 | `freq-2T-rep3.csv` | 394 | 2000.0 | 2969.7 | 2753.9 | 2950.2 | 2970.7 | 44.625 | 88 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `gemm152-w2-c` | 2T | 4 | `freq-2T-rep4.csv` | 394 | 2000.0 | 2969.6 | 2751.4 | 2952.6 | 2970.7 | 44.625 | 89 | 0 | PASS | `0-1` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `gemm152-w4-f` | 4T | 0 | `freq-4T-rep0.csv` | 1168 | 2000.0 | 2961.0 | 2601.0 | 2924.9 | 2969.6 | 47.125 | 444 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `gemm152-w4-f` | 4T | 1 | `freq-4T-rep1.csv` | 1168 | 2000.0 | 2961.8 | 2609.8 | 2925.4 | 2969.0 | 47.25 | 433 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `gemm152-w4-f` | 4T | 2 | `freq-4T-rep2.csv` | 1168 | 2000.0 | 2962.7 | 2599.4 | 2940.8 | 2969.6 | 47.125 | 446 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `gemm152-w4-f` | 4T | 3 | `freq-4T-rep3.csv` | 1168 | 2000.0 | 2961.4 | 2613.9 | 2928.7 | 2969.0 | 47.375 | 428 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `gemm152-w4-f` | 4T | 4 | `freq-4T-rep4.csv` | 1164 | 2000.0 | 2960.2 | 2612.7 | 2932.7 | 2967.6 | 47.625 | 427 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `gemm152-w4-c` | 4T | 0 | `freq-4T-rep0.csv` | 1172 | 2000.0 | 2961.8 | 2596.3 | 2929.7 | 2969.3 | 47.125 | 451 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `gemm152-w4-c` | 4T | 1 | `freq-4T-rep1.csv` | 1168 | 2000.0 | 2960.1 | 2609.5 | 2907.5 | 2968.5 | 47.5 | 433 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `gemm152-w4-c` | 4T | 2 | `freq-4T-rep2.csv` | 1172 | 2000.0 | 2960.0 | 2619.4 | 2910.1 | 2967.9 | 47.375 | 422 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `gemm152-w4-c` | 4T | 3 | `freq-4T-rep3.csv` | 1172 | 2000.0 | 2961.2 | 2600.0 | 2929.0 | 2968.5 | 47.375 | 446 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `gemm152-w4-c` | 4T | 4 | `freq-4T-rep4.csv` | 1168 | 2000.0 | 2962.3 | 2617.8 | 2926.5 | 2968.6 | 47.625 | 423 | 0 | PASS | `0-3` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `gemm152-w8-f` | 8T | 0 | `freq-8T-rep0.csv` | 3112 | 2000.0 | 2942.5 | 2500.3 | 2900.9 | 2968.3 | 50.625 | 1504 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `gemm152-w8-f` | 8T | 1 | `freq-8T-rep1.csv` | 3120 | 2000.0 | 2934.8 | 2500.5 | 2895.0 | 2967.5 | 51.25 | 1506 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `gemm152-w8-f` | 8T | 2 | `freq-8T-rep2.csv` | 3112 | 2000.0 | 2933.4 | 2495.0 | 2867.2 | 2968.2 | 51.5 | 1521 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `gemm152-w8-f` | 8T | 3 | `freq-8T-rep3.csv` | 3112 | 2000.0 | 2931.5 | 2494.7 | 2871.7 | 2968.2 | 51.0 | 1522 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `gemm152-w8-f` | 8T | 4 | `freq-8T-rep4.csv` | 3128 | 2000.0 | 2926.9 | 2494.1 | 2900.1 | 2966.5 | 51.25 | 1529 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `gemm152-w8-c` | 8T | 0 | `freq-8T-rep0.csv` | 3128 | 2000.0 | 2928.2 | 2491.0 | 2900.5 | 2968.3 | 51.25 | 1542 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `gemm152-w8-c` | 8T | 1 | `freq-8T-rep1.csv` | 3128 | 2000.0 | 2930.0 | 2493.7 | 2897.8 | 2966.9 | 51.75 | 1531 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `gemm152-w8-c` | 8T | 2 | `freq-8T-rep2.csv` | 3128 | 2000.0 | 2917.9 | 2487.4 | 2884.8 | 2966.7 | 51.0 | 1551 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `gemm152-w8-c` | 8T | 3 | `freq-8T-rep3.csv` | 3112 | 2000.0 | 2934.4 | 2497.1 | 2899.8 | 2968.0 | 51.125 | 1514 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `gemm152-w8-c` | 8T | 4 | `freq-8T-rep4.csv` | 3128 | 2000.0 | 2919.4 | 2490.4 | 2902.4 | 2965.9 | 51.5 | 1540 | 0 | PASS | `0-7` | 16 | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `gemm152-w1-f-rest` | 1T | 0 | `freq-1T-rep0.csv` | 55 | 2967.9 | 2975.8 | 2975.1 | 2967.9 | 2975.1 | 43.5 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `gemm152-w1-f-rest` | 1T | 1 | `freq-1T-rep1.csv` | 55 | 2967.5 | 2975.3 | 2974.7 | 2967.5 | 2974.7 | 42.5 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `gemm152-w1-f-rest` | 1T | 2 | `freq-1T-rep2.csv` | 55 | 2968.9 | 2973.9 | 2974.2 | 2968.9 | 2974.2 | 42.0 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `gemm152-w1-f-rest` | 1T | 3 | `freq-1T-rep3.csv` | 55 | 2968.1 | 2975.7 | 2974.6 | 2968.1 | 2974.6 | 41.5 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `gemm152-w1-f-rest` | 1T | 4 | `freq-1T-rep4.csv` | 55 | 2967.1 | 2974.2 | 2973.5 | 2967.1 | 2973.5 | 41.0 | 0 | 0 | PASS | `0` | 16 | outside-measured, observer-overlap |
<!-- /tune-report:passes -->

## Per-cell timing and frequency

`cells.csv` includes the selected median in seconds and `gflops = 2*m*n*k / median_ns`. Flat cells retain all recorded per-pass statistics inline with the shared active minimum kHz, not cell-local readings. Raw inner timing samples are not preserved in this checkout.

<!-- tune-report:cells -->
| rev | Job | Cell | Group | Status | Selected candidate | Selected median | Samples | Pass | Verdict | Observed CPUs | Host logical CPUs | Active min MHz | Active mean MHz | Retained flat statistics (candidate / repetition) | Placement flag |
|---|---:|---|---|---|---|---:|---:|---|---|---|---:|---:|---:|---|---|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `4x512x512 c @1T` | skinny-m | single | `team-1` | 44.95 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `8x512x512 c @1T` | skinny-m | single | `team-1` | 89.64 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `16x512x512 c @1T` | skinny-m | single | `team-1` | 130.02 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `32x32x32 c @1T` | square-small | single | `team-1` | 0.94 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `48x48x48 c @1T` | square-small | single | `team-1` | 2.68 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `64x64x64 c @1T` | square-small | single | `team-1` | 6.30 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `80x80x80 c @1T` | square-small | single | `team-1` | 11.83 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `96x96x96 c @1T` | square-small | single | `team-1` | 19.78 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `112x112x112 c @1T` | square-small | single | `team-1` | 32.64 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `128x128x128 c @1T` | square-small | single | `team-1` | 47.32 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `144x144x144 c @1T` | square-small | single | `team-1` | 68.59 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `160x160x160 c @1T` | square-small | single | `team-1` | 95.25 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `176x176x176 c @1T` | square-small | single | `team-1` | 124.00 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `192x192x192 c @1T` | square-small | single | `team-1` | 160.75 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `448x448x448 c @1T` | square-cliff | single | `team-1` | 2011.07 us | 125 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `480x480x480 c @1T` | square-cliff | single | `team-1` | 2424.67 us | 105 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `512x4x512 c @1T` | skinny-n | single | `team-1` | 59.76 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `512x8x512 c @1T` | skinny-n | single | `team-1` | 60.27 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `512x16x512 c @1T` | skinny-n | single | `team-1` | 95.63 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `512x512x512 c @1T` | square-cliff | single | `team-1` | 2950.89 us | 86 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `544x544x544 c @1T` | square-cliff | single | `team-1` | 3573.77 us | 71 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `286` | `576x576x576 c @1T` | square-cliff | single | `team-1` | 4258.08 us | 60 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2949.946 | 2968.163 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `4x512x512 f @2T` | skinny-m | win | `team-2` | 29.22 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `8x512x512 f @2T` | skinny-m | win | `team-2` | 29.41 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `16x512x512 f @2T` | skinny-m | win | `team-2` | 47.38 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `32x32x32 f @2T` | square-small | flat | `team-1` | 0.95 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | team-1/r0: 950.0 ns @ 2950675 kHz; team-1/r1: 940.0 ns @ 2951518 kHz; team-1/r2: 1000.0 ns @ 2947609 kHz; team-1/r3: 940.0 ns @ 2948611 kHz; team-1/r4: 950.0 ns @ 2951673 kHz; team-2/r0: 980.0 ns @ 2950675 kHz; team-2/r1: 970.0 ns @ 2951518 kHz; team-2/r2: 980.0 ns @ 2947609 kHz; team-2/r3: 970.0 ns @ 2948611 kHz; team-2/r4: 980.0 ns @ 2951673 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `48x48x48 f @2T` | square-small | win | `team-2` | 1.82 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `64x64x64 f @2T` | square-small | win | `team-2` | 3.93 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `80x80x80 f @2T` | square-small | win | `team-2` | 6.88 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `96x96x96 f @2T` | square-small | win | `team-2` | 10.72 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `112x112x112 f @2T` | square-small | win | `team-2` | 17.82 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `128x128x128 f @2T` | square-small | win | `team-2` | 25.08 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `144x144x144 f @2T` | square-small | win | `team-2` | 35.65 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `160x160x160 f @2T` | square-small | win | `team-2` | 49.57 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `176x176x176 f @2T` | square-small | win | `team-2` | 64.17 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `192x192x192 f @2T` | square-small | win | `team-2` | 82.35 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `448x448x448 f @2T` | square-cliff | win | `team-2` | 1016.62 us | 375 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `480x480x480 f @2T` | square-cliff | win | `team-2` | 1229.60 us | 310 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `512x4x512 f @2T` | skinny-n | win | `team-2` | 23.20 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `512x8x512 f @2T` | skinny-n | win | `team-2` | 45.81 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `512x16x512 f @2T` | skinny-n | win | `team-2` | 65.64 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `512x512x512 f @2T` | square-cliff | win | `team-2` | 1513.88 us | 255 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `544x544x544 f @2T` | square-cliff | win | `team-2` | 1865.13 us | 207 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `287` | `576x576x576 f @2T` | square-cliff | win | `team-2` | 2201.95 us | 175 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2947.609 | 2970.201 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `4x512x512 c @2T` | skinny-m | win | `team-2` | 23.23 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `8x512x512 c @2T` | skinny-m | win | `team-2` | 45.77 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `16x512x512 c @2T` | skinny-m | win | `team-2` | 65.61 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `32x32x32 c @2T` | square-small | flat | `team-2` | 0.93 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | team-1/r0: 930.0 ns @ 2946978 kHz; team-1/r1: 940.0 ns @ 2949147 kHz; team-1/r2: 940.0 ns @ 2951959 kHz; team-1/r3: 940.0 ns @ 2950227 kHz; team-1/r4: 940.0 ns @ 2952581 kHz; team-2/r0: 920.0 ns @ 2946978 kHz; team-2/r1: 930.0 ns @ 2949147 kHz; team-2/r2: 930.0 ns @ 2951959 kHz; team-2/r3: 950.0 ns @ 2950227 kHz; team-2/r4: 990.0 ns @ 2952581 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `48x48x48 c @2T` | square-small | win | `team-2` | 2.00 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `64x64x64 c @2T` | square-small | win | `team-2` | 3.85 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `80x80x80 c @2T` | square-small | win | `team-2` | 6.49 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `96x96x96 c @2T` | square-small | win | `team-2` | 10.81 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `112x112x112 c @2T` | square-small | win | `team-2` | 18.52 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `128x128x128 c @2T` | square-small | win | `team-2` | 25.69 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `144x144x144 c @2T` | square-small | win | `team-2` | 35.55 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `160x160x160 c @2T` | square-small | win | `team-2` | 47.89 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `176x176x176 c @2T` | square-small | win | `team-2` | 62.64 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `192x192x192 c @2T` | square-small | win | `team-2` | 81.08 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `448x448x448 c @2T` | square-cliff | win | `team-2` | 1025.62 us | 370 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `480x480x480 c @2T` | square-cliff | win | `team-2` | 1231.89 us | 310 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `512x4x512 c @2T` | skinny-n | win | `team-2` | 29.12 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `512x8x512 c @2T` | skinny-n | win | `team-2` | 29.28 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `512x16x512 c @2T` | skinny-n | win | `team-2` | 47.45 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `512x512x512 c @2T` | square-cliff | win | `team-2` | 1513.67 us | 253 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `544x544x544 c @2T` | square-cliff | win | `team-2` | 1865.11 us | 209 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `288` | `576x576x576 c @2T` | square-cliff | win | `team-2` | 2185.86 us | 175 | `freq-2T-rep<R>.csv` | PASS | `0-1` | 16 | 2946.978 | 2970.446 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `4x512x512 f @4T` | skinny-m | win | `team-4` | 14.51 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `8x512x512 f @4T` | skinny-m | win | `team-4` | 14.46 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `16x512x512 f @4T` | skinny-m | win | `team-4` | 23.55 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `32x32x32 f @4T` | square-small | flat | `team-4` | 0.87 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | team-1/r0: 950.0 ns @ 2924862 kHz; team-1/r1: 960.0 ns @ 2925418 kHz; team-1/r2: 950.0 ns @ 2940770 kHz; team-1/r3: 990.0 ns @ 2928690 kHz; team-1/r4: 940.0 ns @ 2932686 kHz; team-2/r0: 970.0 ns @ 2924862 kHz; team-2/r1: 980.0 ns @ 2925418 kHz; team-2/r2: 1000.0 ns @ 2940770 kHz; team-2/r3: 990.0 ns @ 2928690 kHz; team-2/r4: 980.0 ns @ 2932686 kHz; team-4/r0: 830.0 ns @ 2924862 kHz; team-4/r1: 960.0 ns @ 2925418 kHz; team-4/r2: 860.0 ns @ 2940770 kHz; team-4/r3: 870.0 ns @ 2928690 kHz; team-4/r4: 910.0 ns @ 2932686 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `48x48x48 f @4T` | square-small | win | `team-4` | 1.38 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `64x64x64 f @4T` | square-small | win | `team-4` | 2.40 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `80x80x80 f @4T` | square-small | win | `team-4` | 3.85 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `96x96x96 f @4T` | square-small | win | `team-4` | 6.36 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `112x112x112 f @4T` | square-small | win | `team-4` | 10.30 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `128x128x128 f @4T` | square-small | win | `team-4` | 13.56 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `144x144x144 f @4T` | square-small | win | `team-4` | 18.62 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `160x160x160 f @4T` | square-small | win | `team-4` | 25.08 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `176x176x176 f @4T` | square-small | win | `team-4` | 32.41 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `192x192x192 f @4T` | square-small | win | `team-4` | 41.83 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `448x448x448 f @4T` | square-cliff | win | `team-4` | 531.78 us | 843 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `480x480x480 f @4T` | square-cliff | win | `team-4` | 662.74 us | 688 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `512x4x512 f @4T` | skinny-n | win | `team-4` | 12.28 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `512x8x512 f @4T` | skinny-n | win | `team-4` | 23.82 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `512x16x512 f @4T` | skinny-n | win | `team-4` | 33.11 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `512x512x512 f @4T` | square-cliff | win | `team-4` | 783.40 us | 576 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `544x544x544 f @4T` | square-cliff | win | `team-4` | 965.57 us | 468 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `289` | `576x576x576 f @4T` | square-cliff | win | `team-4` | 1130.10 us | 400 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2924.862 | 2968.982 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `4x512x512 c @4T` | skinny-m | win | `team-4` | 12.22 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `8x512x512 c @4T` | skinny-m | win | `team-4` | 23.83 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `16x512x512 c @4T` | skinny-m | win | `team-4` | 33.17 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `32x32x32 c @4T` | square-small | flat | `team-4` | 0.87 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | team-1/r0: 970.0 ns @ 2929704 kHz; team-1/r1: 950.0 ns @ 2907462 kHz; team-1/r2: 940.0 ns @ 2910147 kHz; team-1/r3: 940.0 ns @ 2929027 kHz; team-1/r4: 940.0 ns @ 2926502 kHz; team-2/r0: 930.0 ns @ 2929704 kHz; team-2/r1: 920.0 ns @ 2907462 kHz; team-2/r2: 960.0 ns @ 2910147 kHz; team-2/r3: 950.0 ns @ 2929027 kHz; team-2/r4: 940.0 ns @ 2926502 kHz; team-4/r0: 860.0 ns @ 2929704 kHz; team-4/r1: 870.0 ns @ 2907462 kHz; team-4/r2: 850.0 ns @ 2910147 kHz; team-4/r3: 880.0 ns @ 2929027 kHz; team-4/r4: 940.0 ns @ 2926502 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `48x48x48 c @4T` | square-small | win | `team-4` | 1.36 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `64x64x64 c @4T` | square-small | win | `team-4` | 2.38 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `80x80x80 c @4T` | square-small | win | `team-4` | 3.71 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `96x96x96 c @4T` | square-small | win | `team-4` | 5.89 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `112x112x112 c @4T` | square-small | win | `team-4` | 10.05 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `128x128x128 c @4T` | square-small | win | `team-4` | 13.72 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `144x144x144 c @4T` | square-small | win | `team-4` | 18.92 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `160x160x160 c @4T` | square-small | win | `team-4` | 25.21 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `176x176x176 c @4T` | square-small | win | `team-4` | 32.68 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `192x192x192 c @4T` | square-small | win | `team-4` | 41.88 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `448x448x448 c @4T` | square-cliff | win | `team-4` | 533.82 us | 840 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `480x480x480 c @4T` | square-cliff | win | `team-4` | 673.01 us | 685 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `512x4x512 c @4T` | skinny-n | win | `team-4` | 14.39 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `512x8x512 c @4T` | skinny-n | win | `team-4` | 14.42 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `512x16x512 c @4T` | skinny-n | win | `team-4` | 23.58 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `512x512x512 c @4T` | square-cliff | win | `team-4` | 783.99 us | 574 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `544x544x544 c @4T` | square-cliff | win | `team-4` | 968.33 us | 467 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `290` | `576x576x576 c @4T` | square-cliff | win | `team-4` | 1129.83 us | 400 | `freq-4T-rep<R>.csv` | PASS | `0-3` | 16 | 2907.462 | 2968.567 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `4x512x512 f @8T` | skinny-m | win | `team-8` | 7.87 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `8x512x512 f @8T` | skinny-m | win | `team-8` | 7.89 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `16x512x512 f @8T` | skinny-m | win | `team-8` | 12.41 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `32x32x32 f @8T` | square-small | win | `team-4` | 0.84 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `48x48x48 f @8T` | square-small | flat | `team-8` | 1.22 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | team-1/r0: 2630.0 ns @ 2900938 kHz; team-1/r1: 2650.0 ns @ 2894994 kHz; team-1/r2: 2710.0 ns @ 2867165 kHz; team-1/r3: 2660.0 ns @ 2871654 kHz; team-1/r4: 2620.0 ns @ 2900055 kHz; team-2/r0: 1790.0 ns @ 2900938 kHz; team-2/r1: 1800.0 ns @ 2894994 kHz; team-2/r2: 1820.0 ns @ 2867165 kHz; team-2/r3: 1820.0 ns @ 2871654 kHz; team-2/r4: 1810.0 ns @ 2900055 kHz; team-4/r0: 1260.0 ns @ 2900938 kHz; team-4/r1: 1240.0 ns @ 2894994 kHz; team-4/r2: 1340.0 ns @ 2867165 kHz; team-4/r3: 1300.0 ns @ 2871654 kHz; team-4/r4: 1280.0 ns @ 2900055 kHz; team-8/r0: 1200.0 ns @ 2900938 kHz; team-8/r1: 1220.0 ns @ 2894994 kHz; team-8/r2: 1260.0 ns @ 2867165 kHz; team-8/r3: 1280.0 ns @ 2871654 kHz; team-8/r4: 1220.0 ns @ 2900055 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `64x64x64 f @8T` | square-small | win | `team-8` | 1.76 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `80x80x80 f @8T` | square-small | win | `team-8` | 2.43 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `96x96x96 f @8T` | square-small | win | `team-8` | 3.49 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `112x112x112 f @8T` | square-small | win | `team-8` | 6.01 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `128x128x128 f @8T` | square-small | win | `team-8` | 7.82 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `144x144x144 f @8T` | square-small | win | `team-8` | 10.46 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `160x160x160 f @8T` | square-small | win | `team-8` | 13.82 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `176x176x176 f @8T` | square-small | win | `team-8` | 17.67 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `192x192x192 f @8T` | square-small | win | `team-8` | 22.55 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `448x448x448 f @8T` | square-cliff | win | `team-8` | 275.50 us | 1754 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `480x480x480 f @8T` | square-cliff | win | `team-8` | 348.48 us | 1406 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `512x4x512 f @8T` | skinny-n | flat | `team-8` | 9.02 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | team-1/r0: 44719.0 ns @ 2900938 kHz; team-1/r1: 44859.0 ns @ 2894994 kHz; team-1/r2: 44819.0 ns @ 2867165 kHz; team-1/r3: 44858.0 ns @ 2871654 kHz; team-1/r4: 44578.0 ns @ 2900055 kHz; team-2/r0: 33009.0 ns @ 2900938 kHz; team-2/r1: 23169.0 ns @ 2894994 kHz; team-2/r2: 23180.0 ns @ 2867165 kHz; team-2/r3: 23029.0 ns @ 2871654 kHz; team-2/r4: 23269.0 ns @ 2900055 kHz; team-4/r0: 18170.0 ns @ 2900938 kHz; team-4/r1: 12099.0 ns @ 2894994 kHz; team-4/r2: 12299.0 ns @ 2867165 kHz; team-4/r3: 12130.0 ns @ 2871654 kHz; team-4/r4: 12180.0 ns @ 2900055 kHz; team-8/r0: 12580.0 ns @ 2900938 kHz; team-8/r1: 12040.0 ns @ 2894994 kHz; team-8/r2: 9020.0 ns @ 2867165 kHz; team-8/r3: 8959.0 ns @ 2871654 kHz; team-8/r4: 8959.0 ns @ 2900055 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `512x8x512 f @8T` | skinny-n | flat | `team-8` | 23.81 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | team-1/r0: 89288.0 ns @ 2900938 kHz; team-1/r1: 90257.0 ns @ 2894994 kHz; team-1/r2: 90077.0 ns @ 2867165 kHz; team-1/r3: 89677.0 ns @ 2871654 kHz; team-1/r4: 89847.0 ns @ 2900055 kHz; team-2/r0: 65348.0 ns @ 2900938 kHz; team-2/r1: 64738.0 ns @ 2894994 kHz; team-2/r2: 45919.0 ns @ 2867165 kHz; team-2/r3: 45549.0 ns @ 2871654 kHz; team-2/r4: 45729.0 ns @ 2900055 kHz; team-4/r0: 35849.0 ns @ 2900938 kHz; team-4/r1: 32249.0 ns @ 2894994 kHz; team-4/r2: 23979.0 ns @ 2867165 kHz; team-4/r3: 23639.0 ns @ 2871654 kHz; team-4/r4: 23870.0 ns @ 2900055 kHz; team-8/r0: 24479.0 ns @ 2900938 kHz; team-8/r1: 23210.0 ns @ 2894994 kHz; team-8/r2: 23179.0 ns @ 2867165 kHz; team-8/r3: 23810.0 ns @ 2871654 kHz; team-8/r4: 24389.0 ns @ 2900055 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `512x16x512 f @8T` | skinny-n | win | `team-8` | 22.40 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `512x512x512 f @8T` | square-cliff | win | `team-8` | 416.56 us | 1178 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `544x544x544 f @8T` | square-cliff | win | `team-8` | 514.07 us | 958 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `291` | `576x576x576 f @8T` | square-cliff | win | `team-8` | 618.01 us | 805 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2867.165 | 2967.731 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `4x512x512 c @8T` | skinny-m | flat | `team-8` | 12.17 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | team-1/r0: 44798.0 ns @ 2900475 kHz; team-1/r1: 45149.0 ns @ 2897807 kHz; team-1/r2: 44748.0 ns @ 2884846 kHz; team-1/r3: 45119.0 ns @ 2899839 kHz; team-1/r4: 44699.0 ns @ 2902364 kHz; team-2/r0: 23239.0 ns @ 2900475 kHz; team-2/r1: 23249.0 ns @ 2897807 kHz; team-2/r2: 23229.0 ns @ 2884846 kHz; team-2/r3: 23279.0 ns @ 2899839 kHz; team-2/r4: 23160.0 ns @ 2902364 kHz; team-4/r0: 12329.0 ns @ 2900475 kHz; team-4/r1: 12130.0 ns @ 2897807 kHz; team-4/r2: 12239.0 ns @ 2884846 kHz; team-4/r3: 12240.0 ns @ 2899839 kHz; team-4/r4: 12149.0 ns @ 2902364 kHz; team-8/r0: 12540.0 ns @ 2900475 kHz; team-8/r1: 12170.0 ns @ 2897807 kHz; team-8/r2: 9000.0 ns @ 2884846 kHz; team-8/r3: 12269.0 ns @ 2899839 kHz; team-8/r4: 12130.0 ns @ 2902364 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `8x512x512 c @8T` | skinny-m | flat | `team-8` | 23.75 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | team-1/r0: 89577.0 ns @ 2900475 kHz; team-1/r1: 89997.0 ns @ 2897807 kHz; team-1/r2: 89867.0 ns @ 2884846 kHz; team-1/r3: 89807.0 ns @ 2899839 kHz; team-1/r4: 89497.0 ns @ 2902364 kHz; team-2/r0: 45909.0 ns @ 2900475 kHz; team-2/r1: 45729.0 ns @ 2897807 kHz; team-2/r2: 45748.0 ns @ 2884846 kHz; team-2/r3: 45709.0 ns @ 2899839 kHz; team-2/r4: 45539.0 ns @ 2902364 kHz; team-4/r0: 24050.0 ns @ 2900475 kHz; team-4/r1: 23699.0 ns @ 2897807 kHz; team-4/r2: 23849.0 ns @ 2884846 kHz; team-4/r3: 23909.0 ns @ 2899839 kHz; team-4/r4: 31719.0 ns @ 2902364 kHz; team-8/r0: 23449.0 ns @ 2900475 kHz; team-8/r1: 23789.0 ns @ 2897807 kHz; team-8/r2: 17320.0 ns @ 2884846 kHz; team-8/r3: 23989.0 ns @ 2899839 kHz; team-8/r4: 23749.0 ns @ 2902364 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `16x512x512 c @8T` | skinny-m | win | `team-8` | 22.51 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `32x32x32 c @8T` | square-small | win | `team-4` | 0.84 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `48x48x48 c @8T` | square-small | flat | `team-4` | 1.34 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | team-1/r0: 2630.0 ns @ 2900475 kHz; team-1/r1: 2730.0 ns @ 2897807 kHz; team-1/r2: 2680.0 ns @ 2884846 kHz; team-1/r3: 2730.0 ns @ 2899839 kHz; team-1/r4: 2680.0 ns @ 2902364 kHz; team-2/r0: 1820.0 ns @ 2900475 kHz; team-2/r1: 1990.0 ns @ 2897807 kHz; team-2/r2: 1940.0 ns @ 2884846 kHz; team-2/r3: 1940.0 ns @ 2899839 kHz; team-2/r4: 1820.0 ns @ 2902364 kHz; team-4/r0: 1290.0 ns @ 2900475 kHz; team-4/r1: 1340.0 ns @ 2897807 kHz; team-4/r2: 1410.0 ns @ 2884846 kHz; team-4/r3: 1340.0 ns @ 2899839 kHz; team-4/r4: 1340.0 ns @ 2902364 kHz; team-8/r0: 1370.0 ns @ 2900475 kHz; team-8/r1: 1350.0 ns @ 2897807 kHz; team-8/r2: 1350.0 ns @ 2884846 kHz; team-8/r3: 1340.0 ns @ 2899839 kHz; team-8/r4: 1380.0 ns @ 2902364 kHz | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `64x64x64 c @8T` | square-small | win | `team-8` | 1.77 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `80x80x80 c @8T` | square-small | win | `team-8` | 2.94 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `96x96x96 c @8T` | square-small | win | `team-8` | 3.64 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `112x112x112 c @8T` | square-small | win | `team-8` | 6.26 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `128x128x128 c @8T` | square-small | win | `team-8` | 7.29 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `144x144x144 c @8T` | square-small | win | `team-8` | 10.59 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `160x160x160 c @8T` | square-small | win | `team-8` | 12.89 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `176x176x176 c @8T` | square-small | win | `team-8` | 18.03 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `192x192x192 c @8T` | square-small | win | `team-8` | 21.01 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `448x448x448 c @8T` | square-cliff | win | `team-8` | 260.22 us | 1811 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `480x480x480 c @8T` | square-cliff | win | `team-8` | 310.83 us | 1492 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `512x4x512 c @8T` | skinny-n | win | `team-8` | 7.86 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `512x8x512 c @8T` | skinny-n | win | `team-8` | 7.92 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `512x16x512 c @8T` | skinny-n | win | `team-8` | 12.50 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `512x512x512 c @8T` | square-cliff | win | `team-8` | 416.52 us | 1181 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `544x544x544 c @8T` | square-cliff | win | `team-8` | 513.39 us | 958 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `292` | `576x576x576 c @8T` | square-cliff | win | `team-8` | 618.32 us | 807 | `freq-8T-rep<R>.csv` | PASS | `0-7` | 16 | 2884.846 | 2967.171 | — | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `4x512x512 f @1T` | skinny-m | single | `team-1` | 61.30 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `8x512x512 f @1T` | skinny-m | single | `team-1` | 60.78 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `16x512x512 f @1T` | skinny-m | single | `team-1` | 94.97 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `448x448x448 f @1T` | square-cliff | single | `team-1` | 1999.01 us | 127 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `480x480x480 f @1T` | square-cliff | single | `team-1` | 2417.30 us | 105 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `512x4x512 f @1T` | skinny-n | single | `team-1` | 60.85 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `512x8x512 f @1T` | skinny-n | single | `team-1` | 114.37 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `512x16x512 f @1T` | skinny-n | single | `team-1` | 129.90 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `512x512x512 f @1T` | square-cliff | single | `team-1` | 2936.41 us | 88 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `544x544x544 f @1T` | square-cliff | single | `team-1` | 3558.17 us | 73 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `293` | `576x576x576 f @1T` | square-cliff | single | `team-1` | 4238.61 us | 60 | `freq-1T-rep<R>.csv` | PASS | `0` | 16 | 2967.101 | 2974.419 | — | outside-measured, observer-overlap |
<!-- /tune-report:cells -->

## Original diff inventory

`git diff --stat main...41ea9292`: 190 files, 74,285 additions. Frequency sidecars account for 47,669 lines; job analysis JSON accounts for 19,443. No individual file exceeds 20,000 lines. Paths below are relative to this directory.

<details><summary>Original file → added lines</summary>

| File | Added lines |
|---|---:|
| [`REPORT.md`](REPORT.md) | 207 |
| [`STATUS.md`](STATUS.md) | 98 |
| [`cells.csv`](cells.csv) | 166 |
| [`jobs/285/scontrol.txt`](jobs/285/scontrol.txt) | 29 |
| [`jobs/286/affinity-1T-rep0.txt`](jobs/286/affinity-1T-rep0.txt) | 4 |
| [`jobs/286/affinity-1T-rep1.txt`](jobs/286/affinity-1T-rep1.txt) | 4 |
| [`jobs/286/affinity-1T-rep2.txt`](jobs/286/affinity-1T-rep2.txt) | 4 |
| [`jobs/286/affinity-1T-rep3.txt`](jobs/286/affinity-1T-rep3.txt) | 4 |
| [`jobs/286/affinity-1T-rep4.txt`](jobs/286/affinity-1T-rep4.txt) | 4 |
| [`jobs/286/analysis.json`](jobs/286/analysis.json) | 1036 |
| [`jobs/286/analysis.txt`](jobs/286/analysis.txt) | 33 |
| [`jobs/286/dropped.jsonl`](jobs/286/dropped.jsonl) | 0 |
| [`jobs/286/freq-1T-rep0.csv`](jobs/286/freq-1T-rep0.csv) | 105 |
| [`jobs/286/freq-1T-rep1.csv`](jobs/286/freq-1T-rep1.csv) | 105 |
| [`jobs/286/freq-1T-rep2.csv`](jobs/286/freq-1T-rep2.csv) | 104 |
| [`jobs/286/freq-1T-rep3.csv`](jobs/286/freq-1T-rep3.csv) | 105 |
| [`jobs/286/freq-1T-rep4.csv`](jobs/286/freq-1T-rep4.csv) | 104 |
| [`jobs/286/guard-1T-rep0.log`](jobs/286/guard-1T-rep0.log) | 3 |
| [`jobs/286/guard-1T-rep1.log`](jobs/286/guard-1T-rep1.log) | 3 |
| [`jobs/286/guard-1T-rep2.log`](jobs/286/guard-1T-rep2.log) | 3 |
| [`jobs/286/guard-1T-rep3.log`](jobs/286/guard-1T-rep3.log) | 13 |
| [`jobs/286/guard-1T-rep4.log`](jobs/286/guard-1T-rep4.log) | 3 |
| [`jobs/286/manifest.json`](jobs/286/manifest.json) | 425 |
| [`jobs/286/scontrol-final.txt`](jobs/286/scontrol-final.txt) | 28 |
| [`jobs/286/scontrol.txt`](jobs/286/scontrol.txt) | 29 |
| [`jobs/287/affinity-2T-rep0.txt`](jobs/287/affinity-2T-rep0.txt) | 4 |
| [`jobs/287/affinity-2T-rep1.txt`](jobs/287/affinity-2T-rep1.txt) | 4 |
| [`jobs/287/affinity-2T-rep2.txt`](jobs/287/affinity-2T-rep2.txt) | 4 |
| [`jobs/287/affinity-2T-rep3.txt`](jobs/287/affinity-2T-rep3.txt) | 4 |
| [`jobs/287/affinity-2T-rep4.txt`](jobs/287/affinity-2T-rep4.txt) | 4 |
| [`jobs/287/analysis.json`](jobs/287/analysis.json) | 2103 |
| [`jobs/287/analysis.txt`](jobs/287/analysis.txt) | 33 |
| [`jobs/287/dropped.jsonl`](jobs/287/dropped.jsonl) | 0 |
| [`jobs/287/freq-2T-rep0.csv`](jobs/287/freq-2T-rep0.csv) | 395 |
| [`jobs/287/freq-2T-rep1.csv`](jobs/287/freq-2T-rep1.csv) | 395 |
| [`jobs/287/freq-2T-rep2.csv`](jobs/287/freq-2T-rep2.csv) | 393 |
| [`jobs/287/freq-2T-rep3.csv`](jobs/287/freq-2T-rep3.csv) | 397 |
| [`jobs/287/freq-2T-rep4.csv`](jobs/287/freq-2T-rep4.csv) | 393 |
| [`jobs/287/guard-2T-rep0.log`](jobs/287/guard-2T-rep0.log) | 3 |
| [`jobs/287/guard-2T-rep1.log`](jobs/287/guard-2T-rep1.log) | 3 |
| [`jobs/287/guard-2T-rep2.log`](jobs/287/guard-2T-rep2.log) | 3 |
| [`jobs/287/guard-2T-rep3.log`](jobs/287/guard-2T-rep3.log) | 3 |
| [`jobs/287/guard-2T-rep4.log`](jobs/287/guard-2T-rep4.log) | 3 |
| [`jobs/287/manifest.json`](jobs/287/manifest.json) | 588 |
| [`jobs/287/scontrol-final.txt`](jobs/287/scontrol-final.txt) | 28 |
| [`jobs/287/scontrol.txt`](jobs/287/scontrol.txt) | 29 |
| [`jobs/288/affinity-2T-rep0.txt`](jobs/288/affinity-2T-rep0.txt) | 4 |
| [`jobs/288/affinity-2T-rep1.txt`](jobs/288/affinity-2T-rep1.txt) | 4 |
| [`jobs/288/affinity-2T-rep2.txt`](jobs/288/affinity-2T-rep2.txt) | 4 |
| [`jobs/288/affinity-2T-rep3.txt`](jobs/288/affinity-2T-rep3.txt) | 4 |
| [`jobs/288/affinity-2T-rep4.txt`](jobs/288/affinity-2T-rep4.txt) | 4 |
| [`jobs/288/analysis.json`](jobs/288/analysis.json) | 2103 |
| [`jobs/288/analysis.txt`](jobs/288/analysis.txt) | 33 |
| [`jobs/288/dropped.jsonl`](jobs/288/dropped.jsonl) | 0 |
| [`jobs/288/freq-2T-rep0.csv`](jobs/288/freq-2T-rep0.csv) | 395 |
| [`jobs/288/freq-2T-rep1.csv`](jobs/288/freq-2T-rep1.csv) | 397 |
| [`jobs/288/freq-2T-rep2.csv`](jobs/288/freq-2T-rep2.csv) | 395 |
| [`jobs/288/freq-2T-rep3.csv`](jobs/288/freq-2T-rep3.csv) | 395 |
| [`jobs/288/freq-2T-rep4.csv`](jobs/288/freq-2T-rep4.csv) | 395 |
| [`jobs/288/guard-2T-rep0.log`](jobs/288/guard-2T-rep0.log) | 3 |
| [`jobs/288/guard-2T-rep1.log`](jobs/288/guard-2T-rep1.log) | 3 |
| [`jobs/288/guard-2T-rep2.log`](jobs/288/guard-2T-rep2.log) | 3 |
| [`jobs/288/guard-2T-rep3.log`](jobs/288/guard-2T-rep3.log) | 3 |
| [`jobs/288/guard-2T-rep4.log`](jobs/288/guard-2T-rep4.log) | 3 |
| [`jobs/288/manifest.json`](jobs/288/manifest.json) | 588 |
| [`jobs/288/scontrol-final.txt`](jobs/288/scontrol-final.txt) | 28 |
| [`jobs/288/scontrol.txt`](jobs/288/scontrol.txt) | 29 |
| [`jobs/289/affinity-4T-rep0.txt`](jobs/289/affinity-4T-rep0.txt) | 4 |
| [`jobs/289/affinity-4T-rep1.txt`](jobs/289/affinity-4T-rep1.txt) | 4 |
| [`jobs/289/affinity-4T-rep2.txt`](jobs/289/affinity-4T-rep2.txt) | 4 |
| [`jobs/289/affinity-4T-rep3.txt`](jobs/289/affinity-4T-rep3.txt) | 4 |
| [`jobs/289/affinity-4T-rep4.txt`](jobs/289/affinity-4T-rep4.txt) | 4 |
| [`jobs/289/analysis.json`](jobs/289/analysis.json) | 2940 |
| [`jobs/289/analysis.txt`](jobs/289/analysis.txt) | 33 |
| [`jobs/289/dropped.jsonl`](jobs/289/dropped.jsonl) | 0 |
| [`jobs/289/freq-4T-rep0.csv`](jobs/289/freq-4T-rep0.csv) | 1169 |
| [`jobs/289/freq-4T-rep1.csv`](jobs/289/freq-4T-rep1.csv) | 1169 |
| [`jobs/289/freq-4T-rep2.csv`](jobs/289/freq-4T-rep2.csv) | 1169 |
| [`jobs/289/freq-4T-rep3.csv`](jobs/289/freq-4T-rep3.csv) | 1169 |
| [`jobs/289/freq-4T-rep4.csv`](jobs/289/freq-4T-rep4.csv) | 1165 |
| [`jobs/289/guard-4T-rep0.log`](jobs/289/guard-4T-rep0.log) | 3 |
| [`jobs/289/guard-4T-rep1.log`](jobs/289/guard-4T-rep1.log) | 3 |
| [`jobs/289/guard-4T-rep2.log`](jobs/289/guard-4T-rep2.log) | 3 |
| [`jobs/289/guard-4T-rep3.log`](jobs/289/guard-4T-rep3.log) | 3 |
| [`jobs/289/guard-4T-rep4.log`](jobs/289/guard-4T-rep4.log) | 3 |
| [`jobs/289/manifest.json`](jobs/289/manifest.json) | 588 |
| [`jobs/289/scontrol-final.txt`](jobs/289/scontrol-final.txt) | 28 |
| [`jobs/289/scontrol.txt`](jobs/289/scontrol.txt) | 29 |
| [`jobs/290/affinity-4T-rep0.txt`](jobs/290/affinity-4T-rep0.txt) | 4 |
| [`jobs/290/affinity-4T-rep1.txt`](jobs/290/affinity-4T-rep1.txt) | 4 |
| [`jobs/290/affinity-4T-rep2.txt`](jobs/290/affinity-4T-rep2.txt) | 4 |
| [`jobs/290/affinity-4T-rep3.txt`](jobs/290/affinity-4T-rep3.txt) | 4 |
| [`jobs/290/affinity-4T-rep4.txt`](jobs/290/affinity-4T-rep4.txt) | 4 |
| [`jobs/290/analysis.json`](jobs/290/analysis.json) | 2940 |
| [`jobs/290/analysis.txt`](jobs/290/analysis.txt) | 33 |
| [`jobs/290/dropped.jsonl`](jobs/290/dropped.jsonl) | 0 |
| [`jobs/290/freq-4T-rep0.csv`](jobs/290/freq-4T-rep0.csv) | 1173 |
| [`jobs/290/freq-4T-rep1.csv`](jobs/290/freq-4T-rep1.csv) | 1169 |
| [`jobs/290/freq-4T-rep2.csv`](jobs/290/freq-4T-rep2.csv) | 1173 |
| [`jobs/290/freq-4T-rep3.csv`](jobs/290/freq-4T-rep3.csv) | 1173 |
| [`jobs/290/freq-4T-rep4.csv`](jobs/290/freq-4T-rep4.csv) | 1169 |
| [`jobs/290/guard-4T-rep0.log`](jobs/290/guard-4T-rep0.log) | 3 |
| [`jobs/290/guard-4T-rep1.log`](jobs/290/guard-4T-rep1.log) | 3 |
| [`jobs/290/guard-4T-rep2.log`](jobs/290/guard-4T-rep2.log) | 3 |
| [`jobs/290/guard-4T-rep3.log`](jobs/290/guard-4T-rep3.log) | 3 |
| [`jobs/290/guard-4T-rep4.log`](jobs/290/guard-4T-rep4.log) | 3 |
| [`jobs/290/manifest.json`](jobs/290/manifest.json) | 588 |
| [`jobs/290/scontrol-final.txt`](jobs/290/scontrol-final.txt) | 28 |
| [`jobs/290/scontrol.txt`](jobs/290/scontrol.txt) | 29 |
| [`jobs/291/affinity-8T-rep0.txt`](jobs/291/affinity-8T-rep0.txt) | 4 |
| [`jobs/291/affinity-8T-rep1.txt`](jobs/291/affinity-8T-rep1.txt) | 4 |
| [`jobs/291/affinity-8T-rep2.txt`](jobs/291/affinity-8T-rep2.txt) | 4 |
| [`jobs/291/affinity-8T-rep3.txt`](jobs/291/affinity-8T-rep3.txt) | 4 |
| [`jobs/291/affinity-8T-rep4.txt`](jobs/291/affinity-8T-rep4.txt) | 4 |
| [`jobs/291/analysis.json`](jobs/291/analysis.json) | 3857 |
| [`jobs/291/analysis.txt`](jobs/291/analysis.txt) | 37 |
| [`jobs/291/dropped.jsonl`](jobs/291/dropped.jsonl) | 0 |
| [`jobs/291/freq-8T-rep0.csv`](jobs/291/freq-8T-rep0.csv) | 3113 |
| [`jobs/291/freq-8T-rep1.csv`](jobs/291/freq-8T-rep1.csv) | 3121 |
| [`jobs/291/freq-8T-rep2.csv`](jobs/291/freq-8T-rep2.csv) | 3113 |
| [`jobs/291/freq-8T-rep3.csv`](jobs/291/freq-8T-rep3.csv) | 3113 |
| [`jobs/291/freq-8T-rep4.csv`](jobs/291/freq-8T-rep4.csv) | 3129 |
| [`jobs/291/guard-8T-rep0.log`](jobs/291/guard-8T-rep0.log) | 3 |
| [`jobs/291/guard-8T-rep1.log`](jobs/291/guard-8T-rep1.log) | 3 |
| [`jobs/291/guard-8T-rep2.log`](jobs/291/guard-8T-rep2.log) | 3 |
| [`jobs/291/guard-8T-rep3.log`](jobs/291/guard-8T-rep3.log) | 3 |
| [`jobs/291/guard-8T-rep4.log`](jobs/291/guard-8T-rep4.log) | 3 |
| [`jobs/291/manifest.json`](jobs/291/manifest.json) | 588 |
| [`jobs/291/scontrol-final.txt`](jobs/291/scontrol-final.txt) | 28 |
| [`jobs/291/scontrol.txt`](jobs/291/scontrol.txt) | 29 |
| [`jobs/292/affinity-8T-rep0.txt`](jobs/292/affinity-8T-rep0.txt) | 4 |
| [`jobs/292/affinity-8T-rep1.txt`](jobs/292/affinity-8T-rep1.txt) | 4 |
| [`jobs/292/affinity-8T-rep2.txt`](jobs/292/affinity-8T-rep2.txt) | 4 |
| [`jobs/292/affinity-8T-rep3.txt`](jobs/292/affinity-8T-rep3.txt) | 4 |
| [`jobs/292/affinity-8T-rep4.txt`](jobs/292/affinity-8T-rep4.txt) | 4 |
| [`jobs/292/analysis.json`](jobs/292/analysis.json) | 3857 |
| [`jobs/292/analysis.txt`](jobs/292/analysis.txt) | 37 |
| [`jobs/292/dropped.jsonl`](jobs/292/dropped.jsonl) | 0 |
| [`jobs/292/freq-8T-rep0.csv`](jobs/292/freq-8T-rep0.csv) | 3129 |
| [`jobs/292/freq-8T-rep1.csv`](jobs/292/freq-8T-rep1.csv) | 3129 |
| [`jobs/292/freq-8T-rep2.csv`](jobs/292/freq-8T-rep2.csv) | 3129 |
| [`jobs/292/freq-8T-rep3.csv`](jobs/292/freq-8T-rep3.csv) | 3113 |
| [`jobs/292/freq-8T-rep4.csv`](jobs/292/freq-8T-rep4.csv) | 3129 |
| [`jobs/292/guard-8T-rep0.log`](jobs/292/guard-8T-rep0.log) | 3 |
| [`jobs/292/guard-8T-rep1.log`](jobs/292/guard-8T-rep1.log) | 3 |
| [`jobs/292/guard-8T-rep2.log`](jobs/292/guard-8T-rep2.log) | 3 |
| [`jobs/292/guard-8T-rep3.log`](jobs/292/guard-8T-rep3.log) | 3 |
| [`jobs/292/guard-8T-rep4.log`](jobs/292/guard-8T-rep4.log) | 3 |
| [`jobs/292/manifest.json`](jobs/292/manifest.json) | 588 |
| [`jobs/292/scontrol-final.txt`](jobs/292/scontrol-final.txt) | 28 |
| [`jobs/292/scontrol.txt`](jobs/292/scontrol.txt) | 29 |
| [`jobs/293/affinity-1T-rep0.txt`](jobs/293/affinity-1T-rep0.txt) | 4 |
| [`jobs/293/affinity-1T-rep1.txt`](jobs/293/affinity-1T-rep1.txt) | 4 |
| [`jobs/293/affinity-1T-rep2.txt`](jobs/293/affinity-1T-rep2.txt) | 4 |
| [`jobs/293/affinity-1T-rep3.txt`](jobs/293/affinity-1T-rep3.txt) | 4 |
| [`jobs/293/affinity-1T-rep4.txt`](jobs/293/affinity-1T-rep4.txt) | 4 |
| [`jobs/293/analysis.json`](jobs/293/analysis.json) | 607 |
| [`jobs/293/analysis.txt`](jobs/293/analysis.txt) | 22 |
| [`jobs/293/dropped.jsonl`](jobs/293/dropped.jsonl) | 0 |
| [`jobs/293/freq-1T-rep0.csv`](jobs/293/freq-1T-rep0.csv) | 56 |
| [`jobs/293/freq-1T-rep1.csv`](jobs/293/freq-1T-rep1.csv) | 56 |
| [`jobs/293/freq-1T-rep2.csv`](jobs/293/freq-1T-rep2.csv) | 56 |
| [`jobs/293/freq-1T-rep3.csv`](jobs/293/freq-1T-rep3.csv) | 56 |
| [`jobs/293/freq-1T-rep4.csv`](jobs/293/freq-1T-rep4.csv) | 56 |
| [`jobs/293/guard-1T-rep0.log`](jobs/293/guard-1T-rep0.log) | 3 |
| [`jobs/293/guard-1T-rep1.log`](jobs/293/guard-1T-rep1.log) | 3 |
| [`jobs/293/guard-1T-rep2.log`](jobs/293/guard-1T-rep2.log) | 3 |
| [`jobs/293/guard-1T-rep3.log`](jobs/293/guard-1T-rep3.log) | 3 |
| [`jobs/293/guard-1T-rep4.log`](jobs/293/guard-1T-rep4.log) | 3 |
| [`jobs/293/manifest.json`](jobs/293/manifest.json) | 430 |
| [`jobs/293/scontrol-final.txt`](jobs/293/scontrol-final.txt) | 28 |
| [`jobs/293/scontrol.txt`](jobs/293/scontrol.txt) | 29 |
| [`logs/gemm152-w1-c-286.err`](logs/gemm152-w1-c-286.err) | 179 |
| [`logs/gemm152-w1-c-286.out`](logs/gemm152-w1-c-286.out) | 11 |
| [`logs/gemm152-w1-f-rest-293.err`](logs/gemm152-w1-f-rest-293.err) | 104 |
| [`logs/gemm152-w1-f-rest-293.out`](logs/gemm152-w1-f-rest-293.out) | 11 |
| [`logs/gemm152-w2-c-288.err`](logs/gemm152-w2-c-288.err) | 105 |
| [`logs/gemm152-w2-c-288.out`](logs/gemm152-w2-c-288.out) | 11 |
| [`logs/gemm152-w2-f-287.err`](logs/gemm152-w2-f-287.err) | 105 |
| [`logs/gemm152-w2-f-287.out`](logs/gemm152-w2-f-287.out) | 11 |
| [`logs/gemm152-w4-c-290.err`](logs/gemm152-w4-c-290.err) | 106 |
| [`logs/gemm152-w4-c-290.out`](logs/gemm152-w4-c-290.out) | 11 |
| [`logs/gemm152-w4-f-289.err`](logs/gemm152-w4-f-289.err) | 105 |
| [`logs/gemm152-w4-f-289.out`](logs/gemm152-w4-f-289.out) | 11 |
| [`logs/gemm152-w8-c-292.err`](logs/gemm152-w8-c-292.err) | 105 |
| [`logs/gemm152-w8-c-292.out`](logs/gemm152-w8-c-292.out) | 11 |
| [`logs/gemm152-w8-f-291.err`](logs/gemm152-w8-f-291.err) | 105 |
| [`logs/gemm152-w8-f-291.out`](logs/gemm152-w8-f-291.out) | 11 |
| [`logs/scontrol_tuning.txt`](logs/scontrol_tuning.txt) | 240 |
| [`passes.csv`](passes.csv) | 41 |

</details>

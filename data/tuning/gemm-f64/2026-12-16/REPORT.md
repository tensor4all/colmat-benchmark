# Stage 1 `gemm-f64` tuning sweep on evo2 (2026-12-16)

Tracked, revision-labelled result page for the `#152` Stage 1 sweep data recorded on `evo2` under Slurm (`placement: allocated`), profile `evo2-zen5-16c-smt-off`.

- `colmat`: `7b9ad9af145a9ee61eff22def10fdc9453562398` (`0.35.0`, matches `pins/colmat.rev`; `dirty=false`)
- upstream `faer`: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- harness: `8bc1f0c8caf66cda486f39216606791484c69601` (`dirty=false`)
- profile / placement: `evo2-zen5-16c-smt-off` / `allocated`; host `evo2` (`AMD Ryzen AI MAX+ 395`); boost `0`, governor `performance`, `scaling_max_freq=3000000` kHz
- declared grid: `benchmarks/tuning/gemm-f64.yaml` (sha256 `42e8e67faddd10e145090cbcdca78d8492f0c4537a01a90039c72bee1c45e92e`), 5 sets, 22 shapes x 2 orders x 4 widths = 176 cell-widths; **165 cell-widths re-recorded at harness `8bc1f0c8` in jobs `236`-`243` plus the 11 `w1-f-square-small` cell-widths from the earlier passing Job `154` (harness `00799258`) = 176/176 declared cell-widths**

Raw `samples.jsonl` remain on `evo2` at `~/work/cb-262-2026-12-16/<job>/tuning/gemm-f64/`. This directory carries the per-job `manifest.json`, `analysis.json`, `analysis.txt`, `dropped.jsonl`, per-rep `freq-*.csv`, the job logs and `scontrol` records, plus `cells.csv` (per-cell timing), `passes.csv` (per-`(width, rep)` frequency pass aggregates) and `REPORT.md`. `python3 scripts/tune_report.py data/tuning/gemm-f64/2026-12-16 --check` verifies and `--write` regenerates `cells.csv`, `passes.csv` and the marked tables below from the committed evidence.

This is historical evidence, not a measurement of the current PR head. Job 59's failed run is not used here. The 176-cell coverage count combines two harness revisions: `cells.csv` contains only the 165 cells from jobs `236`–`243`, not the 11 from job `154`. The tracked frequency sidecars summarize passes, not individual cells, and this report does not cover the six allocated cells from #246. The review remains open: the follow-up run must record the full 176-cell-width grid and the six #246 allocated cells from a clean checkout of the updated harness. Track the run's manifest (including the exact harness SHA), per-cell frequency and peak temperature, job IDs, and `scontrol show job` evidence alongside its results. Do not attribute the historical rows below to that checkout or use pass aggregates as per-cell readings.

## Jobs and per-width frequency floor

Each job ran one thread width. The min, median, mean and temperature columns are the manifest's aggregates across all passes in the job. Below-floor counts come directly from the `freq-<W>T-rep<R>.csv` sidecars. These are not per-cell values; see the pass table below and `passes.csv` for per-rep values. `Samples` is the job's timing sample count.

<!-- tune-report:jobs -->
| rev | Job | Label | Width | Partition / state / wall | Cells | Samples | Raw min MHz | Raw median MHz | Raw mean MHz | Temp max C | Raw below-floor CPU readings | Verdict |
|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `gemm152-w1-f-rest` | 1T | perf / COMPLETED 0:0 / 00:01:44 | 11 | 6487 | 2955.9 | 2975.6 | 2975.9 | 32.0 | 0 | PASS |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `gemm152-w1-c` | 1T | perf / COMPLETED 0:0 / 00:01:44 | 22 | 17544 | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 | PASS |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `gemm152-w2-f` | 2T | perf / COMPLETED 0:0 / 00:01:41 | 22 | 35488 | 2000.0 | 2968.2 | 2751.5 | 35.125 | 451 | FAIL |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `gemm152-w2-c` | 2T | perf / COMPLETED 0:0 / 00:01:41 | 22 | 35481 | 2000.0 | 2963.4 | 2745.8 | 35.875 | 459 | FAIL |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `gemm152-w4-f` | 4T | perf / COMPLETED 0:0 / 00:02:11 | 22 | 54223 | 2000.0 | 2960.4 | 2601.5 | 40.5 | 2232 | FAIL |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `gemm152-w4-c` | 4T | perf / COMPLETED 0:0 / 00:02:11 | 22 | 54224 | 2000.0 | 2961.1 | 2599.0 | 42.0 | 2248 | FAIL |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `gemm152-w8-f` | 8T | perf / COMPLETED 0:0 / 00:02:42 | 22 | 74412 | 2000.0 | 2923.1 | 2488.8 | 47.5 | 7755 | FAIL |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `gemm152-w8-c` | 8T | perf / COMPLETED 0:0 / 00:02:42 | 22 | 74576 | 2000.0 | 2928.0 | 2490.6 | 49.375 | 7721 | FAIL |
<!-- /tune-report:jobs -->

<!-- tune-report:legacy-recorded-floor -->
<!-- tune-report:floor-verdict -->
### Frequency floor verdict: **FAIL** (6 of 8 jobs failed; `238`, `239`, `240`, `241`, `242`, `243`)

Recorded sampler settings from `manifest.frequency`: `min_freq_khz=2,850,000` kHz at `interval_s: 0.05`. See `manifest.frequency.sampling_rule` for the sampling window. The verdict uses the recorded `frequency.ok` flags. Below-floor CPU readings from the frequency sidecars: 20,866 at `2,000,000` kHz. The sidecars record frequency, not CPU activity, so they cannot distinguish an idle thread from throttling.
<!-- /tune-report:floor-verdict -->

## Frequency per `(width, rep)` pass

The sampler records one `freq-<W>T-rep<R>.csv` sidecar per `(width, rep)` pass (`manifest.frequency.sampling_rule`); every cell timed in that pass shares these values, so no MHz or temperature is a per-cell measurement. `passes.csv` carries the same rows. Each row aggregates the raw CPU rows of one pass file.

<!-- tune-report:passes -->
| rev | Job | Label | Width | Rep | Freq file | Sample rows | Min MHz | Median MHz | Mean MHz | Temp max C | Below-floor CPU readings |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `gemm152-w1-f-rest` | 1T | 0 | `freq-1T-rep0.csv` | 60 | 2963.2 | 2975.7 | 2976.2 | 31.5 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `gemm152-w1-f-rest` | 1T | 1 | `freq-1T-rep1.csv` | 60 | 2958.9 | 2976.9 | 2976.4 | 31.5 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `gemm152-w1-f-rest` | 1T | 2 | `freq-1T-rep2.csv` | 60 | 2963.6 | 2976.1 | 2976.5 | 32.0 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `gemm152-w1-f-rest` | 1T | 3 | `freq-1T-rep3.csv` | 60 | 2957.0 | 2975.5 | 2975.5 | 32.0 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `gemm152-w1-f-rest` | 1T | 4 | `freq-1T-rep4.csv` | 62 | 2955.9 | 2974.8 | 2975.0 | 32.0 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `gemm152-w1-c` | 1T | 0 | `freq-1T-rep0.csv` | 108 | 2967.0 | 2975.8 | 2976.0 | 32.0 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `gemm152-w1-c` | 1T | 1 | `freq-1T-rep1.csv` | 108 | 2962.7 | 2975.6 | 2976.0 | 32.0 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `gemm152-w1-c` | 1T | 2 | `freq-1T-rep2.csv` | 108 | 2958.7 | 2976.0 | 2976.1 | 32.0 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `gemm152-w1-c` | 1T | 3 | `freq-1T-rep3.csv` | 108 | 2958.3 | 2975.5 | 2976.0 | 32.0 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `gemm152-w1-c` | 1T | 4 | `freq-1T-rep4.csv` | 109 | 2959.6 | 2975.7 | 2976.1 | 32.5 | 0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `gemm152-w2-f` | 2T | 0 | `freq-2T-rep0.csv` | 394 | 2000.0 | 2969.2 | 2758.8 | 33.875 | 86 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `gemm152-w2-f` | 2T | 1 | `freq-2T-rep1.csv` | 410 | 2000.0 | 2970.5 | 2751.0 | 34.0 | 93 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `gemm152-w2-f` | 2T | 2 | `freq-2T-rep2.csv` | 394 | 2000.0 | 2968.2 | 2758.2 | 34.375 | 86 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `gemm152-w2-f` | 2T | 3 | `freq-2T-rep3.csv` | 410 | 2000.0 | 2968.7 | 2738.2 | 34.5 | 98 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `gemm152-w2-f` | 2T | 4 | `freq-2T-rep4.csv` | 394 | 2000.0 | 2964.1 | 2751.7 | 35.125 | 88 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `gemm152-w2-c` | 2T | 0 | `freq-2T-rep0.csv` | 394 | 2000.0 | 2964.0 | 2744.1 | 35.125 | 91 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `gemm152-w2-c` | 2T | 1 | `freq-2T-rep1.csv` | 410 | 2000.0 | 2965.2 | 2741.6 | 35.125 | 96 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `gemm152-w2-c` | 2T | 2 | `freq-2T-rep2.csv` | 394 | 2000.0 | 2962.5 | 2748.5 | 35.5 | 89 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `gemm152-w2-c` | 2T | 3 | `freq-2T-rep3.csv` | 410 | 2000.0 | 2963.3 | 2745.7 | 35.375 | 94 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `gemm152-w2-c` | 2T | 4 | `freq-2T-rep4.csv` | 394 | 2000.0 | 2963.4 | 2748.9 | 35.875 | 89 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `gemm152-w4-f` | 4T | 0 | `freq-4T-rep0.csv` | 1168 | 2000.0 | 2960.6 | 2613.2 | 39.0 | 427 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `gemm152-w4-f` | 4T | 1 | `freq-4T-rep1.csv` | 1200 | 2000.0 | 2960.3 | 2599.0 | 39.5 | 457 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `gemm152-w4-f` | 4T | 2 | `freq-4T-rep2.csv` | 1168 | 2000.0 | 2960.9 | 2592.0 | 39.875 | 453 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `gemm152-w4-f` | 4T | 3 | `freq-4T-rep3.csv` | 1172 | 2000.0 | 2960.1 | 2600.2 | 40.5 | 444 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `gemm152-w4-f` | 4T | 4 | `freq-4T-rep4.csv` | 1200 | 2000.0 | 2960.5 | 2603.3 | 40.5 | 451 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `gemm152-w4-c` | 4T | 0 | `freq-4T-rep0.csv` | 1172 | 2000.0 | 2961.0 | 2603.7 | 40.75 | 440 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `gemm152-w4-c` | 4T | 1 | `freq-4T-rep1.csv` | 1200 | 2000.0 | 2961.5 | 2592.8 | 41.0 | 465 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `gemm152-w4-c` | 4T | 2 | `freq-4T-rep2.csv` | 1168 | 2000.0 | 2961.5 | 2603.4 | 41.75 | 439 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `gemm152-w4-c` | 4T | 3 | `freq-4T-rep3.csv` | 1164 | 2000.0 | 2960.9 | 2601.8 | 41.75 | 439 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `gemm152-w4-c` | 4T | 4 | `freq-4T-rep4.csv` | 1204 | 2000.0 | 2961.1 | 2593.6 | 42.0 | 465 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `gemm152-w8-f` | 8T | 0 | `freq-8T-rep0.csv` | 3128 | 2000.0 | 2925.8 | 2490.4 | 45.25 | 1541 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `gemm152-w8-f` | 8T | 1 | `freq-8T-rep1.csv` | 3192 | 2000.0 | 2918.3 | 2486.9 | 45.875 | 1586 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `gemm152-w8-f` | 8T | 2 | `freq-8T-rep2.csv` | 3120 | 2000.0 | 2926.1 | 2489.0 | 46.75 | 1542 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `gemm152-w8-f` | 8T | 3 | `freq-8T-rep3.csv` | 3120 | 2000.0 | 2930.7 | 2491.3 | 47.25 | 1535 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `gemm152-w8-f` | 8T | 4 | `freq-8T-rep4.csv` | 3120 | 2000.0 | 2909.5 | 2486.3 | 47.5 | 1551 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `gemm152-w8-c` | 8T | 0 | `freq-8T-rep0.csv` | 3128 | 2000.0 | 2935.8 | 2492.9 | 47.875 | 1534 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `gemm152-w8-c` | 8T | 1 | `freq-8T-rep1.csv` | 3184 | 2000.0 | 2915.9 | 2486.7 | 48.25 | 1581 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `gemm152-w8-c` | 8T | 2 | `freq-8T-rep2.csv` | 3120 | 2000.0 | 2936.7 | 2499.2 | 48.75 | 1509 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `gemm152-w8-c` | 8T | 3 | `freq-8T-rep3.csv` | 3120 | 2000.0 | 2932.7 | 2490.7 | 49.125 | 1537 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `gemm152-w8-c` | 8T | 4 | `freq-8T-rep4.csv` | 3120 | 2000.0 | 2449.6 | 2483.3 | 49.375 | 1560 |
<!-- /tune-report:passes -->

## Sampler-floor re-measure check (Job `207`, fixed `campaign_toolkit@a927175`)

A dedicated post-idle-gate sampler check on `evo2` in Slurm Job `207` (`perf`, `EVO-X2`, `COMPLETED 0:0`, 2026-12-16 08:49 JST) ran a 12 s active load on CPU 0 under `pinned.sh` with the fixed `campaign_toolkit@a927175` sampler after the idle gate. All 11 samples were taken in the active window (`sample_count=11`, no pre/post-idle `2,000,000` kHz reading): minimum `2,970,748` kHz (`2970.748` MHz), median `2,973,677` kHz, mean `2,973,694` kHz, `temp_max_c=30.0` C, `below_floor_active=0` against `min_freq_khz=2850000` -> **floor PASS** (evidence: `logs/job207_sampler_remeasure.txt`; raw host path `evo2:~/work/colmat-p27.2/`).

## Historical Job `154`: 11 `w1-f-square-small` cell-widths (harness `00799258`)

These 11 declared cells were recorded on 2026-12-14 in Slurm Job `154` (`gemm152-w1-f-small`, `perf`, `EVO-X2`, `COMPLETED 0:0`, 11,055 samples, 0 drops, guard `ok=True`) and are carried here unchanged from the PR #262 Job `154` evidence comment; their raw run directory on `evo2` no longer exists. Slurm evidence is in `logs/jobcomp_154.txt`. All 11 are single-candidate `1T` `team-1` `f` `square-small` cells; the Job `154` frequency figures are job-level pass values (`2964.3` / `2969.0` MHz min/mean, `30.0` C, 0 below-floor CPU readings), not per-cell measurements, and the raw per-rep files no longer exist:

| rev | Job | Cell | Group | Status | Winner | Winner median |
|---|---:|---|---|---|---|---:|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `32x32x32 f @1T` | square-small | single | `team-1` | 0.94 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `48x48x48 f @1T` | square-small | single | `team-1` | 2.67 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `64x64x64 f @1T` | square-small | single | `team-1` | 6.30 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `80x80x80 f @1T` | square-small | single | `team-1` | 11.84 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `96x96x96 f @1T` | square-small | single | `team-1` | 19.97 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `112x112x112 f @1T` | square-small | single | `team-1` | 33.02 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `128x128x128 f @1T` | square-small | single | `team-1` | 47.80 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `144x144x144 f @1T` | square-small | single | `team-1` | 68.79 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `160x160x160 f @1T` | square-small | single | `team-1` | 95.30 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `176x176x176 f @1T` | square-small | single | `team-1` | 124.22 us |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `154` | `192x192x192 f @1T` | square-small | single | `team-1` | 160.32 us |

## Per-cell timing results (165 cell-widths re-recorded in jobs `236`-`243`)

`cells.csv` holds the same per-cell rows: cell identity, status, selected candidate and median, retained flat statistics, sample count, and the `freq-<W>T-rep<R>.csv` pass the cell was timed in. Frequency and temperature are not per-cell measurements; see the per-`(width, rep)` pass table above and `passes.csv`.

<!-- tune-report:cells -->
| rev | Job | Cell | Group | Status | Selected candidate | Selected median | Samples | Pass | Retained flat statistics (candidate / repetition) |
|---|---:|---|---|---|---|---:|---:|---|---|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `4x512x512 f @1T` | skinny-m | single | `team-1` | 58.65 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `8x512x512 f @1T` | skinny-m | single | `team-1` | 55.54 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `16x512x512 f @1T` | skinny-m | single | `team-1` | 92.48 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `448x448x448 f @1T` | square-cliff | single | `team-1` | 1995.95 us | 129 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `480x480x480 f @1T` | square-cliff | single | `team-1` | 2416.59 us | 105 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `512x4x512 f @1T` | skinny-n | single | `team-1` | 38.41 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `512x8x512 f @1T` | skinny-n | single | `team-1` | 76.43 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `512x16x512 f @1T` | skinny-n | single | `team-1` | 124.70 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `512x512x512 f @1T` | square-cliff | single | `team-1` | 2937.51 us | 88 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `544x544x544 f @1T` | square-cliff | single | `team-1` | 3557.21 us | 75 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `236` | `576x576x576 f @1T` | square-cliff | single | `team-1` | 4238.22 us | 60 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `4x512x512 c @1T` | skinny-m | single | `team-1` | 45.10 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `8x512x512 c @1T` | skinny-m | single | `team-1` | 89.85 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `16x512x512 c @1T` | skinny-m | single | `team-1` | 129.25 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `32x32x32 c @1T` | square-small | single | `team-1` | 0.94 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `48x48x48 c @1T` | square-small | single | `team-1` | 2.63 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `64x64x64 c @1T` | square-small | single | `team-1` | 6.23 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `80x80x80 c @1T` | square-small | single | `team-1` | 11.85 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `96x96x96 c @1T` | square-small | single | `team-1` | 19.93 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `112x112x112 c @1T` | square-small | single | `team-1` | 33.03 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `128x128x128 c @1T` | square-small | single | `team-1` | 47.78 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `144x144x144 c @1T` | square-small | single | `team-1` | 68.86 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `160x160x160 c @1T` | square-small | single | `team-1` | 95.57 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `176x176x176 c @1T` | square-small | single | `team-1` | 124.15 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `192x192x192 c @1T` | square-small | single | `team-1` | 159.84 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `448x448x448 c @1T` | square-cliff | single | `team-1` | 1996.06 us | 129 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `480x480x480 c @1T` | square-cliff | single | `team-1` | 2416.38 us | 105 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `512x4x512 c @1T` | skinny-n | single | `team-1` | 59.21 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `512x8x512 c @1T` | skinny-n | single | `team-1` | 59.52 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `512x16x512 c @1T` | skinny-n | single | `team-1` | 95.43 us | 1005 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `512x512x512 c @1T` | square-cliff | single | `team-1` | 2933.39 us | 90 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `544x544x544 c @1T` | square-cliff | single | `team-1` | 3557.07 us | 75 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `237` | `576x576x576 c @1T` | square-cliff | single | `team-1` | 4234.05 us | 60 | `freq-1T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `4x512x512 f @2T` | skinny-m | win | `team-2` | 30.13 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `8x512x512 f @2T` | skinny-m | win | `team-2` | 30.15 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `16x512x512 f @2T` | skinny-m | win | `team-2` | 47.70 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `32x32x32 f @2T` | square-small | win | `team-1` | 0.94 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `48x48x48 f @2T` | square-small | win | `team-2` | 1.82 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `64x64x64 f @2T` | square-small | win | `team-2` | 3.81 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `80x80x80 f @2T` | square-small | win | `team-2` | 6.66 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `96x96x96 f @2T` | square-small | win | `team-2` | 10.83 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `112x112x112 f @2T` | square-small | win | `team-2` | 17.78 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `128x128x128 f @2T` | square-small | win | `team-2` | 25.49 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `144x144x144 f @2T` | square-small | win | `team-2` | 36.11 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `160x160x160 f @2T` | square-small | win | `team-2` | 49.85 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `176x176x176 f @2T` | square-small | win | `team-2` | 64.54 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `192x192x192 f @2T` | square-small | win | `team-2` | 82.57 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `448x448x448 f @2T` | square-cliff | win | `team-2` | 1018.23 us | 372 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `480x480x480 f @2T` | square-cliff | win | `team-2` | 1229.33 us | 310 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `512x4x512 f @2T` | skinny-n | win | `team-2` | 23.33 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `512x8x512 f @2T` | skinny-n | win | `team-2` | 45.86 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `512x16x512 f @2T` | skinny-n | win | `team-2` | 66.04 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `512x512x512 f @2T` | square-cliff | win | `team-2` | 1512.53 us | 254 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `544x544x544 f @2T` | square-cliff | win | `team-2` | 1866.80 us | 207 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `238` | `576x576x576 f @2T` | square-cliff | win | `team-2` | 2191.04 us | 175 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `4x512x512 c @2T` | skinny-m | win | `team-2` | 23.29 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `8x512x512 c @2T` | skinny-m | win | `team-2` | 46.09 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `16x512x512 c @2T` | skinny-m | win | `team-2` | 66.04 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `32x32x32 c @2T` | square-small | flat | `team-2` | 0.91 us | 2010 | `freq-2T-rep<R>.csv` | team-1/r0: 940.0 ns @ 2950684 kHz; team-1/r1: 930.0 ns @ 2950474 kHz; team-1/r2: 940.0 ns @ 2946744 kHz; team-1/r3: 960.0 ns @ 2953564 kHz; team-1/r4: 950.0 ns @ 2946591 kHz; team-2/r0: 930.0 ns @ 2950684 kHz; team-2/r1: 900.0 ns @ 2950474 kHz; team-2/r2: 910.0 ns @ 2946744 kHz; team-2/r3: 900.0 ns @ 2953564 kHz; team-2/r4: 910.0 ns @ 2946591 kHz |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `48x48x48 c @2T` | square-small | win | `team-2` | 1.90 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `64x64x64 c @2T` | square-small | win | `team-2` | 3.68 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `80x80x80 c @2T` | square-small | win | `team-2` | 6.31 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `96x96x96 c @2T` | square-small | win | `team-2` | 10.45 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `112x112x112 c @2T` | square-small | win | `team-2` | 18.41 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `128x128x128 c @2T` | square-small | win | `team-2` | 25.80 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `144x144x144 c @2T` | square-small | win | `team-2` | 35.46 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `160x160x160 c @2T` | square-small | win | `team-2` | 48.19 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `176x176x176 c @2T` | square-small | win | `team-2` | 62.83 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `192x192x192 c @2T` | square-small | win | `team-2` | 81.22 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `448x448x448 c @2T` | square-cliff | win | `team-2` | 1026.66 us | 368 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `480x480x480 c @2T` | square-cliff | win | `team-2` | 1236.06 us | 310 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `512x4x512 c @2T` | skinny-n | win | `team-2` | 30.06 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `512x8x512 c @2T` | skinny-n | win | `team-2` | 30.04 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `512x16x512 c @2T` | skinny-n | win | `team-2` | 47.94 us | 2010 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `512x512x512 c @2T` | square-cliff | win | `team-2` | 1514.72 us | 252 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `544x544x544 c @2T` | square-cliff | win | `team-2` | 1865.11 us | 206 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `239` | `576x576x576 c @2T` | square-cliff | win | `team-2` | 2194.36 us | 175 | `freq-2T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `4x512x512 f @4T` | skinny-m | win | `team-4` | 14.77 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `8x512x512 f @4T` | skinny-m | win | `team-4` | 14.83 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `16x512x512 f @4T` | skinny-m | win | `team-4` | 23.55 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `32x32x32 f @4T` | square-small | win | `team-4` | 0.86 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `48x48x48 f @4T` | square-small | win | `team-4` | 1.37 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `64x64x64 f @4T` | square-small | win | `team-4` | 2.39 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `80x80x80 f @4T` | square-small | win | `team-4` | 3.59 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `96x96x96 f @4T` | square-small | win | `team-4` | 5.78 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `112x112x112 f @4T` | square-small | win | `team-4` | 9.98 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `128x128x128 f @4T` | square-small | win | `team-4` | 13.86 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `144x144x144 f @4T` | square-small | win | `team-4` | 18.97 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `160x160x160 f @4T` | square-small | win | `team-4` | 25.28 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `176x176x176 f @4T` | square-small | win | `team-4` | 32.82 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `192x192x192 f @4T` | square-small | win | `team-4` | 41.95 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `448x448x448 f @4T` | square-cliff | win | `team-4` | 531.99 us | 843 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `480x480x480 f @4T` | square-cliff | win | `team-4` | 667.79 us | 686 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `512x4x512 f @4T` | skinny-n | win | `team-4` | 15.65 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `512x8x512 f @4T` | skinny-n | win | `team-4` | 28.92 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `512x16x512 f @4T` | skinny-n | win | `team-4` | 39.01 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `512x512x512 f @4T` | square-cliff | win | `team-4` | 783.21 us | 572 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `544x544x544 f @4T` | square-cliff | win | `team-4` | 969.17 us | 467 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `240` | `576x576x576 f @4T` | square-cliff | win | `team-4` | 1129.81 us | 400 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `4x512x512 c @4T` | skinny-m | win | `team-4` | 12.11 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `8x512x512 c @4T` | skinny-m | win | `team-4` | 23.55 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `16x512x512 c @4T` | skinny-m | win | `team-4` | 38.08 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `32x32x32 c @4T` | square-small | win | `team-4` | 0.87 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `48x48x48 c @4T` | square-small | win | `team-4` | 1.35 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `64x64x64 c @4T` | square-small | win | `team-4` | 2.37 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `80x80x80 c @4T` | square-small | win | `team-4` | 3.65 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `96x96x96 c @4T` | square-small | win | `team-4` | 5.78 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `112x112x112 c @4T` | square-small | win | `team-4` | 10.02 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `128x128x128 c @4T` | square-small | win | `team-4` | 13.85 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `144x144x144 c @4T` | square-small | win | `team-4` | 18.93 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `160x160x160 c @4T` | square-small | win | `team-4` | 25.32 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `176x176x176 c @4T` | square-small | win | `team-4` | 32.67 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `192x192x192 c @4T` | square-small | win | `team-4` | 41.99 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `448x448x448 c @4T` | square-cliff | win | `team-4` | 539.92 us | 841 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `480x480x480 c @4T` | square-cliff | win | `team-4` | 674.88 us | 685 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `512x4x512 c @4T` | skinny-n | win | `team-4` | 14.79 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `512x8x512 c @4T` | skinny-n | win | `team-4` | 14.83 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `512x16x512 c @4T` | skinny-n | win | `team-4` | 23.60 us | 3015 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `512x512x512 c @4T` | square-cliff | win | `team-4` | 782.98 us | 576 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `544x544x544 c @4T` | square-cliff | win | `team-4` | 968.93 us | 467 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `241` | `576x576x576 c @4T` | square-cliff | win | `team-4` | 1128.75 us | 400 | `freq-4T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `4x512x512 f @8T` | skinny-m | win | `team-8` | 8.10 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `8x512x512 f @8T` | skinny-m | win | `team-8` | 7.98 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `16x512x512 f @8T` | skinny-m | win | `team-8` | 12.39 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `32x32x32 f @8T` | square-small | win | `team-4` | 0.85 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `48x48x48 f @8T` | square-small | flat | `team-8` | 1.22 us | 4020 | `freq-8T-rep<R>.csv` | team-1/r0: 2650.0 ns @ 2905543 kHz; team-1/r1: 2680.0 ns @ 2901728 kHz; team-1/r2: 2700.0 ns @ 2905152 kHz; team-1/r3: 2760.0 ns @ 2887233 kHz; team-1/r4: 2690.0 ns @ 2898748 kHz; team-2/r0: 1820.0 ns @ 2905543 kHz; team-2/r1: 1800.0 ns @ 2901728 kHz; team-2/r2: 1830.0 ns @ 2905152 kHz; team-2/r3: 1820.0 ns @ 2887233 kHz; team-2/r4: 1850.0 ns @ 2898748 kHz; team-4/r0: 1320.0 ns @ 2905543 kHz; team-4/r1: 1240.0 ns @ 2901728 kHz; team-4/r2: 1400.0 ns @ 2905152 kHz; team-4/r3: 1320.0 ns @ 2887233 kHz; team-4/r4: 1350.0 ns @ 2898748 kHz; team-8/r0: 1220.0 ns @ 2905543 kHz; team-8/r1: 1170.0 ns @ 2901728 kHz; team-8/r2: 1190.0 ns @ 2905152 kHz; team-8/r3: 1260.0 ns @ 2887233 kHz; team-8/r4: 1250.0 ns @ 2898748 kHz |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `64x64x64 f @8T` | square-small | win | `team-8` | 1.78 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `80x80x80 f @8T` | square-small | win | `team-8` | 2.39 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `96x96x96 f @8T` | square-small | win | `team-8` | 3.46 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `112x112x112 f @8T` | square-small | win | `team-8` | 5.96 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `128x128x128 f @8T` | square-small | win | `team-8` | 7.97 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `144x144x144 f @8T` | square-small | win | `team-8` | 10.63 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `160x160x160 f @8T` | square-small | win | `team-8` | 13.94 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `176x176x176 f @8T` | square-small | win | `team-8` | 17.79 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `192x192x192 f @8T` | square-small | win | `team-8` | 22.60 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `448x448x448 f @8T` | square-cliff | win | `team-8` | 281.56 us | 1732 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `480x480x480 f @8T` | square-cliff | win | `team-8` | 349.50 us | 1401 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `512x4x512 f @8T` | skinny-n | flat | `team-8` | 11.20 us | 4020 | `freq-8T-rep<R>.csv` | team-1/r0: 44309.0 ns @ 2905543 kHz; team-1/r1: 44609.0 ns @ 2901728 kHz; team-1/r2: 44709.0 ns @ 2905152 kHz; team-1/r3: 61068.0 ns @ 2887233 kHz; team-1/r4: 54228.0 ns @ 2898748 kHz; team-2/r0: 23240.0 ns @ 2905543 kHz; team-2/r1: 23279.0 ns @ 2901728 kHz; team-2/r2: 23390.0 ns @ 2905152 kHz; team-2/r3: 31489.0 ns @ 2887233 kHz; team-2/r4: 27999.0 ns @ 2898748 kHz; team-4/r0: 11990.0 ns @ 2905543 kHz; team-4/r1: 12100.0 ns @ 2901728 kHz; team-4/r2: 12130.0 ns @ 2905152 kHz; team-4/r3: 15760.0 ns @ 2887233 kHz; team-4/r4: 14520.0 ns @ 2898748 kHz; team-8/r0: 9210.0 ns @ 2905543 kHz; team-8/r1: 9179.0 ns @ 2901728 kHz; team-8/r2: 11700.0 ns @ 2905152 kHz; team-8/r3: 12770.0 ns @ 2887233 kHz; team-8/r4: 11199.0 ns @ 2898748 kHz |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `512x8x512 f @8T` | skinny-n | flat | `team-8` | 21.02 us | 4020 | `freq-8T-rep<R>.csv` | team-1/r0: 89137.0 ns @ 2905543 kHz; team-1/r1: 89168.0 ns @ 2901728 kHz; team-1/r2: 89037.0 ns @ 2905152 kHz; team-1/r3: 121926.0 ns @ 2887233 kHz; team-1/r4: 108417.0 ns @ 2898748 kHz; team-2/r0: 45908.0 ns @ 2905543 kHz; team-2/r1: 45969.0 ns @ 2901728 kHz; team-2/r2: 46039.0 ns @ 2905152 kHz; team-2/r3: 71938.0 ns @ 2887233 kHz; team-2/r4: 55378.0 ns @ 2898748 kHz; team-4/r0: 23599.0 ns @ 2905543 kHz; team-4/r1: 23839.0 ns @ 2901728 kHz; team-4/r2: 23629.0 ns @ 2905152 kHz; team-4/r3: 31099.0 ns @ 2887233 kHz; team-4/r4: 28439.0 ns @ 2898748 kHz; team-8/r0: 17630.0 ns @ 2905543 kHz; team-8/r1: 17569.0 ns @ 2901728 kHz; team-8/r2: 23209.0 ns @ 2905152 kHz; team-8/r3: 22729.0 ns @ 2887233 kHz; team-8/r4: 21020.0 ns @ 2898748 kHz |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `512x16x512 f @8T` | skinny-n | win | `team-8` | 21.89 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `512x512x512 f @8T` | square-cliff | win | `team-8` | 416.11 us | 1177 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `544x544x544 f @8T` | square-cliff | win | `team-8` | 514.31 us | 957 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `242` | `576x576x576 f @8T` | square-cliff | win | `team-8` | 618.04 us | 805 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `4x512x512 c @8T` | skinny-m | flat | `team-8` | 11.93 us | 4020 | `freq-8T-rep<R>.csv` | team-1/r0: 60178.0 ns @ 2892118 kHz; team-1/r1: 61928.0 ns @ 2906083 kHz; team-1/r2: 44709.0 ns @ 2899457 kHz; team-1/r3: 45188.0 ns @ 2901128 kHz; team-1/r4: 44489.0 ns @ 2899233 kHz; team-2/r0: 31069.0 ns @ 2892118 kHz; team-2/r1: 32059.0 ns @ 2906083 kHz; team-2/r2: 23199.0 ns @ 2899457 kHz; team-2/r3: 23239.0 ns @ 2901128 kHz; team-2/r4: 23389.0 ns @ 2899233 kHz; team-4/r0: 15719.0 ns @ 2892118 kHz; team-4/r1: 16410.0 ns @ 2906083 kHz; team-4/r2: 12050.0 ns @ 2899457 kHz; team-4/r3: 12159.0 ns @ 2901128 kHz; team-4/r4: 12120.0 ns @ 2899233 kHz; team-8/r0: 11929.0 ns @ 2892118 kHz; team-8/r1: 12060.0 ns @ 2906083 kHz; team-8/r2: 11470.0 ns @ 2899457 kHz; team-8/r3: 12329.0 ns @ 2901128 kHz; team-8/r4: 9030.0 ns @ 2899233 kHz |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `8x512x512 c @8T` | skinny-m | flat | `team-8` | 23.22 us | 4020 | `freq-8T-rep<R>.csv` | team-1/r0: 120416.0 ns @ 2892118 kHz; team-1/r1: 124356.0 ns @ 2906083 kHz; team-1/r2: 88967.0 ns @ 2899457 kHz; team-1/r3: 89807.0 ns @ 2901128 kHz; team-1/r4: 89497.0 ns @ 2899233 kHz; team-2/r0: 61508.0 ns @ 2892118 kHz; team-2/r1: 63938.0 ns @ 2906083 kHz; team-2/r2: 45678.0 ns @ 2899457 kHz; team-2/r3: 45919.0 ns @ 2901128 kHz; team-2/r4: 45629.0 ns @ 2899233 kHz; team-4/r0: 31509.0 ns @ 2892118 kHz; team-4/r1: 33219.0 ns @ 2906083 kHz; team-4/r2: 23500.0 ns @ 2899457 kHz; team-4/r3: 23920.0 ns @ 2901128 kHz; team-4/r4: 23579.0 ns @ 2899233 kHz; team-8/r0: 23219.0 ns @ 2892118 kHz; team-8/r1: 23199.0 ns @ 2906083 kHz; team-8/r2: 17370.0 ns @ 2899457 kHz; team-8/r3: 23989.0 ns @ 2901128 kHz; team-8/r4: 23870.0 ns @ 2899233 kHz |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `16x512x512 c @8T` | skinny-m | win | `team-8` | 22.77 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `32x32x32 c @8T` | square-small | win | `team-4` | 0.88 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `48x48x48 c @8T` | square-small | flat | `team-4` | 1.35 us | 4020 | `freq-8T-rep<R>.csv` | team-1/r0: 2730.0 ns @ 2892118 kHz; team-1/r1: 2660.0 ns @ 2906083 kHz; team-1/r2: 2670.0 ns @ 2899457 kHz; team-1/r3: 2670.0 ns @ 2901128 kHz; team-1/r4: 2710.0 ns @ 2899233 kHz; team-2/r0: 1890.0 ns @ 2892118 kHz; team-2/r1: 1840.0 ns @ 2906083 kHz; team-2/r2: 1870.0 ns @ 2899457 kHz; team-2/r3: 1900.0 ns @ 2901128 kHz; team-2/r4: 1880.0 ns @ 2899233 kHz; team-4/r0: 1330.0 ns @ 2892118 kHz; team-4/r1: 1280.0 ns @ 2906083 kHz; team-4/r2: 1430.0 ns @ 2899457 kHz; team-4/r3: 1410.0 ns @ 2901128 kHz; team-4/r4: 1350.0 ns @ 2899233 kHz; team-8/r0: 1380.0 ns @ 2892118 kHz; team-8/r1: 1380.0 ns @ 2906083 kHz; team-8/r2: 1400.0 ns @ 2899457 kHz; team-8/r3: 1390.0 ns @ 2901128 kHz; team-8/r4: 1400.0 ns @ 2899233 kHz |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `64x64x64 c @8T` | square-small | win | `team-8` | 1.70 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `80x80x80 c @8T` | square-small | win | `team-8` | 2.88 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `96x96x96 c @8T` | square-small | win | `team-8` | 3.56 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `112x112x112 c @8T` | square-small | win | `team-8` | 5.82 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `128x128x128 c @8T` | square-small | win | `team-8` | 7.34 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `144x144x144 c @8T` | square-small | win | `team-8` | 10.64 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `160x160x160 c @8T` | square-small | win | `team-8` | 12.85 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `176x176x176 c @8T` | square-small | win | `team-8` | 17.99 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `192x192x192 c @8T` | square-small | win | `team-8` | 20.97 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `448x448x448 c @8T` | square-cliff | win | `team-8` | 260.28 us | 1803 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `480x480x480 c @8T` | square-cliff | win | `team-8` | 310.81 us | 1487 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `512x4x512 c @8T` | skinny-n | win | `team-8` | 8.11 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `512x8x512 c @8T` | skinny-n | win | `team-8` | 8.15 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `512x16x512 c @8T` | skinny-n | win | `team-8` | 12.39 us | 4020 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `512x512x512 c @8T` | square-cliff | win | `team-8` | 415.41 us | 1180 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `544x544x544 c @8T` | square-cliff | win | `team-8` | 514.33 us | 959 | `freq-8T-rep<R>.csv` | — |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `243` | `576x576x576 c @8T` | square-cliff | win | `team-8` | 617.63 us | 807 | `freq-8T-rep<R>.csv` | — |
<!-- /tune-report:cells -->

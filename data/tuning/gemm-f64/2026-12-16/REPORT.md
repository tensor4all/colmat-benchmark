# Stage 1 `gemm-f64` tuning sweep on evo2 (2026-12-16)

Tracked, revision-labelled result page for the `#152` Stage 1 sweep data recorded on `evo2` under Slurm (`placement: allocated`), profile `evo2-zen5-16c-smt-off`.

- `colmat`: `7b9ad9af145a9ee61eff22def10fdc9453562398` (`0.35.0`, matches `pins/colmat.rev`; `dirty=false`)
- upstream `faer`: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- harness: `8bc1f0c8caf66cda486f39216606791484c69601` (`dirty=false`)
- profile / placement: `evo2-zen5-16c-smt-off` / `allocated`; host `evo2` (`AMD Ryzen AI MAX+ 395`); boost `0`, governor `performance`, `scaling_max_freq=3000000` kHz
- declared grid: `benchmarks/tuning/gemm-f64.yaml` (sha256 `42e8e67faddd10e145090cbcdca78d8492f0c4537a01a90039c72bee1c45e92e`), 5 sets, 22 shapes x 2 orders x 4 widths = 176 cell-widths; **165 cell-widths re-recorded at harness `8bc1f0c8` in jobs `236`-`243` plus the 11 `w1-f-square-small` cell-widths from the earlier passing Job `154` (harness `00799258`) = 176/176 declared cell-widths**

Raw `samples.jsonl` remain on `evo2` at `~/work/cb-262-2026-12-16/<job>/tuning/gemm-f64/`. This directory carries the per-job `manifest.json`, `analysis.json`, `analysis.txt`, `dropped.jsonl`, per-rep `freq-*.csv`, the job logs and `scontrol` records, plus `cells.csv` (per-cell aggregates over every sample: MHz and temperature).

## Jobs and frequency floor

| Job | Label | Width | Partition / state / wall | Cells | Samples | Min MHz | Median MHz | Mean MHz | Temp max C | Below 2.85 GHz ticks | Floor |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `236` | `gemm152-w1-f-rest` | 1T | perf / COMPLETED 0:0 / 00:01:44 | 11 | 6487 | 2955.9 | 2975.6 | 2975.9 | 32.0 | 0 | PASS |
| `237` | `gemm152-w1-c` | 1T | perf / COMPLETED 0:0 / 00:01:44 | 22 | 17544 | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 | PASS |
| `238` | `gemm152-w2-f` | 2T | perf / COMPLETED 0:0 / 00:01:41 | 22 | 35488 | 2000.0 | 2968.2 | 2751.5 | 35.125 | 451 | FAIL |
| `239` | `gemm152-w2-c` | 2T | perf / COMPLETED 0:0 / 00:01:41 | 22 | 35481 | 2000.0 | 2963.4 | 2745.8 | 35.875 | 459 | FAIL |
| `240` | `gemm152-w4-f` | 4T | perf / COMPLETED 0:0 / 00:02:11 | 22 | 54223 | 2000.0 | 2960.4 | 2601.5 | 40.5 | 2232 | FAIL |
| `241` | `gemm152-w4-c` | 4T | perf / COMPLETED 0:0 / 00:02:11 | 22 | 54224 | 2000.0 | 2961.1 | 2599.0 | 42.0 | 2248 | FAIL |
| `242` | `gemm152-w8-f` | 8T | perf / COMPLETED 0:0 / 00:02:42 | 22 | 74412 | 2000.0 | 2923.1 | 2488.8 | 47.5 | 7755 | FAIL |
| `243` | `gemm152-w8-c` | 8T | perf / COMPLETED 0:0 / 00:02:42 | 22 | 74576 | 2000.0 | 2928.0 | 2490.6 | 49.375 | 7721 | FAIL |

### Frequency floor verdict: **FAIL** (6 of 8 jobs; `238`-`243`)

`236` and `237` (1T) PASS: minimum `2,955,911` / `2,958,320` kHz, no sample below the recorded `min_freq_khz=2,850,000` kHz. `238`-`243` (2T/4T/8T) FAIL the recorded floor: their manifests carry `frequency.ok=false` and `status=below_min_freq` with `451`/`459`/`2232`/`2248`/`7755`/`7721` frequency-CSV ticks below `2,850,000` kHz. **Every** below-floor reading in those six jobs is exactly `2,000,000` kHz (the idle CPU P-state), never any other value; the active-core medians are `2,923.1`-`2,968.2` MHz and max temperature is `49.4` C. It is therefore an idle-thread reading inside the measured width set, not a throttled active core - and it is sustained (hundreds to thousands of 50 ms ticks), not a single isolated 2,000,000 kHz sample. Under the manifest's `min_freq_khz` rule the verdict is FAIL.

## Sampler-floor re-measure check (Job `207`, fixed `campaign_toolkit@a927175`)

A dedicated post-idle-gate sampler check on `evo2` in Slurm Job `207` (`perf`, `EVO-X2`, `COMPLETED 0:0`, 2026-12-16 08:49 JST) ran a 12 s active load on CPU 0 under `pinned.sh` with the fixed `campaign_toolkit@a927175` sampler after the idle gate. All 11 samples were taken in the active window (`sample_count=11`, no pre/post-idle `2,000,000` kHz reading): minimum `2,970,748` kHz (`2970.748` MHz), median `2,973,677` kHz, mean `2,973,694` kHz, `temp_max_c=30.0` C, `below_floor_active=0` against `min_freq_khz=2850000` -> **floor PASS** (evidence: `logs/job207_sampler_remeasure.txt`; raw host path `evo2:~/work/colmat-p27.2/`).

## Historical Job `154`: 11 `w1-f-square-small` cell-widths (harness `00799258`)

These 11 declared cells were recorded on 2026-12-14 in Slurm Job `154` (`gemm152-w1-f-small`, `perf`, `EVO-X2`, `COMPLETED 0:0`, 11,055 samples, 0 drops, guard `ok=True`, row MHz `min=2,964.3` / `mean=2,969.0`, `temp_max=30.0` C) and are carried here unchanged from the PR #262 Job `154` evidence comment; their raw run directory on `evo2` no longer exists. Slurm evidence is in `logs/jobcomp_154.txt`. All 11 are single-candidate `1T` `team-1` `f` `square-small` cells at `2964.3` / `2969.0` MHz min/mean (active, no below-floor sample):

| Job | Cell | Group | Status | Winner | Winner median | Min MHz | Mean MHz | Temp max C | Below-floor samples |
|---:|---|---|---|---|---:|---:|---:|---:|---:|
| `154` | `32x32x32 f @1T` | square-small | single | `team-1` | 0.94 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `48x48x48 f @1T` | square-small | single | `team-1` | 2.67 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `64x64x64 f @1T` | square-small | single | `team-1` | 6.30 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `80x80x80 f @1T` | square-small | single | `team-1` | 11.84 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `96x96x96 f @1T` | square-small | single | `team-1` | 19.97 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `112x112x112 f @1T` | square-small | single | `team-1` | 33.02 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `128x128x128 f @1T` | square-small | single | `team-1` | 47.80 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `144x144x144 f @1T` | square-small | single | `team-1` | 68.79 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `160x160x160 f @1T` | square-small | single | `team-1` | 95.30 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `176x176x176 f @1T` | square-small | single | `team-1` | 124.22 us | 2964.3 | 2969.0 | 30.0 | 0 |
| `154` | `192x192x192 f @1T` | square-small | single | `team-1` | 160.32 us | 2964.3 | 2969.0 | 30.0 | 0 |

## Per-cell results (165 cell-widths re-recorded in jobs `236`-`243`)

Per-cell MHz are the minimum / median / mean of the per-sample `freq_khz_min` / `freq_khz_median` / `freq_khz_mean` over all samples of the cell (all candidates and reps); exact kHz values are in `cells.csv`.

| Job | Cell | Group | Status | Winner | Winner median | Min MHz | Median MHz | Mean MHz | Temp max C | Below-floor samples |
|---:|---|---|---|---|---:|---:|---:|---:|---:|---:|
| `236` | `4x512x512 f @1T` | skinny-m | single | `team-1` | 58.65 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `8x512x512 f @1T` | skinny-m | single | `team-1` | 55.54 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `16x512x512 f @1T` | skinny-m | single | `team-1` | 92.48 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `448x448x448 f @1T` | square-cliff | single | `team-1` | 1995.95 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `480x480x480 f @1T` | square-cliff | single | `team-1` | 2416.59 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `512x4x512 f @1T` | skinny-n | single | `team-1` | 38.41 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `512x8x512 f @1T` | skinny-n | single | `team-1` | 76.43 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `512x16x512 f @1T` | skinny-n | single | `team-1` | 124.70 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `512x512x512 f @1T` | square-cliff | single | `team-1` | 2937.51 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `544x544x544 f @1T` | square-cliff | single | `team-1` | 3557.21 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `236` | `576x576x576 f @1T` | square-cliff | single | `team-1` | 4238.22 us | 2955.9 | 2975.7 | 2975.9 | 32.0 | 0 |
| `237` | `4x512x512 c @1T` | skinny-m | single | `team-1` | 45.10 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `8x512x512 c @1T` | skinny-m | single | `team-1` | 89.85 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `16x512x512 c @1T` | skinny-m | single | `team-1` | 129.25 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `32x32x32 c @1T` | square-small | single | `team-1` | 0.94 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `48x48x48 c @1T` | square-small | single | `team-1` | 2.63 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `64x64x64 c @1T` | square-small | single | `team-1` | 6.23 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `80x80x80 c @1T` | square-small | single | `team-1` | 11.85 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `96x96x96 c @1T` | square-small | single | `team-1` | 19.93 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `112x112x112 c @1T` | square-small | single | `team-1` | 33.03 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `128x128x128 c @1T` | square-small | single | `team-1` | 47.78 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `144x144x144 c @1T` | square-small | single | `team-1` | 68.86 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `160x160x160 c @1T` | square-small | single | `team-1` | 95.57 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `176x176x176 c @1T` | square-small | single | `team-1` | 124.15 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `192x192x192 c @1T` | square-small | single | `team-1` | 159.84 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `448x448x448 c @1T` | square-cliff | single | `team-1` | 1996.06 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `480x480x480 c @1T` | square-cliff | single | `team-1` | 2416.38 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `512x4x512 c @1T` | skinny-n | single | `team-1` | 59.21 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `512x8x512 c @1T` | skinny-n | single | `team-1` | 59.52 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `512x16x512 c @1T` | skinny-n | single | `team-1` | 95.43 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `512x512x512 c @1T` | square-cliff | single | `team-1` | 2933.39 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `544x544x544 c @1T` | square-cliff | single | `team-1` | 3557.07 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `237` | `576x576x576 c @1T` | square-cliff | single | `team-1` | 4234.05 us | 2958.3 | 2975.7 | 2976.0 | 32.5 | 0 |
| `238` | `4x512x512 f @2T` | skinny-m | win | `team-2` | 30.13 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `8x512x512 f @2T` | skinny-m | win | `team-2` | 30.15 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `16x512x512 f @2T` | skinny-m | win | `team-2` | 47.70 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `32x32x32 f @2T` | square-small | win | `team-1` | 0.94 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `48x48x48 f @2T` | square-small | win | `team-2` | 1.82 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `64x64x64 f @2T` | square-small | win | `team-2` | 3.81 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `80x80x80 f @2T` | square-small | win | `team-2` | 6.66 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `96x96x96 f @2T` | square-small | win | `team-2` | 10.83 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `112x112x112 f @2T` | square-small | win | `team-2` | 17.78 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `128x128x128 f @2T` | square-small | win | `team-2` | 25.49 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `144x144x144 f @2T` | square-small | win | `team-2` | 36.11 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `160x160x160 f @2T` | square-small | win | `team-2` | 49.85 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `176x176x176 f @2T` | square-small | win | `team-2` | 64.54 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `192x192x192 f @2T` | square-small | win | `team-2` | 82.57 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `448x448x448 f @2T` | square-cliff | win | `team-2` | 1018.23 us | 2000.0 | 2968.7 | 2751.5 | 35.125 | 372 |
| `238` | `480x480x480 f @2T` | square-cliff | win | `team-2` | 1229.33 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 310 |
| `238` | `512x4x512 f @2T` | skinny-n | win | `team-2` | 23.33 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `512x8x512 f @2T` | skinny-n | win | `team-2` | 45.86 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `512x16x512 f @2T` | skinny-n | win | `team-2` | 66.04 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 2010 |
| `238` | `512x512x512 f @2T` | square-cliff | win | `team-2` | 1512.53 us | 2000.0 | 2968.7 | 2751.5 | 35.125 | 254 |
| `238` | `544x544x544 f @2T` | square-cliff | win | `team-2` | 1866.80 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 207 |
| `238` | `576x576x576 f @2T` | square-cliff | win | `team-2` | 2191.04 us | 2000.0 | 2968.7 | 2751.6 | 35.125 | 175 |
| `239` | `4x512x512 c @2T` | skinny-m | win | `team-2` | 23.29 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `8x512x512 c @2T` | skinny-m | win | `team-2` | 46.09 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `16x512x512 c @2T` | skinny-m | win | `team-2` | 66.04 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `32x32x32 c @2T` | square-small | flat | `` | - | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `48x48x48 c @2T` | square-small | win | `team-2` | 1.90 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `64x64x64 c @2T` | square-small | win | `team-2` | 3.68 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `80x80x80 c @2T` | square-small | win | `team-2` | 6.31 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `96x96x96 c @2T` | square-small | win | `team-2` | 10.45 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `112x112x112 c @2T` | square-small | win | `team-2` | 18.41 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `128x128x128 c @2T` | square-small | win | `team-2` | 25.80 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `144x144x144 c @2T` | square-small | win | `team-2` | 35.46 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `160x160x160 c @2T` | square-small | win | `team-2` | 48.19 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `176x176x176 c @2T` | square-small | win | `team-2` | 62.83 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `192x192x192 c @2T` | square-small | win | `team-2` | 81.22 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `448x448x448 c @2T` | square-cliff | win | `team-2` | 1026.66 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 368 |
| `239` | `480x480x480 c @2T` | square-cliff | win | `team-2` | 1236.06 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 310 |
| `239` | `512x4x512 c @2T` | skinny-n | win | `team-2` | 30.06 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `512x8x512 c @2T` | skinny-n | win | `team-2` | 30.04 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `512x16x512 c @2T` | skinny-n | win | `team-2` | 47.94 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 2010 |
| `239` | `512x512x512 c @2T` | square-cliff | win | `team-2` | 1514.72 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 252 |
| `239` | `544x544x544 c @2T` | square-cliff | win | `team-2` | 1865.11 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 206 |
| `239` | `576x576x576 c @2T` | square-cliff | win | `team-2` | 2194.36 us | 2000.0 | 2963.4 | 2745.8 | 35.875 | 175 |
| `240` | `4x512x512 f @4T` | skinny-m | win | `team-4` | 14.77 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `8x512x512 f @4T` | skinny-m | win | `team-4` | 14.83 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `16x512x512 f @4T` | skinny-m | win | `team-4` | 23.55 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `32x32x32 f @4T` | square-small | win | `team-4` | 0.86 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `48x48x48 f @4T` | square-small | win | `team-4` | 1.37 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `64x64x64 f @4T` | square-small | win | `team-4` | 2.39 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `80x80x80 f @4T` | square-small | win | `team-4` | 3.59 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `96x96x96 f @4T` | square-small | win | `team-4` | 5.78 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `112x112x112 f @4T` | square-small | win | `team-4` | 9.98 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `128x128x128 f @4T` | square-small | win | `team-4` | 13.86 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `144x144x144 f @4T` | square-small | win | `team-4` | 18.97 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `160x160x160 f @4T` | square-small | win | `team-4` | 25.28 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `176x176x176 f @4T` | square-small | win | `team-4` | 32.82 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `192x192x192 f @4T` | square-small | win | `team-4` | 41.95 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `448x448x448 f @4T` | square-cliff | win | `team-4` | 531.99 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 843 |
| `240` | `480x480x480 f @4T` | square-cliff | win | `team-4` | 667.79 us | 2000.0 | 2960.5 | 2601.6 | 40.5 | 686 |
| `240` | `512x4x512 f @4T` | skinny-n | win | `team-4` | 15.65 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `512x8x512 f @4T` | skinny-n | win | `team-4` | 28.92 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `512x16x512 f @4T` | skinny-n | win | `team-4` | 39.01 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 3015 |
| `240` | `512x512x512 f @4T` | square-cliff | win | `team-4` | 783.21 us | 2000.0 | 2960.5 | 2601.6 | 40.5 | 572 |
| `240` | `544x544x544 f @4T` | square-cliff | win | `team-4` | 969.17 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 467 |
| `240` | `576x576x576 f @4T` | square-cliff | win | `team-4` | 1129.81 us | 2000.0 | 2960.5 | 2601.5 | 40.5 | 400 |
| `241` | `4x512x512 c @4T` | skinny-m | win | `team-4` | 12.11 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `8x512x512 c @4T` | skinny-m | win | `team-4` | 23.55 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `16x512x512 c @4T` | skinny-m | win | `team-4` | 38.08 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `32x32x32 c @4T` | square-small | win | `team-4` | 0.87 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `48x48x48 c @4T` | square-small | win | `team-4` | 1.35 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `64x64x64 c @4T` | square-small | win | `team-4` | 2.37 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `80x80x80 c @4T` | square-small | win | `team-4` | 3.65 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `96x96x96 c @4T` | square-small | win | `team-4` | 5.78 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `112x112x112 c @4T` | square-small | win | `team-4` | 10.02 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `128x128x128 c @4T` | square-small | win | `team-4` | 13.85 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `144x144x144 c @4T` | square-small | win | `team-4` | 18.93 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `160x160x160 c @4T` | square-small | win | `team-4` | 25.32 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `176x176x176 c @4T` | square-small | win | `team-4` | 32.67 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `192x192x192 c @4T` | square-small | win | `team-4` | 41.99 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `448x448x448 c @4T` | square-cliff | win | `team-4` | 539.92 us | 2000.0 | 2961.1 | 2599.1 | 42.0 | 841 |
| `241` | `480x480x480 c @4T` | square-cliff | win | `team-4` | 674.88 us | 2000.0 | 2961.1 | 2599.1 | 42.0 | 685 |
| `241` | `512x4x512 c @4T` | skinny-n | win | `team-4` | 14.79 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `512x8x512 c @4T` | skinny-n | win | `team-4` | 14.83 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `512x16x512 c @4T` | skinny-n | win | `team-4` | 23.60 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 3015 |
| `241` | `512x512x512 c @4T` | square-cliff | win | `team-4` | 782.98 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 576 |
| `241` | `544x544x544 c @4T` | square-cliff | win | `team-4` | 968.93 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 467 |
| `241` | `576x576x576 c @4T` | square-cliff | win | `team-4` | 1128.75 us | 2000.0 | 2961.1 | 2599.0 | 42.0 | 400 |
| `242` | `4x512x512 f @8T` | skinny-m | win | `team-8` | 8.10 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `8x512x512 f @8T` | skinny-m | win | `team-8` | 7.98 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `16x512x512 f @8T` | skinny-m | win | `team-8` | 12.39 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `32x32x32 f @8T` | square-small | win | `team-4` | 0.85 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `48x48x48 f @8T` | square-small | flat | `` | - | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `64x64x64 f @8T` | square-small | win | `team-8` | 1.78 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `80x80x80 f @8T` | square-small | win | `team-8` | 2.39 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `96x96x96 f @8T` | square-small | win | `team-8` | 3.46 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `112x112x112 f @8T` | square-small | win | `team-8` | 5.96 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `128x128x128 f @8T` | square-small | win | `team-8` | 7.97 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `144x144x144 f @8T` | square-small | win | `team-8` | 10.63 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `160x160x160 f @8T` | square-small | win | `team-8` | 13.94 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `176x176x176 f @8T` | square-small | win | `team-8` | 17.79 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `192x192x192 f @8T` | square-small | win | `team-8` | 22.60 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `448x448x448 f @8T` | square-cliff | win | `team-8` | 281.56 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 1732 |
| `242` | `480x480x480 f @8T` | square-cliff | win | `team-8` | 349.50 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 1401 |
| `242` | `512x4x512 f @8T` | skinny-n | flat | `` | - | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `512x8x512 f @8T` | skinny-n | flat | `` | - | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `512x16x512 f @8T` | skinny-n | win | `team-8` | 21.89 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 4020 |
| `242` | `512x512x512 f @8T` | square-cliff | win | `team-8` | 416.11 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 1177 |
| `242` | `544x544x544 f @8T` | square-cliff | win | `team-8` | 514.31 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 957 |
| `242` | `576x576x576 f @8T` | square-cliff | win | `team-8` | 618.04 us | 2000.0 | 2925.8 | 2488.8 | 47.5 | 805 |
| `243` | `4x512x512 c @8T` | skinny-m | flat | `` | - | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `8x512x512 c @8T` | skinny-m | flat | `` | - | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `16x512x512 c @8T` | skinny-m | win | `team-8` | 22.77 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `32x32x32 c @8T` | square-small | win | `team-4` | 0.88 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `48x48x48 c @8T` | square-small | flat | `` | - | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `64x64x64 c @8T` | square-small | win | `team-8` | 1.70 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `80x80x80 c @8T` | square-small | win | `team-8` | 2.88 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `96x96x96 c @8T` | square-small | win | `team-8` | 3.56 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `112x112x112 c @8T` | square-small | win | `team-8` | 5.82 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `128x128x128 c @8T` | square-small | win | `team-8` | 7.34 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `144x144x144 c @8T` | square-small | win | `team-8` | 10.64 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `160x160x160 c @8T` | square-small | win | `team-8` | 12.85 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `176x176x176 c @8T` | square-small | win | `team-8` | 17.99 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `192x192x192 c @8T` | square-small | win | `team-8` | 20.97 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `448x448x448 c @8T` | square-cliff | win | `team-8` | 260.28 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 1803 |
| `243` | `480x480x480 c @8T` | square-cliff | win | `team-8` | 310.81 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 1487 |
| `243` | `512x4x512 c @8T` | skinny-n | win | `team-8` | 8.11 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `512x8x512 c @8T` | skinny-n | win | `team-8` | 8.15 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `512x16x512 c @8T` | skinny-n | win | `team-8` | 12.39 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 4020 |
| `243` | `512x512x512 c @8T` | square-cliff | win | `team-8` | 415.41 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 1180 |
| `243` | `544x544x544 c @8T` | square-cliff | win | `team-8` | 514.33 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 959 |
| `243` | `576x576x576 c @8T` | square-cliff | win | `team-8` | 617.63 us | 2000.0 | 2932.7 | 2490.6 | 49.375 | 807 |


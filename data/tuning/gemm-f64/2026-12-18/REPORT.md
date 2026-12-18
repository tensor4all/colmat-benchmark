# Stage 1 `gemm-f64` tuning sweep on evo2 (2026-12-18)

Measured numbers for tensor4all/colmat-benchmark#152 (stage-1 sweep for tensor4all/colmat-rs#262), tracked by PR #306.

- Host / profile / placement: `evo2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 cores, SMT off), `evo2-zen5-16c-smt-off`, `allocated`.
- Harness: `69fb4c754e4b8a9ac35416a6dfd3f3b45b2835eb`; `colmat`: `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0), matches pin, `dirty=false`.
- Declared grid: `benchmarks/tuning/gemm-f64.yaml` (sha256 `42e8e67faddd10e145090cbcdca78d8492f0c4537a01a90039c72bee1c45e92e`), 22 shapes x 2 orders x 4 widths = 176 cell-widths.
- This page records the **165 cell-widths** measured in jobs `286`-`293`: 154 cells in jobs `286`-`292` (22 each for 1T/c, 2T/f, 2T/c, 4T/f, 4T/c, 8T/f, 8T/c) plus 11 `w1-f-rest` cells in job `293`. The remaining 11 `w1-f-square-small` cell-widths are the reused Job `154` set in `../2026-12-16/`.
- Raw `samples.jsonl` remain on `evo2` at `/home/shinaoka/work/colmat-p38-2-2026-12-18/out/<job>/tuning/gemm-f64/`; this page commits the per-job `manifest.json`, `analysis.json`, `analysis.txt`, `dropped.jsonl`, `freq-*.csv`, `guard-*.log`, `affinity-*.txt`, Slurm logs and `scontrol` records, plus `cells.csv`, `passes.csv` and this report.

## Slurm job states (from `logs/scontrol_tuning.txt`)

| Job | Name | Width | State | ExitCode | RunTime | Cells | Samples | Active rows | Idle 2,000,000 kHz rows | Active min MHz | Active mean MHz | Temp max C | PASS |
|---:|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `286` | `gemm152-w1-c` | 1T | COMPLETED | 0:0 | 00:02:31 | 22 | 17532 | 518 | 0 | 2949.9 | 2968.2 | 46.75 | PASS |
| `287` | `gemm152-w2-f` | 2T | COMPLETED | 0:0 | 00:01:39 | 22 | 35492 | 1551 | 417 | 2947.6 | 2970.2 | 45.625 | PASS |
| `288` | `gemm152-w2-c` | 2T | COMPLETED | 0:0 | 00:01:38 | 22 | 35487 | 1534 | 438 | 2947.0 | 2970.4 | 45.0 | PASS |
| `289` | `gemm152-w4-f` | 4T | COMPLETED | 0:0 | 00:02:10 | 22 | 54230 | 3658 | 2178 | 2924.9 | 2969.0 | 47.625 | PASS |
| `290` | `gemm152-w4-c` | 4T | COMPLETED | 0:0 | 00:02:11 | 22 | 54221 | 3677 | 2175 | 2907.5 | 2968.6 | 47.625 | PASS |
| `291` | `gemm152-w8-f` | 8T | COMPLETED | 0:0 | 00:02:41 | 22 | 74441 | 8002 | 7582 | 2867.2 | 2967.7 | 51.5 | PASS |
| `292` | `gemm152-w8-c` | 8T | COMPLETED | 0:0 | 00:02:41 | 22 | 74589 | 7946 | 7678 | 2884.8 | 2967.2 | 51.75 | PASS |
| `293` | `gemm152-w1-f-rest` | 1T | COMPLETED | 0:0 | 00:00:54 | 11 | 6483 | 275 | 0 | 2967.1 | 2974.4 | 43.5 | PASS |

## Frequency floor and the 2,000,000 kHz idle reading

PASS rule: job must be `COMPLETED` with exit `0:0`, and active-sample CPU frequency must be >= `2,850,000` kHz (`min_freq_khz`). All eight jobs are `COMPLETED` `0:0` and all active samples are >= `2,850,000` kHz; **165 / 165 cells PASS** (0 FAIL, 0 `no_mhz`).

The multi-thread jobs (`287`-`292`) contain rows at exactly `2,000,000` kHz in their `freq-<W>T-rep<R>.csv` sidecars (the idle-thread artefact also seen in the 2026-12-16 report). An idle thread reports the lowest cpufreq state; this is not a throttle reading. The manifest `frequency.ok` flag aggregates every sidecar row including idle rows and is therefore `false` for those jobs. Re-judging on **active samples** (all rows except the exact 2,000,000 kHz readings in multi-thread jobs) gives an active minimum of `2,867,165` kHz (job `291`), above the `2,850,000` kHz floor for every job. The 2,000,000 kHz rows are counted in `passes.csv` (`idle_2000000_rows`, `below_floor_readings`) and excluded from the active columns (`active_*`, `below_floor_active_readings`). Single-thread jobs `286` and `293` have zero such rows.

No per-cell frequency sidecar exists: the sampler writes one `freq-<W>T-rep<R>.csv` per `(width, rep)` pass, shared by every cell timed in that job. Per-cell MHz and temp columns are therefore the job active-sample aggregate, not an independent per-cell reading, and `cells.csv` names the source files in `frequency_source`. All 165 cells have their per-rep frequency CSVs; none is `no_mhz`.

## Per-job pass evidence

See `passes.csv` for all 40 `(job, width, rep)` sidecar rows with raw and active min/median/mean, idle-row counts and below-floor counts.

## Per-cell timing and frequency (165 cells)

`seconds` is the selected-candidate median (`median_ns / 1e9`) and `gflops` is `2*m*n*k / median_ns`. For `win`/`single` cells the selected candidate is the reported winner/sole candidate; for the 10 `flat` cells it is the candidate with the lowest retained-set median (`selection=fastest_of_flat`, policy in #308). The inline evidence gives all retained per-pass timing statistics and the shared pass-sidecar active minimum kHz, not cell-local readings. Raw sample counts are in `samples`; inner sample values were not preserved in this checkout.

| Job | Cell | Group | Threads | Status | Candidate | Seconds | GFlops | Samples | Active min MHz | Active mean MHz | Temp max C | PASS | Retained flat samples (candidate / repetition) |
|---:|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|---|
| `286` | `4x512x512 c @1T` | skinny-m | 1 | single | `team-1` | 0.000044949 | 46.656 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `8x512x512 c @1T` | skinny-m | 1 | single | `team-1` | 0.000089637 | 46.792 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `16x512x512 c @1T` | skinny-m | 1 | single | `team-1` | 0.000130017 | 64.519 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `32x32x32 c @1T` | square-small | 1 | single | `team-1` | 0.000000940 | 69.719 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `48x48x48 c @1T` | square-small | 1 | single | `team-1` | 0.000002680 | 82.531 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `64x64x64 c @1T` | square-small | 1 | single | `team-1` | 0.000006300 | 83.220 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `80x80x80 c @1T` | square-small | 1 | single | `team-1` | 0.000011830 | 86.560 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `96x96x96 c @1T` | square-small | 1 | single | `team-1` | 0.000019779 | 89.462 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `112x112x112 c @1T` | square-small | 1 | single | `team-1` | 0.000032639 | 86.089 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `128x128x128 c @1T` | square-small | 1 | single | `team-1` | 0.000047319 | 88.639 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `144x144x144 c @1T` | square-small | 1 | single | `team-1` | 0.000068588 | 87.070 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `160x160x160 c @1T` | square-small | 1 | single | `team-1` | 0.000095247 | 86.008 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `176x176x176 c @1T` | square-small | 1 | single | `team-1` | 0.000123997 | 87.934 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `192x192x192 c @1T` | square-small | 1 | single | `team-1` | 0.000160746 | 88.063 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `448x448x448 c @1T` | square-cliff | 1 | single | `team-1` | 0.002011072 | 89.420 | 125 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `480x480x480 c @1T` | square-cliff | 1 | single | `team-1` | 0.002424666 | 91.222 | 105 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `512x4x512 c @1T` | skinny-n | 1 | single | `team-1` | 0.000059759 | 35.093 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `512x8x512 c @1T` | skinny-n | 1 | single | `team-1` | 0.000060269 | 69.593 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `512x16x512 c @1T` | skinny-n | 1 | single | `team-1` | 0.000095628 | 87.721 | 1005 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `512x512x512 c @1T` | square-cliff | 1 | single | `team-1` | 0.002950885 | 90.968 | 86 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `544x544x544 c @1T` | square-cliff | 1 | single | `team-1` | 0.003573772 | 90.095 | 71 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `286` | `576x576x576 c @1T` | square-cliff | 1 | single | `team-1` | 0.004258082 | 89.760 | 60 | 2949.9 | 2968.2 | 46.75 | PASS | — |
| `287` | `4x512x512 f @2T` | skinny-m | 2 | win | `team-2` | 0.000029219 | 71.774 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `8x512x512 f @2T` | skinny-m | 2 | win | `team-2` | 0.000029409 | 142.620 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `16x512x512 f @2T` | skinny-m | 2 | win | `team-2` | 0.000047379 | 177.053 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `32x32x32 f @2T` | square-small | 2 | flat | `team-1` | 0.000000950 | 68.985 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | team-1/r0: 950.0 ns @ 2950675 kHz; team-1/r1: 940.0 ns @ 2951518 kHz; team-1/r2: 1000.0 ns @ 2947609 kHz; team-1/r3: 940.0 ns @ 2948611 kHz; team-1/r4: 950.0 ns @ 2951673 kHz; team-2/r0: 980.0 ns @ 2950675 kHz; team-2/r1: 970.0 ns @ 2951518 kHz; team-2/r2: 980.0 ns @ 2947609 kHz; team-2/r3: 970.0 ns @ 2948611 kHz; team-2/r4: 980.0 ns @ 2951673 kHz |
| `287` | `48x48x48 f @2T` | square-small | 2 | win | `team-2` | 0.000001819 | 121.596 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `64x64x64 f @2T` | square-small | 2 | win | `team-2` | 0.000003930 | 133.407 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `80x80x80 f @2T` | square-small | 2 | win | `team-2` | 0.000006880 | 148.837 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `96x96x96 f @2T` | square-small | 2 | win | `team-2` | 0.000010720 | 165.063 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `112x112x112 f @2T` | square-small | 2 | win | `team-2` | 0.000017819 | 157.689 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `128x128x128 f @2T` | square-small | 2 | win | `team-2` | 0.000025080 | 167.237 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `144x144x144 f @2T` | square-small | 2 | win | `team-2` | 0.000035649 | 167.521 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `160x160x160 f @2T` | square-small | 2 | win | `team-2` | 0.000049568 | 165.268 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `176x176x176 f @2T` | square-small | 2 | win | `team-2` | 0.000064168 | 169.922 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `192x192x192 f @2T` | square-small | 2 | win | `team-2` | 0.000082347 | 171.904 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `448x448x448 f @2T` | square-cliff | 2 | win | `team-2` | 0.001016615 | 176.892 | 375 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `480x480x480 f @2T` | square-cliff | 2 | win | `team-2` | 0.001229604 | 179.882 | 310 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `512x4x512 f @2T` | skinny-n | 2 | win | `team-2` | 0.000023199 | 90.398 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `512x8x512 f @2T` | skinny-n | 2 | win | `team-2` | 0.000045806 | 91.567 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `512x16x512 f @2T` | skinny-n | 2 | win | `team-2` | 0.000065645 | 127.787 | 2010 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `512x512x512 f @2T` | square-cliff | 2 | win | `team-2` | 0.001513875 | 177.317 | 255 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `544x544x544 f @2T` | square-cliff | 2 | win | `team-2` | 0.001865126 | 172.631 | 207 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `287` | `576x576x576 f @2T` | square-cliff | 2 | win | `team-2` | 0.002201945 | 173.577 | 175 | 2947.6 | 2970.2 | 45.625 | PASS | — |
| `288` | `4x512x512 c @2T` | skinny-m | 2 | win | `team-2` | 0.000023229 | 90.282 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `8x512x512 c @2T` | skinny-m | 2 | win | `team-2` | 0.000045768 | 91.643 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `16x512x512 c @2T` | skinny-m | 2 | win | `team-2` | 0.000065608 | 127.860 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `32x32x32 c @2T` | square-small | 2 | flat | `team-2` | 0.000000930 | 70.469 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | team-1/r0: 930.0 ns @ 2946978 kHz; team-1/r1: 940.0 ns @ 2949147 kHz; team-1/r2: 940.0 ns @ 2951959 kHz; team-1/r3: 940.0 ns @ 2950227 kHz; team-1/r4: 940.0 ns @ 2952581 kHz; team-2/r0: 920.0 ns @ 2946978 kHz; team-2/r1: 930.0 ns @ 2949147 kHz; team-2/r2: 930.0 ns @ 2951959 kHz; team-2/r3: 950.0 ns @ 2950227 kHz; team-2/r4: 990.0 ns @ 2952581 kHz |
| `288` | `48x48x48 c @2T` | square-small | 2 | win | `team-2` | 0.000002000 | 110.592 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `64x64x64 c @2T` | square-small | 2 | win | `team-2` | 0.000003849 | 136.214 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `80x80x80 c @2T` | square-small | 2 | win | `team-2` | 0.000006490 | 157.781 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `96x96x96 c @2T` | square-small | 2 | win | `team-2` | 0.000010809 | 163.704 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `112x112x112 c @2T` | square-small | 2 | win | `team-2` | 0.000018519 | 151.728 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `128x128x128 c @2T` | square-small | 2 | win | `team-2` | 0.000025690 | 163.266 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `144x144x144 c @2T` | square-small | 2 | win | `team-2` | 0.000035549 | 167.993 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `160x160x160 c @2T` | square-small | 2 | win | `team-2` | 0.000047888 | 171.066 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `176x176x176 c @2T` | square-small | 2 | win | `team-2` | 0.000062638 | 174.072 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `192x192x192 c @2T` | square-small | 2 | win | `team-2` | 0.000081077 | 174.597 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `448x448x448 c @2T` | square-cliff | 2 | win | `team-2` | 0.001025618 | 175.339 | 370 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `480x480x480 c @2T` | square-cliff | 2 | win | `team-2` | 0.001231895 | 179.548 | 310 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `512x4x512 c @2T` | skinny-n | 2 | win | `team-2` | 0.000029119 | 72.020 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `512x8x512 c @2T` | skinny-n | 2 | win | `team-2` | 0.000029279 | 143.253 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `512x16x512 c @2T` | skinny-n | 2 | win | `team-2` | 0.000047448 | 176.796 | 2010 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `512x512x512 c @2T` | square-cliff | 2 | win | `team-2` | 0.001513673 | 177.340 | 253 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `544x544x544 c @2T` | square-cliff | 2 | win | `team-2` | 0.001865111 | 172.632 | 209 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `288` | `576x576x576 c @2T` | square-cliff | 2 | win | `team-2` | 0.002185858 | 174.854 | 175 | 2947.0 | 2970.4 | 45.0 | PASS | — |
| `289` | `4x512x512 f @4T` | skinny-m | 4 | win | `team-4` | 0.000014510 | 144.531 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `8x512x512 f @4T` | skinny-m | 4 | win | `team-4` | 0.000014460 | 290.063 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `16x512x512 f @4T` | skinny-m | 4 | win | `team-4` | 0.000023549 | 356.219 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `32x32x32 f @4T` | square-small | 4 | flat | `team-4` | 0.000000870 | 75.329 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | team-1/r0: 950.0 ns @ 2924862 kHz; team-1/r1: 960.0 ns @ 2925418 kHz; team-1/r2: 950.0 ns @ 2940770 kHz; team-1/r3: 990.0 ns @ 2928690 kHz; team-1/r4: 940.0 ns @ 2932686 kHz; team-2/r0: 970.0 ns @ 2924862 kHz; team-2/r1: 980.0 ns @ 2925418 kHz; team-2/r2: 1000.0 ns @ 2940770 kHz; team-2/r3: 990.0 ns @ 2928690 kHz; team-2/r4: 980.0 ns @ 2932686 kHz; team-4/r0: 830.0 ns @ 2924862 kHz; team-4/r1: 960.0 ns @ 2925418 kHz; team-4/r2: 860.0 ns @ 2940770 kHz; team-4/r3: 870.0 ns @ 2928690 kHz; team-4/r4: 910.0 ns @ 2932686 kHz |
| `289` | `48x48x48 f @4T` | square-small | 4 | win | `team-4` | 0.000001380 | 160.278 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `64x64x64 f @4T` | square-small | 4 | win | `team-4` | 0.000002400 | 218.453 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `80x80x80 f @4T` | square-small | 4 | win | `team-4` | 0.000003850 | 265.974 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `96x96x96 f @4T` | square-small | 4 | win | `team-4` | 0.000006360 | 278.219 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `112x112x112 f @4T` | square-small | 4 | win | `team-4` | 0.000010300 | 272.802 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `128x128x128 f @4T` | square-small | 4 | win | `team-4` | 0.000013560 | 309.314 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `144x144x144 f @4T` | square-small | 4 | win | `team-4` | 0.000018620 | 320.729 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `160x160x160 f @4T` | square-small | 4 | win | `team-4` | 0.000025079 | 326.648 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `176x176x176 f @4T` | square-small | 4 | win | `team-4` | 0.000032409 | 336.436 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `192x192x192 f @4T` | square-small | 4 | win | `team-4` | 0.000041829 | 338.420 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `448x448x448 f @4T` | square-cliff | 4 | win | `team-4` | 0.000531784 | 338.165 | 843 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `480x480x480 f @4T` | square-cliff | 4 | win | `team-4` | 0.000662740 | 333.742 | 688 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `512x4x512 f @4T` | skinny-n | 4 | win | `team-4` | 0.000012280 | 170.778 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `512x8x512 f @4T` | skinny-n | 4 | win | `team-4` | 0.000023819 | 176.091 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `512x16x512 f @4T` | skinny-n | 4 | win | `team-4` | 0.000033109 | 253.363 | 3015 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `512x512x512 f @4T` | square-cliff | 4 | win | `team-4` | 0.000783400 | 342.654 | 576 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `544x544x544 f @4T` | square-cliff | 4 | win | `team-4` | 0.000965570 | 333.459 | 468 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `289` | `576x576x576 f @4T` | square-cliff | 4 | win | `team-4` | 0.001130095 | 338.207 | 400 | 2924.9 | 2969.0 | 47.625 | PASS | — |
| `290` | `4x512x512 c @4T` | skinny-m | 4 | win | `team-4` | 0.000012220 | 171.616 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `8x512x512 c @4T` | skinny-m | 4 | win | `team-4` | 0.000023829 | 176.017 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `16x512x512 c @4T` | skinny-m | 4 | win | `team-4` | 0.000033169 | 252.905 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `32x32x32 c @4T` | square-small | 4 | flat | `team-4` | 0.000000870 | 75.329 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | team-1/r0: 970.0 ns @ 2929704 kHz; team-1/r1: 950.0 ns @ 2907462 kHz; team-1/r2: 940.0 ns @ 2910147 kHz; team-1/r3: 940.0 ns @ 2929027 kHz; team-1/r4: 940.0 ns @ 2926502 kHz; team-2/r0: 930.0 ns @ 2929704 kHz; team-2/r1: 920.0 ns @ 2907462 kHz; team-2/r2: 960.0 ns @ 2910147 kHz; team-2/r3: 950.0 ns @ 2929027 kHz; team-2/r4: 940.0 ns @ 2926502 kHz; team-4/r0: 860.0 ns @ 2929704 kHz; team-4/r1: 870.0 ns @ 2907462 kHz; team-4/r2: 850.0 ns @ 2910147 kHz; team-4/r3: 880.0 ns @ 2929027 kHz; team-4/r4: 940.0 ns @ 2926502 kHz |
| `290` | `48x48x48 c @4T` | square-small | 4 | win | `team-4` | 0.000001360 | 162.635 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `64x64x64 c @4T` | square-small | 4 | win | `team-4` | 0.000002380 | 220.289 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `80x80x80 c @4T` | square-small | 4 | win | `team-4` | 0.000003710 | 276.011 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `96x96x96 c @4T` | square-small | 4 | win | `team-4` | 0.000005890 | 300.420 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `112x112x112 c @4T` | square-small | 4 | win | `team-4` | 0.000010050 | 279.588 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `128x128x128 c @4T` | square-small | 4 | win | `team-4` | 0.000013719 | 305.730 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `144x144x144 c @4T` | square-small | 4 | win | `team-4` | 0.000018920 | 315.643 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `160x160x160 c @4T` | square-small | 4 | win | `team-4` | 0.000025210 | 324.950 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `176x176x176 c @4T` | square-small | 4 | win | `team-4` | 0.000032679 | 333.656 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `192x192x192 c @4T` | square-small | 4 | win | `team-4` | 0.000041878 | 338.024 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `448x448x448 c @4T` | square-cliff | 4 | win | `team-4` | 0.000533818 | 336.877 | 840 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `480x480x480 c @4T` | square-cliff | 4 | win | `team-4` | 0.000673009 | 328.649 | 685 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `512x4x512 c @4T` | skinny-n | 4 | win | `team-4` | 0.000014390 | 145.737 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `512x8x512 c @4T` | skinny-n | 4 | win | `team-4` | 0.000014420 | 290.867 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `512x16x512 c @4T` | skinny-n | 4 | win | `team-4` | 0.000023579 | 355.766 | 3015 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `512x512x512 c @4T` | square-cliff | 4 | win | `team-4` | 0.000783990 | 342.397 | 574 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `544x544x544 c @4T` | square-cliff | 4 | win | `team-4` | 0.000968330 | 332.509 | 467 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `290` | `576x576x576 c @4T` | square-cliff | 4 | win | `team-4` | 0.001129834 | 338.285 | 400 | 2907.5 | 2968.6 | 47.625 | PASS | — |
| `291` | `4x512x512 f @8T` | skinny-m | 8 | win | `team-8` | 0.000007869 | 266.508 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `8x512x512 f @8T` | skinny-m | 8 | win | `team-8` | 0.000007890 | 531.597 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `16x512x512 f @8T` | skinny-m | 8 | win | `team-8` | 0.000012410 | 675.956 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `32x32x32 f @8T` | square-small | 8 | win | `team-4` | 0.000000840 | 78.019 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `48x48x48 f @8T` | square-small | 8 | flat | `team-8` | 0.000001220 | 181.298 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | team-1/r0: 2630.0 ns @ 2900938 kHz; team-1/r1: 2650.0 ns @ 2894994 kHz; team-1/r2: 2710.0 ns @ 2867165 kHz; team-1/r3: 2660.0 ns @ 2871654 kHz; team-1/r4: 2620.0 ns @ 2900055 kHz; team-2/r0: 1790.0 ns @ 2900938 kHz; team-2/r1: 1800.0 ns @ 2894994 kHz; team-2/r2: 1820.0 ns @ 2867165 kHz; team-2/r3: 1820.0 ns @ 2871654 kHz; team-2/r4: 1810.0 ns @ 2900055 kHz; team-4/r0: 1260.0 ns @ 2900938 kHz; team-4/r1: 1240.0 ns @ 2894994 kHz; team-4/r2: 1340.0 ns @ 2867165 kHz; team-4/r3: 1300.0 ns @ 2871654 kHz; team-4/r4: 1280.0 ns @ 2900055 kHz; team-8/r0: 1200.0 ns @ 2900938 kHz; team-8/r1: 1220.0 ns @ 2894994 kHz; team-8/r2: 1260.0 ns @ 2867165 kHz; team-8/r3: 1280.0 ns @ 2871654 kHz; team-8/r4: 1220.0 ns @ 2900055 kHz |
| `291` | `64x64x64 f @8T` | square-small | 8 | win | `team-8` | 0.000001760 | 297.891 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `80x80x80 f @8T` | square-small | 8 | win | `team-8` | 0.000002430 | 421.399 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `96x96x96 f @8T` | square-small | 8 | win | `team-8` | 0.000003489 | 507.157 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `112x112x112 f @8T` | square-small | 8 | win | `team-8` | 0.000006010 | 467.530 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `128x128x128 f @8T` | square-small | 8 | win | `team-8` | 0.000007820 | 536.356 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `144x144x144 f @8T` | square-small | 8 | win | `team-8` | 0.000010460 | 570.934 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `160x160x160 f @8T` | square-small | 8 | win | `team-8` | 0.000013820 | 592.764 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `176x176x176 f @8T` | square-small | 8 | win | `team-8` | 0.000017670 | 617.066 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `192x192x192 f @8T` | square-small | 8 | win | `team-8` | 0.000022549 | 627.778 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `448x448x448 f @8T` | square-cliff | 8 | win | `team-8` | 0.000275496 | 652.753 | 1754 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `480x480x480 f @8T` | square-cliff | 8 | win | `team-8` | 0.000348484 | 634.704 | 1406 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `512x4x512 f @8T` | skinny-n | 8 | flat | `team-8` | 0.000009020 | 232.500 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | team-1/r0: 44719.0 ns @ 2900938 kHz; team-1/r1: 44859.0 ns @ 2894994 kHz; team-1/r2: 44819.0 ns @ 2867165 kHz; team-1/r3: 44858.0 ns @ 2871654 kHz; team-1/r4: 44578.0 ns @ 2900055 kHz; team-2/r0: 33009.0 ns @ 2900938 kHz; team-2/r1: 23169.0 ns @ 2894994 kHz; team-2/r2: 23180.0 ns @ 2867165 kHz; team-2/r3: 23029.0 ns @ 2871654 kHz; team-2/r4: 23269.0 ns @ 2900055 kHz; team-4/r0: 18170.0 ns @ 2900938 kHz; team-4/r1: 12099.0 ns @ 2894994 kHz; team-4/r2: 12299.0 ns @ 2867165 kHz; team-4/r3: 12130.0 ns @ 2871654 kHz; team-4/r4: 12180.0 ns @ 2900055 kHz; team-8/r0: 12580.0 ns @ 2900938 kHz; team-8/r1: 12040.0 ns @ 2894994 kHz; team-8/r2: 9020.0 ns @ 2867165 kHz; team-8/r3: 8959.0 ns @ 2871654 kHz; team-8/r4: 8959.0 ns @ 2900055 kHz |
| `291` | `512x8x512 f @8T` | skinny-n | 8 | flat | `team-8` | 0.000023810 | 176.157 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | team-1/r0: 89288.0 ns @ 2900938 kHz; team-1/r1: 90257.0 ns @ 2894994 kHz; team-1/r2: 90077.0 ns @ 2867165 kHz; team-1/r3: 89677.0 ns @ 2871654 kHz; team-1/r4: 89847.0 ns @ 2900055 kHz; team-2/r0: 65348.0 ns @ 2900938 kHz; team-2/r1: 64738.0 ns @ 2894994 kHz; team-2/r2: 45919.0 ns @ 2867165 kHz; team-2/r3: 45549.0 ns @ 2871654 kHz; team-2/r4: 45729.0 ns @ 2900055 kHz; team-4/r0: 35849.0 ns @ 2900938 kHz; team-4/r1: 32249.0 ns @ 2894994 kHz; team-4/r2: 23979.0 ns @ 2867165 kHz; team-4/r3: 23639.0 ns @ 2871654 kHz; team-4/r4: 23870.0 ns @ 2900055 kHz; team-8/r0: 24479.0 ns @ 2900938 kHz; team-8/r1: 23210.0 ns @ 2894994 kHz; team-8/r2: 23179.0 ns @ 2867165 kHz; team-8/r3: 23810.0 ns @ 2871654 kHz; team-8/r4: 24389.0 ns @ 2900055 kHz |
| `291` | `512x16x512 f @8T` | skinny-n | 8 | win | `team-8` | 0.000022400 | 374.491 | 4020 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `512x512x512 f @8T` | square-cliff | 8 | win | `team-8` | 0.000416557 | 644.415 | 1178 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `544x544x544 f @8T` | square-cliff | 8 | win | `team-8` | 0.000514069 | 626.333 | 958 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `291` | `576x576x576 f @8T` | square-cliff | 8 | win | `team-8` | 0.000618010 | 618.446 | 805 | 2867.2 | 2967.7 | 51.5 | PASS | — |
| `292` | `4x512x512 c @8T` | skinny-m | 8 | flat | `team-8` | 0.000012170 | 172.321 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | team-1/r0: 44798.0 ns @ 2900475 kHz; team-1/r1: 45149.0 ns @ 2897807 kHz; team-1/r2: 44748.0 ns @ 2884846 kHz; team-1/r3: 45119.0 ns @ 2899839 kHz; team-1/r4: 44699.0 ns @ 2902364 kHz; team-2/r0: 23239.0 ns @ 2900475 kHz; team-2/r1: 23249.0 ns @ 2897807 kHz; team-2/r2: 23229.0 ns @ 2884846 kHz; team-2/r3: 23279.0 ns @ 2899839 kHz; team-2/r4: 23160.0 ns @ 2902364 kHz; team-4/r0: 12329.0 ns @ 2900475 kHz; team-4/r1: 12130.0 ns @ 2897807 kHz; team-4/r2: 12239.0 ns @ 2884846 kHz; team-4/r3: 12240.0 ns @ 2899839 kHz; team-4/r4: 12149.0 ns @ 2902364 kHz; team-8/r0: 12540.0 ns @ 2900475 kHz; team-8/r1: 12170.0 ns @ 2897807 kHz; team-8/r2: 9000.0 ns @ 2884846 kHz; team-8/r3: 12269.0 ns @ 2899839 kHz; team-8/r4: 12130.0 ns @ 2902364 kHz |
| `292` | `8x512x512 c @8T` | skinny-m | 8 | flat | `team-8` | 0.000023749 | 176.610 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | team-1/r0: 89577.0 ns @ 2900475 kHz; team-1/r1: 89997.0 ns @ 2897807 kHz; team-1/r2: 89867.0 ns @ 2884846 kHz; team-1/r3: 89807.0 ns @ 2899839 kHz; team-1/r4: 89497.0 ns @ 2902364 kHz; team-2/r0: 45909.0 ns @ 2900475 kHz; team-2/r1: 45729.0 ns @ 2897807 kHz; team-2/r2: 45748.0 ns @ 2884846 kHz; team-2/r3: 45709.0 ns @ 2899839 kHz; team-2/r4: 45539.0 ns @ 2902364 kHz; team-4/r0: 24050.0 ns @ 2900475 kHz; team-4/r1: 23699.0 ns @ 2897807 kHz; team-4/r2: 23849.0 ns @ 2884846 kHz; team-4/r3: 23909.0 ns @ 2899839 kHz; team-4/r4: 31719.0 ns @ 2902364 kHz; team-8/r0: 23449.0 ns @ 2900475 kHz; team-8/r1: 23789.0 ns @ 2897807 kHz; team-8/r2: 17320.0 ns @ 2884846 kHz; team-8/r3: 23989.0 ns @ 2899839 kHz; team-8/r4: 23749.0 ns @ 2902364 kHz |
| `292` | `16x512x512 c @8T` | skinny-m | 8 | win | `team-8` | 0.000022509 | 372.678 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `32x32x32 c @8T` | square-small | 8 | win | `team-4` | 0.000000840 | 78.019 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `48x48x48 c @8T` | square-small | 8 | flat | `team-4` | 0.000001340 | 165.063 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | team-1/r0: 2630.0 ns @ 2900475 kHz; team-1/r1: 2730.0 ns @ 2897807 kHz; team-1/r2: 2680.0 ns @ 2884846 kHz; team-1/r3: 2730.0 ns @ 2899839 kHz; team-1/r4: 2680.0 ns @ 2902364 kHz; team-2/r0: 1820.0 ns @ 2900475 kHz; team-2/r1: 1990.0 ns @ 2897807 kHz; team-2/r2: 1940.0 ns @ 2884846 kHz; team-2/r3: 1940.0 ns @ 2899839 kHz; team-2/r4: 1820.0 ns @ 2902364 kHz; team-4/r0: 1290.0 ns @ 2900475 kHz; team-4/r1: 1340.0 ns @ 2897807 kHz; team-4/r2: 1410.0 ns @ 2884846 kHz; team-4/r3: 1340.0 ns @ 2899839 kHz; team-4/r4: 1340.0 ns @ 2902364 kHz; team-8/r0: 1370.0 ns @ 2900475 kHz; team-8/r1: 1350.0 ns @ 2897807 kHz; team-8/r2: 1350.0 ns @ 2884846 kHz; team-8/r3: 1340.0 ns @ 2899839 kHz; team-8/r4: 1380.0 ns @ 2902364 kHz |
| `292` | `64x64x64 c @8T` | square-small | 8 | win | `team-8` | 0.000001770 | 296.208 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `80x80x80 c @8T` | square-small | 8 | win | `team-8` | 0.000002940 | 348.299 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `96x96x96 c @8T` | square-small | 8 | win | `team-8` | 0.000003639 | 486.252 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `112x112x112 c @8T` | square-small | 8 | win | `team-8` | 0.000006260 | 448.859 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `128x128x128 c @8T` | square-small | 8 | win | `team-8` | 0.000007289 | 575.429 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `144x144x144 c @8T` | square-small | 8 | win | `team-8` | 0.000010589 | 563.978 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `160x160x160 c @8T` | square-small | 8 | win | `team-8` | 0.000012889 | 635.581 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `176x176x176 c @8T` | square-small | 8 | win | `team-8` | 0.000018029 | 604.779 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `192x192x192 c @8T` | square-small | 8 | win | `team-8` | 0.000021010 | 673.764 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `448x448x448 c @8T` | square-cliff | 8 | win | `team-8` | 0.000260216 | 691.083 | 1811 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `480x480x480 c @8T` | square-cliff | 8 | win | `team-8` | 0.000310831 | 711.589 | 1492 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `512x4x512 c @8T` | skinny-n | 8 | win | `team-8` | 0.000007860 | 266.813 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `512x8x512 c @8T` | skinny-n | 8 | win | `team-8` | 0.000007919 | 529.651 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `512x16x512 c @8T` | skinny-n | 8 | win | `team-8` | 0.000012500 | 671.089 | 4020 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `512x512x512 c @8T` | square-cliff | 8 | win | `team-8` | 0.000416517 | 644.477 | 1181 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `544x544x544 c @8T` | square-cliff | 8 | win | `team-8` | 0.000513394 | 627.156 | 958 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `292` | `576x576x576 c @8T` | square-cliff | 8 | win | `team-8` | 0.000618321 | 618.135 | 807 | 2884.8 | 2967.2 | 51.75 | PASS | — |
| `293` | `4x512x512 f @1T` | skinny-m | 1 | single | `team-1` | 0.000061298 | 34.212 | 1005 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `8x512x512 f @1T` | skinny-m | 1 | single | `team-1` | 0.000060778 | 69.010 | 1005 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `16x512x512 f @1T` | skinny-m | 1 | single | `team-1` | 0.000094967 | 88.332 | 1005 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `448x448x448 f @1T` | square-cliff | 1 | single | `team-1` | 0.001999007 | 89.960 | 127 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `480x480x480 f @1T` | square-cliff | 1 | single | `team-1` | 0.002417304 | 91.500 | 105 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `512x4x512 f @1T` | skinny-n | 1 | single | `team-1` | 0.000060848 | 34.465 | 1005 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `512x8x512 f @1T` | skinny-n | 1 | single | `team-1` | 0.000114366 | 36.674 | 1005 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `512x16x512 f @1T` | skinny-n | 1 | single | `team-1` | 0.000129896 | 64.579 | 1005 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `512x512x512 f @1T` | square-cliff | 1 | single | `team-1` | 0.002936407 | 91.416 | 88 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `544x544x544 f @1T` | square-cliff | 1 | single | `team-1` | 0.003558167 | 90.490 | 73 | 2967.1 | 2974.4 | 43.5 | PASS | — |
| `293` | `576x576x576 f @1T` | square-cliff | 1 | single | `team-1` | 0.004238606 | 90.173 | 60 | 2967.1 | 2974.4 | 43.5 | PASS | — |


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

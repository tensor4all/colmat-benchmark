# Stage 1 `gemm-f64` tuning sweep on evo2 (2026-12-19)

Measured numbers for tensor4all/colmat-benchmark#152 (stage-1 sweep for tensor4all/colmat-rs#262), tracked by PR #310.

- Host / profile / placement: `evo2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 cores, SMT off), `evo2-zen5-16c-smt-off`, manifest `placement: declared`; observed CPUs and `nproc=16` are recorded per row.
- Provenance: the 132 new cell-widths (jobs `366`-`497`) were measured with harness `6f07c2c6f3d270714e3195f2cd29d589a2af9b71` and `colmat` `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0, matches pin, `dirty=false`). The 44 pre-existing 1T rows (jobs `343`-`345`) were recorded with harness `e4e148411b9c2c6aec4b6e1b255ce047f288e88b` and the same `colmat` revision.
- Declared grid: `benchmarks/tuning/gemm-f64.yaml` (sha256 `42e8e67faddd10e145090cbcdca78d8492f0c4537a01a90039c72bee1c45e92e`), 22 shapes x 2 orders x 4 widths = 176 cell-widths; each new job used the one-cell grid recorded in its `manifest.json`.
- This page records **176 cell-widths**: the 44 pre-existing 1T cells in jobs `343`-`345` (`w1-c`, `w1-f-rest`, `w1-f-square-small`) plus **132 new cells in one-cell-per-job Slurm jobs `366`-`497`** covering 2T/4T/8T across all 22 shapes x 2 orders (66 square-small, 30 square-cliff, 18 skinny-m, 18 skinny-n).
- Raw `samples.jsonl` remain on `evo2` at `/home/shinaoka/work/colmat-benchmark/p382-2026-12-19/raw/<job>/tuning/gemm-f64/` for jobs `366`-`497`; this page commits the per-job `manifest.json`, `analysis.json`, `analysis.txt`, `dropped.jsonl`, `freq-*.csv`, `guard-*.log`, `affinity-*.txt`, job logs and the existing jobs `343`-`345` records/scontrol files, plus `cells.csv`, `passes.csv` and this report. Values are merged by job id: 44 + 132 = 176 cells.

## Job states and evidence

<!-- tune-report:jobs -->
| Job | Label | Width | Evidence / state / wall | Cells | Samples | Raw min MHz | Raw median MHz | Raw mean MHz | Temp max C | Raw below-floor CPU readings | Verdict | Observed CPUs | nproc | Placement flag |
|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| `343` | `w1-c` | 1T | perf / COMPLETED 0:0 / 00:03:52 | 22 | 17540 | 2973.4 | 2980.8 | 2980.7 | 35.5 | 0 | PASS | `8` | 16 | — |
| `344` | `w1-f-rest` | 1T | perf / COMPLETED 0:0 / 00:01:58 | 11 | 6484 | 2972.2 | 2980.3 | 2979.9 | 34.75 | 0 | PASS | `8` | 16 | — |
| `345` | `w1-f-square-small` | 1T | perf / COMPLETED 0:0 / 00:00:59 | 11 | 13266 | 2973.1 | 2980.4 | 2979.9 | 34.5 | 0 | PASS | `8` | 16 | — |
| `366` | `square-small-32x32x32-f-2T` | 2T | log 366-square-small-32x32x32-f-2T.log / rc=0 / post-power=ok / 199s | 1 | 2010 | 2000.0 | 2979.3 | 2771.1 | 33.0 | 17 | PASS | `8-9` | 16 | — |
| `367` | `square-small-32x32x32-f-4T` | 4T | log 367-square-small-32x32x32-f-4T.log / rc=0 / post-power=ok / 68s | 1 | 3015 | 2000.0 | 2966.4 | 2575.3 | 33.0 | 98 | PASS | `8-11` | 16 | — |
| `368` | `square-small-32x32x32-f-8T` | 8T | log 368-square-small-32x32x32-f-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2000.0 | 2392.5 | 33.0 | 381 | PASS | `8-15` | 16 | — |
| `369` | `square-small-32x32x32-c-2T` | 2T | log 369-square-small-32x32x32-c-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2978.5 | 2758.4 | 33.0 | 18 | PASS | `8-9` | 16 | — |
| `370` | `square-small-32x32x32-c-4T` | 4T | log 370-square-small-32x32x32-c-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2967.3 | 2579.5 | 33.0 | 97 | PASS | `8-11` | 16 | — |
| `371` | `square-small-32x32x32-c-8T` | 8T | log 371-square-small-32x32x32-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2000.0 | 2392.3 | 33.0 | 381 | PASS | `8-15` | 16 | — |
| `372` | `square-small-48x48x48-f-2T` | 2T | log 372-square-small-48x48x48-f-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2972.9 | 2761.6 | 33.0 | 17 | PASS | `8-9` | 16 | — |
| `373` | `square-small-48x48x48-f-4T` | 4T | log 373-square-small-48x48x48-f-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2962.6 | 2578.7 | 33.85 | 97 | PASS | `8-11` | 16 | — |
| `374` | `square-small-48x48x48-f-8T` | 8T | log 374-square-small-48x48x48-f-8T.log / rc=0 / post-power=ok / 44s | 1 | 4824 | 2000.0 | 2955.6 | 2503.8 | 32.5 | 307 | PASS | `8-15` | 16 | — |
| `375` | `square-small-48x48x48-c-2T` | 2T | log 375-square-small-48x48x48-c-2T.log / rc=0 / post-power=ok / 67s | 1 | 2010 | 2000.0 | 2967.2 | 2776.6 | 32.5 | 16 | PASS | `8-9` | 16 | — |
| `376` | `square-small-48x48x48-c-4T` | 4T | log 376-square-small-48x48x48-c-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2962.2 | 2585.6 | 32.5 | 95 | PASS | `8-11` | 16 | — |
| `377` | `square-small-48x48x48-c-8T` | 8T | log 377-square-small-48x48x48-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2958.3 | 2509.9 | 32.5 | 303 | PASS | `8-15` | 16 | — |
| `378` | `square-small-64x64x64-f-2T` | 2T | log 378-square-small-64x64x64-f-2T.log / rc=0 / post-power=ok / 41s | 1 | 2412 | 2000.0 | 2966.4 | 2752.1 | 32.5 | 18 | PASS | `8-9` | 16 | — |
| `379` | `square-small-64x64x64-f-4T` | 4T | log 379-square-small-64x64x64-f-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2961.3 | 2576.0 | 32.5 | 97 | PASS | `8-11` | 16 | — |
| `380` | `square-small-64x64x64-f-8T` | 8T | log 380-square-small-64x64x64-f-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2957.0 | 2504.6 | 32.5 | 306 | PASS | `8-15` | 16 | — |
| `381` | `square-small-64x64x64-c-2T` | 2T | log 381-square-small-64x64x64-c-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2965.4 | 2745.7 | 32.5 | 18 | PASS | `8-9` | 16 | — |
| `382` | `square-small-64x64x64-c-4T` | 4T | log 382-square-small-64x64x64-c-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2961.3 | 2568.2 | 32.5 | 99 | PASS | `8-11` | 16 | — |
| `383` | `square-small-64x64x64-c-8T` | 8T | log 383-square-small-64x64x64-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2953.5 | 2498.9 | 32.5 | 310 | PASS | `8-15` | 16 | — |
| `384` | `square-small-80x80x80-f-2T` | 2T | log 384-square-small-80x80x80-f-2T.log / rc=0 / post-power=ok / 67s | 1 | 2010 | 2000.0 | 2967.4 | 2752.0 | 32.0 | 18 | PASS | `8-9` | 16 | — |
| `385` | `square-small-80x80x80-f-4T` | 4T | log 385-square-small-80x80x80-f-4T.log / rc=0 / post-power=ok / 49s | 1 | 4221 | 2000.0 | 2960.5 | 2589.4 | 32.0 | 94 | PASS | `8-11` | 16 | — |
| `386` | `square-small-80x80x80-f-8T` | 8T | log 386-square-small-80x80x80-f-8T.log / rc=0 / post-power=ok / 44s | 1 | 4824 | 2000.0 | 2952.7 | 2522.9 | 32.5 | 294 | PASS | `8-15` | 16 | — |
| `387` | `square-small-80x80x80-c-2T` | 2T | log 387-square-small-80x80x80-c-2T.log / rc=0 / post-power=ok / 67s | 1 | 2010 | 2000.0 | 2967.1 | 2764.2 | 32.5 | 17 | PASS | `8-9` | 16 | — |
| `388` | `square-small-80x80x80-c-4T` | 4T | log 388-square-small-80x80x80-c-4T.log / rc=0 / post-power=ok / 69s | 1 | 3015 | 2000.0 | 2961.7 | 2577.1 | 32.5 | 97 | PASS | `8-11` | 16 | — |
| `389` | `square-small-80x80x80-c-8T` | 8T | log 389-square-small-80x80x80-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2948.3 | 2493.8 | 32.5 | 313 | PASS | `8-15` | 16 | — |
| `390` | `square-small-96x96x96-f-2T` | 2T | log 390-square-small-96x96x96-f-2T.log / rc=0 / post-power=ok / 67s | 1 | 2010 | 2000.0 | 2967.2 | 2764.7 | 32.5 | 17 | PASS | `8-9` | 16 | — |
| `391` | `square-small-96x96x96-f-4T` | 4T | log 391-square-small-96x96x96-f-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2961.1 | 2590.4 | 32.5 | 94 | PASS | `8-11` | 16 | — |
| `392` | `square-small-96x96x96-f-8T` | 8T | log 392-square-small-96x96x96-f-8T.log / rc=0 / post-power=ok / 77s | 1 | 4824 | 2000.0 | 2949.6 | 2497.8 | 32.875 | 311 | PASS | `8-15` | 16 | — |
| `393` | `square-small-96x96x96-c-2T` | 2T | log 393-square-small-96x96x96-c-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2965.9 | 2763.5 | 32.5 | 17 | PASS | `8-9` | 16 | — |
| `394` | `square-small-96x96x96-c-4T` | 4T | log 394-square-small-96x96x96-c-4T.log / rc=0 / post-power=ok / 69s | 1 | 3015 | 2000.0 | 2963.5 | 2586.0 | 32.5 | 95 | PASS | `8-11` | 16 | — |
| `395` | `square-small-96x96x96-c-8T` | 8T | log 395-square-small-96x96x96-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2950.2 | 2501.5 | 32.5 | 308 | PASS | `8-15` | 16 | — |
| `396` | `square-small-112x112x112-f-2T` | 2T | log 396-square-small-112x112x112-f-2T.log / rc=0 / post-power=ok / 41s | 1 | 2412 | 2000.0 | 2963.4 | 2727.2 | 32.5 | 20 | PASS | `8-9` | 16 | — |
| `397` | `square-small-112x112x112-f-4T` | 4T | log 397-square-small-112x112x112-f-4T.log / rc=0 / post-power=ok / 42s | 1 | 3618 | 2000.0 | 2962.2 | 2585.9 | 32.5 | 95 | PASS | `8-11` | 16 | — |
| `398` | `square-small-112x112x112-f-8T` | 8T | log 398-square-small-112x112x112-f-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2952.0 | 2501.7 | 33.5 | 308 | PASS | `8-15` | 16 | — |
| `399` | `square-small-112x112x112-c-2T` | 2T | log 399-square-small-112x112x112-c-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2969.3 | 2752.6 | 32.5 | 18 | PASS | `8-9` | 16 | — |
| `400` | `square-small-112x112x112-c-4T` | 4T | log 400-square-small-112x112x112-c-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2960.6 | 2589.1 | 32.5 | 94 | PASS | `8-11` | 16 | — |
| `401` | `square-small-112x112x112-c-8T` | 8T | log 401-square-small-112x112x112-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2944.5 | 2494.5 | 32.75 | 313 | PASS | `8-15` | 16 | — |
| `402` | `square-small-128x128x128-f-2T` | 2T | log 402-square-small-128x128x128-f-2T.log / rc=0 / post-power=ok / 67s | 1 | 2010 | 2000.0 | 2968.7 | 2764.5 | 32.5 | 17 | PASS | `8-9` | 16 | — |
| `403` | `square-small-128x128x128-f-4T` | 4T | log 403-square-small-128x128x128-f-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2962.4 | 2589.7 | 32.5 | 94 | PASS | `8-11` | 16 | — |
| `404` | `square-small-128x128x128-f-8T` | 8T | log 404-square-small-128x128x128-f-8T.log / rc=0 / post-power=ok / 70s | 1 | 4020 | 2000.0 | 2955.3 | 2503.6 | 33.0 | 307 | PASS | `8-15` | 16 | — |
| `405` | `square-small-128x128x128-c-2T` | 2T | log 405-square-small-128x128x128-c-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2965.8 | 2739.2 | 32.5 | 19 | PASS | `8-9` | 16 | — |
| `406` | `square-small-128x128x128-c-4T` | 4T | log 406-square-small-128x128x128-c-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2963.8 | 2581.5 | 32.5 | 96 | PASS | `8-11` | 16 | — |
| `407` | `square-small-128x128x128-c-8T` | 8T | log 407-square-small-128x128x128-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2946.2 | 2504.6 | 33.75 | 306 | PASS | `8-15` | 16 | — |
| `408` | `square-small-144x144x144-f-2T` | 2T | log 408-square-small-144x144x144-f-2T.log / rc=0 / post-power=ok / 41s | 1 | 2412 | 2000.0 | 2967.5 | 2751.9 | 32.5 | 18 | PASS | `8-9` | 16 | — |
| `409` | `square-small-144x144x144-f-4T` | 4T | log 409-square-small-144x144x144-f-4T.log / rc=0 / post-power=ok / 69s | 1 | 3015 | 2000.0 | 2962.7 | 2587.8 | 32.5 | 96 | PASS | `8-11` | 16 | — |
| `410` | `square-small-144x144x144-f-8T` | 8T | log 410-square-small-144x144x144-f-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2952.2 | 2517.2 | 33.375 | 302 | PASS | `8-15` | 16 | — |
| `411` | `square-small-144x144x144-c-2T` | 2T | log 411-square-small-144x144x144-c-2T.log / rc=0 / post-power=ok / 67s | 1 | 2010 | 2000.0 | 2967.5 | 2763.9 | 32.5 | 17 | PASS | `8-9` | 16 | — |
| `412` | `square-small-144x144x144-c-4T` | 4T | log 412-square-small-144x144x144-c-4T.log / rc=0 / post-power=ok / 43s | 1 | 3618 | 2000.0 | 2963.2 | 2593.6 | 32.5 | 93 | PASS | `8-11` | 16 | — |
| `413` | `square-small-144x144x144-c-8T` | 8T | log 413-square-small-144x144x144-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2957.6 | 2523.1 | 33.5 | 302 | PASS | `8-15` | 16 | — |
| `414` | `square-small-160x160x160-f-2T` | 2T | log 414-square-small-160x160x160-f-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2966.6 | 2751.8 | 32.5 | 18 | PASS | `8-9` | 16 | — |
| `415` | `square-small-160x160x160-f-4T` | 4T | log 415-square-small-160x160x160-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2962.3 | 2582.1 | 32.5 | 96 | PASS | `8-11` | 16 | — |
| `416` | `square-small-160x160x160-f-8T` | 8T | log 416-square-small-160x160x160-f-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2956.6 | 2529.3 | 34.0 | 309 | PASS | `8-15` | 16 | — |
| `417` | `square-small-160x160x160-c-2T` | 2T | log 417-square-small-160x160x160-c-2T.log / rc=0 / post-power=ok / 67s | 1 | 2010 | 2000.0 | 2968.3 | 2764.2 | 33.0 | 17 | PASS | `8-9` | 16 | — |
| `418` | `square-small-160x160x160-c-4T` | 4T | log 418-square-small-160x160x160-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2965.3 | 2582.5 | 32.5 | 96 | PASS | `8-11` | 16 | — |
| `419` | `square-small-160x160x160-c-8T` | 8T | log 419-square-small-160x160x160-c-8T.log / rc=0 / post-power=ok / 70s | 1 | 4020 | 2000.0 | 2951.5 | 2510.1 | 34.125 | 318 | PASS | `8-15` | 16 | — |
| `420` | `square-small-176x176x176-f-2T` | 2T | log 420-square-small-176x176x176-f-2T.log / rc=0 / post-power=ok / 41s | 1 | 2412 | 2000.0 | 2968.3 | 2740.1 | 32.5 | 19 | PASS | `8-9` | 16 | — |
| `421` | `square-small-176x176x176-f-4T` | 4T | log 421-square-small-176x176x176-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2962.1 | 2605.6 | 32.5 | 96 | PASS | `8-11` | 16 | — |
| `422` | `square-small-176x176x176-f-8T` | 8T | log 422-square-small-176x176x176-f-8T.log / rc=0 / post-power=ok / 44s | 1 | 4824 | 2000.0 | 2951.6 | 2501.6 | 34.125 | 328 | PASS | `8-15` | 16 | — |
| `423` | `square-small-176x176x176-c-2T` | 2T | log 423-square-small-176x176x176-c-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2968.4 | 2776.5 | 33.0 | 16 | PASS | `8-9` | 16 | — |
| `424` | `square-small-176x176x176-c-4T` | 4T | log 424-square-small-176x176x176-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2962.3 | 2593.2 | 32.5 | 98 | PASS | `8-11` | 16 | — |
| `425` | `square-small-176x176x176-c-8T` | 8T | log 425-square-small-176x176x176-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2956.6 | 2515.4 | 34.75 | 318 | PASS | `8-15` | 16 | — |
| `426` | `square-small-192x192x192-f-2T` | 2T | log 426-square-small-192x192x192-f-2T.log / rc=0 / post-power=ok / 41s | 1 | 2412 | 2000.0 | 2964.5 | 2716.8 | 33.0 | 22 | PASS | `8-9` | 16 | — |
| `427` | `square-small-192x192x192-f-4T` | 4T | log 427-square-small-192x192x192-f-4T.log / rc=0 / post-power=ok / 43s | 1 | 3618 | 2000.0 | 2961.8 | 2589.8 | 33.85 | 102 | PASS | `8-11` | 16 | — |
| `428` | `square-small-192x192x192-f-8T` | 8T | log 428-square-small-192x192x192-f-8T.log / rc=0 / post-power=ok / 70s | 1 | 4020 | 2000.0 | 2950.2 | 2489.4 | 34.625 | 337 | PASS | `8-15` | 16 | — |
| `429` | `square-small-192x192x192-c-2T` | 2T | log 429-square-small-192x192x192-c-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2966.3 | 2750.8 | 32.5 | 19 | PASS | `8-9` | 16 | — |
| `430` | `square-small-192x192x192-c-4T` | 4T | log 430-square-small-192x192x192-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2962.5 | 2590.1 | 32.5 | 102 | PASS | `8-11` | 16 | — |
| `431` | `square-small-192x192x192-c-8T` | 8T | log 431-square-small-192x192x192-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2953.2 | 2505.0 | 34.125 | 326 | PASS | `8-15` | 16 | — |
| `432` | `square-cliff-448x448x448-f-2T` | 2T | log 432-square-cliff-448x448x448-f-2T.log / rc=0 / post-power=ok / 35s | 1 | 376 | 2000.0 | 2963.1 | 2756.6 | 33.0 | 22 | PASS | `8-9` | 16 | — |
| `433` | `square-cliff-448x448x448-f-4T` | 4T | log 433-square-cliff-448x448x448-f-4T.log / rc=0 / post-power=ok / 69s | 1 | 842 | 2000.0 | 2960.3 | 2580.8 | 33.0 | 120 | PASS | `8-11` | 16 | — |
| `434` | `square-cliff-448x448x448-f-8T` | 8T | log 434-square-cliff-448x448x448-f-8T.log / rc=0 / post-power=ok / 38s | 1 | 1684 | 2000.0 | 2956.0 | 2524.2 | 35.125 | 367 | PASS | `8-15` | 16 | — |
| `435` | `square-cliff-448x448x448-c-2T` | 2T | log 435-square-cliff-448x448x448-c-2T.log / rc=0 / post-power=ok / 35s | 1 | 371 | 2000.0 | 2969.6 | 2747.5 | 33.0 | 23 | PASS | `8-9` | 16 | — |
| `436` | `square-cliff-448x448x448-c-4T` | 4T | log 436-square-cliff-448x448x448-c-4T.log / rc=0 / post-power=ok / 43s | 1 | 1020 | 2000.0 | 2961.6 | 2577.7 | 33.0 | 121 | PASS | `8-11` | 16 | — |
| `437` | `square-cliff-448x448x448-c-8T` | 8T | log 437-square-cliff-448x448x448-c-8T.log / rc=0 / post-power=ok / 38s | 1 | 1804 | 2000.0 | 2953.9 | 2514.5 | 35.75 | 375 | PASS | `8-15` | 16 | — |
| `438` | `square-cliff-480x480x480-f-2T` | 2T | log 438-square-cliff-480x480x480-f-2T.log / rc=0 / post-power=ok / 35s | 1 | 310 | 2000.0 | 2964.3 | 2756.9 | 33.5 | 22 | PASS | `8-9` | 16 | — |
| `439` | `square-cliff-480x480x480-f-4T` | 4T | log 439-square-cliff-480x480x480-f-4T.log / rc=0 / post-power=ok / 43s | 1 | 830 | 2000.0 | 2961.7 | 2584.5 | 33.5 | 119 | PASS | `8-11` | 16 | — |
| `440` | `square-cliff-480x480x480-f-8T` | 8T | log 440-square-cliff-480x480x480-f-8T.log / rc=0 / post-power=ok / 38s | 1 | 1397 | 2000.0 | 2957.3 | 2525.0 | 36.125 | 367 | PASS | `8-15` | 16 | — |
| `441` | `square-cliff-480x480x480-c-2T` | 2T | log 441-square-cliff-480x480x480-c-2T.log / rc=0 / post-power=ok / 68s | 1 | 310 | 2000.0 | 2962.7 | 2737.4 | 33.5 | 24 | PASS | `8-9` | 16 | — |
| `442` | `square-cliff-480x480x480-c-4T` | 4T | log 442-square-cliff-480x480x480-c-4T.log / rc=0 / post-power=ok / 69s | 1 | 692 | 2000.0 | 2962.9 | 2588.7 | 33.0 | 118 | PASS | `8-11` | 16 | — |
| `443` | `square-cliff-480x480x480-c-8T` | 8T | log 443-square-cliff-480x480x480-c-8T.log / rc=0 / post-power=ok / 38s | 1 | 1489 | 2000.0 | 2954.8 | 2507.8 | 35.625 | 380 | PASS | `8-15` | 16 | — |
| `444` | `square-cliff-512x512x512-f-2T` | 2T | log 444-square-cliff-512x512x512-f-2T.log / rc=0 / post-power=ok / 68s | 1 | 255 | 2000.0 | 2970.6 | 2786.7 | 33.0 | 19 | PASS | `8-9` | 16 | — |
| `445` | `square-cliff-512x512x512-f-4T` | 4T | log 445-square-cliff-512x512x512-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 574 | 2000.0 | 2961.7 | 2588.6 | 33.0 | 118 | PASS | `8-11` | 16 | — |
| `446` | `square-cliff-512x512x512-f-8T` | 8T | log 446-square-cliff-512x512x512-f-8T.log / rc=0 / post-power=ok / 38s | 1 | 1180 | 2000.0 | 2955.5 | 2517.1 | 35.375 | 373 | PASS | `8-15` | 16 | — |
| `447` | `square-cliff-512x512x512-c-2T` | 2T | log 447-square-cliff-512x512x512-c-2T.log / rc=0 / post-power=ok / 75s | 1 | 306 | 2000.0 | 2968.9 | 2757.1 | 33.0 | 22 | PASS | `8-9` | 16 | — |
| `448` | `square-cliff-512x512x512-c-4T` | 4T | log 448-square-cliff-512x512x512-c-4T.log / rc=0 / post-power=ok / 69s | 1 | 575 | 2000.0 | 2958.6 | 2612.3 | 33.0 | 110 | PASS | `8-11` | 16 | — |
| `449` | `square-cliff-512x512x512-c-8T` | 8T | log 449-square-cliff-512x512x512-c-8T.log / rc=0 / post-power=ok / 71s | 1 | 1179 | 2000.0 | 2955.1 | 2506.7 | 34.75 | 386 | PASS | `8-15` | 16 | — |
| `450` | `square-cliff-544x544x544-f-2T` | 2T | log 450-square-cliff-544x544x544-f-2T.log / rc=0 / post-power=ok / 35s | 1 | 208 | 2000.0 | 2969.2 | 2777.0 | 33.0 | 20 | PASS | `8-9` | 16 | — |
| `451` | `square-cliff-544x544x544-f-4T` | 4T | log 451-square-cliff-544x544x544-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 470 | 2000.0 | 2963.2 | 2626.1 | 33.0 | 106 | PASS | `8-11` | 16 | — |
| `452` | `square-cliff-544x544x544-f-8T` | 8T | log 452-square-cliff-544x544x544-f-8T.log / rc=0 / post-power=ok / 45s | 1 | 1093 | 2000.0 | 2956.8 | 2546.9 | 34.875 | 348 | PASS | `8-15` | 16 | — |
| `453` | `square-cliff-544x544x544-c-2T` | 2T | log 453-square-cliff-544x544x544-c-2T.log / rc=0 / post-power=ok / 68s | 1 | 208 | 2000.0 | 2967.6 | 2776.6 | 33.0 | 20 | PASS | `8-9` | 16 | — |
| `454` | `square-cliff-544x544x544-c-4T` | 4T | log 454-square-cliff-544x544x544-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 468 | 2000.0 | 2961.3 | 2610.4 | 33.0 | 111 | PASS | `8-11` | 16 | — |
| `455` | `square-cliff-544x544x544-c-8T` | 8T | log 455-square-cliff-544x544x544-c-8T.log / rc=0 / post-power=ok / 71s | 1 | 959 | 2000.0 | 2950.5 | 2524.1 | 35.125 | 366 | PASS | `8-15` | 16 | — |
| `456` | `square-cliff-576x576x576-f-2T` | 2T | log 456-square-cliff-576x576x576-f-2T.log / rc=0 / post-power=ok / 101s | 1 | 175 | 2000.0 | 2967.0 | 2746.8 | 33.0 | 23 | PASS | `8-9` | 16 | — |
| `457` | `square-cliff-576x576x576-f-4T` | 4T | log 457-square-cliff-576x576x576-f-4T.log / rc=0 / post-power=ok / 44s | 1 | 480 | 2000.0 | 2959.5 | 2609.4 | 33.0 | 111 | PASS | `8-11` | 16 | — |
| `458` | `square-cliff-576x576x576-f-8T` | 8T | log 458-square-cliff-576x576x576-f-8T.log / rc=0 / post-power=ok / 71s | 1 | 805 | 2000.0 | 2952.3 | 2511.0 | 35.625 | 389 | PASS | `8-15` | 16 | — |
| `459` | `square-cliff-576x576x576-c-2T` | 2T | log 459-square-cliff-576x576x576-c-2T.log / rc=0 / post-power=ok / 68s | 1 | 175 | 2000.0 | 2966.1 | 2768.7 | 33.0 | 21 | PASS | `8-9` | 16 | — |
| `460` | `square-cliff-576x576x576-c-4T` | 4T | log 460-square-cliff-576x576x576-c-4T.log / rc=0 / post-power=ok / 77s | 1 | 480 | 2000.0 | 2963.3 | 2608.1 | 33.0 | 115 | PASS | `8-11` | 16 | — |
| `461` | `square-cliff-576x576x576-c-8T` | 8T | log 461-square-cliff-576x576x576-c-8T.log / rc=0 / post-power=ok / 38s | 1 | 807 | 2000.0 | 2956.3 | 2522.0 | 34.75 | 377 | PASS | `8-15` | 16 | — |
| `462` | `skinny-m-4x512x512-f-2T` | 2T | log 462-skinny-m-4x512x512-f-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2964.9 | 2775.2 | 33.0 | 16 | PASS | `8-9` | 16 | — |
| `463` | `skinny-m-4x512x512-f-4T` | 4T | log 463-skinny-m-4x512x512-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2963.1 | 2586.7 | 33.0 | 95 | PASS | `8-11` | 16 | — |
| `464` | `skinny-m-4x512x512-f-8T` | 8T | log 464-skinny-m-4x512x512-f-8T.log / rc=0 / post-power=ok / 70s | 1 | 4020 | 2000.0 | 2955.3 | 2526.3 | 33.25 | 292 | PASS | `8-15` | 16 | — |
| `465` | `skinny-m-4x512x512-c-2T` | 2T | log 465-skinny-m-4x512x512-c-2T.log / rc=0 / post-power=ok / 68s | 1 | 2010 | 2000.0 | 2969.9 | 2739.5 | 33.0 | 19 | PASS | `8-9` | 16 | — |
| `466` | `skinny-m-4x512x512-c-4T` | 4T | log 466-skinny-m-4x512x512-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2964.8 | 2590.1 | 32.5 | 94 | PASS | `8-11` | 16 | — |
| `467` | `skinny-m-4x512x512-c-8T` | 8T | log 467-skinny-m-4x512x512-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2946.7 | 2500.8 | 33.0 | 309 | PASS | `8-15` | 16 | — |
| `468` | `skinny-m-8x512x512-f-2T` | 2T | log 468-skinny-m-8x512x512-f-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2969.2 | 2739.5 | 33.0 | 19 | PASS | `8-9` | 16 | — |
| `469` | `skinny-m-8x512x512-f-4T` | 4T | log 469-skinny-m-8x512x512-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2960.5 | 2573.4 | 33.0 | 98 | PASS | `8-11` | 16 | — |
| `470` | `skinny-m-8x512x512-f-8T` | 8T | log 470-skinny-m-8x512x512-f-8T.log / rc=0 / post-power=ok / 44s | 1 | 4824 | 2000.0 | 2947.9 | 2498.4 | 33.375 | 314 | PASS | `8-15` | 16 | — |
| `471` | `skinny-m-8x512x512-c-2T` | 2T | log 471-skinny-m-8x512x512-c-2T.log / rc=0 / post-power=ok / 41s | 1 | 2412 | 2000.0 | 2970.3 | 2764.0 | 33.0 | 17 | PASS | `8-9` | 16 | — |
| `472` | `skinny-m-8x512x512-c-4T` | 4T | log 472-skinny-m-8x512x512-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2962.8 | 2597.5 | 33.0 | 92 | PASS | `8-11` | 16 | — |
| `473` | `skinny-m-8x512x512-c-8T` | 8T | log 473-skinny-m-8x512x512-c-8T.log / rc=0 / post-power=ok / 70s | 1 | 4020 | 2000.0 | 2951.0 | 2522.0 | 33.0 | 309 | PASS | `8-15` | 16 | — |
| `474` | `skinny-m-16x512x512-f-2T` | 2T | log 474-skinny-m-16x512x512-f-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2966.2 | 2763.2 | 32.5 | 17 | PASS | `8-9` | 16 | — |
| `475` | `skinny-m-16x512x512-f-4T` | 4T | log 475-skinny-m-16x512x512-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2963.8 | 2595.7 | 32.5 | 94 | PASS | `8-11` | 16 | — |
| `476` | `skinny-m-16x512x512-f-8T` | 8T | log 476-skinny-m-16x512x512-f-8T.log / rc=0 / post-power=ok / 70s | 1 | 4020 | 2000.0 | 2954.5 | 2505.5 | 34.875 | 318 | PASS | `8-15` | 16 | — |
| `477` | `skinny-m-16x512x512-c-2T` | 2T | log 477-skinny-m-16x512x512-c-2T.log / rc=0 / post-power=ok / 35s | 1 | 2010 | 2000.0 | 2970.1 | 2752.1 | 32.5 | 18 | PASS | `8-9` | 16 | — |
| `478` | `skinny-m-16x512x512-c-4T` | 4T | log 478-skinny-m-16x512x512-c-4T.log / rc=0 / post-power=ok / 69s | 1 | 3015 | 2000.0 | 2964.5 | 2596.9 | 33.0 | 98 | PASS | `8-11` | 16 | — |
| `479` | `skinny-m-16x512x512-c-8T` | 8T | log 479-skinny-m-16x512x512-c-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2938.4 | 2488.1 | 33.125 | 337 | PASS | `8-15` | 16 | — |
| `480` | `skinny-n-512x4x512-f-2T` | 2T | log 480-skinny-n-512x4x512-f-2T.log / rc=0 / post-power=ok / 41s | 1 | 2412 | 2000.0 | 2969.0 | 2727.8 | 33.0 | 20 | PASS | `8-9` | 16 | — |
| `481` | `skinny-n-512x4x512-f-4T` | 4T | log 481-skinny-n-512x4x512-f-4T.log / rc=0 / post-power=ok / 35s | 1 | 3015 | 2000.0 | 2962.9 | 2572.4 | 33.0 | 98 | PASS | `8-11` | 16 | — |
| `482` | `skinny-n-512x4x512-f-8T` | 8T | log 482-skinny-n-512x4x512-f-8T.log / rc=0 / post-power=ok / 44s | 1 | 4824 | 2000.0 | 2939.1 | 2493.6 | 33.0 | 313 | PASS | `8-15` | 16 | — |
| `483` | `skinny-n-512x4x512-c-2T` | 2T | log 483-skinny-n-512x4x512-c-2T.log / rc=0 / post-power=ok / 41s | 1 | 2412 | 2000.0 | 2965.3 | 2752.0 | 33.0 | 18 | PASS | `8-9` | 16 | — |
| `484` | `skinny-n-512x4x512-c-4T` | 4T | log 484-skinny-n-512x4x512-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2961.0 | 2593.8 | 34.85 | 93 | PASS | `8-11` | 16 | — |
| `485` | `skinny-n-512x4x512-c-8T` | 8T | log 485-skinny-n-512x4x512-c-8T.log / rc=0 / post-power=ok / 78s | 1 | 4824 | 2000.0 | 2953.0 | 2525.6 | 33.0 | 292 | PASS | `8-15` | 16 | — |
| `486` | `skinny-n-512x8x512-f-2T` | 2T | log 486-skinny-n-512x8x512-f-2T.log / rc=0 / post-power=ok / 35s | 1 | 2010 | 2000.0 | 2970.2 | 2752.6 | 33.0 | 18 | PASS | `8-9` | 16 | — |
| `487` | `skinny-n-512x8x512-f-4T` | 4T | log 487-skinny-n-512x8x512-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2959.9 | 2599.6 | 33.0 | 91 | PASS | `8-11` | 16 | — |
| `488` | `skinny-n-512x8x512-f-8T` | 8T | log 488-skinny-n-512x8x512-f-8T.log / rc=0 / post-power=ok / 37s | 1 | 4020 | 2000.0 | 2954.5 | 2522.0 | 33.0 | 306 | PASS | `8-15` | 16 | — |
| `489` | `skinny-n-512x8x512-c-2T` | 2T | log 489-skinny-n-512x8x512-c-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2966.9 | 2739.5 | 33.0 | 19 | PASS | `8-9` | 16 | — |
| `490` | `skinny-n-512x8x512-c-4T` | 4T | log 490-skinny-n-512x8x512-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2960.5 | 2589.4 | 33.0 | 94 | PASS | `8-11` | 16 | — |
| `491` | `skinny-n-512x8x512-c-8T` | 8T | log 491-skinny-n-512x8x512-c-8T.log / rc=0 / post-power=ok / 70s | 1 | 4020 | 2000.0 | 2950.9 | 2516.0 | 33.625 | 302 | PASS | `8-15` | 16 | — |
| `492` | `skinny-n-512x16x512-f-2T` | 2T | log 492-skinny-n-512x16x512-f-2T.log / rc=0 / post-power=ok / 34s | 1 | 2010 | 2000.0 | 2970.0 | 2775.8 | 32.5 | 16 | PASS | `8-9` | 16 | — |
| `493` | `skinny-n-512x16x512-f-4T` | 4T | log 493-skinny-n-512x16x512-f-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2963.4 | 2598.9 | 32.5 | 96 | PASS | `8-11` | 16 | — |
| `494` | `skinny-n-512x16x512-f-8T` | 8T | log 494-skinny-n-512x16x512-f-8T.log / rc=0 / post-power=ok / 77s | 1 | 4824 | 2000.0 | 2946.3 | 2501.7 | 33.375 | 327 | PASS | `8-15` | 16 | — |
| `495` | `skinny-n-512x16x512-c-2T` | 2T | log 495-skinny-n-512x16x512-c-2T.log / rc=0 / post-power=ok / 35s | 1 | 2010 | 2000.0 | 2966.2 | 2774.9 | 32.5 | 16 | PASS | `8-9` | 16 | — |
| `496` | `skinny-n-512x16x512-c-4T` | 4T | log 496-skinny-n-512x16x512-c-4T.log / rc=0 / post-power=ok / 36s | 1 | 3015 | 2000.0 | 2965.0 | 2608.8 | 32.5 | 91 | PASS | `8-11` | 16 | — |
| `497` | `skinny-n-512x16x512-c-8T` | 8T | log 497-skinny-n-512x16x512-c-8T.log / rc=0 / post-power=ok / 77s | 1 | 4824 | 2000.0 | 2954.8 | 2527.2 | 34.75 | 303 | PASS | `8-15` | 16 | — |
<!-- /tune-report:jobs -->

## Frequency floor and the 2,000,000 kHz idle reading

<!-- tune-report:floor-verdict -->
**176 PASS / 0 FAIL / 0 no_mhz** across 135 jobs and 176 cells. No scontrol records exist for jobs `366`-`497`; their completion evidence is `log rc=0 / post-power-ok`, and scontrol evidence covers `343`-`345` only. PASS requires completed job evidence (`rc=0` and `ok` post power check for jobs `366`-`497`; `COMPLETED 0:0` scontrol evidence for jobs `343`-`345`) and active readings at or above the manifest floor. The identical 2,000,000 kHz reading is retained in the committed raw sidecars and excluded only when computing active statistics for multi-thread jobs. For the 132 new cells (jobs `366`-`497`), the global active minimum is 2852.328 MHz (job `458`, rep 3), above the 2,850,000 kHz floor. Raw and active statistics are retained in `passes.csv`; each row also records `observed_cpus`, `nproc`, and active scaling_cur_freq in MHz in `cells.csv`.
<!-- /tune-report:floor-verdict -->

## Per-job pass evidence

<!-- tune-report:passes -->
| Job | Label | Width | Rep | Freq file | Sample rows | Min MHz | Median MHz | Mean MHz | Active min MHz | Active mean MHz | Temp max C | Below-floor CPU readings | Active below-floor | Verdict | Observed CPUs | nproc |
|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `343` | `w1-c` | 1T | 0 | `freq-1T-rep0.csv` | 100 | 2977.6 | 2981.1 | 2981.2 | 2977.6 | 2981.2 | 35.25 | 0 | 0 | PASS | `8` | 16 |
| `343` | `w1-c` | 1T | 1 | `freq-1T-rep1.csv` | 101 | 2973.8 | 2980.3 | 2980.3 | 2973.8 | 2980.3 | 35.375 | 0 | 0 | PASS | `8` | 16 |
| `343` | `w1-c` | 1T | 2 | `freq-1T-rep2.csv` | 102 | 2975.4 | 2980.7 | 2980.5 | 2975.4 | 2980.5 | 35.375 | 0 | 0 | PASS | `8` | 16 |
| `343` | `w1-c` | 1T | 3 | `freq-1T-rep3.csv` | 101 | 2977.8 | 2980.9 | 2980.9 | 2977.8 | 2980.9 | 35.25 | 0 | 0 | PASS | `8` | 16 |
| `343` | `w1-c` | 1T | 4 | `freq-1T-rep4.csv` | 101 | 2973.4 | 2981.0 | 2980.8 | 2973.4 | 2980.8 | 35.5 | 0 | 0 | PASS | `8` | 16 |
| `344` | `w1-f-rest` | 1T | 0 | `freq-1T-rep0.csv` | 54 | 2975.3 | 2980.6 | 2980.7 | 2975.3 | 2980.7 | 34.75 | 0 | 0 | PASS | `8` | 16 |
| `344` | `w1-f-rest` | 1T | 1 | `freq-1T-rep1.csv` | 53 | 2974.4 | 2980.3 | 2980.0 | 2974.4 | 2980.0 | 34.375 | 0 | 0 | PASS | `8` | 16 |
| `344` | `w1-f-rest` | 1T | 2 | `freq-1T-rep2.csv` | 53 | 2974.6 | 2980.3 | 2979.6 | 2974.6 | 2979.6 | 34.375 | 0 | 0 | PASS | `8` | 16 |
| `344` | `w1-f-rest` | 1T | 3 | `freq-1T-rep3.csv` | 53 | 2972.2 | 2980.0 | 2979.7 | 2972.2 | 2979.7 | 34.5 | 0 | 0 | PASS | `8` | 16 |
| `344` | `w1-f-rest` | 1T | 4 | `freq-1T-rep4.csv` | 54 | 2974.4 | 2979.8 | 2979.5 | 2974.4 | 2979.5 | 34.25 | 0 | 0 | PASS | `8` | 16 |
| `345` | `w1-f-square-small` | 1T | 0 | `freq-1T-rep0.csv` | 46 | 2975.6 | 2980.4 | 2979.9 | 2975.6 | 2979.9 | 34.5 | 0 | 0 | PASS | `8` | 16 |
| `345` | `w1-f-square-small` | 1T | 1 | `freq-1T-rep1.csv` | 46 | 2975.4 | 2980.4 | 2980.1 | 2975.4 | 2980.1 | 34.5 | 0 | 0 | PASS | `8` | 16 |
| `345` | `w1-f-square-small` | 1T | 2 | `freq-1T-rep2.csv` | 46 | 2973.1 | 2980.3 | 2979.5 | 2973.1 | 2979.5 | 34.375 | 0 | 0 | PASS | `8` | 16 |
| `345` | `w1-f-square-small` | 1T | 3 | `freq-1T-rep3.csv` | 46 | 2975.9 | 2981.0 | 2980.3 | 2975.9 | 2980.3 | 34.5 | 0 | 0 | PASS | `8` | 16 |
| `345` | `w1-f-square-small` | 1T | 4 | `freq-1T-rep4.csv` | 46 | 2975.1 | 2980.4 | 2980.0 | 2975.1 | 2980.0 | 34.5 | 0 | 0 | PASS | `8` | 16 |
| `366` | `square-small-32x32x32-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2980.0 | 2796.8 | 2974.0 | 2980.7 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `366` | `square-small-32x32x32-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2980.5 | 2736.2 | 2979.3 | 2981.5 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `366` | `square-small-32x32x32-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2978.1 | 2794.6 | 2973.7 | 2978.0 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `366` | `square-small-32x32x32-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2976.5 | 2733.9 | 2974.1 | 2978.5 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `366` | `square-small-32x32x32-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2977.7 | 2794.1 | 2965.9 | 2977.4 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `367` | `square-small-32x32x32-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2967.2 | 2588.1 | 2967.1 | 2973.4 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `367` | `square-small-32x32x32-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2966.4 | 2586.7 | 2966.3 | 2971.1 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `367` | `square-small-32x32x32-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2967.8 | 2568.1 | 2967.5 | 2974.0 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `367` | `square-small-32x32x32-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2966.5 | 2567.0 | 2961.6 | 2972.0 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `367` | `square-small-32x32x32-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2966.0 | 2566.6 | 2965.9 | 2971.2 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `368` | `square-small-32x32x32-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2424.1 | 2950.7 | 2969.5 | 33.0 | 72 | 0 | PASS | `8-15` | 16 |
| `368` | `square-small-32x32x32-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2000.0 | 2401.7 | 2960.0 | 2970.2 | 33.0 | 75 | 0 | PASS | `8-15` | 16 |
| `368` | `square-small-32x32x32-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2000.0 | 2401.4 | 2934.1 | 2969.5 | 33.0 | 75 | 0 | PASS | `8-15` | 16 |
| `368` | `square-small-32x32x32-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2000.0 | 2364.1 | 2952.5 | 2971.0 | 33.0 | 80 | 0 | PASS | `8-15` | 16 |
| `368` | `square-small-32x32x32-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2000.0 | 2371.1 | 2960.4 | 2969.5 | 33.0 | 79 | 0 | PASS | `8-15` | 16 |
| `369` | `square-small-32x32x32-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2979.2 | 2796.0 | 2975.5 | 2979.7 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `369` | `square-small-32x32x32-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2974.8 | 2733.4 | 2973.5 | 2977.8 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `369` | `square-small-32x32x32-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2976.5 | 2793.9 | 2972.7 | 2977.1 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `369` | `square-small-32x32x32-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2975.5 | 2733.8 | 2973.5 | 2978.5 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `369` | `square-small-32x32x32-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2978.9 | 2734.8 | 2978.4 | 2979.7 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `370` | `square-small-32x32x32-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2968.3 | 2587.7 | 2967.8 | 2972.8 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `370` | `square-small-32x32x32-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2969.4 | 2588.5 | 2969.1 | 2974.0 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `370` | `square-small-32x32x32-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2965.1 | 2567.1 | 2965.0 | 2972.1 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `370` | `square-small-32x32x32-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2966.9 | 2587.3 | 2966.2 | 2972.1 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `370` | `square-small-32x32x32-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2966.1 | 2567.1 | 2964.7 | 2972.1 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `371` | `square-small-32x32x32-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2386.5 | 2959.7 | 2969.9 | 33.0 | 77 | 0 | PASS | `8-15` | 16 |
| `371` | `square-small-32x32x32-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2000.0 | 2401.4 | 2950.3 | 2969.3 | 33.0 | 75 | 0 | PASS | `8-15` | 16 |
| `371` | `square-small-32x32x32-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2000.0 | 2439.1 | 2937.5 | 2969.0 | 33.0 | 70 | 0 | PASS | `8-15` | 16 |
| `371` | `square-small-32x32x32-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2000.0 | 2386.0 | 2941.4 | 2968.9 | 33.0 | 77 | 0 | PASS | `8-15` | 16 |
| `371` | `square-small-32x32x32-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2000.0 | 2348.5 | 2960.4 | 2969.9 | 33.0 | 82 | 0 | PASS | `8-15` | 16 |
| `372` | `square-small-48x48x48-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2974.4 | 2731.7 | 2973.5 | 2975.7 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `372` | `square-small-48x48x48-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.4 | 2729.6 | 2964.7 | 2972.8 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `372` | `square-small-48x48x48-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2972.2 | 2791.6 | 2969.6 | 2974.3 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `372` | `square-small-48x48x48-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 14 | 2000.0 | 2970.0 | 2764.2 | 2962.6 | 2972.6 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `372` | `square-small-48x48x48-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2973.9 | 2791.4 | 2957.7 | 2974.0 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `373` | `square-small-48x48x48-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2959.1 | 2585.1 | 2956.1 | 2968.5 | 33.85 | 19 | 0 | PASS | `8-11` | 16 |
| `373` | `square-small-48x48x48-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2968.0 | 2588.0 | 2965.3 | 2973.3 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `373` | `square-small-48x48x48-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2965.0 | 2567.1 | 2962.5 | 2972.2 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `373` | `square-small-48x48x48-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2966.7 | 2586.8 | 2960.4 | 2971.3 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `373` | `square-small-48x48x48-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2962.2 | 2566.5 | 2956.5 | 2971.2 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `374` | `square-small-48x48x48-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2953.8 | 2498.4 | 2953.8 | 2966.5 | 32.5 | 62 | 0 | PASS | `8-15` | 16 |
| `374` | `square-small-48x48x48-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2960.5 | 2506.8 | 2957.7 | 2968.3 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `374` | `square-small-48x48x48-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2953.6 | 2514.3 | 2935.7 | 2968.2 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `374` | `square-small-48x48x48-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2953.8 | 2491.6 | 2952.1 | 2968.0 | 32.5 | 63 | 0 | PASS | `8-15` | 16 |
| `374` | `square-small-48x48x48-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2960.9 | 2508.0 | 2954.3 | 2970.5 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `375` | `square-small-48x48x48-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2969.9 | 2790.8 | 2965.5 | 2973.2 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `375` | `square-small-48x48x48-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2965.2 | 2787.5 | 2962.2 | 2969.2 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `375` | `square-small-48x48x48-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2967.4 | 2788.3 | 2965.9 | 2970.2 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `375` | `square-small-48x48x48-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2960.8 | 2726.7 | 2957.8 | 2968.9 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `375` | `square-small-48x48x48-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2968.2 | 2789.6 | 2966.4 | 2971.8 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `376` | `square-small-48x48x48-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2966.4 | 2586.0 | 2962.3 | 2969.9 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `376` | `square-small-48x48x48-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2961.7 | 2585.8 | 2960.5 | 2969.5 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `376` | `square-small-48x48x48-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2961.1 | 2625.3 | 2946.7 | 2968.2 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `376` | `square-small-48x48x48-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2960.2 | 2565.1 | 2956.3 | 2968.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `376` | `square-small-48x48x48-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2963.4 | 2565.9 | 2960.2 | 2970.0 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `377` | `square-small-48x48x48-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2959.5 | 2508.2 | 2958.4 | 2970.8 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `377` | `square-small-48x48x48-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2959.1 | 2507.4 | 2956.2 | 2969.4 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `377` | `square-small-48x48x48-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2957.2 | 2514.1 | 2953.7 | 2967.6 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `377` | `square-small-48x48x48-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2958.4 | 2514.3 | 2952.8 | 2968.2 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `377` | `square-small-48x48x48-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2958.8 | 2505.4 | 2940.6 | 2965.5 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `378` | `square-small-64x64x64-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2969.9 | 2728.2 | 2957.1 | 2970.9 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `378` | `square-small-64x64x64-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2963.9 | 2727.1 | 2960.3 | 2969.4 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `378` | `square-small-64x64x64-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2973.7 | 2791.4 | 2963.7 | 2974.1 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `378` | `square-small-64x64x64-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2967.2 | 2788.9 | 2958.7 | 2971.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `378` | `square-small-64x64x64-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2959.7 | 2724.8 | 2957.4 | 2966.4 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `379` | `square-small-64x64x64-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2964.4 | 2624.9 | 2962.0 | 2967.6 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `379` | `square-small-64x64x64-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2948.3 | 2561.0 | 2947.7 | 2961.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `379` | `square-small-64x64x64-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2961.6 | 2564.5 | 2953.3 | 2967.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `379` | `square-small-64x64x64-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2960.8 | 2564.3 | 2959.5 | 2967.3 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `379` | `square-small-64x64x64-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2962.7 | 2565.1 | 2962.5 | 2968.7 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `380` | `square-small-64x64x64-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2957.7 | 2507.3 | 2954.5 | 2969.2 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `380` | `square-small-64x64x64-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2952.4 | 2490.8 | 2947.8 | 2966.5 | 32.5 | 63 | 0 | PASS | `8-15` | 16 |
| `380` | `square-small-64x64x64-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2950.4 | 2497.8 | 2939.7 | 2965.5 | 32.5 | 62 | 0 | PASS | `8-15` | 16 |
| `380` | `square-small-64x64x64-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2960.5 | 2528.0 | 2938.3 | 2965.5 | 32.5 | 58 | 0 | PASS | `8-15` | 16 |
| `380` | `square-small-64x64x64-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2960.7 | 2498.9 | 2958.1 | 2967.6 | 32.5 | 62 | 0 | PASS | `8-15` | 16 |
| `381` | `square-small-64x64x64-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2964.8 | 2787.3 | 2959.2 | 2969.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `381` | `square-small-64x64x64-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 14 | 2000.0 | 2962.8 | 2760.6 | 2956.8 | 2968.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `381` | `square-small-64x64x64-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2963.2 | 2726.4 | 2960.0 | 2968.5 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `381` | `square-small-64x64x64-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2970.8 | 2729.9 | 2967.0 | 2973.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `381` | `square-small-64x64x64-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2963.7 | 2726.2 | 2962.8 | 2968.3 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `382` | `square-small-64x64x64-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2965.3 | 2583.8 | 2951.8 | 2966.2 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `382` | `square-small-64x64x64-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2961.7 | 2564.4 | 2960.9 | 2967.6 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `382` | `square-small-64x64x64-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2961.1 | 2564.2 | 2960.9 | 2967.2 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `382` | `square-small-64x64x64-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2953.5 | 2563.4 | 2949.7 | 2965.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `382` | `square-small-64x64x64-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2965.3 | 2565.4 | 2958.9 | 2969.2 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `383` | `square-small-64x64x64-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2958.5 | 2521.5 | 2954.3 | 2967.5 | 32.5 | 59 | 0 | PASS | `8-15` | 16 |
| `383` | `square-small-64x64x64-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2954.5 | 2507.1 | 2952.9 | 2968.9 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `383` | `square-small-64x64x64-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2946.4 | 2491.4 | 2943.4 | 2967.7 | 32.5 | 63 | 0 | PASS | `8-15` | 16 |
| `383` | `square-small-64x64x64-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2953.5 | 2512.4 | 2927.9 | 2964.6 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `383` | `square-small-64x64x64-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2000.0 | 2461.8 | 2963.6 | 2969.0 | 32.5 | 67 | 0 | PASS | `8-15` | 16 |
| `384` | `square-small-80x80x80-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2965.3 | 2784.4 | 2948.1 | 2965.4 | 32.0 | 3 | 0 | PASS | `8-9` | 16 |
| `384` | `square-small-80x80x80-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.4 | 2790.7 | 2968.2 | 2973.1 | 32.0 | 3 | 0 | PASS | `8-9` | 16 |
| `384` | `square-small-80x80x80-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2965.9 | 2728.0 | 2964.0 | 2970.7 | 32.0 | 4 | 0 | PASS | `8-9` | 16 |
| `384` | `square-small-80x80x80-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2965.0 | 2727.7 | 2955.7 | 2970.3 | 32.0 | 4 | 0 | PASS | `8-9` | 16 |
| `384` | `square-small-80x80x80-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2972.9 | 2729.4 | 2963.4 | 2972.5 | 32.0 | 4 | 0 | PASS | `8-9` | 16 |
| `385` | `square-small-80x80x80-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2960.8 | 2584.9 | 2953.3 | 2968.1 | 32.0 | 19 | 0 | PASS | `8-11` | 16 |
| `385` | `square-small-80x80x80-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2963.7 | 2607.1 | 2954.5 | 2971.4 | 32.0 | 18 | 0 | PASS | `8-11` | 16 |
| `385` | `square-small-80x80x80-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2953.8 | 2563.1 | 2952.1 | 2965.4 | 32.0 | 20 | 0 | PASS | `8-11` | 16 |
| `385` | `square-small-80x80x80-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2958.5 | 2604.6 | 2957.5 | 2967.3 | 32.0 | 18 | 0 | PASS | `8-11` | 16 |
| `385` | `square-small-80x80x80-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2962.8 | 2587.1 | 2956.7 | 2971.7 | 32.0 | 19 | 0 | PASS | `8-11` | 16 |
| `386` | `square-small-80x80x80-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2954.7 | 2514.7 | 2952.7 | 2968.8 | 32.0 | 60 | 0 | PASS | `8-15` | 16 |
| `386` | `square-small-80x80x80-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2958.1 | 2507.8 | 2958.1 | 2970.1 | 32.0 | 61 | 0 | PASS | `8-15` | 16 |
| `386` | `square-small-80x80x80-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2947.4 | 2535.2 | 2938.1 | 2964.9 | 32.5 | 57 | 0 | PASS | `8-15` | 16 |
| `386` | `square-small-80x80x80-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2958.3 | 2558.5 | 2934.5 | 2966.0 | 32.5 | 54 | 0 | PASS | `8-15` | 16 |
| `386` | `square-small-80x80x80-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2951.1 | 2498.1 | 2951.1 | 2966.0 | 32.5 | 62 | 0 | PASS | `8-15` | 16 |
| `387` | `square-small-80x80x80-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2968.8 | 2788.9 | 2962.8 | 2971.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `387` | `square-small-80x80x80-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2973.8 | 2730.6 | 2959.9 | 2974.1 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `387` | `square-small-80x80x80-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2969.3 | 2786.6 | 2943.1 | 2968.1 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `387` | `square-small-80x80x80-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2966.7 | 2729.3 | 2964.4 | 2972.4 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `387` | `square-small-80x80x80-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2963.3 | 2785.7 | 2959.1 | 2967.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `388` | `square-small-80x80x80-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2960.9 | 2564.9 | 2956.1 | 2968.5 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `388` | `square-small-80x80x80-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2962.1 | 2565.8 | 2962.0 | 2970.0 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `388` | `square-small-80x80x80-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2963.1 | 2605.8 | 2961.6 | 2969.2 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `388` | `square-small-80x80x80-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2961.7 | 2584.8 | 2957.4 | 2967.9 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `388` | `square-small-80x80x80-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2960.6 | 2564.3 | 2959.7 | 2967.4 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `389` | `square-small-80x80x80-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2475.7 | 2958.8 | 2966.6 | 32.5 | 65 | 0 | PASS | `8-15` | 16 |
| `389` | `square-small-80x80x80-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2000.0 | 2462.2 | 2956.5 | 2969.8 | 32.5 | 67 | 0 | PASS | `8-15` | 16 |
| `389` | `square-small-80x80x80-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2951.0 | 2505.4 | 2940.6 | 2965.5 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `389` | `square-small-80x80x80-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2954.4 | 2512.8 | 2934.7 | 2965.3 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `389` | `square-small-80x80x80-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2951.0 | 2513.2 | 2948.3 | 2965.9 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `390` | `square-small-96x96x96-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2970.8 | 2850.4 | 2962.9 | 2971.8 | 32.5 | 2 | 0 | PASS | `8-9` | 16 |
| `390` | `square-small-96x96x96-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.4 | 2729.3 | 2966.1 | 2972.4 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `390` | `square-small-96x96x96-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2967.2 | 2727.6 | 2960.0 | 2970.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `390` | `square-small-96x96x96-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2967.0 | 2727.7 | 2957.9 | 2970.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `390` | `square-small-96x96x96-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2965.4 | 2788.6 | 2963.3 | 2970.6 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `391` | `square-small-96x96x96-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2953.9 | 2604.3 | 2952.7 | 2966.9 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `391` | `square-small-96x96x96-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2972.9 | 2589.1 | 2959.1 | 2975.1 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `391` | `square-small-96x96x96-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2966.4 | 2607.7 | 2956.2 | 2972.3 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `391` | `square-small-96x96x96-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2961.4 | 2584.7 | 2957.5 | 2967.8 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `391` | `square-small-96x96x96-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2959.9 | 2566.2 | 2958.5 | 2970.6 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `392` | `square-small-96x96x96-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2454.0 | 2959.2 | 2968.6 | 32.5 | 68 | 0 | PASS | `8-15` | 16 |
| `392` | `square-small-96x96x96-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2000.0 | 2470.3 | 2958.4 | 2971.0 | 32.875 | 66 | 0 | PASS | `8-15` | 16 |
| `392` | `square-small-96x96x96-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2949.6 | 2550.7 | 2926.9 | 2965.6 | 32.5 | 55 | 0 | PASS | `8-15` | 16 |
| `392` | `square-small-96x96x96-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2960.3 | 2508.2 | 2949.9 | 2970.9 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `392` | `square-small-96x96x96-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2953.3 | 2505.6 | 2953.1 | 2965.9 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `393` | `square-small-96x96x96-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2961.6 | 2786.8 | 2961.1 | 2968.3 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `393` | `square-small-96x96x96-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.0 | 2729.1 | 2966.4 | 2972.1 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `393` | `square-small-96x96x96-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2963.4 | 2786.5 | 2958.2 | 2967.9 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `393` | `square-small-96x96x96-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2966.7 | 2728.1 | 2963.9 | 2970.8 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `393` | `square-small-96x96x96-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2965.3 | 2787.0 | 2962.7 | 2968.6 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `394` | `square-small-96x96x96-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2972.8 | 2588.6 | 2964.0 | 2974.2 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `394` | `square-small-96x96x96-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2960.6 | 2586.0 | 2956.9 | 2969.9 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `394` | `square-small-96x96x96-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2964.1 | 2606.3 | 2959.4 | 2970.1 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `394` | `square-small-96x96x96-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2953.2 | 2582.7 | 2945.3 | 2964.5 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `394` | `square-small-96x96x96-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2961.7 | 2566.6 | 2960.2 | 2971.3 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `395` | `square-small-96x96x96-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2475.5 | 2956.0 | 2966.1 | 32.5 | 65 | 0 | PASS | `8-15` | 16 |
| `395` | `square-small-96x96x96-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2955.5 | 2514.9 | 2948.9 | 2969.3 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `395` | `square-small-96x96x96-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2934.4 | 2505.0 | 2927.6 | 2964.8 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `395` | `square-small-96x96x96-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2954.7 | 2521.6 | 2939.2 | 2967.6 | 32.5 | 59 | 0 | PASS | `8-15` | 16 |
| `395` | `square-small-96x96x96-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2941.3 | 2490.3 | 2940.5 | 2965.6 | 32.5 | 63 | 0 | PASS | `8-15` | 16 |
| `396` | `square-small-112x112x112-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2960.0 | 2725.7 | 2957.2 | 2967.6 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `396` | `square-small-112x112x112-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2966.0 | 2727.0 | 2958.3 | 2969.3 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `396` | `square-small-112x112x112-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2962.8 | 2727.0 | 2961.2 | 2969.4 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `396` | `square-small-112x112x112-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2967.6 | 2728.7 | 2960.3 | 2971.6 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `396` | `square-small-112x112x112-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2964.1 | 2727.3 | 2958.6 | 2969.7 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `397` | `square-small-112x112x112-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2961.8 | 2584.8 | 2952.9 | 2967.9 | 32.0 | 19 | 0 | PASS | `8-11` | 16 |
| `397` | `square-small-112x112x112-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2961.6 | 2586.7 | 2951.7 | 2971.0 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `397` | `square-small-112x112x112-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2961.6 | 2605.6 | 2951.0 | 2968.9 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `397` | `square-small-112x112x112-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2964.9 | 2585.5 | 2959.2 | 2969.1 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `397` | `square-small-112x112x112-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2966.1 | 2567.1 | 2961.8 | 2972.1 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `398` | `square-small-112x112x112-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2958.5 | 2498.8 | 2958.4 | 2967.4 | 32.5 | 62 | 0 | PASS | `8-15` | 16 |
| `398` | `square-small-112x112x112-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2000.0 | 2477.6 | 2956.4 | 2970.3 | 33.5 | 65 | 0 | PASS | `8-15` | 16 |
| `398` | `square-small-112x112x112-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2958.1 | 2520.8 | 2907.2 | 2966.2 | 32.625 | 59 | 0 | PASS | `8-15` | 16 |
| `398` | `square-small-112x112x112-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2949.5 | 2527.9 | 2918.5 | 2965.4 | 32.5 | 58 | 0 | PASS | `8-15` | 16 |
| `398` | `square-small-112x112x112-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2478.2 | 2483.2 | 2956.5 | 2966.3 | 32.5 | 64 | 0 | PASS | `8-15` | 16 |
| `399` | `square-small-112x112x112-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2964.5 | 2726.9 | 2964.0 | 2969.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `399` | `square-small-112x112x112-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2970.2 | 2729.2 | 2967.6 | 2972.3 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `399` | `square-small-112x112x112-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2967.1 | 2788.0 | 2957.9 | 2969.8 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `399` | `square-small-112x112x112-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2968.5 | 2728.8 | 2959.8 | 2971.8 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `399` | `square-small-112x112x112-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2971.0 | 2790.2 | 2962.6 | 2972.6 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `400` | `square-small-112x112x112-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2961.0 | 2584.2 | 2954.8 | 2967.0 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `400` | `square-small-112x112x112-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2960.4 | 2606.7 | 2952.6 | 2970.8 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `400` | `square-small-112x112x112-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2962.2 | 2605.3 | 2935.2 | 2968.5 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `400` | `square-small-112x112x112-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2965.6 | 2586.7 | 2964.4 | 2971.0 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `400` | `square-small-112x112x112-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2949.5 | 2562.6 | 2946.7 | 2964.4 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `401` | `square-small-112x112x112-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2460.8 | 2956.8 | 2967.0 | 32.5 | 67 | 0 | PASS | `8-15` | 16 |
| `401` | `square-small-112x112x112-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2000.0 | 2469.6 | 2958.1 | 2969.5 | 32.75 | 66 | 0 | PASS | `8-15` | 16 |
| `401` | `square-small-112x112x112-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2928.9 | 2513.2 | 2913.5 | 2966.0 | 32.625 | 60 | 0 | PASS | `8-15` | 16 |
| `401` | `square-small-112x112x112-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2949.8 | 2506.5 | 2936.2 | 2967.6 | 32.5 | 61 | 0 | PASS | `8-15` | 16 |
| `401` | `square-small-112x112x112-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2959.4 | 2522.4 | 2945.0 | 2969.2 | 32.5 | 59 | 0 | PASS | `8-15` | 16 |
| `402` | `square-small-128x128x128-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2965.9 | 2788.1 | 2961.6 | 2969.9 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `402` | `square-small-128x128x128-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2972.6 | 2791.4 | 2963.0 | 2974.1 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `402` | `square-small-128x128x128-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2963.0 | 2786.2 | 2959.5 | 2967.7 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `402` | `square-small-128x128x128-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2971.7 | 2730.0 | 2964.9 | 2973.3 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `402` | `square-small-128x128x128-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2965.7 | 2727.1 | 2960.7 | 2969.4 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `403` | `square-small-128x128x128-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2959.9 | 2564.5 | 2955.7 | 2967.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `403` | `square-small-128x128x128-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2968.4 | 2628.5 | 2960.7 | 2973.2 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `403` | `square-small-128x128x128-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2963.0 | 2604.4 | 2925.9 | 2967.0 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `403` | `square-small-128x128x128-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2961.1 | 2584.9 | 2953.3 | 2968.1 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `403` | `square-small-128x128x128-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2960.6 | 2566.1 | 2958.1 | 2970.4 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `404` | `square-small-128x128x128-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2453.0 | 2955.3 | 2966.4 | 32.75 | 68 | 0 | PASS | `8-15` | 16 |
| `404` | `square-small-128x128x128-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2957.4 | 2500.6 | 2956.1 | 2970.8 | 33.0 | 62 | 0 | PASS | `8-15` | 16 |
| `404` | `square-small-128x128x128-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2956.1 | 2550.9 | 2946.0 | 2966.0 | 32.75 | 55 | 0 | PASS | `8-15` | 16 |
| `404` | `square-small-128x128x128-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2961.0 | 2537.7 | 2945.0 | 2969.3 | 32.5 | 57 | 0 | PASS | `8-15` | 16 |
| `404` | `square-small-128x128x128-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2000.0 | 2475.9 | 2948.1 | 2966.9 | 32.625 | 65 | 0 | PASS | `8-15` | 16 |
| `405` | `square-small-128x128x128-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2964.7 | 2726.7 | 2960.8 | 2969.0 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `405` | `square-small-128x128x128-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2964.0 | 2725.9 | 2960.3 | 2967.9 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `405` | `square-small-128x128x128-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2968.5 | 2787.4 | 2960.6 | 2969.1 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `405` | `square-small-128x128x128-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2967.4 | 2727.7 | 2961.7 | 2970.3 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `405` | `square-small-128x128x128-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2966.0 | 2728.2 | 2962.0 | 2970.9 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `406` | `square-small-128x128x128-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2956.2 | 2563.8 | 2953.1 | 2966.5 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `406` | `square-small-128x128x128-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2961.4 | 2587.3 | 2951.9 | 2972.1 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `406` | `square-small-128x128x128-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2962.1 | 2604.9 | 2955.7 | 2967.8 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `406` | `square-small-128x128x128-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2964.8 | 2585.4 | 2960.8 | 2968.9 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `406` | `square-small-128x128x128-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2965.3 | 2566.1 | 2958.8 | 2970.5 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `407` | `square-small-128x128x128-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2467.2 | 2928.5 | 2964.5 | 32.75 | 66 | 0 | PASS | `8-15` | 16 |
| `407` | `square-small-128x128x128-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2959.6 | 2516.2 | 2953.3 | 2971.8 | 33.75 | 60 | 0 | PASS | `8-15` | 16 |
| `407` | `square-small-128x128x128-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2950.9 | 2535.9 | 2916.7 | 2966.1 | 32.875 | 57 | 0 | PASS | `8-15` | 16 |
| `407` | `square-small-128x128x128-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2944.9 | 2513.3 | 2923.2 | 2966.3 | 33.125 | 60 | 0 | PASS | `8-15` | 16 |
| `407` | `square-small-128x128x128-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2945.7 | 2490.5 | 2945.7 | 2965.8 | 32.75 | 63 | 0 | PASS | `8-15` | 16 |
| `408` | `square-small-144x144x144-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2971.4 | 2729.6 | 2965.5 | 2972.8 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `408` | `square-small-144x144x144-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2962.7 | 2726.5 | 2961.0 | 2968.6 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `408` | `square-small-144x144x144-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2964.2 | 2786.6 | 2960.8 | 2968.1 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `408` | `square-small-144x144x144-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2967.7 | 2788.9 | 2960.5 | 2971.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `408` | `square-small-144x144x144-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2968.2 | 2728.0 | 2963.6 | 2970.7 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `409` | `square-small-144x144x144-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2962.4 | 2565.2 | 2961.6 | 2968.9 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `409` | `square-small-144x144x144-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 52 | 2000.0 | 2966.1 | 2596.6 | 2942.1 | 2969.5 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `409` | `square-small-144x144x144-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2963.0 | 2604.8 | 2955.6 | 2967.6 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `409` | `square-small-144x144x144-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2959.8 | 2584.8 | 2947.0 | 2968.0 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `409` | `square-small-144x144x144-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2966.6 | 2586.8 | 2954.4 | 2971.3 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `410` | `square-small-144x144x144-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2901.8 | 2495.8 | 2901.7 | 2961.5 | 32.375 | 62 | 0 | PASS | `8-15` | 16 |
| `410` | `square-small-144x144x144-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2954.2 | 2545.9 | 2942.2 | 2970.6 | 33.375 | 56 | 0 | PASS | `8-15` | 16 |
| `410` | `square-small-144x144x144-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2941.2 | 2492.4 | 2930.3 | 2969.6 | 32.875 | 63 | 0 | PASS | `8-15` | 16 |
| `410` | `square-small-144x144x144-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2951.2 | 2529.3 | 2940.6 | 2967.9 | 32.625 | 58 | 0 | PASS | `8-15` | 16 |
| `410` | `square-small-144x144x144-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2961.8 | 2522.1 | 2957.3 | 2972.6 | 33.125 | 63 | 0 | PASS | `8-15` | 16 |
| `411` | `square-small-144x144x144-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2974.5 | 2851.6 | 2958.3 | 2973.2 | 32.5 | 2 | 0 | PASS | `8-9` | 16 |
| `411` | `square-small-144x144x144-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2959.4 | 2724.4 | 2952.3 | 2965.9 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `411` | `square-small-144x144x144-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2963.4 | 2726.0 | 2959.5 | 2968.1 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `411` | `square-small-144x144x144-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2974.7 | 2790.8 | 2959.1 | 2973.2 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `411` | `square-small-144x144x144-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2964.5 | 2726.6 | 2955.7 | 2968.8 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `412` | `square-small-144x144x144-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2953.2 | 2563.9 | 2941.2 | 2966.7 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `412` | `square-small-144x144x144-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2963.2 | 2627.2 | 2959.4 | 2971.2 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `412` | `square-small-144x144x144-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2964.9 | 2626.7 | 2949.4 | 2970.3 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `412` | `square-small-144x144x144-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2955.5 | 2564.6 | 2950.7 | 2967.9 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `412` | `square-small-144x144x144-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2962.9 | 2585.8 | 2951.5 | 2969.5 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `413` | `square-small-144x144x144-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2960.8 | 2519.6 | 2938.6 | 2968.0 | 33.125 | 63 | 0 | PASS | `8-15` | 16 |
| `413` | `square-small-144x144x144-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2961.5 | 2545.8 | 2954.7 | 2970.3 | 33.5 | 56 | 0 | PASS | `8-15` | 16 |
| `413` | `square-small-144x144x144-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2959.3 | 2531.1 | 2953.6 | 2976.0 | 32.5 | 62 | 0 | PASS | `8-15` | 16 |
| `413` | `square-small-144x144x144-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2954.2 | 2543.3 | 2950.9 | 2965.9 | 33.0 | 56 | 0 | PASS | `8-15` | 16 |
| `413` | `square-small-144x144x144-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2000.0 | 2475.7 | 2957.4 | 2966.5 | 33.125 | 65 | 0 | PASS | `8-15` | 16 |
| `414` | `square-small-160x160x160-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2969.3 | 2789.8 | 2963.0 | 2972.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `414` | `square-small-160x160x160-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.7 | 2787.7 | 2955.7 | 2969.5 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `414` | `square-small-160x160x160-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2961.5 | 2725.5 | 2958.5 | 2967.3 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `414` | `square-small-160x160x160-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2972.9 | 2728.3 | 2958.8 | 2971.1 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `414` | `square-small-160x160x160-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2965.3 | 2727.9 | 2961.8 | 2970.5 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `415` | `square-small-160x160x160-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2965.2 | 2566.8 | 2963.1 | 2971.6 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `415` | `square-small-160x160x160-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2966.4 | 2608.1 | 2959.9 | 2973.0 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `415` | `square-small-160x160x160-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2952.3 | 2603.7 | 2935.2 | 2965.9 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `415` | `square-small-160x160x160-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2954.5 | 2565.0 | 2951.0 | 2968.6 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `415` | `square-small-160x160x160-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2962.2 | 2566.6 | 2956.2 | 2971.4 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `416` | `square-small-160x160x160-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2956.6 | 2535.9 | 2939.9 | 2971.7 | 33.625 | 61 | 0 | PASS | `8-15` | 16 |
| `416` | `square-small-160x160x160-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2958.8 | 2522.4 | 2956.4 | 2973.2 | 34.0 | 63 | 0 | PASS | `8-15` | 16 |
| `416` | `square-small-160x160x160-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2948.8 | 2526.1 | 2902.8 | 2966.9 | 33.625 | 62 | 0 | PASS | `8-15` | 16 |
| `416` | `square-small-160x160x160-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 136 | 2000.0 | 2944.8 | 2533.7 | 2930.6 | 2967.8 | 33.5 | 61 | 0 | PASS | `8-15` | 16 |
| `416` | `square-small-160x160x160-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2958.7 | 2528.5 | 2953.7 | 2971.2 | 33.75 | 62 | 0 | PASS | `8-15` | 16 |
| `417` | `square-small-160x160x160-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2969.9 | 2788.8 | 2963.7 | 2970.8 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `417` | `square-small-160x160x160-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.7 | 2729.2 | 2961.3 | 2972.2 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `417` | `square-small-160x160x160-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2965.3 | 2786.9 | 2960.3 | 2968.4 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `417` | `square-small-160x160x160-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2964.7 | 2726.9 | 2957.5 | 2969.2 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `417` | `square-small-160x160x160-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2969.3 | 2789.4 | 2962.4 | 2971.5 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `418` | `square-small-160x160x160-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2962.5 | 2585.6 | 2953.2 | 2969.3 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `418` | `square-small-160x160x160-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2966.6 | 2566.8 | 2965.4 | 2971.7 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `418` | `square-small-160x160x160-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2960.0 | 2606.0 | 2953.8 | 2969.6 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `418` | `square-small-160x160x160-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2967.6 | 2586.6 | 2961.4 | 2970.9 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `418` | `square-small-160x160x160-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2966.6 | 2567.3 | 2964.8 | 2972.4 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `419` | `square-small-160x160x160-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2956.3 | 2499.1 | 2953.0 | 2969.6 | 33.625 | 66 | 0 | PASS | `8-15` | 16 |
| `419` | `square-small-160x160x160-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2951.1 | 2519.8 | 2949.5 | 2968.4 | 34.125 | 63 | 0 | PASS | `8-15` | 16 |
| `419` | `square-small-160x160x160-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2960.2 | 2499.0 | 2958.5 | 2969.6 | 33.25 | 66 | 0 | PASS | `8-15` | 16 |
| `419` | `square-small-160x160x160-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2954.3 | 2544.3 | 2940.0 | 2967.6 | 33.125 | 56 | 0 | PASS | `8-15` | 16 |
| `419` | `square-small-160x160x160-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2957.1 | 2490.4 | 2957.1 | 2966.6 | 33.75 | 67 | 0 | PASS | `8-15` | 16 |
| `420` | `square-small-176x176x176-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2967.3 | 2787.8 | 2961.6 | 2969.5 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `420` | `square-small-176x176x176-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2972.2 | 2730.6 | 2966.5 | 2974.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `420` | `square-small-176x176x176-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2965.2 | 2727.1 | 2960.2 | 2969.5 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `420` | `square-small-176x176x176-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2970.5 | 2729.1 | 2962.0 | 2972.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `420` | `square-small-176x176x176-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2961.9 | 2726.1 | 2959.2 | 2968.1 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `421` | `square-small-176x176x176-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2963.6 | 2625.0 | 2935.6 | 2967.7 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `421` | `square-small-176x176x176-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 52 | 2000.0 | 2963.3 | 2616.8 | 2957.1 | 2972.0 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `421` | `square-small-176x176x176-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 52 | 2000.0 | 2957.3 | 2594.0 | 2926.0 | 2965.2 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `421` | `square-small-176x176x176-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 52 | 2000.0 | 2970.4 | 2597.8 | 2939.9 | 2971.5 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `421` | `square-small-176x176x176-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 52 | 2000.0 | 2960.6 | 2595.9 | 2945.3 | 2968.3 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `422` | `square-small-176x176x176-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2000.0 | 2478.9 | 2946.6 | 2972.1 | 33.75 | 69 | 0 | PASS | `8-15` | 16 |
| `422` | `square-small-176x176x176-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2956.9 | 2499.6 | 2951.4 | 2970.7 | 34.125 | 66 | 0 | PASS | `8-15` | 16 |
| `422` | `square-small-176x176x176-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2953.2 | 2498.0 | 2951.0 | 2967.6 | 33.75 | 66 | 0 | PASS | `8-15` | 16 |
| `422` | `square-small-176x176x176-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 136 | 2000.0 | 2951.6 | 2519.6 | 2930.6 | 2967.9 | 33.625 | 63 | 0 | PASS | `8-15` | 16 |
| `422` | `square-small-176x176x176-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2942.9 | 2511.7 | 2932.5 | 2966.6 | 33.875 | 64 | 0 | PASS | `8-15` | 16 |
| `423` | `square-small-176x176x176-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2968.3 | 2787.9 | 2961.0 | 2969.7 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `423` | `square-small-176x176x176-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2970.8 | 2790.3 | 2952.3 | 2972.7 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `423` | `square-small-176x176x176-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2962.1 | 2725.9 | 2958.7 | 2967.8 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `423` | `square-small-176x176x176-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2972.9 | 2791.1 | 2961.2 | 2973.7 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `423` | `square-small-176x176x176-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2963.6 | 2787.4 | 2960.4 | 2969.1 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `424` | `square-small-176x176x176-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 52 | 2000.0 | 2964.3 | 2598.5 | 2962.0 | 2972.5 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `424` | `square-small-176x176x176-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2965.5 | 2567.6 | 2961.7 | 2973.0 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `424` | `square-small-176x176x176-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 52 | 2000.0 | 2951.6 | 2594.9 | 2949.4 | 2966.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `424` | `square-small-176x176x176-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2968.9 | 2605.9 | 2937.2 | 2969.4 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `424` | `square-small-176x176x176-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 52 | 2000.0 | 2964.9 | 2597.9 | 2956.6 | 2971.6 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `425` | `square-small-176x176x176-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2955.8 | 2526.5 | 2946.2 | 2967.6 | 33.875 | 62 | 0 | PASS | `8-15` | 16 |
| `425` | `square-small-176x176x176-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2905.7 | 2494.6 | 2905.7 | 2961.0 | 34.75 | 66 | 0 | PASS | `8-15` | 16 |
| `425` | `square-small-176x176x176-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2959.1 | 2500.4 | 2957.0 | 2972.1 | 34.375 | 66 | 0 | PASS | `8-15` | 16 |
| `425` | `square-small-176x176x176-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 136 | 2000.0 | 2961.4 | 2542.4 | 2938.9 | 2970.7 | 33.5 | 60 | 0 | PASS | `8-15` | 16 |
| `425` | `square-small-176x176x176-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2958.1 | 2513.1 | 2956.6 | 2969.1 | 34.0 | 64 | 0 | PASS | `8-15` | 16 |
| `426` | `square-small-192x192x192-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2963.9 | 2727.2 | 2963.2 | 2969.6 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `426` | `square-small-192x192x192-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 18 | 2000.0 | 2969.8 | 2703.3 | 2963.9 | 2973.8 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `426` | `square-small-192x192x192-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2963.3 | 2726.9 | 2961.5 | 2969.2 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `426` | `square-small-192x192x192-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 18 | 2000.0 | 2968.1 | 2702.1 | 2959.4 | 2972.2 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `426` | `square-small-192x192x192-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2964.1 | 2727.8 | 2961.0 | 2970.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `427` | `square-small-192x192x192-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 52 | 2000.0 | 2961.8 | 2596.4 | 2961.1 | 2969.2 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `427` | `square-small-192x192x192-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 52 | 2000.0 | 2960.9 | 2597.1 | 2949.9 | 2970.2 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `427` | `square-small-192x192x192-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 52 | 2000.0 | 2939.4 | 2539.8 | 2939.4 | 2968.0 | 33.85 | 23 | 0 | PASS | `8-11` | 16 |
| `427` | `square-small-192x192x192-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 52 | 2000.0 | 2961.8 | 2596.2 | 2952.9 | 2968.9 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `427` | `square-small-192x192x192-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 52 | 2000.0 | 2970.1 | 2619.4 | 2965.4 | 2976.0 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `428` | `square-small-192x192x192-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2962.0 | 2506.8 | 2955.0 | 2970.8 | 33.625 | 65 | 0 | PASS | `8-15` | 16 |
| `428` | `square-small-192x192x192-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2960.5 | 2550.3 | 2947.8 | 2971.9 | 34.625 | 59 | 0 | PASS | `8-15` | 16 |
| `428` | `square-small-192x192x192-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2000.0 | 2456.9 | 2961.0 | 2971.0 | 33.5 | 72 | 0 | PASS | `8-15` | 16 |
| `428` | `square-small-192x192x192-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 136 | 2000.0 | 2000.0 | 2447.5 | 2951.7 | 2966.1 | 33.375 | 73 | 0 | PASS | `8-15` | 16 |
| `428` | `square-small-192x192x192-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2475.0 | 2485.5 | 2950.0 | 2971.0 | 33.5 | 68 | 0 | PASS | `8-15` | 16 |
| `429` | `square-small-192x192x192-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2973.0 | 2790.5 | 2962.3 | 2973.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `429` | `square-small-192x192x192-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 18 | 2000.0 | 2972.4 | 2757.5 | 2955.2 | 2973.9 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `429` | `square-small-192x192x192-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2959.5 | 2724.1 | 2955.9 | 2965.5 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `429` | `square-small-192x192x192-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2966.7 | 2727.6 | 2961.1 | 2970.1 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `429` | `square-small-192x192x192-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 18 | 2000.0 | 2963.1 | 2753.0 | 2959.9 | 2968.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `430` | `square-small-192x192x192-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 52 | 2000.0 | 2962.5 | 2615.0 | 2960.1 | 2969.1 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `430` | `square-small-192x192x192-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 52 | 2000.0 | 2961.5 | 2598.6 | 2958.1 | 2972.7 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `430` | `square-small-192x192x192-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 52 | 2000.0 | 2966.4 | 2561.9 | 2962.2 | 2974.0 | 32.5 | 22 | 0 | PASS | `8-11` | 16 |
| `430` | `square-small-192x192x192-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 52 | 2000.0 | 2962.6 | 2577.1 | 2947.7 | 2968.1 | 32.5 | 21 | 0 | PASS | `8-11` | 16 |
| `430` | `square-small-192x192x192-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 52 | 2000.0 | 2957.4 | 2597.9 | 2954.9 | 2971.6 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `431` | `square-small-192x192x192-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2950.3 | 2491.5 | 2950.3 | 2968.7 | 33.75 | 67 | 0 | PASS | `8-15` | 16 |
| `431` | `square-small-192x192x192-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2956.1 | 2493.3 | 2956.1 | 2972.4 | 34.125 | 67 | 0 | PASS | `8-15` | 16 |
| `431` | `square-small-192x192x192-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2953.4 | 2548.8 | 2941.7 | 2969.3 | 33.625 | 59 | 0 | PASS | `8-15` | 16 |
| `431` | `square-small-192x192x192-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 136 | 2000.0 | 2000.0 | 2478.1 | 2954.9 | 2970.4 | 33.375 | 69 | 0 | PASS | `8-15` | 16 |
| `431` | `square-small-192x192x192-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2962.1 | 2513.2 | 2955.6 | 2969.4 | 33.625 | 64 | 0 | PASS | `8-15` | 16 |
| `432` | `square-cliff-448x448x448-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2964.5 | 2727.0 | 2960.2 | 2969.4 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `432` | `square-cliff-448x448x448-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2963.7 | 2777.1 | 2961.1 | 2971.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `432` | `square-cliff-448x448x448-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2961.5 | 2774.3 | 2959.2 | 2967.9 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `432` | `square-cliff-448x448x448-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2973.5 | 2778.6 | 2961.9 | 2973.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `432` | `square-cliff-448x448x448-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2962.2 | 2726.2 | 2954.9 | 2968.3 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `433` | `square-cliff-448x448x448-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2961.7 | 2580.8 | 2944.8 | 2968.0 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `433` | `square-cliff-448x448x448-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2962.1 | 2581.6 | 2951.0 | 2969.4 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `433` | `square-cliff-448x448x448-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2957.2 | 2595.4 | 2950.8 | 2965.5 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `433` | `square-cliff-448x448x448-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2961.1 | 2564.3 | 2951.6 | 2967.3 | 33.0 | 25 | 0 | PASS | `8-11` | 16 |
| `433` | `square-cliff-448x448x448-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2959.7 | 2581.8 | 2952.4 | 2969.7 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `434` | `square-cliff-448x448x448-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 160 | 2000.0 | 2957.9 | 2502.4 | 2952.3 | 2968.4 | 34.875 | 77 | 0 | PASS | `8-15` | 16 |
| `434` | `square-cliff-448x448x448-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2960.5 | 2510.3 | 2951.8 | 2971.9 | 34.875 | 76 | 0 | PASS | `8-15` | 16 |
| `434` | `square-cliff-448x448x448-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2954.6 | 2513.7 | 2936.4 | 2966.9 | 34.75 | 75 | 0 | PASS | `8-15` | 16 |
| `434` | `square-cliff-448x448x448-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 160 | 2000.0 | 2953.5 | 2561.2 | 2937.3 | 2965.5 | 34.5 | 67 | 0 | PASS | `8-15` | 16 |
| `434` | `square-cliff-448x448x448-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2960.5 | 2533.4 | 2952.3 | 2969.8 | 35.125 | 72 | 0 | PASS | `8-15` | 16 |
| `435` | `square-cliff-448x448x448-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2959.1 | 2773.1 | 2957.7 | 2966.4 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `435` | `square-cliff-448x448x448-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2969.0 | 2728.9 | 2960.2 | 2971.9 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `435` | `square-cliff-448x448x448-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2972.2 | 2778.4 | 2967.0 | 2973.0 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `435` | `square-cliff-448x448x448-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2972.4 | 2729.8 | 2963.9 | 2973.0 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `435` | `square-cliff-448x448x448-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2970.1 | 2727.5 | 2955.1 | 2970.0 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `436` | `square-cliff-448x448x448-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2967.6 | 2581.8 | 2957.5 | 2969.6 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `436` | `square-cliff-448x448x448-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2964.6 | 2566.7 | 2960.0 | 2971.4 | 33.0 | 25 | 0 | PASS | `8-11` | 16 |
| `436` | `square-cliff-448x448x448-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2961.8 | 2597.7 | 2933.8 | 2969.2 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `436` | `square-cliff-448x448x448-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2962.6 | 2581.7 | 2961.0 | 2969.5 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `436` | `square-cliff-448x448x448-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2941.1 | 2560.7 | 2936.1 | 2961.2 | 33.0 | 25 | 0 | PASS | `8-11` | 16 |
| `437` | `square-cliff-448x448x448-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 160 | 2000.0 | 2950.3 | 2488.4 | 2950.2 | 2964.7 | 35.375 | 79 | 0 | PASS | `8-15` | 16 |
| `437` | `square-cliff-448x448x448-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2961.9 | 2529.2 | 2945.2 | 2973.2 | 35.625 | 73 | 0 | PASS | `8-15` | 16 |
| `437` | `square-cliff-448x448x448-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2957.8 | 2520.8 | 2942.3 | 2969.0 | 35.0 | 74 | 0 | PASS | `8-15` | 16 |
| `437` | `square-cliff-448x448x448-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 160 | 2000.0 | 2951.6 | 2495.9 | 2941.9 | 2967.5 | 34.875 | 78 | 0 | PASS | `8-15` | 16 |
| `437` | `square-cliff-448x448x448-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2954.9 | 2538.1 | 2950.3 | 2967.4 | 35.75 | 71 | 0 | PASS | `8-15` | 16 |
| `438` | `square-cliff-480x480x480-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2970.7 | 2777.2 | 2958.4 | 2971.5 | 33.5 | 4 | 0 | PASS | `8-9` | 16 |
| `438` | `square-cliff-480x480x480-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2964.4 | 2727.7 | 2959.2 | 2970.3 | 33.5 | 5 | 0 | PASS | `8-9` | 16 |
| `438` | `square-cliff-480x480x480-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2962.7 | 2774.6 | 2960.5 | 2968.3 | 33.5 | 4 | 0 | PASS | `8-9` | 16 |
| `438` | `square-cliff-480x480x480-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2968.4 | 2777.8 | 2961.6 | 2972.2 | 33.5 | 4 | 0 | PASS | `8-9` | 16 |
| `438` | `square-cliff-480x480x480-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2961.4 | 2727.2 | 2961.1 | 2969.7 | 33.5 | 5 | 0 | PASS | `8-9` | 16 |
| `439` | `square-cliff-480x480x480-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2968.1 | 2565.9 | 2960.4 | 2970.1 | 33.0 | 25 | 0 | PASS | `8-11` | 16 |
| `439` | `square-cliff-480x480x480-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2962.9 | 2582.1 | 2958.0 | 2970.1 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `439` | `square-cliff-480x480x480-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2958.1 | 2611.2 | 2942.9 | 2965.1 | 33.5 | 22 | 0 | PASS | `8-11` | 16 |
| `439` | `square-cliff-480x480x480-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2964.5 | 2581.6 | 2960.2 | 2969.3 | 33.5 | 24 | 0 | PASS | `8-11` | 16 |
| `439` | `square-cliff-480x480x480-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2962.9 | 2581.7 | 2944.0 | 2969.5 | 33.5 | 24 | 0 | PASS | `8-11` | 16 |
| `440` | `square-cliff-480x480x480-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 160 | 2000.0 | 2954.8 | 2495.7 | 2954.6 | 2967.1 | 35.625 | 78 | 0 | PASS | `8-15` | 16 |
| `440` | `square-cliff-480x480x480-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2960.4 | 2550.9 | 2945.4 | 2968.6 | 36.125 | 69 | 0 | PASS | `8-15` | 16 |
| `440` | `square-cliff-480x480x480-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2958.6 | 2568.5 | 2911.2 | 2967.6 | 35.875 | 66 | 0 | PASS | `8-15` | 16 |
| `440` | `square-cliff-480x480x480-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 160 | 2000.0 | 2956.9 | 2519.9 | 2924.8 | 2978.6 | 34.125 | 75 | 0 | PASS | `8-15` | 16 |
| `440` | `square-cliff-480x480x480-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2947.8 | 2490.1 | 2947.8 | 2968.2 | 35.5 | 79 | 0 | PASS | `8-15` | 16 |
| `441` | `square-cliff-480x480x480-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2970.1 | 2729.3 | 2960.4 | 2972.3 | 33.5 | 5 | 0 | PASS | `8-9` | 16 |
| `441` | `square-cliff-480x480x480-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2960.7 | 2726.4 | 2959.4 | 2968.5 | 33.5 | 5 | 0 | PASS | `8-9` | 16 |
| `441` | `square-cliff-480x480x480-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2961.2 | 2727.0 | 2960.9 | 2969.4 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `441` | `square-cliff-480x480x480-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2962.3 | 2728.0 | 2961.0 | 2970.6 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `441` | `square-cliff-480x480x480-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2968.7 | 2776.1 | 2960.6 | 2970.2 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `442` | `square-cliff-480x480x480-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2963.1 | 2581.4 | 2954.1 | 2969.0 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `442` | `square-cliff-480x480x480-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2969.3 | 2584.4 | 2968.7 | 2974.0 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `442` | `square-cliff-480x480x480-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2962.0 | 2597.8 | 2955.5 | 2969.4 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `442` | `square-cliff-480x480x480-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2963.5 | 2581.9 | 2958.4 | 2969.9 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `442` | `square-cliff-480x480x480-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2962.5 | 2597.9 | 2959.3 | 2969.6 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `443` | `square-cliff-480x480x480-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 160 | 2000.0 | 2000.0 | 2464.6 | 2955.1 | 2965.5 | 35.125 | 83 | 0 | PASS | `8-15` | 16 |
| `443` | `square-cliff-480x480x480-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2477.1 | 2484.2 | 2954.2 | 2968.3 | 35.5 | 80 | 0 | PASS | `8-15` | 16 |
| `443` | `square-cliff-480x480x480-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2963.8 | 2593.1 | 2918.4 | 2968.4 | 34.75 | 62 | 0 | PASS | `8-15` | 16 |
| `443` | `square-cliff-480x480x480-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 160 | 2000.0 | 2949.7 | 2520.2 | 2936.8 | 2967.8 | 34.875 | 74 | 0 | PASS | `8-15` | 16 |
| `443` | `square-cliff-480x480x480-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2000.0 | 2477.1 | 2960.1 | 2966.2 | 35.625 | 81 | 0 | PASS | `8-15` | 16 |
| `444` | `square-cliff-512x512x512-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2972.2 | 2825.0 | 2957.4 | 2970.6 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `444` | `square-cliff-512x512x512-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2968.4 | 2777.8 | 2960.1 | 2972.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `444` | `square-cliff-512x512x512-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2970.9 | 2778.3 | 2963.5 | 2972.8 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `444` | `square-cliff-512x512x512-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2970.1 | 2777.1 | 2960.0 | 2971.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `444` | `square-cliff-512x512x512-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2967.9 | 2775.4 | 2959.8 | 2969.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `445` | `square-cliff-512x512x512-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2965.5 | 2598.2 | 2952.6 | 2970.0 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `445` | `square-cliff-512x512x512-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2964.8 | 2583.9 | 2955.8 | 2973.1 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `445` | `square-cliff-512x512x512-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2962.4 | 2597.2 | 2957.1 | 2968.5 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `445` | `square-cliff-512x512x512-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2959.8 | 2597.1 | 2944.3 | 2968.2 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `445` | `square-cliff-512x512x512-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2963.5 | 2566.9 | 2959.6 | 2971.8 | 33.0 | 25 | 0 | PASS | `8-11` | 16 |
| `446` | `square-cliff-512x512x512-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 160 | 2000.0 | 2000.0 | 2454.2 | 2958.4 | 2969.0 | 35.0 | 85 | 0 | PASS | `8-15` | 16 |
| `446` | `square-cliff-512x512x512-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2951.8 | 2514.3 | 2946.1 | 2968.1 | 35.375 | 75 | 0 | PASS | `8-15` | 16 |
| `446` | `square-cliff-512x512x512-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2957.8 | 2556.9 | 2921.9 | 2968.5 | 34.75 | 68 | 0 | PASS | `8-15` | 16 |
| `446` | `square-cliff-512x512x512-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 160 | 2000.0 | 2957.2 | 2551.8 | 2932.7 | 2970.3 | 34.75 | 69 | 0 | PASS | `8-15` | 16 |
| `446` | `square-cliff-512x512x512-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2958.4 | 2508.3 | 2942.3 | 2968.2 | 35.25 | 76 | 0 | PASS | `8-15` | 16 |
| `447` | `square-cliff-512x512x512-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2968.7 | 2776.7 | 2960.0 | 2970.9 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `447` | `square-cliff-512x512x512-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2970.9 | 2777.8 | 2952.8 | 2972.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `447` | `square-cliff-512x512x512-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2962.3 | 2725.0 | 2954.4 | 2966.7 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `447` | `square-cliff-512x512x512-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2972.7 | 2778.4 | 2953.6 | 2973.0 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `447` | `square-cliff-512x512x512-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2970.3 | 2727.5 | 2956.3 | 2970.0 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `448` | `square-cliff-512x512x512-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2954.4 | 2578.5 | 2936.1 | 2964.2 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `448` | `square-cliff-512x512x512-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2965.3 | 2612.8 | 2932.8 | 2967.6 | 33.0 | 22 | 0 | PASS | `8-11` | 16 |
| `448` | `square-cliff-512x512x512-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2956.3 | 2644.4 | 2935.4 | 2966.6 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `448` | `square-cliff-512x512x512-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2957.6 | 2594.9 | 2943.1 | 2964.7 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `448` | `square-cliff-512x512x512-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2961.0 | 2630.9 | 2957.0 | 2970.6 | 33.0 | 21 | 0 | PASS | `8-11` | 16 |
| `449` | `square-cliff-512x512x512-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 160 | 2000.0 | 2945.2 | 2498.0 | 2945.2 | 2971.6 | 34.0 | 78 | 0 | PASS | `8-15` | 16 |
| `449` | `square-cliff-512x512x512-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2957.8 | 2504.5 | 2943.5 | 2972.5 | 34.75 | 77 | 0 | PASS | `8-15` | 16 |
| `449` | `square-cliff-512x512x512-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 168 | 2000.0 | 2890.9 | 2493.1 | 2890.9 | 2963.2 | 34.25 | 82 | 0 | PASS | `8-15` | 16 |
| `449` | `square-cliff-512x512x512-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 160 | 2000.0 | 2956.0 | 2516.3 | 2955.1 | 2971.9 | 34.125 | 75 | 0 | PASS | `8-15` | 16 |
| `449` | `square-cliff-512x512x512-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2961.7 | 2522.5 | 2930.0 | 2972.2 | 34.375 | 74 | 0 | PASS | `8-15` | 16 |
| `450` | `square-cliff-544x544x544-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2965.8 | 2775.7 | 2962.9 | 2969.6 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `450` | `square-cliff-544x544x544-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2967.7 | 2777.9 | 2959.0 | 2972.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `450` | `square-cliff-544x544x544-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2971.2 | 2776.2 | 2955.9 | 2970.2 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `450` | `square-cliff-544x544x544-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2969.2 | 2777.2 | 2958.8 | 2971.5 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `450` | `square-cliff-544x544x544-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2970.4 | 2778.1 | 2967.4 | 2972.7 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `451` | `square-cliff-544x544x544-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2963.1 | 2613.3 | 2957.3 | 2968.3 | 33.0 | 22 | 0 | PASS | `8-11` | 16 |
| `451` | `square-cliff-544x544x544-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2963.8 | 2646.8 | 2952.5 | 2970.2 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `451` | `square-cliff-544x544x544-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2954.9 | 2642.5 | 2925.5 | 2963.7 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `451` | `square-cliff-544x544x544-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2967.3 | 2598.3 | 2935.9 | 2970.2 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `451` | `square-cliff-544x544x544-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2960.0 | 2629.5 | 2948.9 | 2968.4 | 33.0 | 21 | 0 | PASS | `8-11` | 16 |
| `452` | `square-cliff-544x544x544-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 160 | 2000.0 | 2909.2 | 2524.4 | 2908.3 | 2964.5 | 34.5 | 73 | 0 | PASS | `8-15` | 16 |
| `452` | `square-cliff-544x544x544-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2944.5 | 2555.5 | 2906.0 | 2966.1 | 34.875 | 68 | 0 | PASS | `8-15` | 16 |
| `452` | `square-cliff-544x544x544-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2954.1 | 2580.2 | 2906.1 | 2967.1 | 34.375 | 64 | 0 | PASS | `8-15` | 16 |
| `452` | `square-cliff-544x544x544-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 160 | 2000.0 | 2960.5 | 2577.5 | 2944.7 | 2972.7 | 34.75 | 65 | 0 | PASS | `8-15` | 16 |
| `452` | `square-cliff-544x544x544-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2965.5 | 2496.8 | 2939.9 | 2969.4 | 34.75 | 78 | 0 | PASS | `8-15` | 16 |
| `453` | `square-cliff-544x544x544-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2971.2 | 2825.3 | 2961.9 | 2971.0 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `453` | `square-cliff-544x544x544-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2969.4 | 2777.1 | 2959.8 | 2971.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `453` | `square-cliff-544x544x544-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2973.8 | 2778.4 | 2959.9 | 2973.0 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `453` | `square-cliff-544x544x544-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2965.3 | 2776.5 | 2958.5 | 2970.6 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `453` | `square-cliff-544x544x544-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2963.5 | 2725.6 | 2960.5 | 2967.5 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `454` | `square-cliff-544x544x544-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2954.2 | 2578.4 | 2941.8 | 2964.0 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `454` | `square-cliff-544x544x544-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2962.6 | 2631.5 | 2948.3 | 2971.5 | 33.0 | 21 | 0 | PASS | `8-11` | 16 |
| `454` | `square-cliff-544x544x544-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2964.3 | 2644.2 | 2931.9 | 2966.3 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `454` | `square-cliff-544x544x544-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2966.9 | 2597.5 | 2933.2 | 2969.0 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `454` | `square-cliff-544x544x544-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2969.9 | 2600.5 | 2948.9 | 2973.7 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `455` | `square-cliff-544x544x544-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 160 | 2000.0 | 2935.0 | 2513.9 | 2910.3 | 2967.3 | 34.625 | 75 | 0 | PASS | `8-15` | 16 |
| `455` | `square-cliff-544x544x544-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2954.3 | 2521.9 | 2954.2 | 2970.9 | 35.125 | 74 | 0 | PASS | `8-15` | 16 |
| `455` | `square-cliff-544x544x544-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2950.5 | 2537.4 | 2930.3 | 2966.1 | 34.375 | 71 | 0 | PASS | `8-15` | 16 |
| `455` | `square-cliff-544x544x544-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 160 | 2000.0 | 2907.7 | 2528.7 | 2886.0 | 2961.2 | 34.25 | 72 | 0 | PASS | `8-15` | 16 |
| `455` | `square-cliff-544x544x544-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2952.7 | 2518.8 | 2948.5 | 2965.3 | 35.0 | 74 | 0 | PASS | `8-15` | 16 |
| `456` | `square-cliff-576x576x576-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 20 | 2000.0 | 2962.7 | 2725.1 | 2959.0 | 2966.8 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `456` | `square-cliff-576x576x576-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2968.9 | 2776.8 | 2959.3 | 2971.0 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `456` | `square-cliff-576x576x576-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2966.0 | 2726.6 | 2953.2 | 2968.8 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `456` | `square-cliff-576x576x576-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2974.7 | 2778.5 | 2957.6 | 2973.1 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `456` | `square-cliff-576x576x576-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2969.8 | 2727.1 | 2958.0 | 2969.5 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `457` | `square-cliff-576x576x576-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2958.6 | 2578.4 | 2910.1 | 2963.9 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `457` | `square-cliff-576x576x576-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 60 | 2000.0 | 2968.8 | 2631.1 | 2951.5 | 2970.9 | 33.0 | 21 | 0 | PASS | `8-11` | 16 |
| `457` | `square-cliff-576x576x576-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 60 | 2000.0 | 2959.0 | 2597.8 | 2891.8 | 2969.3 | 33.0 | 23 | 0 | PASS | `8-11` | 16 |
| `457` | `square-cliff-576x576x576-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2964.7 | 2612.7 | 2936.2 | 2967.5 | 33.0 | 22 | 0 | PASS | `8-11` | 16 |
| `457` | `square-cliff-576x576x576-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2955.5 | 2626.9 | 2934.7 | 2964.5 | 33.0 | 21 | 0 | PASS | `8-11` | 16 |
| `458` | `square-cliff-576x576x576-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 168 | 2000.0 | 2940.9 | 2506.6 | 2937.9 | 2967.2 | 34.875 | 80 | 0 | PASS | `8-15` | 16 |
| `458` | `square-cliff-576x576x576-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2958.5 | 2527.2 | 2932.5 | 2969.6 | 35.625 | 73 | 0 | PASS | `8-15` | 16 |
| `458` | `square-cliff-576x576x576-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2952.2 | 2513.7 | 2918.6 | 2967.0 | 34.5 | 75 | 0 | PASS | `8-15` | 16 |
| `458` | `square-cliff-576x576x576-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 168 | 2000.0 | 2957.9 | 2529.2 | 2852.3 | 2966.4 | 34.625 | 76 | 0 | PASS | `8-15` | 16 |
| `458` | `square-cliff-576x576x576-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 168 | 2000.0 | 2000.0 | 2479.1 | 2952.3 | 2969.7 | 34.875 | 85 | 0 | PASS | `8-15` | 16 |
| `459` | `square-cliff-576x576x576-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 22 | 2000.0 | 2966.5 | 2748.6 | 2957.4 | 2968.8 | 33.0 | 5 | 0 | PASS | `8-9` | 16 |
| `459` | `square-cliff-576x576x576-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 20 | 2000.0 | 2956.7 | 2771.3 | 2946.4 | 2964.1 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `459` | `square-cliff-576x576x576-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 20 | 2000.0 | 2962.1 | 2773.3 | 2948.2 | 2966.7 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `459` | `square-cliff-576x576x576-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 20 | 2000.0 | 2964.5 | 2774.5 | 2951.7 | 2968.1 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `459` | `square-cliff-576x576x576-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 20 | 2000.0 | 2969.4 | 2777.9 | 2961.1 | 2972.4 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `460` | `square-cliff-576x576x576-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 60 | 2000.0 | 2968.6 | 2615.6 | 2950.2 | 2972.1 | 33.0 | 22 | 0 | PASS | `8-11` | 16 |
| `460` | `square-cliff-576x576x576-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 64 | 2000.0 | 2959.4 | 2606.6 | 2930.4 | 2970.5 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `460` | `square-cliff-576x576x576-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 64 | 2000.0 | 2960.9 | 2591.3 | 2957.6 | 2970.3 | 33.0 | 25 | 0 | PASS | `8-11` | 16 |
| `460` | `square-cliff-576x576x576-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 60 | 2000.0 | 2954.1 | 2578.4 | 2923.2 | 2964.0 | 33.0 | 24 | 0 | PASS | `8-11` | 16 |
| `460` | `square-cliff-576x576x576-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 60 | 2000.0 | 2970.8 | 2649.6 | 2959.1 | 2974.4 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `461` | `square-cliff-576x576x576-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 168 | 2000.0 | 2956.3 | 2506.7 | 2933.4 | 2967.4 | 34.625 | 80 | 0 | PASS | `8-15` | 16 |
| `461` | `square-cliff-576x576x576-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 160 | 2000.0 | 2958.0 | 2553.4 | 2939.4 | 2973.0 | 34.75 | 69 | 0 | PASS | `8-15` | 16 |
| `461` | `square-cliff-576x576x576-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 160 | 2000.0 | 2956.9 | 2539.5 | 2909.6 | 2969.9 | 34.25 | 71 | 0 | PASS | `8-15` | 16 |
| `461` | `square-cliff-576x576x576-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 168 | 2000.0 | 2954.3 | 2531.4 | 2854.1 | 2970.4 | 34.375 | 76 | 0 | PASS | `8-15` | 16 |
| `461` | `square-cliff-576x576x576-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 160 | 2000.0 | 2000.0 | 2479.4 | 2940.8 | 2970.8 | 34.5 | 81 | 0 | PASS | `8-15` | 16 |
| `462` | `skinny-m-4x512x512-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2962.9 | 2845.7 | 2959.1 | 2966.5 | 33.0 | 2 | 0 | PASS | `8-9` | 16 |
| `462` | `skinny-m-4x512x512-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2961.9 | 2725.9 | 2961.0 | 2967.9 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `462` | `skinny-m-4x512x512-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2972.2 | 2790.0 | 2966.2 | 2972.3 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `462` | `skinny-m-4x512x512-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2963.9 | 2727.5 | 2960.6 | 2970.0 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `462` | `skinny-m-4x512x512-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2961.4 | 2786.9 | 2958.8 | 2968.5 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `463` | `skinny-m-4x512x512-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2961.2 | 2585.4 | 2956.0 | 2968.9 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `463` | `skinny-m-4x512x512-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2963.2 | 2566.5 | 2950.3 | 2971.2 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `463` | `skinny-m-4x512x512-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2966.4 | 2606.7 | 2958.0 | 2970.8 | 33.0 | 18 | 0 | PASS | `8-11` | 16 |
| `463` | `skinny-m-4x512x512-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2960.9 | 2584.8 | 2954.1 | 2968.0 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `463` | `skinny-m-4x512x512-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2971.5 | 2590.2 | 2967.3 | 2976.9 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `464` | `skinny-m-4x512x512-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2950.2 | 2541.4 | 2947.2 | 2962.5 | 33.0 | 56 | 0 | PASS | `8-15` | 16 |
| `464` | `skinny-m-4x512x512-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2960.9 | 2562.1 | 2956.1 | 2972.2 | 33.25 | 54 | 0 | PASS | `8-15` | 16 |
| `464` | `skinny-m-4x512x512-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2959.9 | 2501.1 | 2944.1 | 2971.8 | 33.0 | 62 | 0 | PASS | `8-15` | 16 |
| `464` | `skinny-m-4x512x512-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2955.7 | 2543.5 | 2946.3 | 2966.2 | 33.0 | 56 | 0 | PASS | `8-15` | 16 |
| `464` | `skinny-m-4x512x512-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2467.2 | 2483.4 | 2934.3 | 2966.9 | 33.0 | 64 | 0 | PASS | `8-15` | 16 |
| `465` | `skinny-m-4x512x512-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2967.9 | 2785.7 | 2957.4 | 2967.1 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `465` | `skinny-m-4x512x512-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2967.9 | 2728.1 | 2960.3 | 2970.9 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `465` | `skinny-m-4x512x512-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2970.7 | 2728.9 | 2966.9 | 2971.8 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `465` | `skinny-m-4x512x512-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2965.6 | 2727.1 | 2959.4 | 2969.5 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `465` | `skinny-m-4x512x512-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2970.8 | 2727.7 | 2960.1 | 2970.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `466` | `skinny-m-4x512x512-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2966.2 | 2585.9 | 2959.3 | 2969.8 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `466` | `skinny-m-4x512x512-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2964.9 | 2565.6 | 2964.8 | 2969.7 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `466` | `skinny-m-4x512x512-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2963.6 | 2625.5 | 2948.2 | 2968.5 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `466` | `skinny-m-4x512x512-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2964.8 | 2585.9 | 2961.4 | 2969.7 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `466` | `skinny-m-4x512x512-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2968.7 | 2587.8 | 2958.1 | 2972.9 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `467` | `skinny-m-4x512x512-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2957.6 | 2514.8 | 2954.9 | 2969.1 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `467` | `skinny-m-4x512x512-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2945.8 | 2503.8 | 2945.8 | 2977.1 | 32.5 | 62 | 0 | PASS | `8-15` | 16 |
| `467` | `skinny-m-4x512x512-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2941.7 | 2497.9 | 2921.5 | 2965.7 | 33.0 | 62 | 0 | PASS | `8-15` | 16 |
| `467` | `skinny-m-4x512x512-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2943.7 | 2511.3 | 2927.7 | 2962.4 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `467` | `skinny-m-4x512x512-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2000.0 | 2476.3 | 2955.0 | 2967.7 | 33.0 | 65 | 0 | PASS | `8-15` | 16 |
| `468` | `skinny-m-8x512x512-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2964.9 | 2786.0 | 2958.6 | 2967.4 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `468` | `skinny-m-8x512x512-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.3 | 2727.8 | 2960.5 | 2970.4 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `468` | `skinny-m-8x512x512-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2966.2 | 2726.8 | 2957.0 | 2969.0 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `468` | `skinny-m-8x512x512-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2966.4 | 2728.0 | 2958.0 | 2970.7 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `468` | `skinny-m-8x512x512-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2971.4 | 2728.9 | 2960.8 | 2971.8 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `469` | `skinny-m-8x512x512-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2958.9 | 2585.6 | 2957.9 | 2969.3 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `469` | `skinny-m-8x512x512-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2969.9 | 2568.1 | 2963.7 | 2973.9 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `469` | `skinny-m-8x512x512-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2964.6 | 2564.9 | 2958.5 | 2968.4 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `469` | `skinny-m-8x512x512-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2958.6 | 2584.0 | 2954.1 | 2966.6 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `469` | `skinny-m-8x512x512-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2956.5 | 2564.3 | 2954.7 | 2967.3 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `470` | `skinny-m-8x512x512-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2460.4 | 2957.8 | 2966.0 | 33.0 | 67 | 0 | PASS | `8-15` | 16 |
| `470` | `skinny-m-8x512x512-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2948.0 | 2506.7 | 2947.7 | 2968.0 | 33.375 | 61 | 0 | PASS | `8-15` | 16 |
| `470` | `skinny-m-8x512x512-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2936.8 | 2518.5 | 2911.1 | 2966.0 | 33.25 | 63 | 0 | PASS | `8-15` | 16 |
| `470` | `skinny-m-8x512x512-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2959.3 | 2529.6 | 2927.8 | 2968.4 | 33.125 | 58 | 0 | PASS | `8-15` | 16 |
| `470` | `skinny-m-8x512x512-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2000.0 | 2475.4 | 2956.5 | 2965.9 | 33.25 | 65 | 0 | PASS | `8-15` | 16 |
| `471` | `skinny-m-8x512x512-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2971.9 | 2788.1 | 2959.6 | 2970.0 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `471` | `skinny-m-8x512x512-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2972.6 | 2729.3 | 2960.6 | 2972.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `471` | `skinny-m-8x512x512-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2970.0 | 2788.2 | 2964.3 | 2970.1 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `471` | `skinny-m-8x512x512-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2961.6 | 2725.3 | 2951.9 | 2967.0 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `471` | `skinny-m-8x512x512-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2970.7 | 2789.2 | 2965.2 | 2971.3 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `472` | `skinny-m-8x512x512-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2957.9 | 2604.5 | 2956.6 | 2967.1 | 33.0 | 18 | 0 | PASS | `8-11` | 16 |
| `472` | `skinny-m-8x512x512-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2966.0 | 2566.6 | 2959.7 | 2971.3 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `472` | `skinny-m-8x512x512-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2963.0 | 2605.2 | 2960.8 | 2968.3 | 33.0 | 18 | 0 | PASS | `8-11` | 16 |
| `472` | `skinny-m-8x512x512-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2960.3 | 2585.3 | 2959.6 | 2968.8 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `472` | `skinny-m-8x512x512-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2961.9 | 2625.9 | 2950.4 | 2969.1 | 33.0 | 17 | 0 | PASS | `8-11` | 16 |
| `473` | `skinny-m-8x512x512-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2000.0 | 2475.9 | 2952.9 | 2966.1 | 33.0 | 69 | 0 | PASS | `8-15` | 16 |
| `473` | `skinny-m-8x512x512-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2950.6 | 2532.1 | 2949.7 | 2964.9 | 33.0 | 61 | 0 | PASS | `8-15` | 16 |
| `473` | `skinny-m-8x512x512-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2952.6 | 2533.3 | 2936.0 | 2967.0 | 33.0 | 61 | 0 | PASS | `8-15` | 16 |
| `473` | `skinny-m-8x512x512-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2948.2 | 2528.9 | 2926.9 | 2967.2 | 33.0 | 58 | 0 | PASS | `8-15` | 16 |
| `473` | `skinny-m-8x512x512-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2955.2 | 2540.1 | 2932.5 | 2966.4 | 32.5 | 60 | 0 | PASS | `8-15` | 16 |
| `474` | `skinny-m-16x512x512-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2964.9 | 2786.2 | 2962.4 | 2967.6 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `474` | `skinny-m-16x512x512-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2970.1 | 2729.1 | 2965.4 | 2972.1 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `474` | `skinny-m-16x512x512-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2963.7 | 2785.4 | 2954.2 | 2966.7 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `474` | `skinny-m-16x512x512-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2972.7 | 2789.9 | 2955.6 | 2972.2 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `474` | `skinny-m-16x512x512-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2963.7 | 2725.4 | 2957.6 | 2967.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `475` | `skinny-m-16x512x512-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2957.8 | 2583.0 | 2932.9 | 2965.0 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `475` | `skinny-m-16x512x512-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2956.8 | 2586.8 | 2947.6 | 2971.3 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `475` | `skinny-m-16x512x512-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2964.7 | 2627.3 | 2961.9 | 2971.3 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `475` | `skinny-m-16x512x512-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2954.1 | 2581.3 | 2915.1 | 2962.2 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `475` | `skinny-m-16x512x512-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 52 | 2000.0 | 2972.8 | 2599.9 | 2965.2 | 2974.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `476` | `skinny-m-16x512x512-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2438.7 | 2950.9 | 2968.2 | 33.75 | 70 | 0 | PASS | `8-15` | 16 |
| `476` | `skinny-m-16x512x512-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2962.7 | 2521.6 | 2949.0 | 2971.7 | 34.875 | 63 | 0 | PASS | `8-15` | 16 |
| `476` | `skinny-m-16x512x512-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2000.0 | 2470.8 | 2950.6 | 2970.2 | 34.125 | 70 | 0 | PASS | `8-15` | 16 |
| `476` | `skinny-m-16x512x512-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2960.5 | 2560.3 | 2935.8 | 2969.2 | 34.0 | 54 | 0 | PASS | `8-15` | 16 |
| `476` | `skinny-m-16x512x512-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2960.7 | 2535.5 | 2930.6 | 2971.0 | 34.125 | 61 | 0 | PASS | `8-15` | 16 |
| `477` | `skinny-m-16x512x512-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2970.6 | 2787.6 | 2956.2 | 2969.3 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `477` | `skinny-m-16x512x512-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.0 | 2728.0 | 2959.6 | 2970.6 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `477` | `skinny-m-16x512x512-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2970.4 | 2728.6 | 2967.0 | 2971.4 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `477` | `skinny-m-16x512x512-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2969.9 | 2728.6 | 2958.5 | 2971.5 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `477` | `skinny-m-16x512x512-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2970.1 | 2787.8 | 2957.3 | 2969.6 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `478` | `skinny-m-16x512x512-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 52 | 2000.0 | 2964.1 | 2613.2 | 2956.2 | 2966.2 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `478` | `skinny-m-16x512x512-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 52 | 2000.0 | 2962.8 | 2594.3 | 2927.6 | 2965.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `478` | `skinny-m-16x512x512-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2965.4 | 2605.1 | 2954.2 | 2968.1 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `478` | `skinny-m-16x512x512-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 52 | 2000.0 | 2963.5 | 2558.0 | 2961.1 | 2967.2 | 33.0 | 22 | 0 | PASS | `8-11` | 16 |
| `478` | `skinny-m-16x512x512-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 52 | 2000.0 | 2966.1 | 2614.5 | 2950.2 | 2968.3 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `479` | `skinny-m-16x512x512-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2000.0 | 2456.0 | 2957.5 | 2968.9 | 32.5 | 72 | 0 | PASS | `8-15` | 16 |
| `479` | `skinny-m-16x512x512-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2938.4 | 2496.4 | 2938.2 | 2964.4 | 33.125 | 66 | 0 | PASS | `8-15` | 16 |
| `479` | `skinny-m-16x512x512-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2000.0 | 2470.0 | 2947.7 | 2968.4 | 33.0 | 70 | 0 | PASS | `8-15` | 16 |
| `479` | `skinny-m-16x512x512-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 136 | 2000.0 | 2957.3 | 2513.1 | 2936.1 | 2969.2 | 33.0 | 64 | 0 | PASS | `8-15` | 16 |
| `479` | `skinny-m-16x512x512-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2957.7 | 2505.3 | 2949.6 | 2967.9 | 33.0 | 65 | 0 | PASS | `8-15` | 16 |
| `480` | `skinny-n-512x4x512-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2969.2 | 2727.8 | 2958.6 | 2970.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `480` | `skinny-n-512x4x512-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.7 | 2729.6 | 2967.9 | 2972.7 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `480` | `skinny-n-512x4x512-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2967.1 | 2726.2 | 2960.8 | 2968.2 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `480` | `skinny-n-512x4x512-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2970.4 | 2729.1 | 2963.9 | 2972.2 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `480` | `skinny-n-512x4x512-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2966.3 | 2726.6 | 2957.9 | 2968.7 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `481` | `skinny-n-512x4x512-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2964.8 | 2565.3 | 2963.8 | 2969.1 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `481` | `skinny-n-512x4x512-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2954.1 | 2564.0 | 2946.5 | 2966.8 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `481` | `skinny-n-512x4x512-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2961.8 | 2583.3 | 2946.6 | 2965.5 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `481` | `skinny-n-512x4x512-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2963.1 | 2585.6 | 2961.8 | 2969.3 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `481` | `skinny-n-512x4x512-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2961.6 | 2563.7 | 2951.8 | 2966.3 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `482` | `skinny-n-512x4x512-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2000.0 | 2474.8 | 2938.3 | 2964.6 | 33.0 | 65 | 0 | PASS | `8-15` | 16 |
| `482` | `skinny-n-512x4x512-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2000.0 | 2468.5 | 2939.1 | 2967.1 | 33.0 | 66 | 0 | PASS | `8-15` | 16 |
| `482` | `skinny-n-512x4x512-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2952.8 | 2513.4 | 2921.4 | 2966.4 | 33.0 | 60 | 0 | PASS | `8-15` | 16 |
| `482` | `skinny-n-512x4x512-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2957.8 | 2542.5 | 2917.8 | 2964.5 | 33.0 | 56 | 0 | PASS | `8-15` | 16 |
| `482` | `skinny-n-512x4x512-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2000.0 | 2469.1 | 2954.0 | 2968.4 | 33.0 | 66 | 0 | PASS | `8-15` | 16 |
| `483` | `skinny-n-512x4x512-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2965.9 | 2727.2 | 2958.9 | 2969.5 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `483` | `skinny-n-512x4x512-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2969.3 | 2729.2 | 2963.8 | 2972.3 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `483` | `skinny-n-512x4x512-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2961.1 | 2785.8 | 2959.5 | 2967.1 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `483` | `skinny-n-512x4x512-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2973.7 | 2789.9 | 2960.7 | 2972.2 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `483` | `skinny-n-512x4x512-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2967.7 | 2728.2 | 2960.5 | 2970.9 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `484` | `skinny-n-512x4x512-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2959.9 | 2586.2 | 2959.4 | 2970.3 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `484` | `skinny-n-512x4x512-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2956.1 | 2565.2 | 2952.0 | 2968.9 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `484` | `skinny-n-512x4x512-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2963.6 | 2606.6 | 2953.4 | 2970.6 | 33.0 | 18 | 0 | PASS | `8-11` | 16 |
| `484` | `skinny-n-512x4x512-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2960.3 | 2585.1 | 2960.0 | 2968.5 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `484` | `skinny-n-512x4x512-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2962.4 | 2626.0 | 2956.3 | 2969.3 | 34.85 | 17 | 0 | PASS | `8-11` | 16 |
| `485` | `skinny-n-512x4x512-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 128 | 2000.0 | 2944.2 | 2519.6 | 2935.6 | 2964.0 | 33.0 | 59 | 0 | PASS | `8-15` | 16 |
| `485` | `skinny-n-512x4x512-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2953.1 | 2523.0 | 2953.0 | 2970.2 | 33.0 | 59 | 0 | PASS | `8-15` | 16 |
| `485` | `skinny-n-512x4x512-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2954.1 | 2565.8 | 2924.9 | 2965.7 | 33.0 | 53 | 0 | PASS | `8-15` | 16 |
| `485` | `skinny-n-512x4x512-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2957.8 | 2536.1 | 2918.5 | 2966.5 | 33.0 | 57 | 0 | PASS | `8-15` | 16 |
| `485` | `skinny-n-512x4x512-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2471.8 | 2483.3 | 2943.7 | 2966.6 | 33.0 | 64 | 0 | PASS | `8-15` | 16 |
| `486` | `skinny-n-512x8x512-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2966.5 | 2726.7 | 2959.2 | 2969.0 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `486` | `skinny-n-512x8x512-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2971.0 | 2791.4 | 2969.7 | 2974.0 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `486` | `skinny-n-512x8x512-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2970.5 | 2787.4 | 2959.8 | 2969.2 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `486` | `skinny-n-512x8x512-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2970.1 | 2729.4 | 2968.0 | 2972.5 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `486` | `skinny-n-512x8x512-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2968.6 | 2727.8 | 2966.3 | 2970.4 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `487` | `skinny-n-512x8x512-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2959.6 | 2603.9 | 2958.3 | 2966.3 | 33.0 | 18 | 0 | PASS | `8-11` | 16 |
| `487` | `skinny-n-512x8x512-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2968.0 | 2647.5 | 2955.5 | 2971.2 | 33.0 | 16 | 0 | PASS | `8-11` | 16 |
| `487` | `skinny-n-512x8x512-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2962.2 | 2603.3 | 2954.1 | 2965.3 | 33.0 | 18 | 0 | PASS | `8-11` | 16 |
| `487` | `skinny-n-512x8x512-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2957.3 | 2583.7 | 2957.1 | 2966.1 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `487` | `skinny-n-512x8x512-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2937.3 | 2559.7 | 2936.8 | 2959.5 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `488` | `skinny-n-512x8x512-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2962.3 | 2521.4 | 2936.5 | 2971.3 | 32.5 | 63 | 0 | PASS | `8-15` | 16 |
| `488` | `skinny-n-512x8x512-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2956.2 | 2506.0 | 2954.7 | 2969.2 | 32.5 | 65 | 0 | PASS | `8-15` | 16 |
| `488` | `skinny-n-512x8x512-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2961.2 | 2566.9 | 2950.2 | 2967.6 | 32.5 | 53 | 0 | PASS | `8-15` | 16 |
| `488` | `skinny-n-512x8x512-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 136 | 2000.0 | 2949.7 | 2511.2 | 2935.1 | 2965.6 | 32.5 | 64 | 0 | PASS | `8-15` | 16 |
| `488` | `skinny-n-512x8x512-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2951.6 | 2506.0 | 2950.9 | 2966.7 | 33.0 | 61 | 0 | PASS | `8-15` | 16 |
| `489` | `skinny-n-512x8x512-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2967.2 | 2727.0 | 2958.3 | 2969.4 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `489` | `skinny-n-512x8x512-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2966.2 | 2727.4 | 2959.9 | 2969.8 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `489` | `skinny-n-512x8x512-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2967.5 | 2727.1 | 2963.7 | 2969.4 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `489` | `skinny-n-512x8x512-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2968.3 | 2728.6 | 2962.4 | 2971.4 | 33.0 | 4 | 0 | PASS | `8-9` | 16 |
| `489` | `skinny-n-512x8x512-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2964.4 | 2787.2 | 2961.9 | 2968.9 | 33.0 | 3 | 0 | PASS | `8-9` | 16 |
| `490` | `skinny-n-512x8x512-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2962.1 | 2585.6 | 2956.8 | 2969.3 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `490` | `skinny-n-512x8x512-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2961.2 | 2585.9 | 2957.1 | 2969.7 | 33.0 | 19 | 0 | PASS | `8-11` | 16 |
| `490` | `skinny-n-512x8x512-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2960.4 | 2604.6 | 2942.3 | 2967.4 | 33.0 | 18 | 0 | PASS | `8-11` | 16 |
| `490` | `skinny-n-512x8x512-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 48 | 2000.0 | 2957.2 | 2562.8 | 2943.1 | 2964.8 | 33.0 | 20 | 0 | PASS | `8-11` | 16 |
| `490` | `skinny-n-512x8x512-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2962.0 | 2608.2 | 2959.9 | 2973.2 | 33.0 | 18 | 0 | PASS | `8-11` | 16 |
| `491` | `skinny-n-512x8x512-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2961.6 | 2521.4 | 2961.1 | 2971.4 | 33.125 | 63 | 0 | PASS | `8-15` | 16 |
| `491` | `skinny-n-512x8x512-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 128 | 2000.0 | 2954.1 | 2551.7 | 2952.2 | 2967.4 | 33.625 | 55 | 0 | PASS | `8-15` | 16 |
| `491` | `skinny-n-512x8x512-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2944.7 | 2498.1 | 2922.6 | 2966.0 | 33.125 | 62 | 0 | PASS | `8-15` | 16 |
| `491` | `skinny-n-512x8x512-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2947.6 | 2520.4 | 2943.1 | 2965.4 | 32.5 | 59 | 0 | PASS | `8-15` | 16 |
| `491` | `skinny-n-512x8x512-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 128 | 2000.0 | 2911.8 | 2488.3 | 2911.8 | 2961.6 | 32.5 | 63 | 0 | PASS | `8-15` | 16 |
| `492` | `skinny-n-512x16x512-f-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2969.6 | 2785.7 | 2945.8 | 2967.0 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `492` | `skinny-n-512x16x512-f-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2970.4 | 2727.7 | 2955.6 | 2970.2 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `492` | `skinny-n-512x16x512-f-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2971.3 | 2789.6 | 2964.5 | 2971.8 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `492` | `skinny-n-512x16x512-f-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2968.1 | 2788.7 | 2955.7 | 2970.7 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `492` | `skinny-n-512x16x512-f-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2969.3 | 2787.6 | 2958.7 | 2969.4 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `493` | `skinny-n-512x16x512-f-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2960.4 | 2584.3 | 2959.2 | 2967.2 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `493` | `skinny-n-512x16x512-f-4T` | 4T | 1 | `freq-4T-rep1.csv` | 52 | 2000.0 | 2962.8 | 2596.2 | 2954.8 | 2968.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `493` | `skinny-n-512x16x512-f-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2963.4 | 2604.9 | 2963.3 | 2967.8 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `493` | `skinny-n-512x16x512-f-4T` | 4T | 3 | `freq-4T-rep3.csv` | 52 | 2000.0 | 2959.5 | 2610.7 | 2939.8 | 2962.4 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `493` | `skinny-n-512x16x512-f-4T` | 4T | 4 | `freq-4T-rep4.csv` | 52 | 2000.0 | 2964.7 | 2597.4 | 2964.3 | 2970.8 | 32.5 | 20 | 0 | PASS | `8-11` | 16 |
| `494` | `skinny-n-512x16x512-f-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2932.0 | 2509.5 | 2904.4 | 2962.3 | 32.5 | 64 | 0 | PASS | `8-15` | 16 |
| `494` | `skinny-n-512x16x512-f-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2960.9 | 2528.2 | 2952.0 | 2970.7 | 33.375 | 62 | 0 | PASS | `8-15` | 16 |
| `494` | `skinny-n-512x16x512-f-8T` | 8T | 2 | `freq-8T-rep2.csv` | 136 | 2000.0 | 2000.0 | 2476.6 | 2944.4 | 2967.4 | 32.5 | 69 | 0 | PASS | `8-15` | 16 |
| `494` | `skinny-n-512x16x512-f-8T` | 8T | 3 | `freq-8T-rep3.csv` | 136 | 2000.0 | 2938.6 | 2497.5 | 2920.9 | 2966.5 | 32.5 | 66 | 0 | PASS | `8-15` | 16 |
| `494` | `skinny-n-512x16x512-f-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2933.0 | 2497.0 | 2925.6 | 2965.6 | 32.5 | 66 | 0 | PASS | `8-15` | 16 |
| `495` | `skinny-n-512x16x512-c-2T` | 2T | 0 | `freq-2T-rep0.csv` | 16 | 2000.0 | 2963.9 | 2726.3 | 2960.0 | 2968.4 | 32.5 | 4 | 0 | PASS | `8-9` | 16 |
| `495` | `skinny-n-512x16x512-c-2T` | 2T | 1 | `freq-2T-rep1.csv` | 16 | 2000.0 | 2968.6 | 2788.8 | 2954.3 | 2970.8 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `495` | `skinny-n-512x16x512-c-2T` | 2T | 2 | `freq-2T-rep2.csv` | 16 | 2000.0 | 2966.0 | 2785.5 | 2954.1 | 2966.8 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `495` | `skinny-n-512x16x512-c-2T` | 2T | 3 | `freq-2T-rep3.csv` | 16 | 2000.0 | 2965.0 | 2787.4 | 2963.3 | 2969.1 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `495` | `skinny-n-512x16x512-c-2T` | 2T | 4 | `freq-2T-rep4.csv` | 16 | 2000.0 | 2965.9 | 2786.5 | 2956.9 | 2968.1 | 32.5 | 3 | 0 | PASS | `8-9` | 16 |
| `496` | `skinny-n-512x16x512-c-4T` | 4T | 0 | `freq-4T-rep0.csv` | 48 | 2000.0 | 2972.3 | 2627.5 | 2941.8 | 2971.6 | 32.5 | 17 | 0 | PASS | `8-11` | 16 |
| `496` | `skinny-n-512x16x512-c-4T` | 4T | 1 | `freq-4T-rep1.csv` | 48 | 2000.0 | 2965.4 | 2607.6 | 2952.6 | 2972.1 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `496` | `skinny-n-512x16x512-c-4T` | 4T | 2 | `freq-4T-rep2.csv` | 48 | 2000.0 | 2959.9 | 2604.8 | 2954.1 | 2967.6 | 32.5 | 18 | 0 | PASS | `8-11` | 16 |
| `496` | `skinny-n-512x16x512-c-4T` | 4T | 3 | `freq-4T-rep3.csv` | 52 | 2000.0 | 2971.1 | 2617.4 | 2960.2 | 2972.9 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `496` | `skinny-n-512x16x512-c-4T` | 4T | 4 | `freq-4T-rep4.csv` | 48 | 2000.0 | 2959.7 | 2586.2 | 2958.0 | 2970.2 | 32.5 | 19 | 0 | PASS | `8-11` | 16 |
| `497` | `skinny-n-512x16x512-c-8T` | 8T | 0 | `freq-8T-rep0.csv` | 136 | 2000.0 | 2951.4 | 2490.7 | 2948.3 | 2967.3 | 34.25 | 67 | 0 | PASS | `8-15` | 16 |
| `497` | `skinny-n-512x16x512-c-8T` | 8T | 1 | `freq-8T-rep1.csv` | 136 | 2000.0 | 2959.7 | 2522.1 | 2959.6 | 2972.6 | 34.75 | 63 | 0 | PASS | `8-15` | 16 |
| `497` | `skinny-n-512x16x512-c-8T` | 8T | 2 | `freq-8T-rep2.csv` | 128 | 2000.0 | 2961.0 | 2544.7 | 2954.8 | 2968.3 | 34.125 | 56 | 0 | PASS | `8-15` | 16 |
| `497` | `skinny-n-512x16x512-c-8T` | 8T | 3 | `freq-8T-rep3.csv` | 128 | 2000.0 | 2944.6 | 2527.9 | 2922.9 | 2965.4 | 33.5 | 58 | 0 | PASS | `8-15` | 16 |
| `497` | `skinny-n-512x16x512-c-8T` | 8T | 4 | `freq-8T-rep4.csv` | 136 | 2000.0 | 2951.9 | 2551.8 | 2932.5 | 2974.5 | 32.875 | 59 | 0 | PASS | `8-15` | 16 |
<!-- /tune-report:passes -->

## Per-cell timing and frequency

`cells.csv` includes the selected median in seconds and `gflops = 2*m*n*k / median_ns`, the per-row `observed_cpus`, `nproc`, active `scaling_cur_freq` statistics (`mhz_min_khz`/`mhz_mean_khz` and MHz columns), and retained flat statistics. Active statistics exclude the 2,000,000 kHz idle samples only in multi-thread jobs; the committed raw sidecars retain every recorded sample. Raw inner timing samples are not preserved in this checkout.

<!-- tune-report:cells -->
| Job | Cell | Group | Status | Selected candidate | Selected median | Samples | Pass | Verdict | Observed CPUs | nproc | Active min MHz | Active mean MHz | Retained flat statistics (candidate / repetition) |
|---:|---|---|---|---|---:|---:|---|---|---|---:|---:|---:|---|
| `343` | `4x512x512 c @1T` | skinny-m | single | `team-1` | 44.88 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `8x512x512 c @1T` | skinny-m | single | `team-1` | 89.35 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `16x512x512 c @1T` | skinny-m | single | `team-1` | 129.29 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `32x32x32 c @1T` | square-small | single | `team-1` | 0.93 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `48x48x48 c @1T` | square-small | single | `team-1` | 2.65 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `64x64x64 c @1T` | square-small | single | `team-1` | 6.29 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `80x80x80 c @1T` | square-small | single | `team-1` | 11.86 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `96x96x96 c @1T` | square-small | single | `team-1` | 19.71 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `112x112x112 c @1T` | square-small | single | `team-1` | 32.58 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `128x128x128 c @1T` | square-small | single | `team-1` | 47.12 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `144x144x144 c @1T` | square-small | single | `team-1` | 68.33 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `160x160x160 c @1T` | square-small | single | `team-1` | 95.01 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `176x176x176 c @1T` | square-small | single | `team-1` | 123.62 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `192x192x192 c @1T` | square-small | single | `team-1` | 159.44 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `448x448x448 c @1T` | square-cliff | single | `team-1` | 2005.85 us | 127 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `480x480x480 c @1T` | square-cliff | single | `team-1` | 2415.26 us | 105 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `512x4x512 c @1T` | skinny-n | single | `team-1` | 60.25 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `512x8x512 c @1T` | skinny-n | single | `team-1` | 60.47 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `512x16x512 c @1T` | skinny-n | single | `team-1` | 94.64 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `512x512x512 c @1T` | square-cliff | single | `team-1` | 2935.72 us | 88 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `544x544x544 c @1T` | square-cliff | single | `team-1` | 3560.23 us | 75 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `343` | `576x576x576 c @1T` | square-cliff | single | `team-1` | 4230.74 us | 60 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.446 | 2980.750 | — |
| `344` | `4x512x512 f @1T` | skinny-m | single | `team-1` | 60.74 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `8x512x512 f @1T` | skinny-m | single | `team-1` | 60.02 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `16x512x512 f @1T` | skinny-m | single | `team-1` | 94.82 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `448x448x448 f @1T` | square-cliff | single | `team-1` | 2004.63 us | 126 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `480x480x480 f @1T` | square-cliff | single | `team-1` | 2414.78 us | 105 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `512x4x512 f @1T` | skinny-n | single | `team-1` | 47.95 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `512x8x512 f @1T` | skinny-n | single | `team-1` | 110.49 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `512x16x512 f @1T` | skinny-n | single | `team-1` | 124.41 us | 1005 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `512x512x512 f @1T` | square-cliff | single | `team-1` | 2935.32 us | 89 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `544x544x544 f @1T` | square-cliff | single | `team-1` | 3550.39 us | 74 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `344` | `576x576x576 f @1T` | square-cliff | single | `team-1` | 4231.48 us | 60 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2972.154 | 2979.918 | — |
| `345` | `32x32x32 f @1T` | square-small | single | `team-1` | 0.95 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `48x48x48 f @1T` | square-small | single | `team-1` | 2.63 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `64x64x64 f @1T` | square-small | single | `team-1` | 6.22 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `80x80x80 f @1T` | square-small | single | `team-1` | 11.76 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `96x96x96 f @1T` | square-small | single | `team-1` | 19.71 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `112x112x112 f @1T` | square-small | single | `team-1` | 32.63 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `128x128x128 f @1T` | square-small | single | `team-1` | 47.17 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `144x144x144 f @1T` | square-small | single | `team-1` | 68.04 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `160x160x160 f @1T` | square-small | single | `team-1` | 94.89 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `176x176x176 f @1T` | square-small | single | `team-1` | 123.33 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `345` | `192x192x192 f @1T` | square-small | single | `team-1` | 159.62 us | 1206 | `freq-1T-rep<R>.csv` | PASS | `8` | 16 | 2973.098 | 2979.947 | — |
| `366` | `32x32x32 f @2T` | square-small | flat | `team-1` | 0.95 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2965.862 | 2979.198 | team-1/r0: 950.0 ns @ 2974017 kHz; team-1/r1: 950.0 ns @ 2979340 kHz; team-1/r2: 970.0 ns @ 2973716 kHz; team-1/r3: 950.0 ns @ 2974074 kHz; team-1/r4: 940.0 ns @ 2965862 kHz; team-2/r0: 970.0 ns @ 2974017 kHz; team-2/r1: 1020.0 ns @ 2979340 kHz; team-2/r2: 970.0 ns @ 2973716 kHz; team-2/r3: 980.0 ns @ 2974074 kHz; team-2/r4: 980.0 ns @ 2965862 kHz |
| `367` | `32x32x32 f @4T` | square-small | win | `team-4` | 0.83 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2961.625 | 2972.330 | — |
| `368` | `32x32x32 f @8T` | square-small | flat | `team-4` | 0.90 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2934.078 | 2969.907 | team-1/r0: 960.0 ns @ 2950654 kHz; team-1/r1: 950.0 ns @ 2959993 kHz; team-1/r2: 950.0 ns @ 2934078 kHz; team-1/r3: 940.0 ns @ 2952533 kHz; team-1/r4: 940.0 ns @ 2960377 kHz; team-2/r0: 960.0 ns @ 2950654 kHz; team-2/r1: 970.0 ns @ 2959993 kHz; team-2/r2: 990.0 ns @ 2934078 kHz; team-2/r3: 1020.0 ns @ 2952533 kHz; team-2/r4: 990.0 ns @ 2960377 kHz; team-4/r0: 920.0 ns @ 2950654 kHz; team-4/r1: 900.0 ns @ 2959993 kHz; team-4/r2: 880.0 ns @ 2934078 kHz; team-4/r3: 970.0 ns @ 2952533 kHz; team-4/r4: 880.0 ns @ 2960377 kHz; team-8/r0: 980.0 ns @ 2950654 kHz; team-8/r1: 980.0 ns @ 2959993 kHz; team-8/r2: 910.0 ns @ 2934078 kHz; team-8/r3: 960.0 ns @ 2952533 kHz; team-8/r4: 980.0 ns @ 2960377 kHz |
| `369` | `32x32x32 c @2T` | square-small | flat | `team-1` | 0.94 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2972.686 | 2978.550 | team-1/r0: 950.0 ns @ 2975474 kHz; team-1/r1: 940.0 ns @ 2973549 kHz; team-1/r2: 950.0 ns @ 2972686 kHz; team-1/r3: 940.0 ns @ 2973508 kHz; team-1/r4: 940.0 ns @ 2978445 kHz; team-2/r0: 960.0 ns @ 2975474 kHz; team-2/r1: 950.0 ns @ 2973549 kHz; team-2/r2: 970.0 ns @ 2972686 kHz; team-2/r3: 950.0 ns @ 2973508 kHz; team-2/r4: 980.0 ns @ 2978445 kHz |
| `370` | `32x32x32 c @4T` | square-small | win | `team-4` | 0.83 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2964.743 | 2972.625 | — |
| `371` | `32x32x32 c @8T` | square-small | flat | `team-4` | 0.88 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2937.496 | 2969.383 | team-1/r0: 940.0 ns @ 2959704 kHz; team-1/r1: 940.0 ns @ 2950290 kHz; team-1/r2: 940.0 ns @ 2937496 kHz; team-1/r3: 940.0 ns @ 2941380 kHz; team-1/r4: 940.0 ns @ 2960423 kHz; team-2/r0: 950.0 ns @ 2959704 kHz; team-2/r1: 930.0 ns @ 2950290 kHz; team-2/r2: 940.0 ns @ 2937496 kHz; team-2/r3: 950.0 ns @ 2941380 kHz; team-2/r4: 940.0 ns @ 2960423 kHz; team-4/r0: 950.0 ns @ 2959704 kHz; team-4/r1: 869.0 ns @ 2950290 kHz; team-4/r2: 880.0 ns @ 2937496 kHz; team-4/r3: 850.0 ns @ 2941380 kHz; team-4/r4: 920.0 ns @ 2960423 kHz; team-8/r0: 930.0 ns @ 2959704 kHz; team-8/r1: 960.0 ns @ 2950290 kHz; team-8/r2: 930.0 ns @ 2937496 kHz; team-8/r3: 930.0 ns @ 2941380 kHz; team-8/r4: 940.0 ns @ 2960423 kHz |
| `372` | `48x48x48 f @2T` | square-small | win | `team-2` | 1.84 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.748 | 2973.901 | — |
| `373` | `48x48x48 f @4T` | square-small | win | `team-4` | 1.27 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2956.095 | 2971.276 | — |
| `374` | `48x48x48 f @8T` | square-small | win | `team-8` | 1.26 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2935.677 | 2968.301 | — |
| `375` | `48x48x48 c @2T` | square-small | win | `team-2` | 2.00 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.763 | 2970.700 | — |
| `376` | `48x48x48 c @4T` | square-small | win | `team-4` | 1.27 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2946.714 | 2969.273 | — |
| `377` | `48x48x48 c @8T` | square-small | flat | `team-4` | 1.32 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2940.627 | 2968.310 | team-1/r0: 2660.0 ns @ 2958371 kHz; team-1/r1: 2660.0 ns @ 2956160 kHz; team-1/r2: 2710.0 ns @ 2953719 kHz; team-1/r3: 2700.0 ns @ 2952764 kHz; team-1/r4: 2650.0 ns @ 2940627 kHz; team-2/r0: 1990.0 ns @ 2958371 kHz; team-2/r1: 1980.0 ns @ 2956160 kHz; team-2/r2: 1880.0 ns @ 2953719 kHz; team-2/r3: 1880.0 ns @ 2952764 kHz; team-2/r4: 2000.0 ns @ 2940627 kHz; team-4/r0: 1300.0 ns @ 2958371 kHz; team-4/r1: 1310.0 ns @ 2956160 kHz; team-4/r2: 1320.0 ns @ 2953719 kHz; team-4/r3: 1320.0 ns @ 2952764 kHz; team-4/r4: 1320.0 ns @ 2940627 kHz; team-8/r0: 1340.0 ns @ 2958371 kHz; team-8/r1: 1320.0 ns @ 2956160 kHz; team-8/r2: 1300.0 ns @ 2953719 kHz; team-8/r3: 1370.0 ns @ 2952764 kHz; team-8/r4: 1310.0 ns @ 2940627 kHz |
| `378` | `64x64x64 f @2T` | square-small | win | `team-2` | 4.01 us | 2412 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.056 | 2970.424 | — |
| `379` | `64x64x64 f @4T` | square-small | win | `team-4` | 2.32 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2947.684 | 2966.654 | — |
| `380` | `64x64x64 f @8T` | square-small | win | `team-8` | 1.80 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2938.312 | 2966.859 | — |
| `381` | `64x64x64 c @2T` | square-small | win | `team-2` | 3.76 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2956.801 | 2969.423 | — |
| `382` | `64x64x64 c @4T` | square-small | win | `team-4` | 2.34 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2949.656 | 2967.190 | — |
| `383` | `64x64x64 c @8T` | square-small | win | `team-8` | 1.77 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2927.931 | 2967.498 | — |
| `384` | `80x80x80 f @2T` | square-small | win | `team-2` | 7.00 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2948.100 | 2970.361 | — |
| `385` | `80x80x80 f @4T` | square-small | win | `team-4` | 3.74 us | 4221 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2952.108 | 2968.819 | — |
| `386` | `80x80x80 f @8T` | square-small | win | `team-8` | 2.46 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2934.452 | 2967.131 | — |
| `387` | `80x80x80 c @2T` | square-small | win | `team-2` | 6.46 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2943.117 | 2970.430 | — |
| `388` | `80x80x80 c @4T` | square-small | win | `team-4` | 3.89 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2956.118 | 2968.600 | — |
| `389` | `80x80x80 c @8T` | square-small | win | `team-8` | 3.08 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2934.665 | 2966.554 | — |
| `390` | `96x96x96 f @2T` | square-small | win | `team-2` | 10.83 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.899 | 2971.071 | — |
| `391` | `96x96x96 f @4T` | square-small | win | `team-4` | 5.99 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2952.661 | 2970.507 | — |
| `392` | `96x96x96 f @8T` | square-small | win | `team-8` | 3.49 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2926.939 | 2968.305 | — |
| `393` | `96x96x96 c @2T` | square-small | win | `team-2` | 10.81 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2958.197 | 2969.510 | — |
| `394` | `96x96x96 c @4T` | square-small | win | `team-4` | 6.16 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2945.339 | 2969.994 | — |
| `395` | `96x96x96 c @8T` | square-small | win | `team-8` | 3.97 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2927.636 | 2966.704 | — |
| `396` | `112x112x112 f @2T` | square-small | win | `team-2` | 17.96 us | 2412 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.211 | 2969.549 | — |
| `397` | `112x112x112 f @4T` | square-small | win | `team-4` | 10.23 us | 3618 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2951.017 | 2969.791 | — |
| `398` | `112x112x112 f @8T` | square-small | win | `team-8` | 6.02 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2907.168 | 2967.056 | — |
| `399` | `112x112x112 c @2T` | square-small | win | `team-2` | 18.43 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.888 | 2971.138 | — |
| `400` | `112x112x112 c @4T` | square-small | win | `team-4` | 10.19 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2935.197 | 2968.368 | — |
| `401` | `112x112x112 c @8T` | square-small | win | `team-8` | 6.50 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2913.545 | 2967.841 | — |
| `402` | `128x128x128 f @2T` | square-small | win | `team-2` | 25.55 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2959.543 | 2970.853 | — |
| `403` | `128x128x128 f @4T` | square-small | win | `team-4` | 13.65 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2925.913 | 2969.328 | — |
| `404` | `128x128x128 f @8T` | square-small | win | `team-8` | 7.93 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2944.964 | 2967.906 | — |
| `405` | `128x128x128 c @2T` | square-small | win | `team-2` | 25.63 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2960.316 | 2969.430 | — |
| `406` | `128x128x128 c @4T` | square-small | win | `team-4` | 13.68 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2951.947 | 2969.162 | — |
| `407` | `128x128x128 c @8T` | square-small | win | `team-8` | 7.22 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2916.722 | 2966.928 | — |
| `408` | `144x144x144 f @2T` | square-small | win | `team-2` | 36.18 us | 2412 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2960.497 | 2970.234 | — |
| `409` | `144x144x144 f @4T` | square-small | win | `team-4` | 18.82 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2942.141 | 2969.075 | — |
| `410` | `144x144x144 f @8T` | square-small | win | `team-8` | 10.56 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2901.682 | 2968.540 | — |
| `411` | `144x144x144 c @2T` | square-small | win | `team-2` | 35.43 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2952.263 | 2970.002 | — |
| `412` | `144x144x144 c @4T` | square-small | win | `team-4` | 18.84 us | 3618 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2941.192 | 2969.208 | — |
| `413` | `144x144x144 c @8T` | square-small | win | `team-8` | 10.67 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2938.572 | 2969.445 | — |
| `414` | `160x160x160 f @2T` | square-small | win | `team-2` | 49.69 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2955.682 | 2970.122 | — |
| `415` | `160x160x160 f @4T` | square-small | win | `team-4` | 25.04 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2935.217 | 2970.084 | — |
| `416` | `160x160x160 f @8T` | square-small | win | `team-8` | 13.84 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2902.776 | 2970.161 | — |
| `417` | `160x160x160 c @2T` | square-small | win | `team-2` | 47.86 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.483 | 2970.434 | — |
| `418` | `160x160x160 c @4T` | square-small | win | `team-4` | 25.05 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2953.210 | 2970.774 | — |
| `419` | `160x160x160 c @8T` | square-small | win | `team-8` | 12.87 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2939.985 | 2968.345 | — |
| `420` | `176x176x176 f @2T` | square-small | win | `team-2` | 64.50 us | 2412 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2959.190 | 2970.685 | — |
| `421` | `176x176x176 f @4T` | square-small | win | `team-4` | 32.50 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2925.953 | 2968.966 | — |
| `422` | `176x176x176 f @8T` | square-small | win | `team-8` | 17.80 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2930.611 | 2968.928 | — |
| `423` | `176x176x176 c @2T` | square-small | win | `team-2` | 62.65 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2952.348 | 2970.629 | — |
| `424` | `176x176x176 c @4T` | square-small | win | `team-4` | 32.55 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2937.159 | 2970.618 | — |
| `425` | `176x176x176 c @8T` | square-small | win | `team-8` | 17.94 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2905.650 | 2968.159 | — |
| `426` | `192x192x192 f @2T` | square-small | win | `team-2` | 82.45 us | 2412 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2959.398 | 2971.092 | — |
| `427` | `192x192x192 f @4T` | square-small | win | `team-4` | 41.62 us | 3618 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2939.362 | 2970.544 | — |
| `428` | `192x192x192 f @8T` | square-small | win | `team-8` | 22.53 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2947.827 | 2970.254 | — |
| `429` | `192x192x192 c @2T` | square-small | win | `team-2` | 80.98 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2955.203 | 2970.224 | — |
| `430` | `192x192x192 c @4T` | square-small | win | `team-4` | 41.69 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2947.735 | 2971.080 | — |
| `431` | `192x192x192 c @8T` | square-small | win | `team-8` | 20.97 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2941.702 | 2970.016 | — |
| `432` | `448x448x448 f @2T` | square-cliff | win | `team-2` | 1017.84 us | 376 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2954.920 | 2970.054 | — |
| `433` | `448x448x448 f @4T` | square-cliff | win | `team-4` | 535.19 us | 842 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2944.787 | 2967.989 | — |
| `434` | `448x448x448 f @8T` | square-cliff | win | `team-8` | 275.51 us | 1684 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2936.377 | 2968.456 | — |
| `435` | `448x448x448 c @2T` | square-cliff | win | `team-2` | 1045.14 us | 371 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2955.148 | 2970.820 | — |
| `436` | `448x448x448 c @4T` | square-cliff | win | `team-4` | 527.60 us | 1020 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2933.761 | 2968.208 | — |
| `437` | `448x448x448 c @8T` | square-cliff | win | `team-8` | 260.58 us | 1804 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2941.867 | 2968.431 | — |
| `438` | `480x480x480 f @2T` | square-cliff | win | `team-2` | 1230.60 us | 310 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2958.359 | 2970.384 | — |
| `439` | `480x480x480 f @4T` | square-cliff | win | `team-4` | 660.83 us | 830 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2942.927 | 2968.799 | — |
| `440` | `480x480x480 f @8T` | square-cliff | win | `team-8` | 349.05 us | 1397 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2911.188 | 2969.981 | — |
| `441` | `480x480x480 c @2T` | square-cliff | win | `team-2` | 1233.09 us | 310 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2959.387 | 2970.206 | — |
| `442` | `480x480x480 c @4T` | square-cliff | win | `team-4` | 654.42 us | 692 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2954.052 | 2970.374 | — |
| `443` | `480x480x480 c @8T` | square-cliff | win | `team-8` | 310.91 us | 1489 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2918.382 | 2967.323 | — |
| `444` | `512x512x512 f @2T` | square-cliff | win | `team-2` | 1514.25 us | 255 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.400 | 2971.259 | — |
| `445` | `512x512x512 f @4T` | square-cliff | win | `team-4` | 783.47 us | 574 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2944.299 | 2970.302 | — |
| `446` | `512x512x512 f @8T` | square-cliff | win | `team-8` | 416.97 us | 1180 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2921.868 | 2968.821 | — |
| `447` | `512x512x512 c @2T` | square-cliff | win | `team-2` | 1513.84 us | 306 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2952.782 | 2970.619 | — |
| `448` | `512x512x512 c @4T` | square-cliff | win | `team-4` | 782.97 us | 575 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2932.828 | 2966.786 | — |
| `449` | `512x512x512 c @8T` | square-cliff | win | `team-8` | 416.97 us | 1179 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2890.921 | 2970.256 | — |
| `450` | `544x544x544 f @2T` | square-cliff | win | `team-2` | 1862.61 us | 208 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2955.948 | 2971.258 | — |
| `451` | `544x544x544 f @4T` | square-cliff | win | `team-4` | 967.71 us | 470 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2925.497 | 2968.134 | — |
| `452` | `544x544x544 f @8T` | square-cliff | win | `team-8` | 515.11 us | 1093 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2906.014 | 2967.962 | — |
| `453` | `544x544x544 c @2T` | square-cliff | win | `team-2` | 1861.70 us | 208 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2958.542 | 2970.723 | — |
| `454` | `544x544x544 c @4T` | square-cliff | win | `team-4` | 966.02 us | 468 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2931.869 | 2968.914 | — |
| `455` | `544x544x544 c @8T` | square-cliff | win | `team-8` | 513.91 us | 959 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2885.953 | 2966.139 | — |
| `456` | `576x576x576 f @2T` | square-cliff | win | `team-2` | 2196.46 us | 175 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2953.231 | 2969.896 | — |
| `457` | `576x576x576 f @4T` | square-cliff | win | `team-4` | 1129.41 us | 480 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2891.817 | 2967.264 | — |
| `458` | `576x576x576 f @8T` | square-cliff | win | `team-8` | 618.78 us | 805 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2852.328 | 2967.952 | — |
| `459` | `576x576x576 c @2T` | square-cliff | win | `team-2` | 2191.83 us | 175 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2946.387 | 2968.010 | — |
| `460` | `576x576x576 c @4T` | square-cliff | win | `team-4` | 1128.17 us | 480 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2923.246 | 2970.383 | — |
| `461` | `576x576x576 c @8T` | square-cliff | win | `team-8` | 617.76 us | 807 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2854.071 | 2970.318 | — |
| `462` | `4x512x512 f @2T` | skinny-m | win | `team-2` | 28.79 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2958.832 | 2969.010 | — |
| `463` | `4x512x512 f @4T` | skinny-m | win | `team-4` | 14.30 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2950.327 | 2971.162 | — |
| `464` | `4x512x512 f @8T` | skinny-m | win | `team-8` | 7.85 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2934.341 | 2967.892 | — |
| `465` | `4x512x512 c @2T` | skinny-m | win | `team-2` | 23.13 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.439 | 2969.850 | — |
| `466` | `4x512x512 c @4T` | skinny-m | win | `team-4` | 16.12 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2948.194 | 2970.107 | — |
| `467` | `4x512x512 c @8T` | skinny-m | flat | `team-4` | 12.06 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2921.496 | 2968.376 | team-1/r0: 44468.0 ns @ 2954860 kHz; team-1/r1: 44499.0 ns @ 2945825 kHz; team-1/r2: 44769.0 ns @ 2921496 kHz; team-1/r3: 44688.0 ns @ 2927672 kHz; team-1/r4: 44618.0 ns @ 2954961 kHz; team-2/r0: 23010.0 ns @ 2954860 kHz; team-2/r1: 23050.0 ns @ 2945825 kHz; team-2/r2: 23159.0 ns @ 2921496 kHz; team-2/r3: 23149.0 ns @ 2927672 kHz; team-2/r4: 23109.0 ns @ 2954961 kHz; team-4/r0: 12079.0 ns @ 2954860 kHz; team-4/r1: 12059.0 ns @ 2945825 kHz; team-4/r2: 12100.0 ns @ 2921496 kHz; team-4/r3: 11980.0 ns @ 2927672 kHz; team-4/r4: 12030.0 ns @ 2954961 kHz; team-8/r0: 12059.0 ns @ 2954860 kHz; team-8/r1: 9350.0 ns @ 2945825 kHz; team-8/r2: 9220.0 ns @ 2921496 kHz; team-8/r3: 12370.0 ns @ 2927672 kHz; team-8/r4: 12290.0 ns @ 2954961 kHz |
| `468` | `8x512x512 f @2T` | skinny-m | win | `team-2` | 28.77 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2956.962 | 2969.847 | — |
| `469` | `8x512x512 f @4T` | skinny-m | win | `team-4` | 14.38 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2954.080 | 2969.091 | — |
| `470` | `8x512x512 f @8T` | skinny-m | win | `team-8` | 7.92 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2911.111 | 2966.861 | — |
| `471` | `8x512x512 c @2T` | skinny-m | win | `team-2` | 45.75 us | 2412 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2951.947 | 2970.155 | — |
| `472` | `8x512x512 c @4T` | skinny-m | win | `team-4` | 23.63 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2950.396 | 2968.903 | — |
| `473` | `8x512x512 c @8T` | skinny-m | flat | `team-8` | 23.35 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2926.939 | 2966.310 | team-1/r0: 89247.0 ns @ 2952855 kHz; team-1/r1: 89107.0 ns @ 2949747 kHz; team-1/r2: 89208.0 ns @ 2935953 kHz; team-1/r3: 89058.0 ns @ 2926939 kHz; team-1/r4: 89097.0 ns @ 2932460 kHz; team-2/r0: 63378.0 ns @ 2952855 kHz; team-2/r1: 64718.0 ns @ 2949747 kHz; team-2/r2: 63058.0 ns @ 2935953 kHz; team-2/r3: 45498.0 ns @ 2926939 kHz; team-2/r4: 65188.0 ns @ 2932460 kHz; team-4/r0: 31839.0 ns @ 2952855 kHz; team-4/r1: 32359.0 ns @ 2949747 kHz; team-4/r2: 32049.0 ns @ 2935953 kHz; team-4/r3: 23400.0 ns @ 2926939 kHz; team-4/r4: 32659.0 ns @ 2932460 kHz; team-8/r0: 23220.0 ns @ 2952855 kHz; team-8/r1: 24049.0 ns @ 2949747 kHz; team-8/r2: 23219.0 ns @ 2935953 kHz; team-8/r3: 23749.0 ns @ 2926939 kHz; team-8/r4: 23349.0 ns @ 2932460 kHz |
| `474` | `16x512x512 f @2T` | skinny-m | win | `team-2` | 47.56 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2954.150 | 2969.147 | — |
| `475` | `16x512x512 f @4T` | skinny-m | win | `team-4` | 23.53 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2915.113 | 2969.074 | — |
| `476` | `16x512x512 f @8T` | skinny-m | win | `team-8` | 12.45 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2930.555 | 2970.143 | — |
| `477` | `16x512x512 c @2T` | skinny-m | win | `team-2` | 65.67 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2956.234 | 2970.447 | — |
| `478` | `16x512x512 c @4T` | skinny-m | win | `team-4` | 38.20 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2927.565 | 2967.118 | — |
| `479` | `16x512x512 c @8T` | skinny-m | win | `team-8` | 22.46 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2936.062 | 2967.736 | — |
| `480` | `512x4x512 f @2T` | skinny-n | win | `team-2` | 23.10 us | 2412 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2957.921 | 2970.444 | — |
| `481` | `512x4x512 f @4T` | skinny-n | win | `team-4` | 12.02 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2946.498 | 2967.382 | — |
| `482` | `512x4x512 f @8T` | skinny-n | flat | `team-4` | 12.12 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2917.772 | 2966.157 | team-1/r0: 44838.0 ns @ 2938333 kHz; team-1/r1: 44798.0 ns @ 2939075 kHz; team-1/r2: 44803.5 ns @ 2921450 kHz; team-1/r3: 44978.0 ns @ 2917772 kHz; team-1/r4: 44758.0 ns @ 2954009 kHz; team-2/r0: 23119.0 ns @ 2938333 kHz; team-2/r1: 23210.0 ns @ 2939075 kHz; team-2/r2: 23159.5 ns @ 2921450 kHz; team-2/r3: 23130.0 ns @ 2917772 kHz; team-2/r4: 23139.0 ns @ 2954009 kHz; team-4/r0: 12050.0 ns @ 2938333 kHz; team-4/r1: 12139.0 ns @ 2939075 kHz; team-4/r2: 12130.0 ns @ 2921450 kHz; team-4/r3: 12120.0 ns @ 2917772 kHz; team-4/r4: 12019.0 ns @ 2954009 kHz; team-8/r0: 12160.0 ns @ 2938333 kHz; team-8/r1: 12279.0 ns @ 2939075 kHz; team-8/r2: 12150.0 ns @ 2921450 kHz; team-8/r3: 12210.0 ns @ 2917772 kHz; team-8/r4: 12220.0 ns @ 2954009 kHz |
| `483` | `512x4x512 c @2T` | skinny-n | win | `team-2` | 28.87 us | 2412 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2958.907 | 2970.383 | — |
| `484` | `512x4x512 c @4T` | skinny-n | win | `team-4` | 14.26 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2951.989 | 2969.508 | — |
| `485` | `512x4x512 c @8T` | skinny-n | win | `team-8` | 7.88 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2918.470 | 2966.577 | — |
| `486` | `512x8x512 f @2T` | skinny-n | win | `team-2` | 45.59 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2959.246 | 2971.034 | — |
| `487` | `512x8x512 f @4T` | skinny-n | win | `team-4` | 23.59 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2936.753 | 2965.828 | — |
| `488` | `512x8x512 f @8T` | skinny-n | win | `team-8` | 23.10 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2935.082 | 2968.094 | — |
| `489` | `512x8x512 c @2T` | skinny-n | win | `team-2` | 29.09 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2958.279 | 2969.772 | — |
| `490` | `512x8x512 c @4T` | skinny-n | win | `team-4` | 14.31 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2942.322 | 2968.921 | — |
| `491` | `512x8x512 c @8T` | skinny-n | win | `team-8` | 7.92 us | 4020 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2911.794 | 2966.462 | — |
| `492` | `512x16x512 f @2T` | skinny-n | win | `team-2` | 65.95 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2945.832 | 2969.798 | — |
| `493` | `512x16x512 f @4T` | skinny-n | win | `team-4` | 38.15 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2939.847 | 2967.378 | — |
| `494` | `512x16x512 f @8T` | skinny-n | win | `team-8` | 22.63 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2904.395 | 2966.525 | — |
| `495` | `512x16x512 c @2T` | skinny-n | win | `team-2` | 47.61 us | 2010 | `freq-2T-rep<R>.csv` | PASS | `8-9` | 16 | 2954.066 | 2968.620 | — |
| `496` | `512x16x512 c @4T` | skinny-n | win | `team-4` | 23.56 us | 3015 | `freq-4T-rep<R>.csv` | PASS | `8-11` | 16 | 2941.840 | 2970.933 | — |
| `497` | `512x16x512 c @8T` | skinny-n | win | `team-8` | 12.53 us | 4824 | `freq-8T-rep<R>.csv` | PASS | `8-15` | 16 | 2922.862 | 2969.743 | — |
<!-- /tune-report:cells -->

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T13:14:53.187255Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `aocl` 5.2.0, linked shared, kernel `blis=zen5, flame=avx512`, openmp threading, config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `evo2-zen5-16c-smt-off` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every timed cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 3 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.46%, worst 478.54% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 547 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.96%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00137 ± 1e-05 (W 8.94427e-06) | 0.00511 ± 0.000200749 (W 0.000343136) | 0.00091 ± 1.1547e-05 (W 3.04959e-05) | 🔵 colmat 3.73× faster than `faer` | 🔴 colmat 1.51× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00318 ± 0.00016563 (W 0.000211861) | 0.006539 ± 0.000271932 (W 0.000664546) | 0.00328 ± 2.64575e-05 (W 7.8867e-05) | 🔵 colmat 2.06× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00578 ± 9.64365e-05 (W 0.000171628) | 0.01059 ± 0.000400541 (W 0.000812408) | 0.00499 ± 5e-05 (W 7.7461e-05) | 🔵 colmat 1.83× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00806 ± 0.000177455 (W 0.00016288) | 0.015059 ± 0.000187378 (W 0.000503966) | 0.00946 ± 0.000306181 (W 0.000221728) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015339 ± 0.000139644 (W 0.000201572) | 0.021859 ± 0.000463573 (W 0.000323574) | 0.016609 ± 0.000243414 (W 0.000208584) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030559 ± 0.000445009 (W 0.000443543) | 0.347089 ± 0.0070701 (W 0.00494534) | 0.035119 ± 0.00264252 (W 0.000157274) | 🔵 colmat 11.36× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.089067 ± 0.000311636 (W 0.000216948) | 0.488965 ± 0.000879451 (W 0.00335118) | 0.094657 ± 0.00395414 (W 0.000868545) | 🔵 colmat 5.49× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.487275 ± 0.00604376 (W 0.00491045) | 0.795756 ± 0.00523884 (W 0.0222244) | 0.417268 ± 0.0084935 (W 0.00587523) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.34116 ± 0.0153341 (W 0.036055) | 1.94922 ± 0.0156501 (W 0.0643807) | 0.803145 ± 0.0707359 (W 0.00227635) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.67× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037648 ± 0.000409964 (W 0.000826183) | 0.207084 ± 7.0946e-05 (W 0.00362569) | 0.054658 ± 0.000698665 (W 0.000767501) | 🔵 colmat 5.50× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.071377 ± 0.000598323 (W 0.00161896) | 0.149085 ± 0.000686319 (W 0.00276805) | 0.074297 ± 0.000765524 (W 0.00130455) | 🔵 colmat 2.09× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.038029 ± 0.000339907 (W 0.00258529) | 0.158685 ± 0.00313522 (W 0.00241587) | 0.037299 ± 0.000102031 (W 0.000509399) | 🔵 colmat 4.17× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035579 ± 0.000472476 (W 0.000528365) | 0.047848 ± 0.000639625 (W 0.00159623) | 0.041398 ± 0.000613846 (W 0.000341673) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0014 ± 2.51661e-05 (W 1.30384e-05) | 0.00515 ± 0.000387036 (W 0.000947697) | 0.00087 ± 3.60555e-05 (W 3.89872e-05) | 🔵 colmat 3.68× faster than `faer` | 🔴 colmat 1.61× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00315 ± 0 (W 1.79778e-05) | 0.00673 ± 0.000314897 (W 0.000621546) | 0.003249 ± 5.1449e-05 (W 0.000100748) | 🔵 colmat 2.14× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005639 ± 0.0001138 (W 0.00010334) | 0.011349 ± 0.000205525 (W 0.000738218) | 0.00497 ± 2.51661e-05 (W 9.02774e-05) | 🔵 colmat 2.01× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007779 ± 0.000148224 (W 0.000221179) | 0.015029 ± 8.35484e-05 (W 0.000466805) | 0.00945 ± 0.000292803 (W 0.000302126) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.014839 ± 0.000144535 (W 0.000183721) | 0.02153 ± 0.000513177 (W 0.000268541) | 0.01696 ± 0.000105987 (W 0.000165197) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030499 ± 4.53909e-05 (W 0.000161716) | 0.346109 ± 0.00349295 (W 0.00856912) | 0.031429 ± 9.86577e-05 (W 0.000293513) | 🔵 colmat 11.35× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.086778 ± 0.000661355 (W 0.000289039) | 0.490595 ± 0.00190482 (W 0.00407843) | 0.089257 ± 0.000780833 (W 0.000404324) | 🔵 colmat 5.65× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.488525 ± 0.0390523 (W 0.00473507) | 0.795435 ± 0.00341051 (W 0.0282006) | 0.365739 ± 0.00373366 (W 0.00413573) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.34× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.35222 ± 0.0166557 (W 0.0379105) | 1.85635 ± 0.0563932 (W 0.0952685) | 0.759507 ± 0.0500412 (W 0.00248714) | 🔵 colmat 1.37× faster than `faer` | 🔴 colmat 1.78× slower than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.028869 ± 0.000388115 (W 0.000234989) | 0.079957 ± 0.000734927 (W 0.00218369) | 0.033199 ± 0.000367002 (W 0.000703292) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.074758 ± 0.000783899 (W 0.00185598) | 0.200854 ± 0.00458746 (W 0.00770162) | 0.114127 ± 0.0023062 (W 0.00126154) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.034879 ± 0.000417971 (W 0.000319364) | 0.049868 ± 0.0010745 (W 0.00203973) | 0.041339 ± 0.000393954 (W 0.000330648) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037978 ± 0.000224678 (W 0.000294973) | 0.158645 ± 0.0162427 (W 0.0159407) | 0.036889 ± 0.000270069 (W 0.000504182) | 🔵 colmat 4.18× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00211 ± 4.0501e-05 (W 3.19374e-05) | 0.00327 ± 1.57162e-05 (W 3.36155e-05) | 0.00285 ± 4.93288e-05 (W 0.0001025) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.005819 ± 0.000170001 (W 0.000141273) | 0.012049 ± 0.000115572 (W 0.000522583) | 0.005789 ± 2.52389e-05 (W 9.64064e-05) | 🔵 colmat 2.07× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00944 ± 0.000175529 (W 0.000194307) | 0.01758 ± 0.00035689 (W 0.000777526) | 0.01166 ± 0.000178998 (W 0.000331643) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01647 ± 0.000205029 (W 0.000264506) | 0.022159 ± 0.000128582 (W 0.000462807) | 0.01972 ± 0.000387428 (W 0.000245559) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044918 ± 6.0803e-05 (W 0.000205814) | 0.058558 ± 0.000709718 (W 0.000743794) | 0.054348 ± 0.000459239 (W 0.000259326) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.099857 ± 0.000385781 (W 0.000273441) | 0.399987 ± 0.00809596 (W 0.0135762) | 0.149335 ± 0.00296726 (W 0.00163505) | 🔵 colmat 4.01× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.661319 ± 0.00209787 (W 0.0191242) | 0.929371 ± 0.00741882 (W 0.0456642) | 0.393568 ± 0.00843475 (W 0.00277327) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.68× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.16881 ± 0.00149373 (W 0.00508901) | 1.28042 ± 0.00753305 (W 0.147203) | 1.08582 ± 0.0171883 (W 0.00264304) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 3.11122 ± 0.046367 (W 0.0725963) | 3.12024 ± 0.0305459 (W 0.0422618) | 3.37006 ± 0.00291349 (W 0.00803587) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.111877 ± 0.0015466 (W 0.000477127) | 0.31283 ± 0.00388793 (W 0.00433944) | 0.145136 ± 0.000421379 (W 0.000799769) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.136495 ± 0.000840072 (W 0.00182651) | 0.270672 ± 0.000641654 (W 0.00326849) | 0.140086 ± 0.000898436 (W 0.00183447) | 🔵 colmat 1.98× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.098816 ± 0.000255246 (W 0.00119047) | 0.251312 ± 0.00889092 (W 0.00947245) | 0.105056 ± 8.72372e-05 (W 0.00100585) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100387 ± 0.000584123 (W 0.000541175) | 0.117737 ± 0.00150667 (W 0.00078115) | 0.125596 ± 0.000513258 (W 0.00053106) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00216 ± 4.50925e-05 (W 2.88097e-05) | 0.00329 ± 2.08167e-05 (W 3.49285e-05) | 0.00282 ± 2.64575e-05 (W 9.1214e-05) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00606 ± 0.000228546 (W 0.000149148) | 0.01255 ± 0.000145717 (W 0.000558013) | 0.00573 ± 9.50438e-06 (W 0.000150639) | 🔵 colmat 2.07× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009 ± 7.23418e-05 (W 0.000157395) | 0.018219 ± 0.00103229 (W 0.000441972) | 0.01189 ± 0.000497052 (W 0.000216139) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01627 ± 0.00011576 (W 0.000184245) | 0.0217 ± 0.000201495 (W 0.000364936) | 0.01957 ± 0.00105054 (W 0.000173584) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043938 ± 0.000312021 (W 0.000326186) | 0.057968 ± 0.000448442 (W 0.000396741) | 0.054528 ± 0.000678005 (W 0.000490102) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.099657 ± 8.18535e-05 (W 0.000195269) | 0.398398 ± 0.00604124 (W 0.0136976) | 0.135986 ± 0.000314399 (W 0.00132599) | 🔵 colmat 4.00× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.657169 ± 0.00269699 (W 0.0213186) | 0.927421 ± 0.00758575 (W 0.0853819) | 0.374779 ± 0.00200778 (W 0.00124307) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.75× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.16364 ± 0.0434195 (W 0.00537088) | 1.28911 ± 0.103323 (W 0.0720506) | 0.98331 ± 0.0212373 (W 0.00423745) | · | 🔴 colmat 1.18× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.09338 ± 0.0193055 (W 0.0799328) | 3.0845 ± 0.0349798 (W 0.0525121) | 3.38308 ± 0.0455223 (W 0.00537072) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102987 ± 0.000926301 (W 0.000961612) | 1.91507 ± 0.0382386 (W 0.105406) | 0.119746 ± 0.000429706 (W 0.00168015) | 🔵 colmat 18.60× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.146365 ± 0.00220229 (W 0.00305814) | 0.331439 ± 0.0039617 (W 0.0106346) | 0.289741 ± 0.00959285 (W 0.00498976) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100467 ± 0.000353695 (W 0.00131379) | 0.117177 ± 0.00331836 (W 0.00287765) | 0.110987 ± 0.000385007 (W 0.00167678) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098707 ± 0.000197569 (W 0.000384672) | 0.260002 ± 0.00526899 (W 0.0441226) | 0.100847 ± 0.000345109 (W 0.00125089) | 🔵 colmat 2.63× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.52753e-05 (W 3.08221e-05) | 0.00491 ± 0.000208087 (W 0.000388161) | 0.006569 ± 0.000248818 (W 0.000274241) | 🔵 colmat 7.67× faster than `faer` | 🔵 colmat 10.26× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00238 ± 3.21455e-05 (W 0.000102475) | 0.00502 ± 5.52298e-05 (W 0.000394388) | 0.006649 ± 0.000164044 (W 0.000327653) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00454 ± 6.08276e-05 (W 2.70185e-05) | 0.00673 ± 0.000235797 (W 0.000468808) | 0.00809 ± 0.000136137 (W 0.000435454) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00709 ± 0.000133167 (W 0.000176415) | 0.00983 ± 0.000130128 (W 0.00029358) | 0.008889 ± 0.000141599 (W 0.0003694) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00902 ± 0.000164418 (W 0.00011096) | 0.02022 ± 4.56107e-05 (W 0.000238777) | 0.013219 ± 0.00035609 (W 0.000428639) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017829 ± 0.000396342 (W 0.00025038) | 0.393648 ± 0.00217293 (W 0.00856112) | 0.018999 ± 0.000348281 (W 0.00035737) | 🔵 colmat 22.08× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.64 of the difference) | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045509 ± 0.000100135 (W 0.000253896) | 0.64233 ± 0.00269146 (W 0.00539017) | 0.057818 ± 0.000495076 (W 0.00168567) | 🔵 colmat 14.11× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.104727 ± 0.000519904 (W 0.000351571) | 0.835945 ± 0.0570983 (W 0.0659988) | 0.134346 ± 0.00594684 (W 0.000786149) | 🔵 colmat 7.98× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.675459 ± 0.00206171 (W 0.00513785) | 1.15271 ± 0.00309504 (W 0.010966) | 0.436106 ± 0.00116565 (W 0.00225363) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.032279 ± 0.000178979 (W 0.000370203) | 0.199774 ± 5.85947e-05 (W 0.00318527) | 0.059868 ± 0.00493033 (W 0.000497815) | 🔵 colmat 6.19× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.053229 ± 6.98594e-05 (W 0.000234186) | 0.083347 ± 0.00282511 (W 0.00240769) | 0.050739 ± 0.000289656 (W 0.000690055) | 🔵 colmat 1.57× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.019439 ± 0.000415933 (W 0.000311774) | 0.082657 ± 0.000767398 (W 0.0024076) | 0.02107 ± 0.000152306 (W 0.000318332) | 🔵 colmat 4.25× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.023079 ± 0.000315013 (W 0.000360719) | 0.026719 ± 0.000383823 (W 0.00103728) | 0.025449 ± 0.000424774 (W 0.000203642) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.52753e-05 (W 3.46728e-05) | 0.0049 ± 0.00042501 (W 0.000398961) | 0.00639 ± 0.00010583 (W 0.000173491) | 🔵 colmat 7.66× faster than `faer` | 🔵 colmat 9.98× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00243 ± 1.1547e-05 (W 9.39681e-05) | 0.00507 ± 0.000212211 (W 0.000448889) | 0.00642 ± 0.000345012 (W 0.000304953) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00328 ± 6.35085e-05 (W 3.06301e-05) | 0.0073 ± 0.000221886 (W 0.000626763) | 0.00793 ± 0.000165025 (W 0.000287267) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00585 ± 0.000251064 (W 0.000171337) | 0.01087 ± 0.000365445 (W 0.000393143) | 0.00906 ± 0.000381904 (W 0.000335865) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00906 ± 0.000138924 (W 0.000125806) | 0.020439 ± 0.000207895 (W 0.000341813) | 0.01283 ± 0.000304183 (W 0.000297861) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017049 ± 0.000275923 (W 0.000153014) | 0.393038 ± 0.00219643 (W 0.0078986) | 0.01874 ± 0.000100201 (W 0.00021364) | 🔵 colmat 23.05× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044419 ± 0.000371089 (W 0.000204573) | 0.64311 ± 0.00101786 (W 0.0030512) | 0.057338 ± 4.95681e-05 (W 0.000444241) | 🔵 colmat 14.48× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.104447 ± 0.000208471 (W 0.000315619) | 0.818355 ± 0.158484 (W 0.161061) | 0.129476 ± 0.00183372 (W 0.00113715) | 🔵 colmat 7.84× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.673489 ± 0.00372052 (W 0.00264574) | 1.15151 ± 0.00431879 (W 0.00561043) | 0.438316 ± 0.0104005 (W 0.00277617) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.54× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02702 ± 0.000336066 (W 0.000191964) | 0.489725 ± 0.0158147 (W 0.0176401) | 0.038249 ± 0.000612726 (W 0.000510221) | 🔵 colmat 18.12× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.051988 ± 0.00371826 (W 0.000646998) | 0.071487 ± 0.00141161 (W 0.00515498) | 0.057108 ± 0.00072343 (W 0.000590512) | 🔵 colmat 1.38× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.023269 ± 0.000224448 (W 0.000248436) | 0.02703 ± 0.000822537 (W 0.000740962) | 0.025099 ± 0.000329819 (W 0.000342979) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.01971 ± 0.000501046 (W 0.00048362) | 0.082757 ± 0.00095861 (W 0.00156353) | 0.021239 ± 0.000361138 (W 0.000276241) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0021 ± 4.04145e-05 (W 1.30384e-05) | 0.00532 ± 0.000380832 (W 0.000510049) | 0.00262 ± 4.16333e-05 (W 5.78792e-05) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00479 ± 4.58258e-05 (W 5.21364e-05) | 0.00965 ± 0.00027005 (W 0.000558744) | 0.00389 ± 4e-05 (W 5.28129e-05) | 🔵 colmat 2.01× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00988 ± 0.000158368 (W 0.000222419) | 0.01671 ± 0.000448476 (W 0.000802323) | 0.00886 ± 0.000175586 (W 0.000238965) | 🔵 colmat 1.69× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010549 ± 0.000191251 (W 7.83211e-05) | 0.021489 ± 0.000226474 (W 0.000492257) | 0.01325 ± 0.000240208 (W 0.000274413) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02437 ± 0.0001155 (W 0.000174417) | 0.030679 ± 0.000336006 (W 0.000751837) | 0.026249 ± 3.45977e-05 (W 0.000287384) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.052319 ± 0.000369013 (W 0.000163472) | 0.354369 ± 0.00193092 (W 0.00458017) | 0.055768 ± 0.00214794 (W 0.000562334) | 🔵 colmat 6.77× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.161195 ± 0.000415251 (W 0.00105047) | 0.551423 ± 0.0026024 (W 0.00377322) | 0.164515 ± 0.000943204 (W 0.00134331) | 🔵 colmat 3.42× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.669429 ± 0.00193686 (W 0.00513585) | 0.97018 ± 0.00360215 (W 0.00905601) | 1.00513 ± 0.00657895 (W 0.00431332) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.94252 ± 0.00405671 (W 0.00678661) | 2.52791 ± 0.00875374 (W 0.038135) | 1.49263 ± 0.0228195 (W 0.0777357) | 🔵 colmat 1.30× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064358 ± 0.00191443 (W 0.00045225) | 0.305941 ± 0.00225403 (W 0.00365586) | 0.069388 ± 0.000248797 (W 0.00167027) | 🔵 colmat 4.75× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.071978 ± 0.000398447 (W 0.0016359) | 0.154285 ± 0.000750022 (W 0.00560018) | 0.101107 ± 0.000780833 (W 0.00229834) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.053498 ± 0.0002495 (W 0.000135504) | 0.176484 ± 0.000909 (W 0.00243502) | 0.053469 ± 0.000420603 (W 0.000398939) | 🔵 colmat 3.30× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052338 ± 0.000184752 (W 0.000247251) | 0.062308 ± 0.000171561 (W 0.00224433) | 0.061658 ± 0.000323574 (W 0.000372062) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00171 ± 4.16333e-05 (W 2.88097e-05) | 0.005429 ± 9.9985e-05 (W 0.000462704) | 0.00259 ± 2.64575e-05 (W 7.53538e-05) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00367 ± 8.66025e-05 (W 2.54951e-05) | 0.00926 ± 0.000192959 (W 0.000706734) | 0.00386 ± 4.04145e-05 (W 8.93991e-05) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` (marginal: spread 0.79 of the difference) | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00665 ± 0.000183576 (W 0.000107094) | 0.01723 ± 2.5697e-05 (W 0.000463276) | 0.00886 ± 0.000172143 (W 0.000236897) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00984 ± 0.000214166 (W 0.000224663) | 0.021709 ± 5.74195e-05 (W 0.000475929) | 0.01315 ± 0.000268217 (W 0.00031242) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02376 ± 7.83603e-05 (W 0.000210642) | 0.030769 ± 7.2111e-05 (W 0.00139263) | 0.026049 ± 0.000141774 (W 0.000354232) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.052018 ± 0.000119876 (W 0.000112166) | 0.351499 ± 0.00280542 (W 0.00575888) | 0.054668 ± 0.00016773 (W 0.000324623) | 🔵 colmat 6.76× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.158155 ± 0.000241109 (W 0.00105876) | 0.552313 ± 0.00122022 (W 0.00533357) | 0.159385 ± 0.000358097 (W 0.000843119) | 🔵 colmat 3.49× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.669889 ± 0.00016328 (W 0.00386641) | 0.972621 ± 0.00499424 (W 0.0503671) | 0.934561 ± 0.0589577 (W 0.0157304) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.94399 ± 0.0291689 (W 0.038844) | 2.50633 ± 0.00509895 (W 0.149942) | 1.45741 ± 0.021883 (W 0.0415589) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059538 ± 0.000612944 (W 0.000601497) | 0.97152 ± 0.0278108 (W 0.0459668) | 0.053738 ± 0.000276225 (W 0.000458399) | 🔵 colmat 16.32× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.075648 ± 0.000913898 (W 0.00155088) | 0.193104 ± 0.00140119 (W 0.0106511) | 0.143005 ± 0.00492743 (W 0.00707108) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052328 ± 0.0001905 (W 0.000145156) | 0.061908 ± 0.000667108 (W 0.00219018) | 0.061108 ± 0.000760986 (W 0.000946483) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053268 ± 0.000194449 (W 0.000233033) | 0.174814 ± 0.0152563 (W 0.00482517) | 0.053298 ± 0.000506291 (W 0.000215433) | 🔵 colmat 3.28× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00463 ± 1.73205e-05 (W 5.14218e-05) | 0.00531 ± 9.53939e-05 (W 2.94822e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00583 ± 5.2915e-05 (W 3.79631e-05) | 0.00496 ± 2.08167e-05 (W 5.63933e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.017709 ± 0.000270062 (W 0.000311397) | 0.026609 ± 0.00174506 (W 0.00153377) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020329 ± 0.000173494 (W 0.000104548) | 0.029559 ± 0.0341448 (W 0.00450132) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.043439 ± 0.000352846 (W 0.000986947) | 0.064518 ± 0.00406564 (W 0.00820717) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.046768 ± 0.000918822 (W 0.000195848) | 0.063878 ± 0.00136053 (W 0.00664667) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077758 ± 0.000433325 (W 0.00181877) | 0.192384 ± 0.00557371 (W 0.00708641) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.070418 ± 0.00170502 (W 0.00029715) | 0.112296 ± 0.00108131 (W 0.0101861) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.263582 ± 0.000461194 (W 0.00271415) | 1.55336 ± 0.00147256 (W 0.014301) | - | 🔵 colmat 5.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.485525 ± 0.00398497 (W 0.00402556) | 0.682718 ± 0.0448201 (W 0.0295083) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.984059 ± 0.00515162 (W 0.00294065) | 8.72485 ± 0.329448 (W 0.18928) | - | 🔵 colmat 8.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.13182 ± 0.0162233 (W 0.00756601) | 4.83436 ± 0.0447047 (W 0.0876147) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.217733 ± 0.00323522 (W 0.00260507) | 0.728366 ± 0.00687807 (W 0.0130749) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.204524 ± 0.00175678 (W 0.0020946) | 0.350549 ± 0.00425759 (W 0.0039376) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.49087 ± 0.0497719 (W 0.4768) | 23.2427 ± 0.140971 (W 0.341512) | - | 🔵 colmat 9.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.30212 ± 0.0295359 (W 0.00988895) | 8.59702 ± 1.10542 (W 0.331124) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02311 ± 0.0186302 (W 0.0101472) | 12.6906 ± 0.178417 (W 0.215726) | - | 🔵 colmat 12.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.00086 ± 0.0295965 (W 0.072576) | 7.41496 ± 0.494332 (W 0.190481) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.101587 ± 0.00164573 (W 0.00146057) | 0.443687 ± 0.00460158 (W 0.00656937) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.126336 ± 0.00254486 (W 0.00114184) | 0.269392 ± 0.00989234 (W 0.00453404) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006729 ± 3.61985e-05 (W 3.06464e-05) | 0.005899 ± 8.6122e-05 (W 3.9802e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00854 ± 6.6335e-05 (W 0.00014698) | 0.00703 ± 0.00024191 (W 0.000135599) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.031819 ± 0.000719745 (W 7.64853e-05) | 0.028839 ± 0.000400791 (W 7.01427e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035828 ± 0.000350039 (W 0.000231379) | 0.031199 ± 0.000150444 (W 0.000205791) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.109967 ± 0.0019285 (W 0.000851443) | 0.085437 ± 0.000480802 (W 0.000807423) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.120676 ± 0.000221886 (W 0.00172706) | 0.089887 ± 0.000230688 (W 0.00135516) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.215113 ± 0.00161456 (W 0.00110338) | 0.208304 ± 0.00100015 (W 0.00138882) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.229513 ± 0.000111355 (W 0.00161428) | 0.210154 ± 0.00103393 (W 0.00123079) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.798955 ± 0.00291797 (W 0.00202952) | 2.07676 ± 0.00610194 (W 0.0044419) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.996668 ± 0.00998832 (W 0.00295754) | 1.83163 ± 0.00758961 (W 0.00519655) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.37278 ± 0.016926 (W 0.00760674) | 12.8708 ± 0.0160753 (W 0.438279) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.35687 ± 0.0417589 (W 0.010394) | 12.6507 ± 0.103756 (W 0.109063) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.380438 ± 0.00167977 (W 0.0010779) | 0.807924 ± 0.00419293 (W 0.00261293) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.353119 ± 0.00167793 (W 0.00221321) | 0.543442 ± 0.00267622 (W 0.00444607) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.82817 ± 0.0186648 (W 0.0189237) | 28.7043 ± 0.0584939 (W 1.43262) | - | 🔵 colmat 4.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.51289 ± 0.119268 (W 0.056131) | 11.7113 ± 0.553161 (W 0.603338) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.66077 ± 0.0435018 (W 0.00893824) | 7.65036 ± 0.243209 (W 0.100808) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.21978 ± 0.123748 (W 0.0793308) | 24.3597 ± 0.280487 (W 0.0675762) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.248112 ± 0.00127944 (W 0.00123876) | 0.511055 ± 0.00105412 (W 0.00128693) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.518684 ± 0.00180629 (W 0.00101432) | 0.834023 ± 0.0151797 (W 0.00348951) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00263 ± 3.60555e-05 (W 2.19089e-05) | 0.00273 ± 0.000841564 (W 2.23607e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.002169 ± 9.50438e-06 (W 4.08656e-05) | 0.00213 ± 0.000104213 (W 3.91152e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00855 ± 2.12211e-05 (W 3.54443e-05) | 0.01962 ± 0.036747 (W 2.88652e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007639 ± 2.66521e-05 (W 5.1674e-05) | 0.01137 ± 6.60328e-05 (W 0.000142475) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018659 ± 0.00027005 (W 8.66216e-05) | 0.041159 ± 0.000952002 (W 0.00199795) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01809 ± 0.000111355 (W 7.19048e-05) | 0.033379 ± 0.000641275 (W 0.00269515) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029449 ± 0.000166433 (W 0.000142021) | 0.071727 ± 0.0348673 (W 0.0296901) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034878 ± 0.000238069 (W 0.000264419) | 0.058798 ± 0.00265667 (W 0.00575928) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.100646 ± 0.0014615 (W 0.0005351) | 0.408937 ± 0.0433648 (W 0.0203179) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.135206 ± 0.00280115 (W 0.000692726) | 0.265211 ± 0.00903104 (W 0.00533533) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.365968 ± 0.00292264 (W 0.00385987) | 1.56753 ± 0.005497 (W 0.0322709) | - | 🔵 colmat 4.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.572341 ± 0.0188524 (W 0.00240078) | 1.85958 ± 0.324465 (W 0.0244305) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 1e-05 (W 2.04939e-05) | 0.00045 ± 5.7735e-06 (W 1.64317e-05) | 0.00063 ± 0 (W 2.82843e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00114 ± 9.50438e-06 (W 2.34521e-05) | 0.00104 ± 1e-05 (W 1.92354e-05) | 0.0012 ± 0 (W 2.50998e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00201 ± 0 (W 3.91152e-05) | 0.00188 ± 1.09697e-05 (W 0.00011234) | 0.00178 ± 1.1547e-05 (W 2.23607e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.86 of the difference) | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00305 ± 5.03322e-05 (W 3.60721e-05) | 0.00283 ± 6.08276e-06 (W 3.6417e-05) | 0.00244 ± 0 (W 2.48998e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00803 ± 1.12694e-05 (W 0.000125169) | 0.00761 ± 4.16333e-05 (W 5.34247e-05) | 0.00541 ± 4.16333e-05 (W 3.71484e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.48× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02155 ± 0.000391932 (W 0.000162899) | 0.024239 ± 0.000482804 (W 0.000546487) | 0.019629 ± 6.62596e-05 (W 0.000183105) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00497 ± 0.000155027 (W 2.19818e-05) | 0.00571 ± 8.14453e-05 (W 3.3003e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00669 ± 2.70247e-05 (W 8.13892e-05) | 0.005559 ± 5.00033e-05 (W 4.93579e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01687 ± 0.000311834 (W 0.000215537) | 0.027629 ± 0.00212467 (W 0.00224846) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021689 ± 6.65833e-05 (W 6.97008e-05) | 0.02305 ± 0.00339507 (W 0.00332739) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.034768 ± 0.000285021 (W 0.000466508) | 0.061408 ± 0.00106369 (W 0.00458352) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049618 ± 0.0002105 (W 0.000512896) | 0.055518 ± 0.00308571 (W 0.00415759) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.061488 ± 0.000315013 (W 0.000776327) | 0.161964 ± 0.00691494 (W 0.00732391) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.071948 ± 0.00128493 (W 0.000257069) | 0.109256 ± 0.00701193 (W 0.0074511) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.250022 ± 0.0042768 (W 0.00277815) | 1.15813 ± 0.00800388 (W 0.0131561) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30208 ± 0.00503448 (W 0.00186264) | 0.570602 ± 0.00415486 (W 0.0220358) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.91736 ± 0.0102787 (W 0.0905965) | 7.13135 ± 0.275854 (W 0.0898326) | - | 🔵 colmat 7.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.22369 ± 0.0210664 (W 0.00476656) | 4.52841 ± 0.265442 (W 0.0689065) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01341 ± 9.41293e-05 (W 7.18631e-05) | 0.053448 ± 0.00133088 (W 0.00212849) | - | 🔵 colmat 3.99× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.035399 ± 3.51188e-05 (W 0.000419251) | 0.283771 ± 0.00319228 (W 0.00534418) | - | 🔵 colmat 8.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.070478 ± 0.000510033 (W 0.000525195) | 0.584101 ± 0.00537539 (W 0.0100342) | - | 🔵 colmat 8.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.132635 ± 0.000680551 (W 0.000551816) | 0.922451 ± 0.0617022 (W 0.0104674) | - | 🔵 colmat 6.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.469875 ± 0.0019201 (W 0.00158065) | 3.38976 ± 0.234794 (W 0.0366309) | - | 🔵 colmat 7.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 1.53389 ± 0.00254118 (W 0.00379036) | 15.9619 ± 0.612378 (W 1.13275) | - | 🔵 colmat 10.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.429786 ± 0.00148627 (W 0.0026522) | 2.99269 ± 0.0405444 (W 0.130047) | - | 🔵 colmat 6.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 5.36573 ± 0.0220053 (W 0.0234995) | 55.93 ± 0.753202 (W 1.26318) | - | 🔵 colmat 10.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.14629 ± 0.438376 (W 0.119278) | 7.24622 ± 0.0790749 (W 0.117018) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.370598 ± 0.0024102 (W 0.004228) | 0.674579 ± 0.00828853 (W 0.0107229) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0215 ± 0.00032393 (W 0.000102001) | 0.063018 ± 0.00215375 (W 0.00192337) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.01395 ± 0.000143075 (W 5.38544e-05) | 0.057688 ± 0.00141453 (W 0.00236655) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.066698 ± 9.07377e-05 (W 0.000385914) | 0.32771 ± 0.00974135 (W 0.00333694) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.052719 ± 0.000166533 (W 0.000204344) | 0.288001 ± 0.00749128 (W 0.00442996) | - | 🔵 colmat 5.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.126136 ± 0.000807733 (W 0.00097017) | 0.695228 ± 0.0152506 (W 0.00936409) | - | 🔵 colmat 5.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.120246 ± 0.000143643 (W 0.00152759) | 0.606011 ± 0.0194137 (W 0.00535061) | - | 🔵 colmat 5.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.235452 ± 0.00132106 (W 0.00271505) | 1.0818 ± 0.0354941 (W 0.0169646) | - | 🔵 colmat 4.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.263312 ± 0.000292695 (W 0.00140394) | 0.94695 ± 0.0231653 (W 0.0107799) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.631309 ± 0.00313077 (W 0.00271452) | 3.77697 ± 0.515157 (W 0.0209485) | - | 🔵 colmat 5.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 1.02283 ± 0.00667766 (W 0.00518888) | 3.02116 ± 0.165421 (W 0.0722433) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.35093 ± 0.0505117 (W 0.00603113) | 18.9033 ± 0.152374 (W 0.451536) | - | 🔵 colmat 8.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.62872 ± 0.00812316 (W 0.0134063) | 11.5762 ± 0.624808 (W 0.742576) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.717497 ± 0.00960826 (W 0.0239235) | 3.12027 ± 0.0579002 (W 0.124481) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.698718 ± 0.00357757 (W 0.00421572) | 1.35863 ± 0.0153794 (W 0.0160344) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.39724 ± 0.0357188 (W 0.0492751) | 60.4686 ± 1.20036 (W 1.55437) | - | 🔵 colmat 7.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 11.8755 ± 0.485316 (W 0.171688) | 26.4486 ± 0.306812 (W 2.24242) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.78047 ± 0.165816 (W 0.0134399) | 7.84595 ± 0.274731 (W 0.141433) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.11191 ± 0.0744369 (W 0.150815) | 11.3602 ± 0.767666 (W 0.320909) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.385688 ± 0.00177907 (W 0.00325428) | 0.703258 ± 0.000630016 (W 0.00786439) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.214773 ± 0.00375374 (W 0.00212556) | 0.605571 ± 0.00198189 (W 0.00839298) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039679 ± 0.000181751 (W 9.47275e-05) | 0.093817 ± 0.000394631 (W 0.000114804) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040149 ± 0.000219393 (W 0.000160301) | 0.094297 ± 0.000287286 (W 0.000643801) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144886 ± 0.000370918 (W 0.00061581) | 0.342559 ± 0.00100494 (W 0.00156646) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144955 ± 0.000154371 (W 0.000148264) | 0.3438 ± 0.00101557 (W 0.00124068) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.360818 ± 0.000838433 (W 0.00120806) | 0.788775 ± 0.00100231 (W 0.000951472) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.357909 ± 0.000985292 (W 0.00171293) | 0.781095 ± 0.0022004 (W 0.00121961) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.689268 ± 0.0023893 (W 0.00314335) | 1.44755 ± 0.00584717 (W 0.00910567) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.687878 ± 0.00232413 (W 0.00119162) | 1.45359 ± 0.00697072 (W 0.014943) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.13435 ± 0.00438501 (W 0.00865168) | 7.84401 ± 0.041859 (W 0.0327418) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.13283 ± 0.0037907 (W 0.00854067) | 7.91925 ± 0.0499449 (W 0.00788522) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 16.5114 ± 0.856459 (W 0.169848) | 33.2053 ± 0.281681 (W 0.285387) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 15.0799 ± 0.0177791 (W 0.0222288) | 33.5081 ± 0.162935 (W 1.55423) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.605131 ± 0.00214628 (W 0.00248506) | 1.60901 ± 0.0137483 (W 0.00822009) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.605721 ± 0.00260639 (W 0.00347115) | 1.62285 ± 4.47911 (W 0.0902739) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 12.9179 ± 0.0177054 (W 0.0285557) | 27.8551 ± 0.212198 (W 1.23159) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.9421 ± 0.0139552 (W 0.615447) | 27.9437 ± 0.23932 (W 1.07788) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.67085 ± 0.0020036 (W 0.00888763) | 24.0037 ± 0.126102 (W 0.995751) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.70338 ± 0.00480989 (W 0.0173625) | 23.9447 ± 0.150791 (W 0.192472) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.562602 ± 0.00126116 (W 0.00154036) | 1.59824 ± 0.0323548 (W 0.00862887) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.565252 ± 0.00226841 (W 0.00189963) | 1.63179 ± 0.0718553 (W 0.50294) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096047 ± 0.000485833 (W 0.000102348) | 0.122046 ± 0.00109153 (W 0.0007624) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097127 ± 0.000472899 (W 0.0013448) | 0.121987 ± 0.00770141 (W 0.000231841) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.33225 ± 0.00363166 (W 0.001126) | 0.62733 ± 0.00533971 (W 0.00361452) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33223 ± 0.000426654 (W 0.00145065) | 0.63145 ± 0.00324407 (W 0.00332246) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.671829 ± 0.0021511 (W 0.00206741) | 1.50555 ± 0.0432198 (W 0.0142573) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 0.675859 ± 0.00244884 (W 0.000774896) | 1.51368 ± 0.00722733 (W 0.00861102) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.19332 ± 0.00366952 (W 0.0022869) | 2.10137 ± 0.0503114 (W 0.0526532) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.19801 ± 0.00329437 (W 0.00519797) | 2.11505 ± 0.0511681 (W 0.0623944) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.62436 ± 0.00341812 (W 0.0125173) | 10.4103 ± 0.133434 (W 0.384622) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.64919 ± 0.016783 (W 0.0129263) | 10.4591 ± 0.0872552 (W 0.16014) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 19.7028 ± 0.879231 (W 0.0208563) | 44.1509 ± 0.30222 (W 0.548769) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 19.8532 ± 0.0662862 (W 0.0311997) | 45.8046 ± 1.05057 (W 0.761095) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.849133 ± 0.00358402 (W 0.00323204) | 2.0622 ± 0.00711117 (W 0.0128965) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.865493 ± 0.0064404 (W 0.00622491) | 2.09393 ± 0.00214496 (W 0.0184717) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.5473 ± 1.41001 (W 0.10421) | 37.2616 ± 0.12405 (W 0.775583) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.65 ± 0.145737 (W 0.489286) | 38.6539 ± 3.10577 (W 2.42721) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 12.4784 ± 0.50693 (W 0.0223196) | 33.8932 ± 0.189052 (W 0.551968) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 12.7486 ± 0.0339007 (W 0.0223222) | 34.0535 ± 0.400197 (W 1.63577) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.814824 ± 0.00937816 (W 0.0057885) | 2.04384 ± 0.0234964 (W 0.173183) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.844763 ± 0.00144634 (W 0.00704863) | 2.06599 ± 0.0223798 (W 0.0106714) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.044309 ± 0.00018037 (W 0.00016781) | 0.075027 ± 0.0001757 (W 0.000749437) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.044769 ± 0.000186039 (W 0.00023166) | 0.075518 ± 6.08276e-05 (W 0.000161147) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.129725 ± 0.000291325 (W 0.000588055) | 0.32927 ± 0.00190652 (W 0.00174768) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.140636 ± 0.000330182 (W 0.000839755) | 0.330989 ± 0.00118424 (W 0.00214707) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.242093 ± 0.000257501 (W 0.00143387) | 0.815574 ± 0.00434986 (W 0.00401203) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.243932 ± 0.0016464 (W 0.00141165) | 0.819054 ± 0.00145718 (W 0.00392299) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.410316 ± 0.00180772 (W 0.00191258) | 1.54402 ± 0.00622909 (W 0.00616105) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.415646 ± 0.00180307 (W 0.00105047) | 1.55774 ± 0.00954498 (W 0.0125703) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.43344 ± 0.00832492 (W 0.00322082) | 4.93559 ± 0.0489488 (W 0.149347) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.43405 ± 0.00686373 (W 0.00386067) | 4.94741 ± 0.054531 (W 0.129317) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.54557 ± 0.041844 (W 0.0168384) | 19.8602 ± 0.570893 (W 0.452681) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 5.46307 ± 0.0203091 (W 0.133905) | 19.2356 ± 0.370023 (W 0.364401) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.188894 ± 0.000685493 (W 0.000642523) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.941371 ± 0.00402083 (W 0.00194948) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.28186 ± 0.0124338 (W 0.00550087) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.50345 ± 0.00632194 (W 0.0043398) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 24.0346 ± 0.117975 (W 0.184178) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 157.374 ± 0.194081 (W 0.251109) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00557 ± 0.000140119 (W 0.000164533) | 0.004709 ± 0.00021394 (W 0.000458777) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00569 ± 0.000101737 (W 0.000147024) | 0.00474 ± 0.00013 (W 0.000206398) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01027 ± 6.35085e-06 (W 0.000155802) | 0.021969 ± 0.00377315 (W 0.0035257) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.011419 ± 0.00022974 (W 0.000235047) | 0.021829 ± 0.00404418 (W 0.00260849) | - | 🔵 colmat 1.91× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.029249 ± 0.000272274 (W 0.000412347) | 0.056738 ± 0.00341884 (W 0.00445987) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.029469 ± 0.000196044 (W 0.000246157) | 0.060418 ± 0.000470142 (W 0.00451266) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.040968 ± 0.000334575 (W 0.000633309) | 0.091187 ± 0.00441534 (W 0.00499905) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.040709 ± 0.000262742 (W 0.000683068) | 0.094777 ± 0.00348496 (W 0.00797093) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.132875 ± 0.00116503 (W 0.00161992) | 0.485275 ± 0.0177966 (W 0.0296451) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.132576 ± 0.00124388 (W 0.00117002) | 0.492185 ± 0.0157643 (W 0.0335471) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.65321 ± 0.0108208 (W 0.00299224) | 1.64713 ± 0.0327993 (W 0.0873773) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.64656 ± 0.00459177 (W 0.00247793) | 1.66079 ± 0.0534566 (W 0.0626819) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.091747 ± 0.00118395 (W 0.00363732) | 0.101427 ± 0.00369704 (W 0.0033142) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.096517 ± 0.0037393 (W 0.00498451) | 0.099057 ± 0.00396377 (W 0.00516114) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.83711 ± 0.0229195 (W 0.114611) | 3.86444 ± 0.244125 (W 0.239216) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.83701 ± 0.0107616 (W 0.0407499) | 3.72457 ± 0.221701 (W 0.502312) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00377 ± 6.08276e-05 (W 4.219e-05) | 0.00394 ± 5.7735e-06 (W 3.67423e-05) | 0.00283 ± 2.51661e-05 (W 2.93292e-05) | · | 🔴 colmat 1.33× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00475 ± 6.55744e-05 (W 5.38349e-05) | 0.00488 ± 1e-05 (W 4.94894e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014309 ± 2.6839e-05 (W 0.000106805) | 0.019199 ± 0.00271453 (W 0.00170671) | 0.01781 ± 9.48174e-05 (W 5.71603e-05) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01656 ± 0.000110907 (W 0.000143893) | 0.02238 ± 0.00154886 (W 0.00344876) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027369 ± 2.88675e-05 (W 0.000197773) | 0.048489 ± 0.00403113 (W 0.0043313) | 0.045109 ± 0.000212838 (W 0.000102359) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.038919 ± 0.000621396 (W 0.00161739) | 0.061318 ± 0.00594644 (W 0.00477121) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050139 ± 0.00050065 (W 0.000264396) | 0.097857 ± 0.00929904 (W 0.0130964) | 0.081098 ± 0.000360403 (W 0.000897201) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.057668 ± 0.000150111 (W 0.000337623) | 0.105747 ± 0.00637521 (W 0.0142054) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.201233 ± 0.000880884 (W 0.0026211) | 0.558042 ± 0.0209395 (W 0.0223281) | 0.336829 ± 0.00491526 (W 0.00710477) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.432346 ± 0.00267033 (W 0.00253204) | 0.619461 ± 0.0217923 (W 0.0405208) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.840733 ± 0.00409377 (W 0.00585347) | 2.61792 ± 0.0216998 (W 0.0705226) | 1.23617 ± 0.00972526 (W 0.0117152) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.82634 ± 0.00471735 (W 0.0068262) | 2.87982 ± 0.0540942 (W 0.0665533) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.125616 ± 0.00245092 (W 0.00102984) | 0.274971 ± 0.00404984 (W 0.00610148) | 0.126766 ± 0.000864812 (W 0.00125532) | 🔵 colmat 2.19× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.148075 ± 0.00216203 (W 0.000873831) | 0.332049 ± 0.00701337 (W 0.00460395) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.88698 ± 0.0136164 (W 0.0082945) | 4.06136 ± 0.0887386 (W 0.0652459) | 4.98679 ± 0.111464 (W 0.212144) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.78585 ± 0.0126955 (W 0.00981962) | 5.18243 ± 0.0828257 (W 0.0208676) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.631731 ± 0.00339582 (W 0.00231503) | 1.62348 ± 0.0783112 (W 0.169004) | 1.05908 ± 0.00343935 (W 0.00377728) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.09475 ± 0.0165823 (W 0.011918) | 2.68805 ± 0.125117 (W 0.139806) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.044999 ± 0.00182938 (W 0.000565699) | 0.093567 ± 0.00410503 (W 0.00523328) | 0.063528 ± 0.001635 (W 0.00231708) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.075398 ± 0.000117898 (W 0.00124452) | 0.138036 ± 0.00243336 (W 0.00669708) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00648 ± 8.62168e-05 (W 2.85517e-05) | 0.00589 ± 7.0946e-05 (W 2.02287e-05) | 0.023109 ± 8.96289e-05 (W 0.000136317) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 3.57× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00744 ± 2.64575e-05 (W 4.94793e-05) | 0.00709 ± 0.000107503 (W 7.64866e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.031439 ± 0.000330454 (W 6.42651e-05) | 0.028259 ± 0.000204042 (W 5.89067e-05) | 0.154626 ± 0.000361216 (W 0.000735789) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 4.92× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031829 ± 0.000170392 (W 9.49737e-05) | 0.030909 ± 0.00034356 (W 0.000651475) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.110186 ± 0.000760548 (W 0.00105831) | 0.084847 ± 0.000290517 (W 7.5546e-05) | 0.502624 ± 0.00116945 (W 0.000908664) | 🔴 colmat 1.30× slower than `faer` | 🔵 colmat 4.56× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.112177 ± 0.00112468 (W 0.00128624) | 0.088217 ± 0.000505668 (W 0.0015611) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.217663 ± 0.00125117 (W 0.00207949) | 0.203144 ± 0.00109837 (W 0.000941616) | 1.18675 ± 0.00366992 (W 0.00806962) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 5.45× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.215793 ± 0.000514231 (W 0.000944824) | 0.192034 ± 0.000741013 (W 0.00116206) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.779435 ± 0.00404511 (W 0.00138485) | 1.88569 ± 0.00770123 (W 0.00505066) | 10.241 ± 0.138003 (W 0.00828328) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 13.14× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.933441 ± 0.00722774 (W 0.00331831) | 1.74382 ± 0.0154443 (W 0.00601281) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.44463 ± 0.0225592 (W 0.0135472) | 11.0792 ± 0.0225063 (W 0.729826) | 302.919 ± 15.4396 (W 8.73583) | 🔵 colmat 3.22× faster than `faer` | 🔵 colmat 87.94× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.00297 ± 0.00986315 (W 0.017982) | 10.4953 ± 0.0124734 (W 0.0257597) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.277751 ± 0.00192066 (W 0.00161591) | 0.532483 ± 0.00683552 (W 0.00111691) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.296921 ± 0.000642363 (W 0.00219739) | 0.488675 ± 0.00574246 (W 0.00611822) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.19092 ± 0.253408 (W 0.0895453) | 7.44889 ± 0.0284384 (W 0.0482113) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.85374 ± 0.0319868 (W 0.0137284) | 8.00005 ± 0.0305297 (W 0.0890955) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.65692 ± 0.0752887 (W 0.199103) | 19.26 ± 0.0655484 (W 1.06775) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.59146 ± 0.0266859 (W 0.00573861) | 18.6037 ± 0.227063 (W 0.126676) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.480545 ± 0.00241306 (W 0.00231185) | 0.734588 ± 0.00290128 (W 0.00195137) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.464186 ± 0.000750555 (W 0.00184145) | 0.68291 ± 0.00527683 (W 0.0043339) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00171 ± 9.29157e-05 (W 2.16795e-05) | 0.00193 ± 2.70247e-05 (W 3.11448e-05) | 0.00168 ± 1.73205e-05 (W 2.90895e-05) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.77 of the difference) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00216 ± 0.000176163 (W 3.72451e-05) | 0.00232 ± 1e-05 (W 4.65833e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006219 ± 6.02246e-05 (W 3.78048e-05) | 0.0089 ± 0.000744849 (W 3.22986e-05) | 0.00845 ± 8.28674e-05 (W 6.10025e-05) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00771 ± 2.08167e-05 (W 5.06981e-05) | 0.01005 ± 0.000777839 (W 3.56819e-05) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.015279 ± 0.000295229 (W 0.00010305) | 0.027869 ± 0.00166232 (W 0.000833049) | 0.016869 ± 8.96289e-05 (W 7.65852e-05) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01821 ± 0.000178429 (W 0.00013734) | 0.032389 ± 0.00225407 (W 0.00255027) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.024639 ± 0.000401497 (W 0.000140115) | 0.048068 ± 0.00219453 (W 0.00319758) | 0.225852 ± 0.00721739 (W 0.097814) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 9.17× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.031529 ± 0.00025697 (W 0.000171697) | 0.056238 ± 0.00545027 (W 0.00498768) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.079707 ± 0.000276117 (W 0.000405514) | 0.191824 ± 0.0110123 (W 0.0137963) | 0.098227 ± 0.000625058 (W 0.00108393) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.114987 ± 0.000532792 (W 0.000471842) | 0.235282 ± 0.00569408 (W 0.0107496) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.281441 ± 0.00149484 (W 0.00153991) | 0.899921 ± 0.00821586 (W 0.0262617) | 0.366619 ± 0.000375899 (W 0.00207988) | 🔵 colmat 3.20× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.461085 ± 0.00175745 (W 0.0014579) | 1.08968 ± 0.0091508 (W 0.0182505) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00058 ± 1.52753e-05 (W 2.70185e-05) | 0.00049 ± 1.1547e-05 (W 1.34164e-05) | 0.00052 ± 1e-05 (W 1.34164e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00133 ± 1e-05 (W 3.91152e-05) | 0.00122 ± 5.7735e-06 (W 2.23607e-05) | 0.00097 ± 1.52753e-05 (W 1.73205e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00228 ± 2e-05 (W 4.23816e-05) | 0.002129 ± 1.70392e-05 (W 2.48234e-05) | 0.00144 ± 1e-05 (W 1.09545e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.58× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00344 ± 1.73205e-05 (W 4.14994e-05) | 0.00323 ± 3.51188e-05 (W 3.85253e-05) | 0.00197 ± 1.1547e-05 (W 2.72617e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.75× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.008549 ± 3.19427e-05 (W 8.11246e-05) | 0.00822 ± 3.78594e-05 (W 9.47222e-05) | 0.00449 ± 2.64575e-05 (W 2.39207e-05) | · | 🔴 colmat 1.90× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.024559 ± 0.000110151 (W 0.000433045) | 0.029319 ± 0.000287286 (W 0.000475899) | 0.018169 ± 0.000216564 (W 0.00013014) | 🔵 colmat 1.19× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00437 ± 2e-05 (W 3.26527e-05) | 0.004249 ± 3.23574e-05 (W 2.3816e-05) | 0.00319 ± 4e-05 (W 3.9802e-05) | · | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005439 ± 2.00083e-05 (W 5.3406e-05) | 0.005229 ± 2.95014e-05 (W 5.69052e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01531 ± 0.000158925 (W 6.37048e-05) | 0.018799 ± 0.000327486 (W 0.000418826) | 0.01748 ± 0.000109697 (W 2.37129e-05) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017439 ± 8.19776e-05 (W 0.000108822) | 0.022329 ± 0.000679289 (W 0.00116856) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029639 ± 0.000102144 (W 0.00012112) | 0.041298 ± 0.00368427 (W 0.00384971) | 0.041999 ± 7.02377e-05 (W 0.000121599) | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 1.42× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.041369 ± 5.7735e-06 (W 0.00165469) | 0.059008 ± 0.00596072 (W 0.00303215) | - | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.050699 ± 0.000455229 (W 0.000403545) | 0.079767 ± 0.00627927 (W 0.00712296) | 0.069427 ± 4.38216e-05 (W 0.000322145) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.058148 ± 0.000296704 (W 0.000350614) | 0.098786 ± 0.00649821 (W 0.012633) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.197673 ± 0.000662976 (W 0.00264889) | 0.463565 ± 0.00827886 (W 0.0121326) | 0.288451 ± 0.00381098 (W 0.0097591) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.434656 ± 0.00261431 (W 0.00766324) | 0.498024 ± 0.0209538 (W 0.0190864) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.730667 ± 0.00211548 (W 0.0027513) | 2.18551 ± 0.0366335 (W 0.0692799) | 0.852852 ± 0.0937672 (W 0.0915406) | 🔵 colmat 2.99× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.74626 ± 0.0169321 (W 0.00820533) | 2.58533 ± 0.332872 (W 0.0650648) | - | 🔵 colmat 1.48× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00565 ± 6.08276e-05 (W 6.30333e-05) | 0.046548 ± 0.00095861 (W 0.00180927) | 0.0048 ± 3.00056e-05 (W 2.70777e-05) | 🔵 colmat 8.24× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02077 ± 1.57162e-05 (W 7.62253e-05) | 0.246682 ± 0.00709628 (W 0.0053557) | 0.024849 ± 0.000817252 (W 6.85142e-05) | 🔵 colmat 11.88× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.052148 ± 0.000175244 (W 7.69233e-05) | 0.489314 ± 0.00699358 (W 0.0303633) | 0.076707 ± 0.000274585 (W 0.000142931) | 🔵 colmat 9.38× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.108037 ± 0.000636632 (W 0.000183429) | 0.691339 ± 0.00570875 (W 0.00561473) | 0.169264 ± 0.00187877 (W 0.00474745) | 🔵 colmat 6.40× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.411137 ± 0.00121533 (W 0.0017616) | 2.10396 ± 0.017346 (W 0.0304855) | 0.504524 ± 0.00422621 (W 0.0062586) | 🔵 colmat 5.12× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 1.34486 ± 0.000993858 (W 0.00369055) | 5.80814 ± 0.206063 (W 0.501685) | 1.90387 ± 0.00839872 (W 0.0144805) | 🔵 colmat 4.32× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.32443 ± 0.000655592 (W 0.0017268) | 1.1103 ± 0.0122476 (W 0.0113703) | 0.402807 ± 0.00352982 (W 0.00353012) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 4.71743 ± 0.00848204 (W 0.0194285) | 15.0199 ± 0.137984 (W 2.4956) | 3.67535 ± 0.00689575 (W 0.00541661) | 🔵 colmat 3.18× faster than `faer` | 🔴 colmat 1.28× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.60202 ± 0.00245732 (W 0.00729531) | 4.7342 ± 0.0942551 (W 0.125746) | 10.7378 ± 0.0601952 (W 0.0498626) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 6.70× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.117576 ± 0.000446106 (W 0.000902814) | 0.409797 ± 0.00375636 (W 0.00736388) | 0.666539 ± 0.00220123 (W 0.00396885) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 5.67× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01133 ± 0.000116148 (W 3.18009e-05) | 0.056869 ± 0.00181801 (W 0.00194012) | 0.011449 ± 1.52753e-05 (W 4.77315e-05) | 🔵 colmat 5.02× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01293 ± 6.39296e-05 (W 5.25671e-05) | 0.057128 ± 0.00233222 (W 0.00186561) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.044569 ± 0.000174738 (W 0.00014937) | 0.287961 ± 0.0028907 (W 0.00685098) | 0.128356 ± 0.00205456 (W 0.00292813) | 🔵 colmat 6.46× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.049398 ± 0.000410171 (W 0.000123945) | 0.286471 ± 0.196887 (W 0.00416314) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.097267 ± 0.000567656 (W 0.000246008) | 0.596531 ± 0.0249638 (W 0.00944398) | 0.260402 ± 0.000920489 (W 0.00554966) | 🔵 colmat 6.13× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.112267 ± 0.000344161 (W 0.00143696) | 0.626621 ± 0.0173017 (W 0.0090816) | - | 🔵 colmat 5.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.183204 ± 0.00106613 (W 0.000892361) | 0.876312 ± 0.0130824 (W 0.0104349) | 0.521963 ± 0.0107541 (W 0.0126188) | 🔵 colmat 4.78× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.250502 ± 0.00084949 (W 0.00148578) | 0.95141 ± 0.00442871 (W 0.00781126) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.562943 ± 0.00119021 (W 0.00257631) | 2.61074 ± 0.0496707 (W 0.0319747) | 2.57419 ± 0.00269256 (W 0.0232911) | 🔵 colmat 4.64× faster than `faer` | 🔵 colmat 4.57× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.97266 ± 0.00324492 (W 0.0047424) | 2.96622 ± 0.198663 (W 0.152) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.91014 ± 0.004759 (W 0.00388334) | 8.7771 ± 0.114203 (W 0.0717771) | 17.0137 ± 0.285695 (W 1.73802) | 🔵 colmat 4.60× faster than `faer` | 🔵 colmat 8.91× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.43846 ± 0.0149387 (W 0.0122956) | 9.22442 ± 0.590387 (W 0.113298) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.406687 ± 0.00465062 (W 0.00240431) | 1.24159 ± 0.0261798 (W 0.0138025) | 0.746656 ± 0.00401564 (W 0.00905059) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.652089 ± 0.00346991 (W 0.00463765) | 1.34366 ± 0.0304838 (W 0.0165782) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.41772 ± 0.0550775 (W 0.0207768) | 21.1802 ± 2.67066 (W 1.22006) | 15.7879 ± 0.140695 (W 0.76537) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 10.5179 ± 0.200456 (W 0.601608) | 22.193 ± 2.08869 (W 1.47613) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.75052 ± 0.00480777 (W 0.0152167) | 5.15104 ± 0.0461976 (W 0.0862273) | 12.8841 ± 0.0371605 (W 0.0748605) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 7.36× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.44775 ± 0.0182021 (W 0.00700457) | 6.14547 ± 0.160248 (W 0.686845) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.131366 ± 0.0014121 (W 0.00120427) | 0.433286 ± 0.0115586 (W 0.0057386) | 0.775535 ± 0.00786108 (W 0.00966733) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 5.90× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.180334 ± 0.000519647 (W 0.000760252) | 0.481505 ± 0.0161087 (W 0.0073998) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040009 ± 0.00021 (W 7.18206e-05) | 0.094987 ± 0.000809877 (W 0.000808876) | 0.079598 ± 0.000133418 (W 6.07149e-05) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040219 ± 0.000131683 (W 0.000125512) | 0.095427 ± 0.000291605 (W 0.000789221) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.147825 ± 0.000806164 (W 0.000739662) | 0.355949 ± 0.00127524 (W 0.000890028) | 0.144886 ± 0.000657746 (W 0.000173943) | 🔵 colmat 2.41× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.147585 ± 0.000993564 (W 0.000946569) | 0.357459 ± 0.000560833 (W 0.0010693) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.365709 ± 0.00171215 (W 0.00142063) | 0.788985 ± 0.00344741 (W 0.0028403) | 0.347179 ± 0.00364457 (W 0.000956677) | 🔵 colmat 2.16× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.365969 ± 0.000887345 (W 0.00230904) | 0.793265 ± 0.00276328 (W 0.00140212) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.680849 ± 0.00229529 (W 0.00151641) | 1.40073 ± 0.00126263 (W 0.00451359) | 0.718087 ± 0.00181786 (W 0.00102082) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.680039 ± 0.00264815 (W 0.00248182) | 1.42767 ± 0.00475513 (W 0.0141353) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.056 ± 0.00426414 (W 0.00757406) | 7.8004 ± 0.130942 (W 0.162983) | 3.96144 ± 0.0171078 (W 0.0132749) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.05695 ± 0.0546098 (W 0.00823175) | 7.79134 ± 0.0331705 (W 0.0116006) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.1476 ± 0.0311572 (W 0.0153367) | 32.4451 ± 0.794312 (W 0.652007) | 30.7035 ± 0.0830692 (W 0.0596426) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 13.1227 ± 0.0462789 (W 0.0169772) | 32.2207 ± 0.485947 (W 0.814401) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.565153 ± 0.000704785 (W 0.00261446) | 1.58725 ± 0.0362227 (W 0.0129497) | 0.650989 ± 0.00217104 (W 0.00302443) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.568592 ± 0.00390723 (W 0.00287268) | 1.57285 ± 0.0233562 (W 0.00853038) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 9.59562 ± 0.0126854 (W 0.0135) | 23.7382 ± 0.0449787 (W 1.53277) | 9.92712 ± 0.12895 (W 0.0243078) | 🔵 colmat 2.47× faster than `faer` | · |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.62611 ± 0.00560746 (W 0.154897) | 23.9218 ± 1.42059 (W 3.07825) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.8454 ± 0.0263947 (W 0.033569) | 28.0066 ± 0.2387 (W 1.72433) | 41.6213 ± 0.498065 (W 1.11141) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.8936 ± 1.52139 (W 0.178269) | 28.0428 ± 0.113103 (W 1.46141) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.601411 ± 0.001726 (W 0.00232149) | 1.62129 ± 0.0330187 (W 0.0801962) | 1.36193 ± 0.00332773 (W 0.00456608) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.602021 ± 0.00454576 (W 0.00324193) | 1.60847 ± 0.0239693 (W 0.00937602) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.097247 ± 8.7178e-05 (W 0.000132778) | 0.122796 ± 8.14453e-05 (W 0.000925241) | 0.112577 ± 0.000496112 (W 0.00116642) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097827 ± 0.00019218 (W 0.00018727) | 0.123486 ± 0.00029023 (W 0.000342023) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.33219 ± 0.00137893 (W 0.00150561) | 0.65869 ± 0.00198595 (W 0.00322606) | 0.789435 ± 0.00917386 (W 0.00715273) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.335369 ± 0.00195373 (W 0.0013992) | 0.65945 ± 0.000481799 (W 0.00252602) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.671499 ± 0.00894171 (W 0.00215068) | 1.49572 ± 0.045128 (W 0.034549) | 1.31747 ± 0.0124924 (W 0.0112692) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 0.676668 ± 0.00201644 (W 0.00213681) | 1.49742 ± 0.049112 (W 0.00623264) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.18339 ± 0.00333952 (W 0.00333402) | 2.0805 ± 0.0249131 (W 0.0595121) | 2.10302 ± 0.00860286 (W 0.0152615) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.18335 ± 0.00307192 (W 0.00414715) | 2.09354 ± 0.0158695 (W 0.0831001) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.57289 ± 0.00997793 (W 0.0439892) | 10.3151 ± 0.0418395 (W 0.0522966) | 8.66234 ± 0.0515754 (W 0.0435906) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.59897 ± 0.00464897 (W 0.00818043) | 10.4792 ± 0.0129082 (W 0.24187) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.9172 ± 8.46937 (W 1.312) | 41.7831 ± 0.195899 (W 1.44905) | 55.4558 ± 1.99853 (W 0.578635) | 🔵 colmat 2.33× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 3.10× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 17.9917 ± 0.0447539 (W 0.496152) | 43.1256 ± 0.189967 (W 0.79483) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.822344 ± 0.00403595 (W 0.00445939) | 2.0298 ± 0.0181877 (W 0.0129499) | 1.67931 ± 0.00903434 (W 0.029559) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.845933 ± 0.00470921 (W 0.00590474) | 2.06304 ± 0.0254285 (W 0.108946) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 12.4596 ± 0.0205087 (W 0.061501) | 34.463 ± 0.477728 (W 0.817573) | 24.9637 ± 0.31689 (W 0.176883) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 12.6634 ± 0.0936193 (W 0.0212157) | 33.4498 ± 0.597303 (W 1.00102) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.4957 ± 0.0329758 (W 0.0297119) | 36.9459 ± 0.511956 (W 1.04716) | 83.1738 ± 1.14535 (W 1.1817) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 5.37× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.6735 ± 0.0209281 (W 0.029793) | 37.5816 ± 0.0841961 (W 0.631135) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.841594 ± 0.00570559 (W 0.00692712) | 2.08936 ± 0.0307985 (W 0.0126844) | 3.27067 ± 0.0507547 (W 0.0687148) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 3.89× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.872343 ± 0.00741801 (W 0.00572269) | 2.09113 ± 0.129442 (W 0.112358) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.044359 ± 0.000170402 (W 0.000263189) | 0.074918 ± 0.000181475 (W 0.000329089) | 0.072698 ± 0.000365559 (W 0.000188765) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.044568 ± 0.00033978 (W 0.000288087) | 0.075597 ± 0.000387776 (W 0.000140408) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.129756 ± 0.000108167 (W 0.00204462) | 0.330159 ± 0.00119 (W 0.00247596) | 0.790016 ± 0.00374257 (W 0.0106803) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 6.09× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.139695 ± 0.000164621 (W 0.00281573) | 0.3313 ± 4.07063e-05 (W 0.00168384) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.241072 ± 0.000619069 (W 0.00346323) | 0.816095 ± 0.00217798 (W 0.00371944) | 0.668689 ± 0.00410401 (W 0.00746191) | 🔵 colmat 3.39× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.243202 ± 0.00146769 (W 0.00127064) | 0.816223 ± 0.00165803 (W 0.0053436) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.406917 ± 0.00115906 (W 0.00199161) | 1.5403 ± 0.0100011 (W 0.00775578) | 1.17404 ± 0.00506802 (W 0.0102912) | 🔵 colmat 3.79× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.411946 ± 0.00142662 (W 0.00218336) | 1.5485 ± 0.005475 (W 0.00717988) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.34402 ± 0.00219927 (W 0.00286711) | 4.94943 ± 0.162647 (W 0.122126) | 5.61843 ± 0.0187325 (W 0.267716) | 🔵 colmat 3.68× faster than `faer` | 🔵 colmat 4.18× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 1.33976 ± 0.00148984 (W 0.00520164) | 4.99325 ± 0.0252226 (W 0.162939) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.16934 ± 0.0714186 (W 0.00842989) | 18.7931 ± 0.167366 (W 0.341813) | 29.7218 ± 0.0888253 (W 0.969248) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 5.75× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 5.12928 ± 0.00653906 (W 0.0108803) | 18.635 ± 0.104782 (W 0.220028) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.204104 ± 0.000502769 (W 0.000923988) | - | 0.200913 ± 0.000747014 (W 0.000896871) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.928551 ± 0.0013042 (W 0.00137446) | - | 0.913801 ± 0.00107252 (W 0.00252485) | - | · | `*` one row has no measurement here |
| `eig/n96/b1` | 3.1312 ± 0.0072906 (W 0.00414644) | - | 4.08213 ± 0.00237822 (W 0.0319855) | - | 🔵 colmat 1.30× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.37083 ± 0.0165668 (W 0.0129594) | - | 7.89226 ± 0.0374871 (W 0.0214742) | - | 🔵 colmat 1.47× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 23.5213 ± 0.028913 (W 0.145771) | - | 28.4555 ± 0.0831263 (W 0.0807967) | - | 🔵 colmat 1.21× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 158.036 ± 0.767176 (W 0.116077) | - | 354.367 ± 3.43417 (W 2.93426) | - | 🔵 colmat 2.24× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00524 ± 5.50757e-05 (W 3.43511e-05) | 0.00554 ± 0.00050256 (W 0.000484014) | 0.01424 ± 5.04017e-05 (W 6.24844e-05) | · | 🔵 colmat 2.72× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00527 ± 7.37111e-05 (W 6.1887e-05) | 0.00463 ± 0.00030315 (W 0.000393383) | 0.006649 ± 4.50592e-05 (W 2.1822e-05) | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.010239 ± 5.80259e-05 (W 0.000208531) | 0.021229 ± 0.00182601 (W 0.00314115) | 0.047628 ± 0.000848434 (W 0.00141173) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 4.65× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.010379 ± 0.000227156 (W 0.000131933) | 0.019549 ± 0.00232911 (W 0.00319497) | 0.103666 ± 0.00114252 (W 0.00169612) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 9.99× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02642 ± 0.00039024 (W 0.000259741) | 0.057668 ± 0.00319359 (W 0.00360053) | 0.060748 ± 0.00157068 (W 0.00265295) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.026169 ± 0.000262869 (W 0.00037708) | 0.059548 ± 0.00379269 (W 0.00352126) | 0.181584 ± 0.00199149 (W 0.00738464) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 6.94× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.034659 ± 0.000181348 (W 0.00061358) | 0.097207 ± 0.0017147 (W 0.00688428) | 0.189094 ± 0.000894949 (W 0.00427238) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 5.46× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.035209 ± 0.000491223 (W 0.000549245) | 0.097217 ± 0.000233582 (W 0.00671356) | 0.353919 ± 0.00181274 (W 0.0062764) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 10.05× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.128976 ± 0.00151968 (W 0.00106921) | 0.487714 ± 0.0200937 (W 0.045638) | 0.892992 ± 0.00168146 (W 0.00909012) | 🔵 colmat 3.78× faster than `faer` | 🔵 colmat 6.92× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.129515 ± 0.0028017 (W 0.0014081) | 0.445556 ± 0.00941113 (W 0.037237) | 2.04574 ± 0.0124655 (W 0.0201205) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 15.80× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.64063 ± 0.00189147 (W 0.00374566) | 1.57171 ± 0.0317791 (W 0.0794437) | 7.20131 ± 0.0502177 (W 0.0479608) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 11.24× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.64102 ± 0.000853903 (W 0.00264022) | 1.59192 ± 0.0408381 (W 0.0518741) | 14.5751 ± 0.0500978 (W 0.0990653) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 22.74× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.069068 ± 0.0019927 (W 0.00266668) | 0.110767 ± 0.00561455 (W 0.0044453) | 0.362009 ± 0.00309774 (W 0.00411331) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 5.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.067758 ± 0.00159387 (W 0.00109658) | 0.107787 ± 0.00484966 (W 0.00368408) | 0.347468 ± 0.00393281 (W 0.00374994) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 5.13× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.69064 ± 0.0496433 (W 0.225319) | 3.93063 ± 0.377081 (W 0.546105) | 4.39287 ± 0.182137 (W 0.145993) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.66024 ± 0.0977307 (W 0.126616) | 3.82458 ± 0.0296469 (W 0.363673) | 11.8827 ± 0.218188 (W 0.817499) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 7.16× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.009559 ± 3.751e-05 (W 5.26716e-05) | 0.00688 ± 3.45977e-05 (W 2.57332e-05) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0112 ± 8.20183e-05 (W 8.15616e-05) | 0.00734 ± 3.05505e-05 (W 6.51552e-05) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.038009 ± 0.000141892 (W 0.000290912) | 0.031549 ± 0.000230651 (W 7.47877e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039469 ± 0.00010843 (W 0.000163763) | 0.030729 ± 0.000132288 (W 8.42805e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.082328 ± 0.000593549 (W 0.00128865) | 0.082627 ± 0.000491223 (W 0.00776692) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.120956 ± 0.00064291 (W 0.000906873) | 0.081177 ± 0.00136188 (W 0.0138908) | - | 🔴 colmat 1.49× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.165865 ± 0.00105699 (W 0.0032042) | 0.365908 ± 0.0151378 (W 0.0080325) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.238942 ± 0.00226575 (W 0.00178183) | 0.200793 ± 0.0158352 (W 0.0175483) | - | 🔴 colmat 1.19× slower than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.602161 ± 0.00381395 (W 0.00399023) | 2.76978 ± 0.0187529 (W 0.0173023) | - | 🔵 colmat 4.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.0442 ± 0.00646741 (W 0.00533707) | 1.33752 ± 0.0250085 (W 0.0299881) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.0979 ± 0.00881824 (W 0.0040662) | 9.31566 ± 0.0751314 (W 0.0864392) | - | 🔵 colmat 4.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.0175 ± 0.00966248 (W 0.0135107) | 5.75975 ± 0.031087 (W 0.0889347) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.489914 ± 0.00490208 (W 0.00257418) | 0.978618 ± 0.0484037 (W 0.0120568) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.453195 ± 0.00105126 (W 0.00232202) | 0.536593 ± 0.0907669 (W 0.00679599) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.56083 ± 0.112287 (W 0.0176923) | 41.2296 ± 0.0431039 (W 0.213625) | - | 🔵 colmat 6.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.5298 ± 0.0891469 (W 0.0243684) | 16.644 ± 0.180954 (W 0.128846) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.04915 ± 0.0197901 (W 0.00735157) | 13.9358 ± 0.256798 (W 0.232186) | - | 🔵 colmat 6.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 4.88566 ± 0.213685 (W 0.179473) | 8.31681 ± 1.16011 (W 0.649215) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.133386 ± 0.00134993 (W 0.00275963) | 0.464175 ± 0.00614819 (W 0.0480322) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.206174 ± 0.00185696 (W 0.000915761) | 0.28961 ± 0.00134246 (W 0.00354078) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010299 ± 0.000139105 (W 5.12952e-05) | 0.00929 ± 9.50438e-06 (W 2.40873e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01306 ± 7.25282e-05 (W 0.000112891) | 0.010569 ± 9.15442e-05 (W 5.37429e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.070737 ± 0.0003005 (W 0.000372248) | 0.055888 ± 0.000410671 (W 0.000309984) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.079637 ± 0.0001455 (W 0.000254757) | 0.060518 ± 7e-05 (W 0.000238181) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.173974 ± 0.00102182 (W 0.0013071) | 0.174614 ± 0.00120224 (W 0.00084236) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.231722 ± 0.000425793 (W 0.00159069) | 0.176245 ± 0.000690604 (W 0.00123369) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.29167 ± 0.0022409 (W 0.00157667) | 0.527004 ± 0.00493369 (W 0.00457482) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.402077 ± 0.00216945 (W 0.00219777) | 0.516784 ± 0.000587342 (W 0.00286296) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.16317 ± 0.00886917 (W 0.00428487) | 4.26716 ± 0.0208025 (W 0.00524969) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.53254 ± 0.00119142 (W 0.00522744) | 4.17643 ± 0.0278994 (W 0.00564062) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.52686 ± 0.0131227 (W 0.00758219) | 18.1912 ± 0.112365 (W 0.818423) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.30449 ± 0.0191899 (W 0.0171879) | 18.9031 ± 0.232006 (W 0.328958) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.63464 ± 0.00191888 (W 0.00296958) | 1.79858 ± 0.0468615 (W 0.0104898) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.578741 ± 0.00131416 (W 0.00211993) | 1.19573 ± 0.00578626 (W 0.00203793) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0914 ± 0.0652207 (W 0.0769265) | 47.6089 ± 0.249992 (W 1.35068) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.081 ± 0.11178 (W 0.125463) | 20.5408 ± 0.158983 (W 0.835976) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.96427 ± 0.0287627 (W 0.0850486) | 11.3357 ± 0.344948 (W 0.0909178) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 11.0649 ± 0.0247269 (W 0.0535972) | 35.952 ± 0.355588 (W 1.10943) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.398367 ± 0.00141198 (W 0.00171199) | 1.08278 ± 0.00378759 (W 0.00186042) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.553673 ± 0.00162805 (W 0.00277956) | 1.60335 ± 0.0708818 (W 0.0136637) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00406 ± 0.000120611 (W 2.49239e-05) | 0.00687 ± 1.52753e-05 (W 2.09093e-05) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0035 ± 8.5049e-05 (W 4.01896e-05) | 0.0035 ± 2e-05 (W 0.000105214) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018499 ± 0.000189518 (W 9.05941e-05) | 0.050398 ± 0.000158745 (W 0.00114294) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01817 ± 0.000283549 (W 0.000105282) | 0.020299 ± 0.000104403 (W 7.11288e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.045858 ± 0.000498679 (W 0.000617936) | 0.088477 ± 0.00116085 (W 0.00195247) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.045768 ± 0.000204158 (W 0.00018456) | 0.052499 ± 0.000699205 (W 0.00334591) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078608 ± 0.000369013 (W 0.000354506) | 0.172534 ± 0.00424958 (W 0.00723173) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.086787 ± 0.000277339 (W 0.000111992) | 0.111527 ± 0.00300179 (W 0.0103356) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.259252 ± 0.000418366 (W 0.00116676) | 0.854723 ± 0.0134282 (W 0.082789) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.33164 ± 0.00184516 (W 0.00127493) | 0.557632 ± 0.0221911 (W 0.00869557) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.793875 ± 0.00206665 (W 0.00357076) | 2.46111 ± 0.0852205 (W 0.090168) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.33748 ± 0.00700061 (W 0.0102046) | 2.33482 ± 0.0216453 (W 0.0422781) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00085 ± 1.52753e-05 (W 3.53553e-05) | 0.0007 ± 1.52753e-05 (W 1.80056e-05) | 0.00086 ± 0 (W 2.38747e-05) | 🔴 colmat 1.21× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00203 ± 1.18462e-05 (W 2.73167e-05) | 0.00175 ± 1.52753e-05 (W 2.03273e-05) | 0.0018 ± 1.52753e-05 (W 1.51658e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00366 ± 3.751e-05 (W 4.8777e-05) | 0.00318 ± 2e-05 (W 4.94287e-05) | 0.00294 ± 5.7735e-07 (W 2.76803e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00533 ± 5.7735e-07 (W 0.000119353) | 0.0048 ± 3.05505e-05 (W 8.12785e-05) | 0.00419 ± 1.1547e-05 (W 1.7782e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01414 ± 6e-05 (W 9.75413e-05) | 0.015429 ± 8.77515e-05 (W 0.000122333) | 0.01167 ± 0.000235867 (W 4.33163e-05) | 🔵 colmat 1.09× faster than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.034959 ± 0.00056359 (W 0.000206591) | 0.042678 ± 0.00121854 (W 0.000752164) | 0.042359 ± 0.00113956 (W 0.000242341) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009699 ± 3.76431e-05 (W 5.51561e-05) | 0.007589 ± 0.000256373 (W 5.6189e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01218 ± 2.09841e-05 (W 4.98829e-05) | 0.00837 ± 7.0406e-05 (W 5.1896e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.034329 ± 8.544e-05 (W 0.000277363) | 0.033009 ± 0.000113725 (W 0.000112561) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.041379 ± 0.00020502 (W 0.000267364) | 0.032139 ± 0.000151327 (W 6.34823e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.071808 ± 0.000926013 (W 0.000483419) | 0.101977 ± 0.0109677 (W 0.00724004) | - | 🔵 colmat 1.42× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.081327 ± 0.000515917 (W 0.000441961) | 0.083298 ± 0.0142434 (W 0.0118072) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.132175 ± 0.000577105 (W 0.000753238) | 0.258702 ± 0.0124794 (W 0.00939215) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.155105 ± 0.000466047 (W 0.000763979) | 0.204343 ± 0.022993 (W 0.0122164) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.559683 ± 0.00573973 (W 0.00248291) | 2.18099 ± 0.0333098 (W 0.0701783) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.652899 ± 0.000643923 (W 0.00494897) | 1.16567 ± 0.190217 (W 0.042029) | - | 🔵 colmat 1.79× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.93761 ± 0.00587176 (W 0.00436263) | 7.91624 ± 0.0320479 (W 0.0757898) | - | 🔵 colmat 4.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.64864 ± 0.00180148 (W 0.0670964) | 5.27905 ± 0.0473348 (W 0.0334472) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.025 ± 0.000208567 (W 0.000300535) | 0.065098 ± 0.001025 (W 0.00240615) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.069808 ± 0.000420916 (W 0.000221971) | 0.33336 ± 0.0015601 (W 0.0068992) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.195894 ± 0.00140917 (W 0.000937699) | 0.677678 ± 0.00817854 (W 0.0072887) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.333929 ± 0.0002895 (W 0.00234104) | 1.1277 ± 0.0218681 (W 0.0146237) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.02351 ± 0.00470637 (W 0.00410218) | 4.53655 ± 0.183551 (W 0.0692532) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 3.04821 ± 0.00845734 (W 0.00621004) | 18.256 ± 0.757324 (W 1.18793) | - | 🔵 colmat 5.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.801405 ± 0.00341506 (W 0.00231968) | 3.121 ± 0.0638998 (W 0.103699) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 10.8492 ± 0.14917 (W 0.0842023) | 85.6182 ± 0.222926 (W 2.16284) | - | 🔵 colmat 7.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.51737 ± 0.225645 (W 0.0173454) | 10.8574 ± 0.143569 (W 0.631964) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.420847 ± 0.00305079 (W 0.0036844) | 0.758036 ± 0.00763955 (W 0.0121952) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.047309 ± 0.000147039 (W 0.000221362) | 0.089157 ± 0.000946907 (W 0.0019462) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024619 ± 0.000116363 (W 7.57377e-05) | 0.080637 ± 0.000366924 (W 0.00141886) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.121376 ± 0.00090633 (W 0.000518507) | 0.429327 ± 0.0120738 (W 0.00438133) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.124876 ± 0.000992925 (W 0.00162305) | 0.384458 ± 0.011056 (W 0.00937235) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.282721 ± 0.0012344 (W 0.00181768) | 0.856862 ± 0.0342952 (W 0.014201) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.334059 ± 0.00114053 (W 0.00330537) | 0.804155 ± 0.0206856 (W 0.00827995) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.503784 ± 0.00164033 (W 0.00263192) | 1.48598 ± 0.0850735 (W 0.202892) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.610621 ± 0.00223122 (W 0.00164919) | 1.29527 ± 0.0108254 (W 0.0146604) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.38743 ± 0.0621332 (W 0.00693701) | 5.39764 ± 0.0705934 (W 0.563908) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.11926 ± 0.00913842 (W 0.00590524) | 4.54094 ± 0.00842342 (W 0.0230997) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.78592 ± 0.277987 (W 0.209649) | 22.2916 ± 0.370809 (W 1.0021) | - | 🔵 colmat 4.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.51064 ± 0.100096 (W 0.327471) | 17.2001 ± 0.892084 (W 0.96633) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.06031 ± 0.0199409 (W 0.0190727) | 3.31488 ± 0.0797992 (W 0.104166) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.34458 ± 0.0102019 (W 0.00427494) | 2.08055 ± 0.197379 (W 0.0371949) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 18.4884 ± 0.242715 (W 0.502251) | 100.447 ± 0.978597 (W 2.96144) | - | 🔵 colmat 5.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 27.1372 ± 0.240406 (W 0.592761) | 54.77 ± 4.50848 (W 4.67292) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.02451 ± 0.19345 (W 0.0389664) | 11.4755 ± 0.862492 (W 0.206817) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 7.42931 ± 0.362216 (W 0.20071) | 15.547 ± 1.30797 (W 2.33991) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.450625 ± 0.0223555 (W 0.00290138) | 0.810855 ± 0.0176238 (W 0.0254738) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.398118 ± 0.00171192 (W 0.00121065) | 0.804025 ± 0.243372 (W 0.0194298) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049908 ± 3.61985e-05 (W 6.96441e-05) | 0.106777 ± 0.000204206 (W 9.54374e-05) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.050089 ± 1.57162e-05 (W 8.78994e-05) | 0.106857 ± 0.000244336 (W 0.00089235) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.222863 ± 0.00136297 (W 0.000952817) | 0.429566 ± 0.00176342 (W 0.0012823) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.221813 ± 0.000734189 (W 0.000779849) | 0.429056 ± 0.00147034 (W 0.00141244) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.547603 ± 0.00193827 (W 0.00144308) | 0.988979 ± 0.0029036 (W 0.00155395) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.546163 ± 0.00257036 (W 0.00171541) | 0.994879 ± 0.00131288 (W 0.000398761) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.05886 ± 0.00610066 (W 0.00416174) | 1.97579 ± 0.0042907 (W 0.00448795) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.06165 ± 0.00763428 (W 0.0043962) | 1.97807 ± 0.00779722 (W 0.00912836) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.75219 ± 0.16923 (W 0.0193847) | 12.7783 ± 0.129355 (W 0.157422) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 5.54391 ± 0.131408 (W 0.014063) | 13.0385 ± 0.277089 (W 0.0243998) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 27.7839 ± 0.710842 (W 0.30571) | 41.0098 ± 0.458158 (W 1.50353) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 27.6735 ± 0.0456232 (W 0.167599) | 41.5626 ± 0.599056 (W 2.24746) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.05482 ± 0.000910681 (W 0.00360933) | 2.04625 ± 0.108078 (W 0.435815) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.05984 ± 0.00639602 (W 0.00346446) | 2.03213 ± 0.0201343 (W 0.0130756) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 25.6686 ± 0.00494559 (W 0.866434) | 46.953 ± 0.472221 (W 1.36195) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 25.7702 ± 0.249869 (W 0.608339) | 47.0994 ± 0.0863019 (W 1.73317) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.8715 ± 0.0147691 (W 0.915044) | 40.6546 ± 0.20198 (W 1.38836) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 19.5869 ± 1.38576 (W 0.0802089) | 41.3824 ± 0.51138 (W 2.09527) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.02844 ± 0.0157649 (W 0.00404281) | 2.04216 ± 0.00396966 (W 0.0155354) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.06511 ± 0.0135202 (W 0.0484675) | 2.04637 ± 0.0158946 (W 0.014934) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.131936 ± 0.00505915 (W 0.000690398) | 0.156535 ± 0.00103467 (W 0.00121875) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.128626 ± 0.000959114 (W 0.000237971) | 0.155885 ± 0.000507642 (W 0.00148903) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.461796 ± 0.00155581 (W 0.0021241) | 0.775165 ± 0.00100499 (W 0.00197924) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.464645 ± 0.00110183 (W 0.00129728) | 0.775895 ± 0.00472069 (W 0.00305559) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.9561 ± 0.00268671 (W 0.00172795) | 1.98376 ± 0.0190359 (W 0.0105526) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.95929 ± 0.00082465 (W 0.00200661) | 1.97289 ± 0.0205065 (W 0.0111385) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.77889 ± 0.0134539 (W 0.00909101) | 2.8904 ± 0.0132807 (W 0.0678697) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.79926 ± 0.0121546 (W 0.00810345) | 2.933 ± 0.037651 (W 0.0533605) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.56772 ± 0.185109 (W 0.0116177) | 16.4965 ± 0.124819 (W 0.104478) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.67521 ± 0.0329953 (W 0.123241) | 16.815 ± 0.346142 (W 0.543889) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 35.5755 ± 1.02199 (W 1.4385) | 55.8033 ± 0.667502 (W 0.822548) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 35.3714 ± 0.0179134 (W 1.66243) | 58.281 ± 1.97774 (W 1.42935) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.43169 ± 0.0103795 (W 0.0102532) | 2.91163 ± 0.108975 (W 0.0221193) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.44507 ± 0.00473809 (W 0.00718297) | 2.89738 ± 0.0309148 (W 0.0211502) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 33.0266 ± 0.137512 (W 0.828378) | 64.9695 ± 1.30613 (W 1.9649) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 33.3595 ± 0.324009 (W 0.634937) | 66.8472 ± 1.68479 (W 3.245) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 26.768 ± 0.234101 (W 0.852872) | 59.4999 ± 0.23953 (W 1.05949) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 27.6479 ± 0.0324776 (W 1.16061) | 62.8431 ± 0.367795 (W 4.77315) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.46129 ± 0.00813707 (W 0.00577365) | 2.97234 ± 0.0270973 (W 0.0714813) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.52846 ± 0.00555791 (W 0.00958088) | 2.99174 ± 0.0199562 (W 0.0299482) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055108 ± 0.000285658 (W 0.000303976) | 0.093497 ± 0.00029 (W 0.000832929) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.055828 ± 0.000545002 (W 0.000273487) | 0.093547 ± 0.0003995 (W 0.000210309) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.185864 ± 0.000657368 (W 0.00129079) | 0.409716 ± 0.00018284 (W 0.00308301) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.186714 ± 0.000315119 (W 0.000959492) | 0.411607 ± 0.00162124 (W 0.0027789) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.358708 ± 0.000286654 (W 0.00341665) | 1.00696 ± 0.00874545 (W 0.00639569) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.361578 ± 0.00344854 (W 0.00166398) | 1.00846 ± 0.00314013 (W 0.00561848) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.640369 ± 0.000349615 (W 0.00272439) | 1.96089 ± 0.0141576 (W 0.00989243) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.64557 ± 0.00270865 (W 0.00524114) | 1.96755 ± 0.0158458 (W 0.0163268) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.17436 ± 0.00270927 (W 0.005022) | 7.46993 ± 0.0658425 (W 0.0504982) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.19262 ± 0.00266009 (W 0.00267308) | 7.62988 ± 0.0325728 (W 0.168925) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.55026 ± 0.0269218 (W 0.0452849) | 27.1775 ± 0.858651 (W 0.17113) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 8.67177 ± 0.0304184 (W 0.0346549) | 27.358 ± 0.0873438 (W 0.301077) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.418757 ± 0.000354458 (W 0.00147487) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.22972 ± 0.00654132 (W 0.00384184) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.9492 ± 0.00492238 (W 0.0119834) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 11.2022 ± 0.0274507 (W 0.0751654) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 49.7636 ± 0.296397 (W 0.395744) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 213.933 ± 0.77688 (W 1.50572) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.009639 ± 6.78994e-05 (W 8.3602e-05) | 0.014019 ± 9.15442e-05 (W 0.000526519) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009649 ± 5.45924e-05 (W 5.61534e-05) | 0.014919 ± 0.000418688 (W 0.000494717) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.027739 ± 0.000130512 (W 0.000754757) | 0.041059 ± 0.00170486 (W 0.0059161) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.028889 ± 0.000215484 (W 0.000394753) | 0.044119 ± 0.00381398 (W 0.00566262) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054708 ± 0.000273862 (W 0.000934023) | 0.109347 ± 0.0124693 (W 0.0108291) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.054998 ± 0.000780613 (W 0.000859936) | 0.107356 ± 0.0106022 (W 0.00755965) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.082527 ± 0.000208806 (W 0.000908366) | 0.172444 ± 0.00266145 (W 0.00966243) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.082477 ± 0.000444995 (W 0.00134335) | 0.169454 ± 0.00308405 (W 0.0102388) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.374558 ± 0.000720852 (W 0.00235975) | 0.753486 ± 0.0156202 (W 0.045012) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.373128 ± 0.00308853 (W 0.00164045) | 0.750146 ± 0.0108191 (W 0.030683) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.23256 ± 0.031185 (W 0.199891) | 2.74788 ± 0.0607261 (W 0.0619349) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.23898 ± 0.0240746 (W 0.116077) | 2.78714 ± 0.0214377 (W 0.0733461) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.126056 ± 0.000965609 (W 0.00147925) | 0.194244 ± 0.00409202 (W 0.00640043) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.129055 ± 0.000780263 (W 0.000896844) | 0.201424 ± 0.00199513 (W 0.00760207) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 5.04159 ± 0.0832712 (W 0.18022) | 5.61461 ± 0.108522 (W 0.286654) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 5.05892 ± 0.0276693 (W 0.145936) | 5.43786 ± 0.288833 (W 0.392218) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00838 ± 8.41843e-05 (W 5.53823e-05) | 0.00634 ± 4.3589e-05 (W 3.93217e-05) | 0.00479 ± 9.84886e-05 (W 3.65951e-05) | 🔴 colmat 1.32× slower than `faer` | 🔴 colmat 1.75× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00985 ± 2.0664e-05 (W 8.83584e-05) | 0.00744 ± 7.17658e-05 (W 3.58357e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.031058 ± 0.000181907 (W 0.000302523) | 0.026209 ± 0.000120554 (W 0.000202904) | 0.023259 ± 0.000672404 (W 0.000178466) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.34× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.035119 ± 0.000185203 (W 0.000158975) | 0.029399 ± 0.000369098 (W 5.72713e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061638 ± 9.0185e-05 (W 0.000442669) | 0.070737 ± 0.000459413 (W 0.0115324) | 0.090917 ± 0.00284641 (W 0.00113128) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.48× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.109626 ± 0.000929749 (W 0.00127798) | 0.078667 ± 0.00366729 (W 0.0142064) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.123057 ± 0.000452869 (W 0.000922696) | 0.185944 ± 0.00983769 (W 0.0307737) | 0.072578 ± 0.000781516 (W 0.000613878) | 🔵 colmat 1.51× faster than `faer` | 🔴 colmat 1.70× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.230212 ± 0.000983284 (W 0.00144685) | 0.225033 ± 0.030557 (W 0.0595544) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.469955 ± 0.000718981 (W 0.0027796) | 0.920771 ± 0.0319948 (W 0.0423673) | 0.426806 ± 0.00208639 (W 0.00258015) | 🔵 colmat 1.96× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.987629 ± 0.00579487 (W 0.00468556) | 1.04071 ± 0.039952 (W 0.0468241) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.81044 ± 0.00215171 (W 0.00291615) | 3.65305 ± 0.110489 (W 0.0902348) | 1.65928 ± 0.00677582 (W 0.0111312) | 🔵 colmat 2.02× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.67635 ± 0.00714253 (W 0.00711595) | 4.23696 ± 0.0916142 (W 0.0603468) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.3425 ± 0.00196119 (W 0.00250715) | 0.430256 ± 0.00240331 (W 0.00388677) | 0.549593 ± 0.0143893 (W 0.00616993) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.414216 ± 0.000337017 (W 0.00241376) | 0.509473 ± 0.00748437 (W 0.00796134) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.3848 ± 0.0535709 (W 0.0215409) | 7.33914 ± 0.152597 (W 0.0339561) | 5.65148 ± 0.0201635 (W 0.028721) | 🔵 colmat 1.36× faster than `faer` | · |  |
| `lu/4096x256/b1 [api-inclusive]` | 7.21551 ± 0.0185381 (W 0.0553706) | 9.27178 ± 0.0507242 (W 0.0227743) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.66617 ± 0.00402509 (W 0.0071659) | 3.38707 ± 0.0400268 (W 0.104378) | 5.28901 ± 0.0099292 (W 0.00673258) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 3.05599 ± 0.00318822 (W 0.00518177) | 5.12026 ± 0.0469881 (W 0.140073) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.092647 ± 0.000270986 (W 0.00127717) | 0.131006 ± 0.00143 (W 0.00547306) | 0.127007 ± 0.000295061 (W 0.00145546) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.167415 ± 0.000431077 (W 0.00137883) | 0.231933 ± 0.00171438 (W 0.00961756) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010359 ± 3.17857e-05 (W 3.22382e-05) | 0.009269 ± 3.23574e-05 (W 5.32194e-05) | 0.110917 ± 0.0010783 (W 0.000677538) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 10.71× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011669 ± 5.61278e-05 (W 7.03726e-05) | 0.010559 ± 3.01164e-05 (W 4.65435e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.070197 ± 0.000396796 (W 0.000397394) | 0.056038 ± 7.0946e-05 (W 0.000186145) | 1.8278 ± 0.00594026 (W 0.00170406) | 🔴 colmat 1.25× slower than `faer` | 🔵 colmat 26.04× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.073008 ± 0.000358911 (W 0.00045741) | 0.059228 ± 0.000211266 (W 0.000285359) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.177674 ± 0.000876717 (W 0.00138525) | 0.173595 ± 0.00127401 (W 0.000788013) | 6.28414 ± 0.0136545 (W 0.0205259) | · | 🔵 colmat 35.37× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.221172 ± 0.000399675 (W 0.00234271) | 0.174515 ± 0.000817543 (W 0.00161561) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.29893 ± 0.0011407 (W 0.0015057) | 0.492514 ± 0.00414539 (W 0.00537131) | 14.9451 ± 0.0130969 (W 0.013832) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 50.00× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.380498 ± 0.0011471 (W 0.00223566) | 0.492734 ± 0.00704293 (W 0.00379746) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.08464 ± 0.0117194 (W 0.0025166) | 3.92405 ± 0.0160113 (W 0.00603285) | 117.71 ± 0.289588 (W 0.0459169) | 🔵 colmat 3.62× faster than `faer` | 🔵 colmat 108.52× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.45316 ± 0.00243574 (W 0.00402448) | 3.87159 ± 0.0281196 (W 0.00823032) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.40665 ± 0.114315 (W 0.0956964) | 16.741 ± 0.0609538 (W 0.389353) | 973.873 ± 4.95513 (W 1.60802) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 180.13× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 6.89665 ± 0.0580449 (W 0.0183389) | 15.9316 ± 0.0715207 (W 0.214792) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.469995 ± 0.00312165 (W 0.00242473) | 1.13803 ± 0.00502693 (W 0.00197934) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.516554 ± 0.00169755 (W 0.0024924) | 1.1204 ± 0.00354552 (W 0.00176374) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 9.99019 ± 0.0519473 (W 0.0900046) | 12.3761 ± 0.342095 (W 0.642249) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.3012 ± 0.128033 (W 1.1131) | 13.3225 ± 0.384221 (W 0.164871) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.63934 ± 0.0204 (W 0.0159376) | 31.9771 ± 0.515569 (W 1.19735) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 9.13235 ± 0.0253774 (W 0.0976788) | 31.0194 ± 0.473584 (W 0.789852) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.494674 ± 0.00238906 (W 0.00300738) | 1.50403 ± 0.0168877 (W 0.0105982) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.497224 ± 0.00112763 (W 0.00230758) | 1.49925 ± 0.055901 (W 0.0118742) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00296 ± 4.93288e-05 (W 2.30217e-05) | 0.00306 ± 2.08167e-05 (W 2.60768e-05) | 0.028969 ± 0.000149332 (W 8.40833e-05) | · | 🔵 colmat 9.79× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00354 ± 5.50757e-05 (W 2.86915e-05) | 0.0035 ± 2.08167e-05 (W 4.32435e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015759 ± 0.000187262 (W 0.000151718) | 0.01871 ± 5.1316e-05 (W 3.22071e-05) | 0.280501 ± 0.00743276 (W 0.0226166) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 17.80× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017909 ± 0.000191051 (W 0.000105481) | 0.02011 ± 0.000119654 (W 4.97524e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039499 ± 0.000386911 (W 0.0002718) | 0.046848 ± 9.75551e-05 (W 0.00236468) | 0.544673 ± 0.00419025 (W 0.0151815) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 13.79× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.045148 ± 0.000361156 (W 0.000152566) | 0.055319 ± 0.00351136 (W 0.00290789) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.065778 ± 0.000428291 (W 0.000191233) | 0.093707 ± 0.0049744 (W 0.00533503) | 0.826674 ± 0.220664 (W 0.193568) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 12.57× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.077847 ± 0.000371663 (W 0.000113465) | 0.116256 ± 0.0104311 (W 0.00872821) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.226933 ± 0.00216542 (W 0.000852094) | 0.388048 ± 0.0102961 (W 0.00983418) | 1.83845 ± 0.0325944 (W 0.0682522) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 8.10× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.298711 ± 0.00277976 (W 0.00127337) | 0.476995 ± 0.0131947 (W 0.0130487) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.723518 ± 0.00207391 (W 0.00478143) | 1.39945 ± 0.0142791 (W 0.0529698) | 3.90955 ± 0.0340959 (W 0.0651732) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 5.40× faster than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.17816 ± 0.00748497 (W 0.00599987) | 1.73015 ± 0.0133282 (W 0.0450668) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0009 ± 1.52753e-05 (W 1.98796e-05) | 0.00084 ± 5.7735e-06 (W 2.04939e-05) | 0.00079 ± 5.7735e-06 (W 2.48998e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00218 ± 2.64575e-05 (W 5.89067e-05) | 0.00204 ± 1.1547e-05 (W 2.60768e-05) | 0.00166 ± 1.73205e-05 (W 2.38747e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00378 ± 2e-05 (W 4.89612e-05) | 0.00354 ± 1.76163e-05 (W 5.35276e-05) | 0.00278 ± 1.73205e-05 (W 1.10544e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00567 ± 3.4641e-05 (W 0.000133758) | 0.00504 ± 3.66106e-05 (W 3.90666e-05) | 0.00422 ± 1.73205e-05 (W 1.95755e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.34× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.017999 ± 0.000430837 (W 0.000890012) | 0.01715 ± 0.000223361 (W 0.00024896) | 0.0127 ± 2.60832e-05 (W 9.08312e-05) | · | 🔴 colmat 1.42× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.054218 ± 0.00128955 (W 0.000916159) | 0.045819 ± 0.000165258 (W 0.000423097) | 0.046989 ± 0.000710394 (W 0.000326844) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00919 ± 9.29157e-05 (W 4.08203e-05) | 0.00704 ± 9.53939e-05 (W 6.9486e-05) | 0.00521 ± 0.000141539 (W 2.70185e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.76× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01069 ± 3.66106e-05 (W 6.54538e-05) | 0.00829 ± 4.50925e-05 (W 3.33946e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032279 ± 4.6188e-05 (W 0.00016025) | 0.027539 ± 0.000859205 (W 6.30079e-05) | 0.02292 ± 0.000142479 (W 0.000308135) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.41× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.036458 ± 0.00018393 (W 0.000209979) | 0.031089 ± 0.000121244 (W 0.000205012) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062768 ± 0.00050362 (W 0.000231102) | 0.073928 ± 0.000233046 (W 0.00994634) | 0.082158 ± 0.0025206 (W 0.0101294) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.89 of the difference) | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.109306 ± 0.00043715 (W 0.00175274) | 0.082557 ± 0.00249391 (W 0.0144916) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.122147 ± 0.000359514 (W 0.0007163) | 0.169335 ± 0.0234555 (W 0.0092079) | 0.068698 ± 4.41626e-05 (W 0.00055711) | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.95 of the difference) | 🔴 colmat 1.78× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.226573 ± 0.00181133 (W 0.00175698) | 0.182234 ± 0.0101826 (W 0.0252465) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.468695 ± 0.0025955 (W 0.00525324) | 0.810495 ± 0.0182033 (W 0.0310386) | 0.32107 ± 0.00156478 (W 0.0050397) | 🔵 colmat 1.73× faster than `faer` | 🔴 colmat 1.46× slower than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.95797 ± 0.00353921 (W 0.00490534) | 0.868003 ± 0.0315549 (W 0.0202103) | - | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.59568 ± 0.00596438 (W 0.00531758) | 3.28286 ± 0.0171486 (W 0.0460508) | 1.27729 ± 0.00448406 (W 0.00345746) | 🔵 colmat 2.06× faster than `faer` | 🔴 colmat 1.25× slower than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 3.3628 ± 0.00212374 (W 0.0153931) | 3.87685 ± 0.341974 (W 0.0477632) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009979 ± 3.95011e-05 (W 3.78312e-05) | 0.055658 ± 0.00036756 (W 0.00166708) | 0.01283 ± 5.52298e-05 (W 5.15781e-05) | 🔵 colmat 5.58× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051919 ± 0.000280001 (W 6.99014e-05) | 0.277801 ± 0.00357157 (W 0.00408162) | 0.062028 ± 0.0012754 (W 0.000188069) | 🔵 colmat 5.35× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.166515 ± 0.000157121 (W 0.00157007) | 0.567882 ± 0.00868394 (W 0.00963408) | 0.172455 ± 0.00037152 (W 0.000765512) | 🔵 colmat 3.41× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.284841 ± 0.00101372 (W 0.00105047) | 0.850293 ± 0.0129169 (W 0.0124957) | 0.370378 ± 0.00163421 (W 0.00098024) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.909511 ± 0.00267056 (W 0.00260426) | 2.62689 ± 0.0248644 (W 0.0221313) | 2.5493 ± 0.158974 (W 0.0194766) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n512/b1` | 2.79129 ± 0.0218834 (W 0.0080763) | 8.30062 ± 0.105416 (W 0.0833393) | 10.0101 ± 0.0713134 (W 1.22293) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.63319 ± 0.00133989 (W 0.00310268) | 1.40221 ± 0.0150212 (W 0.0188439) | 0.867293 ± 0.0144101 (W 0.00291148) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 9.81628 ± 0.507171 (W 0.123363) | 25.2343 ± 0.229695 (W 1.45776) | 36.5442 ± 0.0916555 (W 0.403419) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 3.72× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.72982 ± 0.0169503 (W 0.0262151) | 8.59928 ± 0.193992 (W 0.1775) | 46.2325 ± 0.400304 (W 0.708924) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 12.40× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.242042 ± 0.00322937 (W 0.00220095) | 0.546453 ± 0.0081934 (W 0.0127982) | 1.23038 ± 0.00237768 (W 0.00285405) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 5.08× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021279 ± 0.00105761 (W 2.9278e-05) | 0.077688 ± 0.00183849 (W 0.00187787) | 0.024029 ± 5.56776e-05 (W 8.61354e-05) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.023289 ± 0.000182008 (W 9.41658e-05) | 0.079168 ± 0.00154772 (W 0.00299899) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.097337 ± 0.000715745 (W 0.000170153) | 0.364678 ± 0.00901127 (W 0.0426387) | 0.333039 ± 0.0062254 (W 0.0805536) | 🔵 colmat 3.75× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.121846 ± 0.00140272 (W 0.00125828) | 0.387628 ± 0.00631146 (W 0.00689158) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.241142 ± 0.000430872 (W 0.00160306) | 0.710647 ± 0.00653855 (W 0.0075524) | 0.621101 ± 0.0159437 (W 0.011868) | 🔵 colmat 2.95× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.32349 ± 0.00177542 (W 0.0011532) | 0.810844 ± 0.00563546 (W 0.00801475) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.430987 ± 0.00307193 (W 0.00227118) | 1.12313 ± 0.0310976 (W 0.0161289) | 1.07203 ± 0.0637146 (W 0.0164217) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.605871 ± 0.00242441 (W 0.00372774) | 1.28082 ± 0.0093738 (W 0.0182569) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.26198 ± 0.00233072 (W 0.00468234) | 4.29321 ± 0.425055 (W 0.566644) | 4.06477 ± 0.0390257 (W 0.024776) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.0599 ± 0.00186281 (W 0.00525914) | 4.30363 ± 0.0325732 (W 0.0624543) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.15671 ± 0.20257 (W 0.209048) | 13.0084 ± 0.0790112 (W 0.20068) | 14.5392 ± 0.0746221 (W 0.245099) | 🔵 colmat 3.13× faster than `faer` | 🔵 colmat 3.50× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.16859 ± 0.146403 (W 0.0217819) | 15.3784 ± 1.26267 (W 0.156993) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.766996 ± 0.0058826 (W 0.00627637) | 1.76583 ± 0.0187487 (W 0.0135202) | 1.50147 ± 0.0255441 (W 0.00979432) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.28272 ± 0.00526597 (W 0.00438495) | 1.9545 ± 0.196064 (W 0.0249626) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 15.0733 ± 0.397554 (W 0.937971) | 39.1708 ± 0.585922 (W 1.89868) | 48.9691 ± 0.0889785 (W 0.813315) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 23.9172 ± 0.119898 (W 0.930175) | 42.0213 ± 0.238334 (W 1.7267) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.02312 ± 0.0394231 (W 0.0121129) | 9.45871 ± 0.228738 (W 0.198561) | 47.9724 ± 0.184739 (W 0.265153) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 11.92× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 5.56534 ± 0.0160643 (W 0.00669617) | 10.8302 ± 0.123739 (W 1.92319) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.271712 ± 0.00432027 (W 0.00158836) | 0.614191 ± 0.00733251 (W 0.0222066) | 1.51102 ± 0.0140768 (W 0.011367) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 5.56× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.360529 ± 0.00272896 (W 0.00288996) | 0.758346 ± 0.0248349 (W 0.0529894) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050828 ± 0.000166944 (W 5.79077e-05) | 0.105196 ± 0.000445945 (W 0.000811419) | 0.064138 ± 0.000248737 (W 0.000970052) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050978 ± 0.000240056 (W 6.26682e-05) | 0.105697 ± 6.95006e-05 (W 0.00138459) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.221853 ± 0.000682562 (W 0.00119883) | 0.411897 ± 0.000487782 (W 0.00148176) | 0.231742 ± 0.000468081 (W 0.00116835) | 🔵 colmat 1.86× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.221633 ± 0.00103928 (W 0.00105891) | 0.411577 ± 0.000359305 (W 0.00123289) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.545983 ± 0.00219816 (W 0.00221197) | 0.97264 ± 0.00351072 (W 0.000621791) | 0.567851 ± 0.00583099 (W 0.000861442) | 🔵 colmat 1.78× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.543923 ± 0.00391032 (W 0.00254408) | 0.973539 ± 0.00489334 (W 0.00125018) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.05165 ± 0.00515154 (W 0.00504203) | 1.95234 ± 0.00185866 (W 0.00522562) | 1.16137 ± 0.00854051 (W 0.00376977) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.04381 ± 0.0022905 (W 0.00752023) | 1.95695 ± 0.00315126 (W 0.0032192) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.26938 ± 0.0111925 (W 0.016747) | 12.3157 ± 0.0878559 (W 0.150975) | 7.8123 ± 0.0598942 (W 0.0334987) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 5.2739 ± 0.0506646 (W 0.0198833) | 12.6027 ± 0.12028 (W 0.0388474) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 26.1269 ± 0.0166587 (W 0.362313) | 38.5708 ± 0.418775 (W 0.58542) | 34.4714 ± 0.505322 (W 0.597809) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 26.1878 ± 0.128259 (W 0.540624) | 39.5766 ± 0.25 (W 2.3684) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.05035 ± 0.00143465 (W 0.00345567) | 2.05036 ± 0.0110198 (W 0.0188578) | 1.17287 ± 0.0114761 (W 0.00307057) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.06412 ± 0.0159458 (W 0.00331431) | 2.0514 ± 0.00210685 (W 0.0155713) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.8968 ± 0.520601 (W 0.525051) | 40.4253 ± 0.0509203 (W 1.37263) | 45.698 ± 0.929417 (W 0.447335) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 19.5435 ± 0.0597341 (W 0.0699348) | 41.2281 ± 0.20784 (W 1.39527) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 25.9213 ± 0.348572 (W 0.156301) | 46.7817 ± 0.503923 (W 0.885538) | 121.693 ± 0.568943 (W 0.31156) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 4.69× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 25.7858 ± 0.0601877 (W 0.373027) | 47.1471 ± 0.413188 (W 1.14743) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.05933 ± 0.00315196 (W 0.00337307) | 2.04197 ± 0.108847 (W 0.570534) | 2.4472 ± 0.0506189 (W 0.00588444) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.05721 ± 0.00544445 (W 0.00246303) | 2.02869 ± 0.011736 (W 0.0138009) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.127056 ± 0.000421466 (W 0.000288496) | 0.154865 ± 0.00072 (W 0.000864968) | 0.139126 ± 0.000156845 (W 0.000186433) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126576 ± 0.000633798 (W 0.000215221) | 0.154215 ± 0.00510945 (W 0.000803262) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.457956 ± 0.00129404 (W 0.00164942) | 0.791854 ± 0.00444131 (W 0.00317735) | 0.543662 ± 0.00283501 (W 0.00157355) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.459626 ± 0.00249688 (W 0.00123093) | 0.798714 ± 0.00838495 (W 0.00472349) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.952709 ± 0.00083538 (W 0.00266397) | 1.93117 ± 0.0197076 (W 0.00843792) | 2.23285 ± 0.106515 (W 0.21658) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 0.956849 ± 0.00171469 (W 0.00234183) | 1.94454 ± 0.011366 (W 0.00899849) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.76865 ± 0.0145466 (W 0.0368258) | 2.88094 ± 0.0634949 (W 0.05486) | 3.45626 ± 0.0988708 (W 0.0259066) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.7967 ± 0.0140873 (W 0.00886722) | 2.90951 ± 0.0212374 (W 0.0561785) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.46387 ± 0.0232404 (W 0.0149671) | 16.0758 ± 0.0698358 (W 0.0925274) | 14.0156 ± 0.420534 (W 0.933545) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 7.7575 ± 0.098142 (W 0.507434) | 16.5322 ± 0.181201 (W 0.293123) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 33.7568 ± 0.0398755 (W 0.575806) | 57.2338 ± 4.54133 (W 1.29309) | 65.6072 ± 1.2187 (W 1.01274) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 33.8816 ± 0.0746221 (W 1.14682) | 54.9342 ± 0.108997 (W 0.841663) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.43603 ± 0.00779283 (W 0.00859757) | 2.92646 ± 0.312825 (W 0.303606) | 2.35752 ± 0.0110766 (W 0.00870291) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.5086 ± 0.010993 (W 0.00814353) | 2.96934 ± 0.0514664 (W 0.0275523) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 26.7484 ± 0.568596 (W 1.61214) | 58.6048 ± 0.503967 (W 1.44837) | 87.9588 ± 0.973012 (W 1.76505) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 26.8732 ± 0.0179436 (W 0.715666) | 61.0679 ± 2.23783 (W 4.54754) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 33.8436 ± 0.113577 (W 0.681645) | 65.2115 ± 0.395678 (W 1.48661) | 240.284 ± 2.43071 (W 0.304859) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 7.10× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 34.2574 ± 0.262241 (W 0.788616) | 68.7078 ± 2.18144 (W 5.00013) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.46056 ± 0.00598967 (W 0.00549199) | 2.96236 ± 0.237705 (W 0.261319) | 4.65586 ± 0.0528631 (W 0.00542991) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.47964 ± 0.0128926 (W 0.00668907) | 2.92888 ± 0.07502 (W 0.0265022) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055098 ± 0.000219393 (W 0.000288243) | 0.093757 ± 0.000510327 (W 0.000826396) | 0.098947 ± 0.000159478 (W 8.82168e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.055848 ± 0.000166233 (W 0.000330898) | 0.093677 ± 0.00031225 (W 0.00173313) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.186805 ± 0.000178691 (W 0.00174551) | 0.409107 ± 0.00164751 (W 0.00225701) | 0.480635 ± 0.00231569 (W 0.00535564) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.187184 ± 0.000223681 (W 0.000961925) | 0.412957 ± 0.000738591 (W 0.00174895) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.359819 ± 0.00161193 (W 0.00215786) | 1.00123 ± 0.00783136 (W 0.00633328) | 1.1476 ± 0.00912318 (W 0.011787) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.361609 ± 0.00114506 (W 0.00212355) | 1.01052 ± 0.00395461 (W 0.00753551) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.6247 ± 0.00553891 (W 0.0023819) | 1.96665 ± 0.0417978 (W 0.0525762) | 2.34647 ± 0.184702 (W 0.0165206) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 3.76× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 0.62781 ± 0.00338887 (W 0.00310637) | 1.97248 ± 0.0106815 (W 0.0083343) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.07911 ± 0.0166546 (W 0.00398768) | 7.5497 ± 0.187602 (W 0.121493) | 11.5778 ± 0.252727 (W 0.0328877) | 🔵 colmat 3.63× faster than `faer` | 🔵 colmat 5.57× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.12026 ± 0.0115835 (W 0.00339) | 7.54025 ± 0.0586348 (W 0.0611063) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.18365 ± 0.0313069 (W 0.0238942) | 26.4934 ± 0.246957 (W 0.446899) | 74.006 ± 0.356494 (W 1.21998) | 🔵 colmat 3.24× faster than `faer` | 🔵 colmat 9.04× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 8.29096 ± 0.0246563 (W 0.0375666) | 26.4657 ± 0.200436 (W 0.328877) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.420847 ± 0.00146261 (W 0.00104753) | - | 1.10545 ± 0.00550395 (W 0.000725836) | - | 🔵 colmat 2.63× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.21158 ± 0.00534732 (W 0.00422123) | - | 5.87283 ± 0.0101383 (W 0.0100192) | - | 🔵 colmat 2.66× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 6.12117 ± 0.0185822 (W 0.00518441) | - | 12.5841 ± 0.0949471 (W 0.122302) | - | 🔵 colmat 2.06× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 11.2208 ± 0.203322 (W 0.239549) | - | 22.6708 ± 0.944993 (W 0.902414) | - | 🔵 colmat 2.02× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `eig/n256/b1` | 48.7252 ± 0.0642959 (W 0.0788135) | - | 108.806 ± 0.465175 (W 3.0631) | - | 🔵 colmat 2.23× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 207.533 ± 0.586333 (W 1.90895) | - | 482.708 ± 0.518901 (W 2.18922) | - | 🔵 colmat 2.33× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00956 ± 2.3094e-05 (W 0.000123046) | 0.01394 ± 0.000613705 (W 0.000764408) | 0.147245 ± 0.00323781 (W 0.00479095) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 15.40× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009659 ± 7.22519e-05 (W 7.00657e-05) | 0.0142 ± 0.000374607 (W 0.00066139) | 0.011159 ± 3.80832e-05 (W 2.12203e-05) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.027339 ± 0.000213854 (W 0.000361137) | 0.040099 ± 0.00812423 (W 0.00614426) | 0.187003 ± 0.00537726 (W 0.00380268) | · | 🔵 colmat 6.84× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.026909 ± 0.000496924 (W 0.000287402) | 0.043309 ± 0.00475579 (W 0.00669635) | 0.267922 ± 0.00387055 (W 0.00724943) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 9.96× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.050448 ± 0.000223384 (W 0.000457438) | 0.102176 ± 0.0108119 (W 0.0121461) | 0.231922 ± 0.00118459 (W 0.00693295) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 4.60× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.049888 ± 0.000581578 (W 0.000561578) | 0.088037 ± 0.00970201 (W 0.0110612) | 0.454085 ± 0.00793382 (W 0.00632927) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 9.10× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.079667 ± 0.000938009 (W 0.00127381) | 0.174034 ± 0.00355685 (W 0.00496835) | 0.446706 ± 0.00731228 (W 0.00686395) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 5.61× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.077328 ± 0.000810823 (W 0.00083526) | 0.168264 ± 0.000744749 (W 0.00326405) | 0.678859 ± 0.0117974 (W 0.011599) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 8.78× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.367728 ± 0.000504239 (W 0.00201284) | 0.721647 ± 0.00973767 (W 0.022832) | 2.18854 ± 0.0110939 (W 0.0290138) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 5.95× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.369088 ± 0.00199041 (W 0.00310881) | 0.707198 ± 0.0125658 (W 0.0338129) | 1.44121 ± 0.00921367 (W 0.0226465) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 3.90× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.2192 ± 0.0162225 (W 0.115427) | 2.80138 ± 0.0521974 (W 0.109493) | 9.10663 ± 0.171008 (W 0.0299655) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 4.10× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.23472 ± 0.0258284 (W 0.138257) | 2.81873 ± 0.0366388 (W 0.0507264) | 4.28786 ± 0.0888725 (W 0.0547868) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.125986 ± 0.000732211 (W 0.000821182) | 0.228783 ± 0.00537082 (W 0.0104692) | 0.519623 ± 0.0198861 (W 0.0133226) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 4.12× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.131416 ± 0.000646091 (W 0.00114362) | 0.224373 ± 0.00278243 (W 0.00871521) | 0.6466 ± 0.107613 (W 0.0129057) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 4.92× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.66729 ± 0.212838 (W 0.148076) | 6.06159 ± 0.167809 (W 0.293537) | 6.88325 ± 0.197288 (W 0.0641483) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.535 ± 0.101643 (W 0.094219) | 5.73343 ± 0.357587 (W 0.430166) | 12.7695 ± 0.138399 (W 0.63242) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00421 ± 9.16515e-05 (W 2.34521e-05) | 0.005119 ± 1.47309e-05 (W 3.53016e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00552 ± 5e-05 (W 6.25556e-05) | 0.00464 ± 0.000106927 (W 0.000141775) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013069 ± 3.61985e-05 (W 8.40196e-05) | 0.026959 ± 0.0014003 (W 0.00094978) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01738 ± 0.000158767 (W 0.000165597) | 0.02007 ± 0.00124977 (W 0.00250008) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035459 ± 0.000240069 (W 0.000416197) | 0.072968 ± 0.00163838 (W 0.00527169) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036399 ± 0.000195192 (W 0.000213727) | 0.060218 ± 0.00164982 (W 0.00513552) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056778 ± 0.00114334 (W 0.00147061) | 0.144715 ± 0.00530834 (W 0.0059786) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.060468 ± 2.88675e-05 (W 0.000445556) | 0.118436 ± 0.00831236 (W 0.00680404) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.173355 ± 0.000925221 (W 0.00141717) | 1.18489 ± 0.0874291 (W 0.027916) | - | 🔵 colmat 6.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.30799 ± 0.00183108 (W 0.00281547) | 0.545433 ± 0.0161467 (W 0.0256497) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.676228 ± 0.00880163 (W 0.0312691) | 5.73171 ± 0.400912 (W 0.128922) | - | 🔵 colmat 8.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.31931 ± 0.00559097 (W 0.00287163) | 2.8386 ± 0.0739601 (W 0.143068) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.172545 ± 0.00150822 (W 0.00119455) | 0.62969 ± 0.00859955 (W 0.00747341) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161375 ± 0.00115596 (W 0.000750597) | 0.261542 ± 0.00348736 (W 0.00684653) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.95307 ± 0.0387387 (W 0.00786145) | 16.8542 ± 0.0993013 (W 0.216342) | - | 🔵 colmat 8.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.95693 ± 0.217639 (W 0.0543911) | 5.28766 ± 0.0264636 (W 0.0223116) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.711488 ± 0.0114983 (W 0.0124599) | 8.46465 ± 1.71208 (W 0.187814) | - | 🔵 colmat 11.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.73964 ± 0.00954095 (W 0.054513) | 7.37685 ± 0.35407 (W 0.158263) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.054149 ± 0.00118542 (W 0.00237264) | 0.441486 ± 0.0124102 (W 0.0141574) | - | 🔵 colmat 8.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.117806 ± 0.00122314 (W 0.000925394) | 0.234033 ± 0.00204056 (W 0.00697738) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00679 ± 5.2915e-05 (W 1.52709e-05) | 0.00561 ± 3.05505e-05 (W 2.12132e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008489 ± 9.02053e-05 (W 0.000152582) | 0.00668 ± 3e-05 (W 4.34419e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025779 ± 0.000455009 (W 2.83055e-05) | 0.022449 ± 0.00043715 (W 3.824e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030359 ± 0.000168226 (W 8.17313e-05) | 0.024809 ± 0.000531131 (W 6.51936e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.063548 ± 0.000366924 (W 0.000105594) | 0.057708 ± 0.000610928 (W 9.0212e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071538 ± 0.000383206 (W 0.000141015) | 0.060488 ± 0.000597439 (W 0.000120333) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.141575 ± 0.00135085 (W 0.000850528) | 0.129956 ± 0.000204287 (W 0.000990192) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.161015 ± 0.00162638 (W 0.00105899) | 0.133946 ± 0.000270167 (W 0.000625915) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.612771 ± 0.0130953 (W 0.00254219) | 0.866413 ± 0.0063833 (W 0.00788436) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.706068 ± 0.00161691 (W 0.00246056) | 0.848833 ± 0.00614015 (W 0.00607662) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.05537 ± 0.0580485 (W 0.00374394) | 7.57741 ± 0.0257148 (W 0.155795) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.52755 ± 0.00159086 (W 0.00465814) | 7.16958 ± 0.201658 (W 0.0698352) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.31061 ± 0.00123164 (W 0.00144127) | 0.595372 ± 0.00558424 (W 0.00514043) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.288301 ± 0.00209386 (W 0.00131266) | 0.342919 ± 0.00219163 (W 0.00444796) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.13159 ± 0.120257 (W 0.0885833) | 18.5554 ± 0.0360951 (W 0.890953) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.17707 ± 0.0780226 (W 0.0243485) | 8.54035 ± 0.0323223 (W 0.037263) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.15143 ± 0.0161035 (W 0.680913) | 6.03521 ± 0.562538 (W 0.0123479) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.66094 ± 0.0199895 (W 0.464681) | 16.8169 ± 0.90078 (W 0.156821) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.190694 ± 0.000644231 (W 0.00134121) | 0.303381 ± 0.000481259 (W 0.00157782) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.380528 ± 0.00389966 (W 0.00173528) | 0.690689 ± 0.00289519 (W 0.00203586) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00236 ± 5.7735e-06 (W 2.09332e-05) | 0.00269 ± 5.7735e-06 (W 1.73205e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00193 ± 1.1547e-05 (W 3.04335e-05) | 0.00174 ± 9.50438e-06 (W 3.83406e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01002 ± 0.000547205 (W 1.18406e-05) | 0.01902 ± 0.00026142 (W 2.49239e-05) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00762 ± 0.00053426 (W 5.6189e-05) | 0.0068 ± 4.30155e-05 (W 3.90666e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01683 ± 0.000663104 (W 4.43543e-05) | 0.037269 ± 0.00126858 (W 0.00165928) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013399 ± 0.000630899 (W 4.82525e-05) | 0.02556 ± 0.00125892 (W 0.00181929) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029649 ± 0.0013037 (W 0.000177989) | 0.073768 ± 0.000483467 (W 0.00294809) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024499 ± 0.00139374 (W 0.000135197) | 0.043839 ± 0.00266508 (W 0.00382213) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.091168 ± 0.000248697 (W 0.000257413) | 0.31132 ± 0.0131641 (W 0.0399125) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.110247 ± 0.000350724 (W 0.00114228) | 0.256332 ± 0.00971691 (W 0.015426) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.370379 ± 0.0061939 (W 0.00335765) | 1.33681 ± 0.0209797 (W 0.0276575) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.423537 ± 0.00597016 (W 0.00256996) | 1.37203 ± 0.0577937 (W 0.0519346) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00055 ± 1.73205e-05 (W 2.28035e-05) | 0.00047 ± 5.7735e-06 (W 0.000127945) | 0.00058 ± 5.7735e-06 (W 2.38747e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00109 ± 0 (W 0.000139947) | 0.00097 ± 1.1547e-05 (W 0.000131453) | 0.00109 ± 9.50438e-06 (W 2.12415e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00179 ± 2.3094e-05 (W 5.59464e-05) | 0.00167 ± 5.7735e-06 (W 1.92354e-05) | 0.00162 ± 1e-05 (W 2.19089e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0025 ± 2.64575e-05 (W 2.70185e-05) | 0.00232 ± 1.21244e-05 (W 3.2453e-05) | 0.00218 ± 0 (W 1.64317e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.006349 ± 1.12694e-05 (W 3.30484e-05) | 0.00596 ± 3.60555e-05 (W 5.71069e-05) | 0.00465 ± 1e-05 (W 1.35351e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.0149 ± 0.000103636 (W 6.89224e-05) | 0.016809 ± 0.000398037 (W 0.000431441) | 0.01144 ± 5.82266e-05 (W 0.000127782) | 🔵 colmat 1.13× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00492 ± 2.51661e-05 (W 3.17364e-05) | 0.005539 ± 8.09135e-05 (W 2.84816e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0066 ± 3.61985e-05 (W 7.0938e-05) | 0.0054 ± 0.00010504 (W 0.000120662) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012839 ± 6.60328e-05 (W 6.83396e-05) | 0.027769 ± 0.00138405 (W 0.00132026) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018489 ± 7.14866e-05 (W 0.000100897) | 0.021149 ± 0.0024025 (W 0.00262913) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029749 ± 0.000832006 (W 0.000951089) | 0.071918 ± 0.000604759 (W 0.00245094) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.037819 ± 0.000447102 (W 0.000231888) | 0.057278 ± 0.00235066 (W 0.00460208) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047758 ± 0.000635009 (W 0.000665928) | 0.140406 ± 0.00101651 (W 0.00471776) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063388 ± 0.000220303 (W 0.000453597) | 0.105077 ± 0.0024768 (W 0.00746671) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.188404 ± 0.00121327 (W 0.00103868) | 0.839833 ± 0.00945978 (W 0.0148656) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.228623 ± 0.000930633 (W 0.00240136) | 0.527343 ± 0.00773637 (W 0.0233547) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.663299 ± 0.00133163 (W 0.00397425) | 4.75603 ± 0.0131382 (W 0.0253275) | - | 🔵 colmat 7.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.914751 ± 0.0055124 (W 0.00391193) | 2.81164 ± 0.0356088 (W 0.108102) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.012829 ± 0.000204287 (W 7.86848e-05) | 0.050079 ± 0.000682288 (W 0.00220357) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.032259 ± 0.000321299 (W 0.000472282) | 0.277871 ± 0.146313 (W 0.00572942) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.060398 ± 0.000531686 (W 0.00040776) | 0.564362 ± 0.0192497 (W 0.00816097) | - | 🔵 colmat 9.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.100627 ± 0.000788277 (W 0.000375705) | 0.899732 ± 0.012088 (W 0.0136005) | - | 🔵 colmat 8.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.396068 ± 0.00174425 (W 0.00180422) | 2.90167 ± 0.0620556 (W 0.11911) | - | 🔵 colmat 7.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.15714 ± 0.0047538 (W 0.00419309) | 11.6678 ± 0.0107523 (W 0.102494) | - | 🔵 colmat 10.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.33515 ± 0.00117841 (W 0.00148973) | 2.28297 ± 0.106454 (W 0.0444289) | - | 🔵 colmat 6.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 3.45593 ± 0.0271618 (W 0.0200592) | 40.0208 ± 0.222612 (W 1.65463) | - | 🔵 colmat 11.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.79418 ± 0.11236 (W 0.0103657) | 6.08755 ± 0.27146 (W 0.0452394) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.365549 ± 0.00133458 (W 0.00417139) | 0.655779 ± 0.00555503 (W 0.00975892) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.019909 ± 0.000280262 (W 8.66793e-05) | 0.060478 ± 0.000153657 (W 0.00222808) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013849 ± 7.60723e-05 (W 9.00239e-05) | 0.053899 ± 0.00130734 (W 0.00192564) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.055278 ± 0.000128582 (W 0.00051674) | 0.32182 ± 0.0116435 (W 0.00901078) | - | 🔵 colmat 5.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.048429 ± 0.000398037 (W 0.000117755) | 0.283401 ± 0.00854473 (W 0.00560094) | - | 🔵 colmat 5.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.108267 ± 0.000342667 (W 0.0010145) | 0.705307 ± 0.00834499 (W 0.0136498) | - | 🔵 colmat 6.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.103216 ± 0.000200001 (W 0.000380951) | 0.611981 ± 0.0105534 (W 0.00667929) | - | 🔵 colmat 5.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.184265 ± 0.000509922 (W 0.001586) | 1.21255 ± 0.0061709 (W 0.0154546) | - | 🔵 colmat 6.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.194944 ± 0.000924175 (W 0.00200187) | 1.09787 ± 0.0167276 (W 0.0095141) | - | 🔵 colmat 5.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.563102 ± 0.00214724 (W 0.00274693) | 3.4745 ± 0.084882 (W 0.0180421) | - | 🔵 colmat 6.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.744917 ± 0.000299812 (W 0.00231614) | 2.75004 ± 0.0651634 (W 0.0217068) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.92485 ± 0.023666 (W 0.0145817) | 13.4346 ± 0.0891113 (W 0.197671) | - | 🔵 colmat 6.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.52111 ± 0.00476132 (W 0.0114154) | 8.81104 ± 0.315791 (W 0.69545) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.65256 ± 0.00818054 (W 0.0209712) | 2.50218 ± 0.0470042 (W 0.0736117) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.487154 ± 0.000670813 (W 0.00220619) | 1.25931 ± 0.0324986 (W 0.0109233) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.97316 ± 0.224891 (W 0.149447) | 44.3657 ± 1.07226 (W 2.05449) | - | 🔵 colmat 6.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 6.9926 ± 0.0263732 (W 0.0198885) | 18.819 ± 1.42358 (W 0.198597) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.95828 ± 0.0364137 (W 0.0143516) | 6.29662 ± 0.0478031 (W 0.0786099) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.54508 ± 0.0217606 (W 0.0435911) | 10.0271 ± 0.231909 (W 0.106961) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.381698 ± 0.00438582 (W 0.00454762) | 0.7058 ± 0.00334522 (W 0.00933829) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.242762 ± 0.00275104 (W 0.00528883) | 0.581552 ± 0.00274703 (W 0.0120421) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032129 ± 0.000155027 (W 5.66851e-05) | 0.073257 ± 0.000219682 (W 0.000857891) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032199 ± 0.000171561 (W 0.000114539) | 0.073937 ± 0.000712353 (W 0.000960326) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115436 ± 0.00102178 (W 0.000324607) | 0.265952 ± 0.00108208 (W 0.00115233) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115796 ± 0.000668755 (W 0.0003812) | 0.266431 ± 0.00156192 (W 0.0013173) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.256492 ± 0.00108002 (W 0.00120245) | 0.587331 ± 0.00166395 (W 0.0010827) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.256862 ± 0.000160053 (W 0.00073328) | 0.58969 ± 0.000873102 (W 0.00145188) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.477905 ± 0.00195042 (W 0.00179097) | 0.96061 ± 0.00222838 (W 0.00265168) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.476725 ± 0.000854478 (W 0.0016012) | 0.95988 ± 0.00314373 (W 0.00295167) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.08143 ± 0.0047976 (W 0.00615793) | 5.10435 ± 0.105504 (W 0.320871) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.07671 ± 0.0102942 (W 0.00481695) | 4.91403 ± 0.000570993 (W 0.00867328) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 9.07089 ± 0.0842567 (W 0.0101152) | 21.9855 ± 0.106102 (W 0.494683) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 9.07014 ± 0.0671625 (W 0.016019) | 22.069 ± 0.174264 (W 1.02148) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.466775 ± 0.00110877 (W 0.00261747) | 1.45864 ± 0.0877375 (W 0.0527267) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.467775 ± 0.0020448 (W 0.00222903) | 1.43102 ± 0.0294675 (W 0.0141972) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.26633 ± 0.0155532 (W 0.0124518) | 20.8943 ± 0.270238 (W 0.177717) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.30581 ± 0.0176464 (W 0.391481) | 21.0958 ± 0.162388 (W 0.989653) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.41145 ± 0.0370869 (W 0.00977439) | 18.271 ± 0.162801 (W 0.164886) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.42605 ± 0.0328756 (W 0.0116982) | 18.5805 ± 0.050866 (W 1.71452) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.438486 ± 0.00184452 (W 0.00199302) | 1.38271 ± 0.0240127 (W 0.0105313) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.437908 ± 0.000782893 (W 0.00111832) | 1.40197 ± 0.0125704 (W 0.0103888) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.081657 ± 0.000633206 (W 0.000308434) | 0.090957 ± 0.000365559 (W 0.000606902) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.083017 ± 0.000445725 (W 0.00046519) | 0.091547 ± 0.00059642 (W 0.000834164) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.255412 ± 0.00145115 (W 0.00144866) | 0.400876 ± 0.0018976 (W 0.00303195) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.270901 ± 0.000890917 (W 0.00374438) | 0.399066 ± 0.00241369 (W 0.00368246) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.489504 ± 0.00122523 (W 0.00199632) | 1.18621 ± 0.00493797 (W 0.00466391) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.492254 ± 0.000932166 (W 0.0018979) | 1.19139 ± 0.00160544 (W 0.00943518) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.834104 ± 0.0038408 (W 0.00288269) | 1.71286 ± 0.0163847 (W 0.0229696) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.836154 ± 0.00122574 (W 0.00207443) | 1.70825 ± 0.0320652 (W 0.0259635) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.94602 ± 0.00925906 (W 0.00666332) | 7.01128 ± 0.0227035 (W 0.0342851) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.95098 ± 0.00710892 (W 0.00506402) | 7.14905 ± 0.0870847 (W 0.0378989) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 12.0078 ± 0.290627 (W 0.0111201) | 28.6149 ± 0.164072 (W 0.141682) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.5947 ± 0.0495995 (W 0.0274182) | 29.2834 ± 0.302512 (W 0.345014) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.65806 ± 0.00298962 (W 0.00177602) | 1.68662 ± 0.0174974 (W 0.00774743) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.668209 ± 0.00189007 (W 0.00262626) | 1.68404 ± 0.123813 (W 0.0256126) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 9.32006 ± 0.0493067 (W 0.0110315) | 25.5583 ± 0.358709 (W 0.222302) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.51903 ± 0.0475996 (W 0.0305948) | 26.0296 ± 0.370272 (W 0.845313) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.48278 ± 0.0211002 (W 0.0116663) | 24.1087 ± 0.0879142 (W 0.434889) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 7.64984 ± 0.0431674 (W 0.0207303) | 24.0712 ± 1.66881 (W 0.2126) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.63575 ± 0.00456591 (W 0.00245918) | 1.67011 ± 0.0269835 (W 0.0352552) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.64268 ± 0.00308663 (W 0.00212443) | 1.67518 ± 0.0165508 (W 0.0108539) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.039789 ± 0.00024255 (W 0.000170919) | 0.058178 ± 0.000336502 (W 0.000108854) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.040189 ± 0.000355949 (W 0.000301972) | 0.058668 ± 0.00012897 (W 0.000112472) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.119266 ± 0.000765036 (W 0.000577001) | 0.236173 ± 0.00134354 (W 0.00190835) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.119407 ± 0.00131238 (W 0.000456906) | 0.238842 ± 0.00123237 (W 0.00266846) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.234772 ± 0.00134286 (W 0.0014223) | 0.59356 ± 0.00236562 (W 0.00414811) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.237342 ± 0.0019469 (W 0.0014545) | 0.600211 ± 0.00349373 (W 0.00758767) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.366898 ± 0.00284633 (W 0.00178777) | 1.17689 ± 0.0133997 (W 0.00915325) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.367779 ± 0.0324578 (W 0.00225347) | 1.18776 ± 0.00222758 (W 0.00485744) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1` | 1.15421 ± 0.00339684 (W 0.00351789) | 3.33772 ± 0.00431943 (W 0.070885) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.16467 ± 0.00363509 (W 0.0039761) | 3.32859 ± 0.100865 (W 0.082092) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 4.06977 ± 0.136228 (W 0.00733312) | 12.431 ± 0.188199 (W 0.1819) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 4.04377 ± 0.0113549 (W 0.0120108) | 12.8214 ± 0.138564 (W 0.198272) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00429 ± 0.000106927 (W 0.000214663) | 0.00422 ± 8.18535e-05 (W 0.000264443) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00443 ± 9.53939e-05 (W 0.000292574) | 0.00419 ± 0.000416773 (W 0.000376032) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.010549 ± 0.000175861 (W 0.000553163) | 0.037429 ± 0.00182185 (W 0.00204355) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01101 ± 0.000364737 (W 0.000381859) | 0.038838 ± 0.00186246 (W 0.00249242) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.028189 ± 0.000325115 (W 0.00102797) | 0.048888 ± 0.00218909 (W 0.0034413) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.029459 ± 0.000497544 (W 0.00096786) | 0.050738 ± 0.00324319 (W 0.00365677) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.039489 ± 0.000635085 (W 0.00139074) | 0.075438 ± 0.00443911 (W 0.00406842) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.038809 ± 0.000143643 (W 0.000595122) | 0.080208 ± 0.00395 (W 0.00496047) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.090687 ± 0.00137791 (W 0.00158718) | 0.368338 ± 0.00286526 (W 0.0264335) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.090717 ± 0.000385876 (W 0.0681482) | 0.374568 ± 0.0124522 (W 0.0240269) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.350949 ± 0.00516722 (W 0.0027614) | 1.28196 ± 0.0140263 (W 0.0724611) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.352369 ± 0.00455777 (W 0.00313674) | 1.24927 ± 0.0772442 (W 0.0717091) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.101847 ± 0.00163819 (W 0.00544729) | 0.088777 ± 0.00417821 (W 0.00263177) | - | 🔴 colmat 1.15× slower than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.102367 ± 0.00250634 (W 0.00215902) | 0.091917 ± 0.000281484 (W 0.00535299) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.08574 ± 0.00687824 (W 0.0969776) | 3.45865 ± 0.330267 (W 0.42886) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.815994 ± 0.189743 (W 0.195636) | 3.46902 ± 0.0982778 (W 0.399982) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00336 ± 2e-05 (W 2.28035e-05) | 0.00368 ± 3.05014e-05 (W 4.0351e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00422 ± 2.94449e-05 (W 5.12835e-05) | 0.00439 ± 2.08167e-05 (W 5.05292e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01153 ± 0.000160104 (W 0.000124432) | 0.01691 ± 0.00057239 (W 0.00155445) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013309 ± 0.000169638 (W 0.000109208) | 0.023349 ± 0.00282988 (W 0.0023938) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02365 ± 0.000140678 (W 0.000126152) | 0.052118 ± 0.00301914 (W 0.00409504) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.026649 ± 0.000161339 (W 0.000151918) | 0.060898 ± 0.00218177 (W 0.00601008) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.040719 ± 0.000606548 (W 0.000389093) | 0.094957 ± 0.00449211 (W 0.00607339) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.045079 ± 0.000244336 (W 0.000384828) | 0.096967 ± 0.00568855 (W 0.0097455) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.137396 ± 0.00139515 (W 0.00120867) | 0.445606 ± 0.0198039 (W 0.0392158) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.249472 ± 0.000789177 (W 0.00175213) | 0.474925 ± 0.0108016 (W 0.0206456) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.553043 ± 0.00307747 (W 0.0308298) | 2.08935 ± 0.0388715 (W 0.0601992) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.04192 ± 0.00172981 (W 0.00176566) | 2.18227 ± 0.0321972 (W 0.086064) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086557 ± 0.000754434 (W 0.000775189) | 0.211233 ± 0.0035586 (W 0.00585766) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095867 ± 0.000899685 (W 0.000598456) | 0.230763 ± 0.00416303 (W 0.0076525) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.38736 ± 0.00188926 (W 0.00358055) | 3.3513 ± 0.247199 (W 0.180918) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 1.92034 ± 0.00538852 (W 0.00788371) | 3.47794 ± 0.0128613 (W 0.0851345) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.398258 ± 0.00159274 (W 0.00278678) | 1.27655 ± 0.0587677 (W 0.0443338) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 0.62741 ± 0.00731836 (W 0.00299461) | 1.91768 ± 0.0283246 (W 0.0678835) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.042149 ± 0.00102149 (W 0.000640632) | 0.091487 ± 0.000926661 (W 0.00403228) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.052319 ± 0.000673862 (W 0.00105829) | 0.108817 ± 0.00189553 (W 0.00690347) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0064 ± 5.50757e-05 (W 2.24767e-05) | 0.005589 ± 5.53203e-05 (W 2.4984e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00728 ± 0.00010724 (W 0.00014508) | 0.006439 ± 6.09945e-05 (W 5.52286e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.02458 ± 0.000128946 (W 2.51635e-05) | 0.023109 ± 0.000386795 (W 4.39795e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.026139 ± 1.09697e-05 (W 5.02991e-05) | 0.024729 ± 0.000474728 (W 8.03567e-05) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061538 ± 0.000466083 (W 0.000454181) | 0.057148 ± 0.000109697 (W 8.94427e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.062268 ± 0.000325167 (W 5.99433e-05) | 0.059428 ± 0.00010583 (W 0.000151822) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.144916 ± 0.0193193 (W 0.00138867) | 0.129076 ± 0.000260097 (W 0.000150207) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.143885 ± 0.000861858 (W 0.000709442) | 0.129385 ± 0.000804736 (W 0.000665891) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.571642 ± 0.00240311 (W 0.000940542) | 0.820454 ± 0.00423932 (W 0.00235774) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.63364 ± 0.000881155 (W 0.00267397) | 0.778795 ± 0.00221869 (W 0.00399834) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.95748 ± 0.00584887 (W 0.0402329) | 6.59542 ± 0.0255977 (W 0.0917736) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.22923 ± 0.0115928 (W 0.00502993) | 6.50617 ± 0.0448132 (W 0.153974) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.220373 ± 0.000550273 (W 0.00124845) | 0.31827 ± 0.000480139 (W 0.00169294) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.222503 ± 0.000198578 (W 0.0010605) | 0.301991 ± 0.000750158 (W 0.00112366) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.58108 ± 0.0202759 (W 0.0128945) | 6.00974 ± 0.0411359 (W 0.114856) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.11076 ± 0.0431411 (W 0.014759) | 6.48116 ± 0.515135 (W 0.0458952) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.5721 ± 0.0122486 (W 0.0102445) | 11.3938 ± 0.113946 (W 0.0886444) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 3.67371 ± 0.0306099 (W 0.0171638) | 11.5105 ± 0.247759 (W 1.21593) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32001 ± 0.00038223 (W 0.00131458) | 0.542643 ± 0.00716563 (W 0.00107366) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31338 ± 0.00148233 (W 0.000950906) | 0.545883 ± 0.0119234 (W 0.00281283) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0013 ± 0.000104403 (W 1.94936e-05) | 0.00132 ± 1e-05 (W 3.1305e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00176 ± 6.245e-05 (W 5.06952e-05) | 0.00167 ± 5.7735e-06 (W 2.88097e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00566 ± 0.000497427 (W 2.16795e-05) | 0.00575 ± 1.73205e-05 (W 2.35627e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00682 ± 0.000511175 (W 3.30333e-05) | 0.00663 ± 1.1547e-05 (W 3.00865e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.011139 ± 0.000684485 (W 3.61566e-05) | 0.02099 ± 0.000809877 (W 0.00206177) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01359 ± 0.000632693 (W 7.21616e-05) | 0.024659 ± 0.00019218 (W 0.00158149) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.022149 ± 0.0001195 (W 4.35924e-05) | 0.042748 ± 0.00231093 (W 0.00328725) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.027089 ± 7e-05 (W 0.000116551) | 0.044279 ± 0.00278579 (W 0.00315519) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.063378 ± 0.00219208 (W 0.000177003) | 0.197864 ± 0.00413754 (W 0.00806551) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.086247 ± 0.00232987 (W 0.000341926) | 0.233802 ± 0.00584225 (W 0.0090931) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.207503 ± 0.00496468 (W 0.00216627) | 0.904901 ± 0.0454442 (W 0.0570637) | - | 🔵 colmat 4.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.32424 ± 0.00369834 (W 0.00204345) | 1.02291 ± 0.0247227 (W 0.0673419) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 5.7735e-06 (W 0.000141138) | 0.00049 ± 0 (W 1.94936e-05) | 0.0005 ± 0 (W 3.03315e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0012 ± 1.73205e-05 (W 0.000103344) | 0.00112 ± 1.52753e-05 (W 1.78885e-05) | 0.00092 ± 5.7735e-07 (W 2.07364e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00192 ± 5.7735e-06 (W 4.22398e-05) | 0.00176 ± 1.1547e-05 (W 2e-05) | 0.00133 ± 5.7735e-06 (W 2.68328e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00293 ± 1.1547e-05 (W 4.65833e-05) | 0.0028 ± 4.04145e-05 (W 3.11448e-05) | 0.00181 ± 1.1547e-05 (W 2.34521e-05) | · | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00738 ± 5.68624e-05 (W 5.687e-05) | 0.007059 ± 1.52753e-05 (W 2.92626e-05) | 0.00386 ± 1e-05 (W 1.64317e-05) | · | 🔴 colmat 1.91× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.017249 ± 9.07377e-05 (W 0.000117453) | 0.020929 ± 0.000573551 (W 0.000373359) | 0.009929 ± 2.04206e-05 (W 0.000103886) | 🔵 colmat 1.21× faster than `faer` | 🔴 colmat 1.74× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00412 ± 0.000159478 (W 3.04828e-05) | 0.004 ± 1.73205e-05 (W 2.33923e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00519 ± 3.05505e-05 (W 3.76829e-05) | 0.0049 ± 4.09919e-05 (W 0.000304373) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01218 ± 0.000157068 (W 7.63629e-05) | 0.017339 ± 0.000222981 (W 0.00140367) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01381 ± 8.7178e-05 (W 0.000142117) | 0.019359 ± 0.00256048 (W 0.00193893) | - | 🔵 colmat 1.40× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02538 ± 0.000459638 (W 0.000120931) | 0.051058 ± 0.000341263 (W 0.00427829) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027559 ± 0.000107858 (W 0.000102241) | 0.054069 ± 0.00280026 (W 0.00519931) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.042098 ± 0.000185203 (W 0.000305827) | 0.096567 ± 0.00600685 (W 0.00807555) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.045948 ± 0.000681188 (W 0.000409284) | 0.109347 ± 0.00403824 (W 0.00904182) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.141795 ± 0.000326037 (W 0.00107425) | 0.443626 ± 0.0287467 (W 0.0206046) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.255362 ± 0.000281839 (W 0.00219389) | 0.463455 ± 0.00793106 (W 0.0172407) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.517594 ± 0.002671 (W 0.0032023) | 1.94077 ± 0.0471192 (W 0.116931) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.01131 ± 0.00697123 (W 0.00500844) | 2.13008 ± 0.0205797 (W 0.0616008) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00588 ± 0.000130424 (W 5.66586e-05) | 0.048708 ± 0.00104242 (W 0.00105206) | - | 🔵 colmat 8.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.019529 ± 0.000430407 (W 0.000237451) | 0.249252 ± 0.0051023 (W 0.00631562) | - | 🔵 colmat 12.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042738 ± 0.00020459 (W 0.000199342) | 0.488854 ± 0.0128677 (W 0.00596735) | - | 🔵 colmat 11.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.080387 ± 0.000530126 (W 0.000352755) | 0.769435 ± 0.00506983 (W 0.637952) | - | 🔵 colmat 9.57× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.356069 ± 0.00101336 (W 0.00158582) | 2.08993 ± 0.228204 (W 0.0252173) | - | 🔵 colmat 5.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 1.00666 ± 0.00796346 (W 0.00403555) | 5.58483 ± 0.0871002 (W 0.0517383) | - | 🔵 colmat 5.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.247032 ± 0.000400541 (W 0.0012961) | 1.22632 ± 0.126627 (W 0.343336) | - | 🔵 colmat 4.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 2.911 ± 0.0436461 (W 0.00592307) | 12.9655 ± 0.168772 (W 0.123989) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.02001 ± 0.000959305 (W 0.00435305) | 3.90879 ± 0.0248363 (W 0.0426261) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.098688 ± 0.000735269 (W 0.0011337) | 0.368568 ± 0.00440669 (W 0.00555861) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01139 ± 0.000255513 (W 0.000108043) | 0.053268 ± 0.000832006 (W 0.00190008) | - | 🔵 colmat 4.68× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.0128 ± 0.000255891 (W 0.000138486) | 0.055159 ± 0.000673209 (W 0.00199509) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.041239 ± 0.000502029 (W 0.000156673) | 0.284131 ± 0.00865368 (W 0.00444407) | - | 🔵 colmat 6.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.043778 ± 0.000432003 (W 0.000216382) | 0.287021 ± 0.00291021 (W 0.0053976) | - | 🔵 colmat 6.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.089327 ± 0.00125938 (W 0.000412539) | 0.599911 ± 0.00824987 (W 0.0125167) | - | 🔵 colmat 6.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.093047 ± 0.000403774 (W 0.000468049) | 0.595851 ± 0.0103674 (W 0.00637693) | - | 🔵 colmat 6.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.152295 ± 0.000699738 (W 0.000281212) | 1.04918 ± 0.0309142 (W 0.0147649) | - | 🔵 colmat 6.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.177215 ± 0.0014983 (W 0.00194912) | 1.0704 ± 0.0347879 (W 0.0110088) | - | 🔵 colmat 6.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.486414 ± 0.00190359 (W 0.00198627) | 2.58695 ± 0.0443686 (W 0.0843395) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.688408 ± 0.00187622 (W 0.00399345) | 2.81091 ± 0.202309 (W 0.108094) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.43554 ± 0.00490108 (W 0.00520204) | 7.86222 ± 0.591635 (W 0.592084) | - | 🔵 colmat 5.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 2.24871 ± 0.00768459 (W 0.00588177) | 8.23715 ± 0.105305 (W 0.209958) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.31193 ± 0.00157963 (W 0.0016048) | 1.17499 ± 0.0173283 (W 0.0497038) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.433666 ± 0.003753 (W 0.00255392) | 1.23305 ± 0.0899518 (W 0.0903064) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 3.89134 ± 0.0116875 (W 0.00959464) | 15.8771 ± 0.787385 (W 2.05444) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 5.87164 ± 0.30758 (W 0.0134737) | 16.7543 ± 0.747907 (W 0.536398) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.12823 ± 0.000705709 (W 0.00390734) | 4.3869 ± 0.045965 (W 0.0475483) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.53345 ± 0.00994114 (W 0.0292402) | 4.87569 ± 0.0356581 (W 0.0521622) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.109547 ± 0.00132087 (W 0.00076937) | 0.414677 ± 0.00509421 (W 0.00664506) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.176865 ± 0.00346679 (W 0.00293627) | 0.462355 ± 0.00249881 (W 0.00956037) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032879 ± 0.000141529 (W 7.78922e-05) | 0.072807 ± 0.000169589 (W 0.000114234) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033209 ± 0.000133167 (W 0.000160842) | 0.073108 ± 0.000616955 (W 9.35804e-05) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.116537 ± 0.000640677 (W 0.000224818) | 0.266192 ± 0.00107743 (W 0.00158853) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116387 ± 0.000518016 (W 0.000268887) | 0.266512 ± 0.000717517 (W 0.000932854) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.260112 ± 0.00111402 (W 0.000651845) | 0.577722 ± 0.00185841 (W 0.00152691) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.260022 ± 0.000752702 (W 0.000866327) | 0.58039 ± 0.00149836 (W 0.00149858) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.473714 ± 0.00192311 (W 0.000989283) | 0.942911 ± 0.0031634 (W 0.00364241) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.475035 ± 0.00161558 (W 0.00108628) | 0.94388 ± 0.0137287 (W 0.00259752) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.01244 ± 0.00372632 (W 0.00383002) | 4.79821 ± 0.00654889 (W 0.0480411) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.00951 ± 0.00576398 (W 0.00343214) | 4.87874 ± 0.0178145 (W 0.0122692) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.44202 ± 0.0281649 (W 0.00592561) | 21.1209 ± 0.161046 (W 1.14767) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.49723 ± 0.00907131 (W 0.0322872) | 21.0252 ± 0.202587 (W 0.640752) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.440156 ± 0.0013647 (W 0.00180883) | 1.4087 ± 0.00360203 (W 0.0056902) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.440446 ± 0.00188681 (W 0.00206115) | 1.42745 ± 0.0207595 (W 0.00791494) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.33742 ± 0.00652642 (W 0.00710414) | 18.3251 ± 0.0967745 (W 0.075176) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.37545 ± 0.0438848 (W 0.0536522) | 18.5025 ± 0.0986646 (W 1.15475) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.23932 ± 0.269437 (W 0.0132706) | 20.9093 ± 0.126434 (W 0.373952) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.21781 ± 0.00752452 (W 0.0124683) | 20.7839 ± 0.350856 (W 1.39751) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.467999 ± 0.00114311 (W 0.00192994) | 1.40256 ± 0.194651 (W 0.00896625) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.468247 ± 0.00284568 (W 0.00179731) | 1.42344 ± 0.0226126 (W 0.0146796) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085358 ± 0.000821529 (W 0.000504994) | 0.097376 ± 0.000779498 (W 0.00073729) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.086707 ± 0.000168028 (W 0.000419097) | 0.097536 ± 0.000428381 (W 0.0012173) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.252102 ± 0.000918205 (W 0.00141151) | 0.403457 ± 0.00268776 (W 0.00336586) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.268862 ± 0.00200496 (W 0.00369485) | 0.403737 ± 0.000845258 (W 0.0028487) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.494514 ± 0.00163121 (W 0.00197189) | 1.194 ± 0.00824053 (W 0.006172) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.495354 ± 0.00111169 (W 0.00226597) | 1.18772 ± 0.00787643 (W 0.00889922) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.834214 ± 0.0022182 (W 0.00329324) | 1.72292 ± 0.00782232 (W 0.0246983) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.836844 ± 0.00356696 (W 0.00252407) | 1.71908 ± 0.0212699 (W 0.0279317) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.91636 ± 0.562713 (W 0.416312) | 7.02744 ± 0.0145883 (W 0.0539055) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 2.92154 ± 0.110956 (W 0.00613537) | 7.05937 ± 0.0494306 (W 0.0717234) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 10.9604 ± 0.0798299 (W 0.0248702) | 27.9119 ± 0.0629054 (W 0.81574) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 10.9621 ± 0.0567445 (W 0.350365) | 28.5773 ± 0.343131 (W 1.04638) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.643589 ± 0.00076952 (W 0.000980221) | 1.64628 ± 0.124901 (W 0.0103139) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.650919 ± 0.00154075 (W 0.00477778) | 1.66291 ± 0.0127195 (W 0.0122109) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 7.53378 ± 0.0626584 (W 0.051953) | 24.1014 ± 0.110168 (W 1.40479) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 7.67441 ± 0.225159 (W 0.0356151) | 24.3021 ± 0.449607 (W 0.480459) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.32979 ± 0.0103356 (W 0.016364) | 25.8647 ± 0.218353 (W 0.646328) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.4547 ± 0.104607 (W 0.0241848) | 26.1191 ± 0.196787 (W 0.827931) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.659802 ± 0.00200724 (W 0.00254624) | 1.68492 ± 0.0139933 (W 0.0161957) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.665591 ± 0.00101264 (W 0.00171112) | 1.68577 ± 0.00406739 (W 0.0150909) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.039758 ± 6.245e-05 (W 0.000156749) | 0.058618 ± 0.000135277 (W 0.000127284) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.040399 ± 0.000434319 (W 0.000308262) | 0.058959 ± 0.000325018 (W 5.71839e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.118746 ± 0.00119081 (W 0.000644621) | 0.235203 ± 0.000747971 (W 0.00204103) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.118826 ± 0.000391587 (W 0.000700771) | 0.236742 ± 0.00867304 (W 0.00391142) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 0.234542 ± 0.000366061 (W 0.0018599) | 0.586091 ± 0.00674585 (W 0.00688536) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.248012 ± 0.00927407 (W 0.00436592) | 0.599581 ± 0.00812672 (W 0.00509867) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.364949 ± 0.00197973 (W 0.00163959) | 1.18432 ± 0.00112468 (W 0.0390873) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.364099 ± 0.0013219 (W 0.00249068) | 1.19314 ± 0.00146616 (W 0.0029679) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.14043 ± 0.00296501 (W 0.00324647) | 3.30893 ± 0.0380999 (W 0.0737587) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.15257 ± 0.00157525 (W 0.00283363) | 3.49596 ± 0.116766 (W 0.136581) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 3.71267 ± 0.0154471 (W 0.00555287) | 12.1929 ± 0.121405 (W 0.335006) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.67342 ± 0.148252 (W 0.101506) | 12.4895 ± 0.29291 (W 0.702261) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00435 ± 2.47049e-05 (W 6.96362e-05) | 0.00471 ± 0.000228983 (W 0.000239437) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00446 ± 5.7735e-06 (W 0.00011866) | 0.0048 ± 0.000378594 (W 0.000363346) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00935 ± 0.000185716 (W 0.000157039) | 0.039049 ± 0.000786893 (W 0.00302653) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00921 ± 4.04145e-05 (W 0.000141057) | 0.038358 ± 0.00065069 (W 0.00262967) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02188 ± 2.95014e-05 (W 0.000679423) | 0.048639 ± 0.000463635 (W 0.00261587) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.022639 ± 0.000318957 (W 0.000425006) | 0.049238 ± 0.00223937 (W 0.00310281) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.027689 ± 0.000133593 (W 0.000686425) | 0.076647 ± 0.00322684 (W 0.00486346) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.028329 ± 0.000109697 (W 0.000289258) | 0.081557 ± 0.00275557 (W 0.00628377) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.085617 ± 0.000651844 (W 0.00159543) | 0.374938 ± 0.00714184 (W 0.0165394) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.084507 ± 0.000816884 (W 0.00101202) | 0.369858 ± 0.00719442 (W 0.0305359) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.369818 ± 0.00296558 (W 0.05502) | 1.29527 ± 0.0442141 (W 0.0831279) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.366708 ± 0.00313896 (W 0.00356801) | 1.26751 ± 0.0116627 (W 0.0501949) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.039769 ± 0.00025632 (W 0.000703867) | 0.093997 ± 0.000196723 (W 0.0020818) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.038778 ± 0.00048774 (W 0.000786843) | 0.091317 ± 0.00361338 (W 0.00374502) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.07601 ± 0.240339 (W 0.28791) | 3.23425 ± 0.275442 (W 0.495861) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.711257 ± 0.208157 (W 0.154532) | 3.25545 ± 0.522633 (W 0.423352) | - | 🔵 colmat 4.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0072 ± 6.02771e-05 (W 0.000177562) | 0.0067 ± 2.3094e-05 (W 3.04335e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008459 ± 4.63717e-05 (W 5.54554e-05) | 0.00648 ± 2.51661e-05 (W 9.01011e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030009 ± 0.000145258 (W 0.000600733) | 0.032049 ± 0.000445421 (W 0.00129239) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029159 ± 7.0713e-05 (W 0.000184022) | 0.030099 ± 0.00474936 (W 0.00478342) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.062718 ± 0.00054151 (W 0.000732277) | 0.076777 ± 0.00141906 (W 0.00959214) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.067148 ± 0.000408575 (W 0.00144607) | 0.073568 ± 0.00652427 (W 0.00651091) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103737 ± 0.000362381 (W 0.00142618) | 0.213053 ± 0.00140296 (W 0.00453513) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.101747 ± 0.000287536 (W 0.000402406) | 0.138486 ± 0.00721046 (W 0.0133707) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.389287 ± 0.00665409 (W 0.00302181) | 1.59987 ± 0.00908519 (W 0.0223823) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.622071 ± 0.00200492 (W 0.00207464) | 0.737527 ± 0.0212896 (W 0.0392969) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.455 ± 0.0121591 (W 0.00478166) | 8.64884 ± 0.0751188 (W 0.422368) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.57595 ± 0.0104401 (W 0.00705754) | 4.8293 ± 0.0622482 (W 0.0447257) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.361819 ± 0.001586 (W 0.00141626) | 0.749346 ± 0.0164807 (W 0.0130603) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.346939 ± 0.000555068 (W 0.00175724) | 0.394898 ± 0.00550206 (W 0.0050007) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.86505 ± 0.0129696 (W 0.008971) | 22.1155 ± 0.0460171 (W 0.0768671) | - | 🔵 colmat 4.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.12513 ± 0.0173552 (W 0.0882747) | 9.23157 ± 0.0576043 (W 0.762765) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.37476 ± 0.0138555 (W 0.00806654) | 13.1832 ± 0.790142 (W 1.38704) | - | 🔵 colmat 9.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.01048 ± 0.0141844 (W 0.0291206) | 12.2546 ± 4.03586 (W 0.227598) | - | 🔵 colmat 3.06× faster than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.089747 ± 0.00115855 (W 0.00144703) | 0.476415 ± 0.00910554 (W 0.0562019) | - | 🔵 colmat 5.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.153605 ± 0.00212759 (W 0.00132644) | 0.329 ± 0.0775473 (W 0.00419855) | - | 🔵 colmat 2.14× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0082 ± 7.6922e-05 (W 1.91364e-05) | 0.00707 ± 3.51188e-05 (W 6.75959e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010639 ± 1.95021e-05 (W 7.85003e-05) | 0.0082 ± 6.80686e-05 (W 5.54545e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037489 ± 0.000228983 (W 3.31406e-05) | 0.034869 ± 9.81495e-05 (W 0.000807034) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044879 ± 0.000220061 (W 0.000112082) | 0.037819 ± 0.00016773 (W 0.000951758) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.120276 ± 0.000579724 (W 0.000525899) | 0.100596 ± 0.000266008 (W 0.000901914) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.142525 ± 0.000958337 (W 0.00140797) | 0.109067 ± 0.000485922 (W 0.00156941) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.217633 ± 0.00145383 (W 0.00093892) | 0.235243 ± 0.0011719 (W 0.00104304) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.245262 ± 0.00207856 (W 0.000746367) | 0.252622 ± 0.00190043 (W 0.00430512) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.854933 ± 0.000546717 (W 0.00215618) | 2.26865 ± 0.00214236 (W 0.0120548) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.05318 ± 0.00329259 (W 0.00334134) | 2.1747 ± 0.00298887 (W 0.00455272) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.7413 ± 0.0228782 (W 0.0103456) | 13.4792 ± 0.127762 (W 0.557907) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.70876 ± 0.0326865 (W 0.0154755) | 13.4127 ± 0.0277382 (W 0.104244) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.464806 ± 0.0019999 (W 0.00278916) | 0.880202 ± 0.00359654 (W 0.00361535) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.439546 ± 0.000833995 (W 0.00175964) | 0.671078 ± 0.0030929 (W 0.00195831) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.2012 ± 0.176236 (W 0.0943517) | 28.4515 ± 0.108724 (W 0.991387) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.32708 ± 0.0968214 (W 0.104004) | 12.5755 ± 0.0972094 (W 0.129722) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.93693 ± 0.0081585 (W 0.141949) | 7.95702 ± 0.192579 (W 0.0378363) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.88295 ± 0.0293041 (W 0.0380061) | 25.9527 ± 8.9145 (W 0.729813) | - | 🔵 colmat 3.29× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.260662 ± 0.00225965 (W 0.00132429) | 0.571862 ± 0.00124952 (W 0.00259404) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.465166 ± 0.00215224 (W 0.00135291) | 0.96685 ± 0.0608529 (W 0.00384995) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00855 ± 4.52806e-05 (W 4.25699e-05) | 0.006 ± 2.08167e-05 (W 2.01296e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008109 ± 3.00056e-05 (W 0.000124564) | 0.00804 ± 1e-05 (W 4.70032e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047299 ± 0.000340162 (W 7.47349e-05) | 0.046469 ± 3.99625e-05 (W 0.000806457) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044608 ± 8.72372e-05 (W 0.00013396) | 0.044598 ± 9.02238e-05 (W 0.000698096) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071478 ± 0.000226495 (W 0.000252484) | 0.080007 ± 0.00284147 (W 0.00358671) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.068697 ± 0.000315019 (W 0.000148655) | 0.079517 ± 0.00205007 (W 0.00308805) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122117 ± 0.000410683 (W 0.000228801) | 0.138836 ± 0.00543597 (W 0.00502564) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.121956 ± 0.000345109 (W 0.000414705) | 0.143465 ± 0.00254231 (W 0.00549556) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.390117 ± 0.00236325 (W 0.00234015) | 0.536953 ± 0.00745182 (W 0.0977271) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.372758 ± 0.00115773 (W 0.00213824) | 0.486204 ± 0.00884098 (W 0.0143387) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.01458 ± 0.00253739 (W 0.00970095) | 2.13786 ± 0.110597 (W 0.0485251) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.08655 ± 0.00525905 (W 0.0027378) | 2.27622 ± 0.0294788 (W 0.0120348) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00076 ± 1.1547e-05 (W 1.78885e-05) | 0.00063 ± 5.7735e-06 (W 1.48324e-05) | 0.000949 ± 5.50757e-06 (W 2.48998e-05) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00173 ± 0 (W 0.000144637) | 0.00145 ± 1.52753e-05 (W 2.38747e-05) | 0.00188 ± 1.1547e-05 (W 2.48998e-05) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.96 of the difference) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00297 ± 1.52753e-05 (W 2.99867e-05) | 0.00259 ± 2.08167e-05 (W 0.000135647) | 0.00287 ± 5.7735e-06 (W 1.80056e-05) | 🔴 colmat 1.15× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00421 ± 1e-05 (W 1.88202e-05) | 0.0037 ± 5.7735e-06 (W 2.94958e-05) | 0.00403 ± 5.7735e-06 (W 1.31985e-05) | 🔴 colmat 1.14× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010749 ± 4.74377e-05 (W 7.96699e-05) | 0.010029 ± 0.000162235 (W 3.57253e-05) | 0.00957 ± 1.12694e-05 (W 2.53041e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.026659 ± 0.00213402 (W 0.000220499) | 0.028079 ± 0.000343948 (W 0.000377981) | 0.028619 ± 0.00021362 (W 0.000148425) | · | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00799 ± 9.84886e-05 (W 0.000118904) | 0.00727 ± 0.000130512 (W 4.89612e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00959 ± 1.1547e-05 (W 8.73745e-05) | 0.00734 ± 0.000111505 (W 7.78023e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.027359 ± 0.000196044 (W 0.000709472) | 0.033469 ± 0.00258032 (W 0.00222156) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.030559 ± 7.37111e-05 (W 0.000162696) | 0.029329 ± 0.00027975 (W 0.00475038) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.056548 ± 6.65833e-05 (W 0.000503215) | 0.083808 ± 0.00124011 (W 0.00687273) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068958 ± 0.000205029 (W 0.000177066) | 0.072308 ± 0.00653892 (W 0.0087327) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.087777 ± 0.000327414 (W 0.000799223) | 0.181094 ± 0.00790251 (W 0.00941852) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.102427 ± 0.000166233 (W 0.000728912) | 0.146696 ± 0.00884669 (W 0.0124984) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.385738 ± 0.000553929 (W 0.00237529) | 1.21203 ± 2.90784 (W 0.0182558) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.437366 ± 0.00405632 (W 0.00140396) | 0.64202 ± 0.0135641 (W 0.0212012) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.35439 ± 0.00289442 (W 0.00459124) | 7.10151 ± 0.0661906 (W 0.0793013) | - | 🔵 colmat 5.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.6962 ± 0.0024347 (W 0.00651421) | 4.53962 ± 0.0364001 (W 0.170302) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019909 ± 0.000300966 (W 0.000106434) | 0.059838 ± 0.000880076 (W 0.00138643) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.055068 ± 0.000271091 (W 0.000265391) | 0.30768 ± 0.00827774 (W 0.00692151) | - | 🔵 colmat 5.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.149846 ± 0.000524176 (W 0.00042608) | 0.62714 ± 0.031174 (W 0.0107767) | - | 🔵 colmat 4.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.226433 ± 0.000585349 (W 0.00133978) | 0.959219 ± 0.00464748 (W 0.00996574) | - | 🔵 colmat 4.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.701908 ± 0.00590952 (W 0.00300057) | 3.32152 ± 0.0323007 (W 0.0208498) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.08026 ± 0.00578257 (W 0.00851762) | 15.8888 ± 0.10328 (W 1.08277) | - | 🔵 colmat 7.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.547542 ± 0.00940455 (W 0.0024892) | 2.80917 ± 0.0817392 (W 0.0859787) | - | 🔵 colmat 5.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 7.24567 ± 0.0203155 (W 0.0245852) | 55.6898 ± 1.69247 (W 1.97164) | - | 🔵 colmat 7.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.46547 ± 2.30995 (W 0.018546) | 7.62124 ± 0.0728856 (W 0.0820327) | - | 🔵 colmat 2.20× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.361899 ± 0.00202294 (W 0.00240655) | 0.661139 ± 0.0145196 (W 0.00866901) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034238 ± 0.000155211 (W 0.000122147) | 0.073997 ± 0.00233457 (W 0.00185167) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.02418 ± 0.00016204 (W 6.06399e-05) | 0.068898 ± 0.000977127 (W 0.0016481) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.094057 ± 0.00201477 (W 0.000325346) | 0.370519 ± 0.00358197 (W 0.00606636) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.083747 ± 0.00134447 (W 0.000240878) | 0.31483 ± 0.00265011 (W 0.0057796) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.221463 ± 0.000792212 (W 0.00149517) | 0.736476 ± 0.0144116 (W 0.010948) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.232093 ± 0.00054151 (W 0.00169645) | 0.675318 ± 0.00651943 (W 0.00704948) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.346509 ± 0.00172518 (W 0.00215155) | 1.17577 ± 0.263475 (W 0.0148797) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.383308 ± 0.000963374 (W 0.00214764) | 1.04367 ± 0.00820206 (W 0.0118652) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.93605 ± 0.0154815 (W 0.00443966) | 3.94197 ± 0.0280048 (W 0.0878765) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.31852 ± 0.00957406 (W 0.0101025) | 3.11434 ± 0.212169 (W 0.0405704) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 3.02248 ± 0.302218 (W 0.00666645) | 18.4465 ± 0.495205 (W 1.26679) | - | 🔵 colmat 6.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 4.54437 ± 0.0172227 (W 0.011273) | 12.166 ± 0.666507 (W 0.426316) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.824554 ± 0.0134365 (W 0.010964) | 2.94877 ± 0.0325653 (W 0.096231) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.835564 ± 0.00641843 (W 0.00349332) | 1.62199 ± 0.126227 (W 0.0507549) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 11.9581 ± 0.0655189 (W 0.073026) | 63.6591 ± 0.420957 (W 1.50776) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 14.684 ± 0.109562 (W 0.29428) | 35.7564 ± 2.38525 (W 1.09952) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.74639 ± 0.257593 (W 0.0135626) | 8.25788 ± 0.0807201 (W 0.0645191) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.4235 ± 0.0372763 (W 0.140578) | 13.4219 ± 2.93037 (W 1.24337) | - | 🔵 colmat 2.47× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.386058 ± 0.00351069 (W 0.00432382) | 0.685529 ± 0.00713182 (W 0.00926193) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.272922 ± 0.000521664 (W 0.00236574) | 0.66687 ± 0.0119607 (W 0.0115189) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039918 ± 0.000213979 (W 0.000141189) | 0.078638 ± 0.000196011 (W 0.000269546) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040119 ± 0.000351279 (W 0.000207013) | 0.078608 ± 0.000891076 (W 0.000288634) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.149455 ± 0.000299561 (W 0.00048319) | 0.30102 ± 0.00134156 (W 0.000843827) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.149506 ± 0.000487419 (W 0.000930015) | 0.30233 ± 0.000787503 (W 0.000985748) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.364358 ± 0.00105129 (W 0.00117381) | 0.690198 ± 0.000604009 (W 0.00112358) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.364109 ± 0.00182122 (W 0.000887007) | 0.691918 ± 0.0011694 (W 0.00155122) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.706617 ± 0.00183094 (W 0.00257639) | 1.22185 ± 0.00083975 (W 0.00625459) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.706107 ± 0.000234458 (W 0.00403525) | 1.2248 ± 0.00407999 (W 0.00256064) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.11393 ± 0.0044157 (W 0.00990321) | 7.32553 ± 0.0115217 (W 0.0313425) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.17242 ± 0.0145479 (W 0.00760481) | 7.53451 ± 0.303855 (W 0.083421) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 15.616 ± 0.0725087 (W 0.300798) | 33.6738 ± 0.12565 (W 0.830397) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 15.59 ± 0.0406512 (W 0.0653482) | 32.3718 ± 0.247369 (W 0.8069) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.721188 ± 0.000481554 (W 0.00343641) | 1.74015 ± 0.0222164 (W 0.0120506) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.723059 ± 0.00157512 (W 0.00259525) | 1.77144 ± 0.115294 (W 0.135286) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 14.581 ± 0.0471004 (W 0.234174) | 31.5512 ± 0.233533 (W 0.141937) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.5559 ± 0.0506006 (W 0.028966) | 31.6378 ± 0.325098 (W 0.163039) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.5015 ± 0.00911419 (W 0.204644) | 28.3724 ± 0.217617 (W 1.07864) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.5221 ± 0.0228967 (W 0.238941) | 28.4378 ± 0.155871 (W 1.06566) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.695249 ± 0.00219267 (W 0.00160445) | 1.71456 ± 0.0309978 (W 0.0162604) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.700078 ± 0.00110315 (W 0.00173567) | 1.70398 ± 0.0280859 (W 0.0178925) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.102426 ± 0.000175643 (W 0.000173699) | 0.113867 ± 0.000359597 (W 0.000240486) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.103177 ± 0.00119159 (W 7.30288e-05) | 0.114566 ± 0.000378726 (W 0.000749743) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.32267 ± 0.000265141 (W 0.00141701) | 0.454335 ± 0.0106092 (W 0.00174181) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.32325 ± 0.000561192 (W 0.00157027) | 0.448515 ± 0.00134886 (W 0.0020294) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.659049 ± 0.00388552 (W 0.00240736) | 1.31695 ± 0.00536472 (W 0.0061344) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.665159 ± 0.000946907 (W 0.00192517) | 1.32281 ± 0.0159314 (W 0.288101) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.16701 ± 0.00644183 (W 0.00283691) | 1.87997 ± 0.00880544 (W 0.0149817) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.16793 ± 0.00230706 (W 0.00764435) | 1.89868 ± 0.151597 (W 0.0209349) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1` | 4.3537 ± 0.0354327 (W 0.011352) | 9.85418 ± 0.0338823 (W 0.12566) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.36329 ± 0.14085 (W 0.507128) | 10.0982 ± 0.0892623 (W 0.114646) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 19.3499 ± 0.809223 (W 0.069382) | 42.1982 ± 1.13074 (W 1.36001) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 19.4655 ± 0.0676648 (W 0.771586) | 42.8618 ± 0.325301 (W 1.56229) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.97916 ± 0.28612 (W 0.00645467) | 2.08025 ± 0.0149281 (W 0.0149928) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.9933 ± 0.0117133 (W 0.00569125) | 2.07323 ± 0.0349156 (W 0.0233339) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 18.1179 ± 0.0734508 (W 0.0831708) | 42.3662 ± 0.511783 (W 0.862713) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 18.4287 ± 0.0382879 (W 0.0612614) | 43.1829 ± 1.15914 (W 2.34684) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.1685 ± 0.0348643 (W 0.0310608) | 40.4905 ± 0.543056 (W 1.83352) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.3375 ± 0.0506286 (W 0.0477905) | 40.2102 ± 1.30732 (W 1.91932) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.96787 ± 0.00820781 (W 0.103385) | 2.10884 ± 0.0230286 (W 0.018686) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.98832 ± 0.00383111 (W 0.00480469) | 2.11998 ± 0.114314 (W 0.266549) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051218 ± 0.00120384 (W 0.000310942) | 0.069368 ± 0.000235867 (W 0.000159283) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.050768 ± 0.000265016 (W 0.000212674) | 0.069887 ± 0.000438521 (W 0.000141775) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.152325 ± 0.00066053 (W 0.00138882) | 0.267321 ± 0.00237593 (W 0.00139448) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.152655 ± 0.000996059 (W 0.000487303) | 0.267601 ± 0.00243649 (W 0.00277534) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31778 ± 0.000823974 (W 0.00182872) | 0.63376 ± 0.00234423 (W 0.00597853) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31782 ± 0.00160217 (W 0.00251132) | 0.63814 ± 0.00810632 (W 0.00449221) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.513593 ± 0.00214472 (W 0.0011995) | 1.26845 ± 0.00793136 (W 0.0106433) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.513984 ± 0.00077637 (W 0.00201329) | 1.2685 ± 0.00648818 (W 0.00439867) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.72302 ± 0.0479656 (W 0.00547371) | 4.6597 ± 0.104971 (W 0.0461871) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 1.73158 ± 0.00203577 (W 0.0033294) | 4.82785 ± 0.00505685 (W 0.0776005) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.50801 ± 0.0123558 (W 0.0248162) | 18.2335 ± 0.276519 (W 0.968036) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.50953 ± 0.00983561 (W 0.0110918) | 17.9172 ± 0.0635582 (W 0.173428) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0072 ± 5.2915e-05 (W 0.000152319) | 0.009629 ± 0.000504807 (W 0.000464904) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0071 ± 0.000109409 (W 0.000200724) | 0.010079 ± 0.000254579 (W 0.000418948) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.022969 ± 0.000219887 (W 0.000361483) | 0.032909 ± 0.000995707 (W 0.00194728) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.023079 ± 0.000141539 (W 0.000368944) | 0.031099 ± 0.000446207 (W 0.00473317) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.039119 ± 0.000165227 (W 0.00089591) | 0.079617 ± 0.00226813 (W 0.0325135) | - | 🔵 colmat 2.04× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.038369 ± 0.000458258 (W 0.000794202) | 0.075618 ± 0.00615581 (W 0.0198953) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.055129 ± 0.000480219 (W 0.000856719) | 0.124566 ± 0.00130293 (W 0.0101691) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.054758 ± 0.000324254 (W 0.000511156) | 0.125926 ± 0.00606441 (W 0.00455962) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.202483 ± 0.00132482 (W 0.00223401) | 0.561382 ± 0.0233281 (W 0.0447531) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.200754 ± 0.00187044 (W 0.00115153) | 0.562802 ± 0.0166708 (W 0.0427564) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.37561 ± 0.00153915 (W 0.0709522) | 1.84306 ± 0.0241553 (W 0.0867664) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.37213 ± 0.00512884 (W 0.0917425) | 1.83451 ± 0.0245349 (W 0.262299) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.125276 ± 0.00113997 (W 0.00190408) | 0.129276 ± 0.000576223 (W 0.00580006) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.123927 ± 0.00126669 (W 0.00199734) | 0.126456 ± 0.00154111 (W 0.00314709) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.54763 ± 0.0320476 (W 0.171129) | 4.29212 ± 0.0881799 (W 0.338498) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.52611 ± 0.0327593 (W 0.127292) | 4.59609 ± 0.0718609 (W 0.327126) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00622 ± 6.9282e-05 (W 5.62956e-05) | 0.00536 ± 1e-05 (W 3.11801e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00735 ± 2.51661e-05 (W 6.86017e-05) | 0.00634 ± 6.94286e-05 (W 3.80158e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.022009 ± 0.00017897 (W 0.000187473) | 0.024149 ± 0.00345581 (W 0.00290679) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.024289 ± 0.000193132 (W 0.000127359) | 0.028669 ± 0.00416505 (W 0.00491796) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.045288 ± 0.000609289 (W 0.000216477) | 0.056149 ± 0.00317833 (W 0.00651579) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.056588 ± 0.000295691 (W 0.0013449) | 0.067907 ± 0.00778879 (W 0.0083142) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.076778 ± 0.000546016 (W 0.000693992) | 0.112296 ± 0.00804657 (W 0.00844286) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.084467 ± 0.00055292 (W 0.000273403) | 0.132145 ± 0.0136318 (W 0.0123942) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.32909 ± 0.00140549 (W 0.00212923) | 0.582392 ± 0.0119978 (W 0.0257051) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.561152 ± 0.00143643 (W 0.00218569) | 0.647189 ± 0.00680792 (W 0.0418151) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.30698 ± 0.00223361 (W 0.00556191) | 2.68467 ± 0.101076 (W 0.0465673) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.2874 ± 0.00539169 (W 0.0127062) | 2.95788 ± 0.275318 (W 0.0842547) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.261892 ± 0.000556776 (W 0.00127269) | 0.31695 ± 0.00433244 (W 0.00817398) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.290141 ± 0.000162194 (W 0.0017099) | 0.360938 ± 0.00220325 (W 0.00405825) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.09078 ± 0.0126856 (W 0.00946273) | 4.69545 ± 0.00488829 (W 0.0169594) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.03164 ± 0.00385213 (W 0.0060176) | 5.68751 ± 0.0360603 (W 0.081027) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.993759 ± 0.00156899 (W 0.00493535) | 2.00651 ± 0.0604535 (W 0.136661) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.43287 ± 0.166633 (W 0.00856931) | 2.79271 ± 0.112715 (W 0.136329) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.066398 ± 0.00102463 (W 0.000824707) | 0.116576 ± 0.00422138 (W 0.00677385) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.105487 ± 0.000953258 (W 0.00253558) | 0.159626 ± 0.00549037 (W 0.00950652) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00832 ± 4.87545e-05 (W 1.91625e-05) | 0.00706 ± 2.08167e-05 (W 0.000211041) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00944 ± 0.000147422 (W 5.45096e-05) | 0.00803 ± 2.88675e-05 (W 4.18712e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.038389 ± 0.000153971 (W 4.18593e-05) | 0.034719 ± 0.000136504 (W 7.68115e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040589 ± 0.000270986 (W 7.84111e-05) | 0.036929 ± 6.1101e-05 (W 4.36028e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.124516 ± 0.00152792 (W 0.000527665) | 0.100877 ± 0.000372707 (W 0.000952992) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.132806 ± 0.000609309 (W 0.00180425) | 0.108357 ± 0.000513868 (W 0.00146495) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.228693 ± 0.00117752 (W 0.000914957) | 0.231572 ± 0.00161257 (W 0.00167339) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.226283 ± 0.00174519 (W 0.00150559) | 0.237543 ± 0.00126976 (W 0.001313) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.821134 ± 0.00432045 (W 0.00136687) | 2.0823 ± 0.0104419 (W 0.00702474) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.981388 ± 0.00377548 (W 0.00226231) | 2.06743 ± 0.00658564 (W 0.0061286) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.73894 ± 0.0341431 (W 0.0136114) | 11.6583 ± 0.0707629 (W 0.119745) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.40434 ± 0.0229015 (W 0.0106983) | 11.4904 ± 0.190001 (W 0.309981) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.345629 ± 0.00131793 (W 0.0015875) | 0.605471 ± 0.00105958 (W 0.00184975) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.367238 ± 0.000781978 (W 0.00185574) | 0.611401 ± 0.0015531 (W 0.00327375) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 7.31646 ± 0.0376302 (W 0.0128451) | 8.04668 ± 0.0565033 (W 0.0982522) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.2281 ± 0.0074586 (W 0.0164821) | 8.78484 ± 0.0787823 (W 0.0907956) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.50646 ± 0.0343496 (W 0.0152581) | 19.6386 ± 0.103257 (W 0.129395) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.6588 ± 0.0634751 (W 0.366943) | 19.1183 ± 0.166507 (W 1.27121) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.420877 ± 0.00175261 (W 0.00115184) | 0.809015 ± 0.00386802 (W 0.00209994) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.396788 ± 0.000526048 (W 0.00162348) | 0.801026 ± 0.00454099 (W 0.00196908) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.007679 ± 2.00083e-05 (W 3.54147e-05) | 0.00767 ± 2.95014e-05 (W 2.41909e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00805 ± 3.59212e-05 (W 3.3216e-05) | 0.00807 ± 3.21455e-05 (W 5.79327e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043559 ± 0.000109637 (W 9.84541e-05) | 0.043589 ± 5.56776e-05 (W 0.000172219) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044629 ± 0.000123654 (W 0.000221778) | 0.044569 ± 3.4356e-05 (W 0.000118618) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.065478 ± 0.000190815 (W 0.000266045) | 0.075587 ± 0.00345701 (W 0.00156034) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.068358 ± 0.000280238 (W 0.000114757) | 0.081978 ± 0.00373528 (W 0.00371754) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111816 ± 0.000115902 (W 0.000291495) | 0.128046 ± 0.00316373 (W 0.0662305) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117866 ± 0.000240901 (W 0.000347031) | 0.136836 ± 0.0028146 (W 0.00556137) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.31021 ± 0.00112291 (W 0.00166276) | 0.387537 ± 0.00515703 (W 0.00989772) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.344159 ± 0.000990017 (W 0.00188956) | 0.449386 ± 0.00710437 (W 0.0130197) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.782945 ± 0.00197358 (W 0.00366508) | 1.29327 ± 0.0205425 (W 0.0317426) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.955399 ± 0.00305209 (W 0.00435364) | 1.50339 ± 0.00688739 (W 0.0261543) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 0 (W 2.07364e-05) | 0.00076 ± 0 (W 0.000127201) | 0.00072 ± 1e-05 (W 1.30384e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00184 ± 5.7735e-06 (W 4.5607e-05) | 0.00176 ± 5.7735e-06 (W 0.000118828) | 0.00148 ± 2.08167e-05 (W 2.68328e-05) | · | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00299 ± 5.7735e-06 (W 3.36155e-05) | 0.00288 ± 4.62637e-05 (W 3.84213e-05) | 0.002389 ± 1.12694e-05 (W 1.94936e-05) | · | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00445 ± 2.64575e-05 (W 3.82518e-05) | 0.00431 ± 6.1101e-05 (W 4.37287e-05) | 0.00349 ± 1.52753e-05 (W 3.04959e-05) | · | 🔴 colmat 1.28× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01073 ± 8.7178e-05 (W 0.000167455) | 0.01035 ± 0.000468359 (W 0.000942916) | 0.009629 ± 2.66521e-05 (W 2.12908e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033359 ± 0.000932541 (W 0.00069277) | 0.035969 ± 0.000533176 (W 0.000580707) | 0.031159 ± 0.000282194 (W 0.000116748) | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.62 of the difference) | 🔴 colmat 1.07× slower than `lapack-aocl` (marginal: spread 0.74 of the difference) |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00694 ± 7.76745e-05 (W 2.30261e-05) | 0.00609 ± 8.32666e-05 (W 0.000215567) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00817 ± 8.14269e-05 (W 6.31372e-05) | 0.00709 ± 2.25167e-05 (W 3.70972e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.023379 ± 0.000178551 (W 0.000125842) | 0.025749 ± 0.00221738 (W 0.0023219) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.025729 ± 0.000127671 (W 0.000123447) | 0.028409 ± 0.00473986 (W 0.0037004) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.047019 ± 0.000160416 (W 0.000274239) | 0.063888 ± 0.00194957 (W 0.00685939) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.058988 ± 0.000282348 (W 0.00174412) | 0.081847 ± 0.00953453 (W 0.00876002) | - | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.078208 ± 0.000515594 (W 0.00058062) | 0.118116 ± 0.0126952 (W 0.00941264) | - | 🔵 colmat 1.51× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.085807 ± 0.000211369 (W 0.000433218) | 0.128716 ± 0.013628 (W 0.0149874) | - | 🔵 colmat 1.50× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.31949 ± 0.00101148 (W 0.00293127) | 0.502334 ± 0.0227453 (W 0.0170747) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.547032 ± 0.00183178 (W 0.00274231) | 0.545092 ± 0.0132865 (W 0.0268778) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.1276 ± 0.00546025 (W 0.00403749) | 2.25362 ± 0.0770446 (W 0.0462225) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.13694 ± 0.00676781 (W 0.00364237) | 2.93432 ± 0.263622 (W 0.700971) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009119 ± 0.000488791 (W 3.31406e-05) | 0.051739 ± 0.000903648 (W 0.00203004) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040009 ± 1.52753e-05 (W 5.52829e-05) | 0.257982 ± 0.00447104 (W 0.00430435) | - | 🔵 colmat 6.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.128266 ± 0.00025697 (W 0.00017869) | 0.516924 ± 0.0127219 (W 0.00584518) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.195334 ± 0.000510718 (W 0.000755566) | 0.757636 ± 0.0132905 (W 0.0918846) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.62353 ± 0.00261184 (W 0.00189678) | 2.20574 ± 0.0553298 (W 0.0171069) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.87243 ± 0.00272728 (W 0.00635784) | 7.20902 ± 0.546249 (W 0.79986) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.431376 ± 4.03361e-05 (W 0.00291426) | 1.32478 ± 0.149617 (W 0.0115792) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 6.44076 ± 0.00932629 (W 0.00946538) | 19.8744 ± 0.521432 (W 1.32027) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.19805 ± 0.120063 (W 0.0307613) | 5.45537 ± 0.0804785 (W 0.0948175) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.158266 ± 0.00252467 (W 0.0011055) | 0.462415 ± 0.00694302 (W 0.00755767) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021289 ± 6.07481e-05 (W 3.09403e-05) | 0.066197 ± 0.000306154 (W 0.00180998) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.022939 ± 0.000130128 (W 0.00017117) | 0.068468 ± 0.000775822 (W 0.00159297) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.074997 ± 0.00039925 (W 0.000182486) | 0.30686 ± 0.00386412 (W 0.00572703) | - | 🔵 colmat 4.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.079788 ± 0.000772975 (W 0.000113782) | 0.31026 ± 0.00366259 (W 0.00475943) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.189334 ± 0.000721318 (W 0.000870678) | 0.63075 ± 0.0111617 (W 0.00391127) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.222103 ± 0.000884892 (W 0.00290095) | 0.661169 ± 0.323196 (W 0.0587024) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.292221 ± 0.0010818 (W 0.00179558) | 0.971579 ± 0.0180597 (W 0.00646964) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.366348 ± 0.00160855 (W 0.00243296) | 1.03305 ± 0.00773135 (W 0.0168226) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.847272 ± 0.00450312 (W 0.123346) | 2.91418 ± 0.0211778 (W 0.0342636) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.2587 ± 0.0131598 (W 0.00915883) | 3.03227 ± 0.00435434 (W 0.0304265) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.75448 ± 0.0555343 (W 0.0877755) | 9.7449 ± 0.138508 (W 0.13688) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.24741 ± 0.0215353 (W 0.0147594) | 10.1499 ± 0.697405 (W 0.189187) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.517724 ± 0.00238906 (W 0.0026733) | 1.51365 ± 0.013775 (W 0.0154116) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.781285 ± 0.00049 (W 0.00410673) | 1.75209 ± 0.0799588 (W 0.021698) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 9.1104 ± 0.81117 (W 0.56021) | 27.1986 ± 0.203938 (W 2.02919) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 13.1101 ± 0.0184009 (W 0.0262934) | 28.1614 ± 0.909103 (W 2.27864) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.38894 ± 0.215141 (W 0.0911199) | 6.25152 ± 0.555427 (W 0.441329) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 3.06486 ± 0.0101762 (W 0.00850867) | 7.13949 ± 0.415553 (W 0.107814) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.172885 ± 0.00437893 (W 0.00120497) | 0.508094 ± 0.190985 (W 0.0161867) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.229573 ± 0.000679877 (W 0.00234364) | 0.565252 ± 0.00469699 (W 0.0152769) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040428 ± 0.000184356 (W 7.87921e-05) | 0.078467 ± 0.000243982 (W 0.00140139) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040469 ± 0.000178681 (W 0.000107575) | 0.078837 ± 0.000140571 (W 0.000101913) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148525 ± 9.81495e-05 (W 0.00021386) | 0.2966 ± 0.00139761 (W 0.00132838) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148576 ± 0.000180602 (W 0.00062593) | 0.299051 ± 0.000652865 (W 0.000798606) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.368338 ± 0.000478156 (W 0.00134305) | 0.690018 ± 0.00437902 (W 0.00129502) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.368318 ± 0.000702894 (W 0.00126884) | 0.688498 ± 0.00500161 (W 0.00258408) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.695188 ± 0.00285977 (W 0.00235032) | 1.21211 ± 0.0121792 (W 0.00481777) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.694247 ± 0.000853364 (W 0.00184273) | 1.22267 ± 0.00579603 (W 0.00504859) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.03878 ± 0.0163051 (W 0.0120337) | 7.3 ± 0.0262869 (W 0.0384661) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.06667 ± 0.0179826 (W 0.0101238) | 7.4661 ± 0.044971 (W 0.0154081) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.8887 ± 0.160446 (W 0.511413) | 30.8101 ± 0.35781 (W 0.207226) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.7582 ± 0.0443468 (W 0.168242) | 30.5858 ± 0.728777 (W 0.204758) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.69774 ± 0.00267925 (W 0.00245714) | 1.70963 ± 0.0358481 (W 0.00970481) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.703458 ± 0.00146538 (W 0.00331283) | 1.70546 ± 0.0230733 (W 0.0132199) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 11.4743 ± 0.00320409 (W 0.0210002) | 28.5194 ± 0.206167 (W 0.444823) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.4936 ± 0.0267538 (W 0.0256126) | 28.6227 ± 0.134911 (W 0.221568) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.6025 ± 0.0224138 (W 0.0455001) | 32.0951 ± 0.102856 (W 1.165) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.6021 ± 0.0179292 (W 0.0217066) | 32.0359 ± 0.0512234 (W 1.59931) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.725787 ± 0.00394751 (W 0.00288013) | 1.7447 ± 0.00657483 (W 0.014075) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.733007 ± 0.000882855 (W 0.002594) | 1.73913 ± 0.00705808 (W 0.0132904) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101097 ± 0.00254272 (W 0.000165062) | 0.115157 ± 0.000423273 (W 0.000217452) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.105107 ± 0.00330518 (W 0.000149011) | 0.115487 ± 0.000570445 (W 0.000639365) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.32418 ± 0.00197572 (W 0.00099965) | 0.452366 ± 0.0037522 (W 0.00197926) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.32301 ± 0.000413562 (W 0.00130644) | 0.451655 ± 0.00180271 (W 0.00377717) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.662719 ± 0.0021362 (W 0.00283953) | 1.32591 ± 0.00691543 (W 0.0548433) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.662649 ± 0.00449805 (W 0.00250192) | 1.33081 ± 0.00182758 (W 0.00645305) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.1443 ± 0.00200662 (W 0.00194989) | 1.86284 ± 0.0223639 (W 0.0166611) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.15497 ± 0.0022545 (W 0.00186625) | 1.86642 ± 0.0166776 (W 0.0157297) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.29283 ± 0.005627 (W 0.0915812) | 9.83116 ± 0.0966345 (W 0.16656) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.32023 ± 0.0182425 (W 0.00833958) | 9.93092 ± 0.0896253 (W 0.0833297) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.5702 ± 0.0981806 (W 0.655988) | 40.4461 ± 0.265984 (W 1.66772) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 17.7693 ± 0.469403 (W 0.31341) | 40.5177 ± 0.22218 (W 1.03491) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.957961 ± 0.0103844 (W 0.00446956) | 2.06957 ± 0.0177375 (W 0.0161093) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.969481 ± 0.00745713 (W 0.00705075) | 2.47479 ± 0.301411 (W 0.58278) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 14.7668 ± 0.588409 (W 0.0903257) | 39.981 ± 0.188334 (W 1.15136) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 14.9429 ± 0.0555261 (W 0.0956188) | 41.1164 ± 1.14037 (W 4.37588) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 18.5094 ± 0.0404537 (W 0.0971792) | 43.6911 ± 0.0881827 (W 2.42745) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 18.6037 ± 0.0496022 (W 0.0316429) | 45.9182 ± 1.6819 (W 1.85977) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.00312 ± 0.00479963 (W 0.0072297) | 2.14674 ± 0.0887774 (W 0.0182451) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.01344 ± 0.0039713 (W 0.00551782) | 2.14618 ± 0.0321496 (W 0.0567777) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.050478 ± 0.00019218 (W 0.000172741) | 0.069058 ± 0.000270247 (W 7.82125e-05) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.050859 ± 0.00041501 (W 0.000144476) | 0.069768 ± 0.000182483 (W 0.000137754) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.152445 ± 0.000329697 (W 0.000330781) | 0.267561 ± 0.000699809 (W 0.0018708) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.152495 ± 0.000911939 (W 0.000744513) | 0.268621 ± 0.000559488 (W 0.00221571) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31722 ± 0.000918822 (W 0.00117852) | 0.63673 ± 0.00707059 (W 0.00756708) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31764 ± 0.00113715 (W 0.00173564) | 0.63584 ± 0.00269979 (W 0.00538731) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.505204 ± 0.00146773 (W 0.00192778) | 1.27505 ± 0.00308626 (W 0.00864877) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.509253 ± 0.00165392 (W 0.0016907) | 1.27428 ± 0.00342443 (W 0.00761918) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.63278 ± 0.00320815 (W 0.00280645) | 4.83397 ± 0.116722 (W 0.04911) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.63817 ± 0.00822064 (W 0.00150701) | 4.80596 ± 0.0174984 (W 0.0854214) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.12786 ± 0.0244347 (W 0.00999983) | 17.0899 ± 0.234299 (W 0.340667) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.16624 ± 0.198451 (W 0.058042) | 17.1043 ± 0.0843257 (W 0.134193) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00725 ± 3.56417e-05 (W 0.000187601) | 0.01007 ± 0.000401971 (W 0.000447033) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00712 ± 9.68005e-05 (W 8.78083e-05) | 0.01017 ± 0.000333527 (W 0.000419338) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.020609 ± 0.000697077 (W 0.000367348) | 0.028289 ± 0.00364303 (W 0.00316508) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.02036 ± 0.000391038 (W 0.000311267) | 0.027769 ± 0.00311936 (W 0.00220799) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.034099 ± 0.000244841 (W 0.0016685) | 0.074858 ± 0.00189697 (W 0.00424573) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.034699 ± 0.000128582 (W 0.000554184) | 0.082757 ± 0.00570908 (W 0.00568333) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.049928 ± 0.000251078 (W 0.000632022) | 0.127446 ± 0.00651621 (W 0.00732132) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.049989 ± 0.000982054 (W 0.000409566) | 0.118076 ± 0.00416358 (W 0.00950556) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.188784 ± 0.00280193 (W 0.00115621) | 0.548003 ± 0.0172106 (W 0.0320485) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.188754 ± 0.00124471 (W 0.00158546) | 0.541413 ± 0.0078425 (W 0.0302833) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.20529 ± 0.182579 (W 0.201348) | 1.69749 ± 0.024144 (W 0.0459436) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.39958 ± 0.004257 (W 0.116205) | 1.75608 ± 0.0369969 (W 0.0606507) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.080958 ± 0.000669453 (W 0.00121523) | 0.149726 ± 0.00580336 (W 0.00451519) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.077247 ± 0.00219524 (W 0.000707598) | 0.148626 ± 0.00577872 (W 0.00287786) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.37544 ± 0.053297 (W 0.0512115) | 4.53685 ± 0.0760133 (W 0.308338) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.37114 ± 0.00471583 (W 0.0070374) | 4.361 ± 0.134293 (W 0.264894) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-small: Not applicable to this population's shapes and reported as skipped: `upgrade_factor/32`, `upgrade_factor/64`, `upgrade_factor/96`.

linalg-mid: Not applicable to this population's shapes and reported as skipped: `upgrade_factor/128`, `upgrade_factor/256`, `upgrade_factor/512`.

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `3b56d80ae1d19cfe6e06465ee77d20a20c0603f941b8c1e978abe1dc82082f3c`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/extern/upstream-faer --label evo2-small-aocl-j8586 --reps 5 --aa 3 --prime-ms 250 --threads 16 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T121858Z-evo2-small-aocl-j8586/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.2.0; kernel dispatched to `blis=zen5, flame=avx512`; openmp threading; config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2947141.713 kHz, median 2971606.0 kHz; max 58.125 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (24 cell(s), 13281 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (708 sample(s) across 21 cell(s); recorded; run kept).**
</details>

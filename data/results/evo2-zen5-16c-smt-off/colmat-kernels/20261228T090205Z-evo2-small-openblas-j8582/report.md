# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T09:23:36.080838Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.63%, worst 1263.89% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 231 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 1.24%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0014 ± 1.1547e-05 (W 2.09093e-05) | 0.005079 ± 0.000245663 (W 0.000270317) | 0.00078 ± 1e-05 (W 2.16795e-05) | 🔵 colmat 3.63× faster than `faer` | 🔴 colmat 1.79× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00305 ± 0.000153731 (W 0.00031225) | 0.006549 ± 0.000205184 (W 0.000719086) | 0.00574 ± 2.13776e-05 (W 2.98195e-05) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00599 ± 3.05505e-05 (W 0.00014083) | 0.01119 ± 0.000313741 (W 0.00059593) | 0.019269 ± 5.2915e-05 (W 0.000825192) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.008219 ± 2.5632e-05 (W 0.000359194) | 0.01538 ± 0.000220787 (W 0.000507845) | 0.01397 ± 0.000138673 (W 0.000246569) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015869 ± 9.76746e-05 (W 0.000117929) | 0.02148 ± 0.00023089 (W 0.000661024) | 0.030409 ± 0.000488092 (W 0.00029626) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030729 ± 0.00019975 (W 0.000110995) | 0.343599 ± 0.00148233 (W 0.00420936) | 0.048109 ± 0.000388043 (W 0.000345597) | 🔵 colmat 11.18× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.090077 ± 0.000265016 (W 0.000306023) | 0.487775 ± 0.00241434 (W 0.00377824) | 0.128656 ± 0.000136137 (W 0.00135761) | 🔵 colmat 5.42× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.484354 ± 0.0016407 (W 0.00412386) | 0.799044 ± 0.0150188 (W 0.0209313) | 0.292281 ± 0.000415428 (W 0.00142992) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.66× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.29156 ± 0.0579724 (W 0.0496541) | 1.92418 ± 0.0160275 (W 0.233826) | 0.820704 ± 0.00245309 (W 0.00518447) | 🔵 colmat 1.49× faster than `faer` | 🔴 colmat 1.57× slower than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037519 ± 0.000562168 (W 0.000642497) | 0.208173 ± 0.00113511 (W 0.00354181) | 0.126106 ± 0.000817985 (W 0.000951141) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.072278 ± 0.000588473 (W 0.00180235) | 0.151395 ± 0.00132334 (W 0.00515748) | 0.075297 ± 0.000188725 (W 0.000185686) | 🔵 colmat 2.09× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.038048 ± 8.17333e-05 (W 0.00278424) | 0.159465 ± 0.0012579 (W 0.002316) | 0.056918 ± 0.000335778 (W 0.000208135) | 🔵 colmat 4.19× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035899 ± 0.00074272 (W 0.00159617) | 0.049588 ± 0.000405237 (W 0.00172284) | 0.065868 ± 0.00037899 (W 0.000553133) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00141 ± 3.78594e-05 (W 1.51658e-05) | 0.00573 ± 0.000343948 (W 0.000612644) | 0.00078 ± 1.52753e-05 (W 2.6119e-05) | 🔵 colmat 4.06× faster than `faer` | 🔴 colmat 1.81× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00314 ± 2.64575e-05 (W 1.62542e-05) | 0.00689 ± 0.000267644 (W 0.000676969) | 0.00577 ± 1e-05 (W 2.62336e-05) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00593 ± 0.00011632 (W 0.000110536) | 0.01195 ± 0.000184825 (W 0.000836402) | 0.019109 ± 8.50706e-05 (W 3.97894e-05) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007829 ± 9.61787e-05 (W 0.000177913) | 0.013829 ± 0.00117191 (W 0.000300655) | 0.013589 ± 0.000158767 (W 0.000402602) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01494 ± 0.000122882 (W 0.000173445) | 0.02117 ± 0.000338098 (W 0.000444731) | 0.030309 ± 0.00086539 (W 0.000413727) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030569 ± 0.000345012 (W 0.000234691) | 0.344269 ± 0.00531965 (W 0.00915421) | 0.047869 ± 0.000304927 (W 0.000560403) | 🔵 colmat 11.26× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.086637 ± 4.09512e-05 (W 0.00019223) | 0.489984 ± 0.0012254 (W 0.00353776) | 0.128205 ± 0.000377823 (W 0.00125344) | 🔵 colmat 5.66× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.486785 ± 0.0051556 (W 0.0043549) | 0.786826 ± 0.0254063 (W 0.0262302) | 0.2905 ± 0.00157629 (W 0.00210475) | 🔵 colmat 1.62× faster than `faer` | 🔴 colmat 1.68× slower than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.36046 ± 0.0616994 (W 0.0375977) | 1.92022 ± 0.00748353 (W 0.111548) | 0.818914 ± 0.000765136 (W 0.00245039) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.66× slower than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.029719 ± 0.000280416 (W 0.0002889) | 0.079948 ± 0.000401435 (W 0.00230433) | 0.062548 ± 0.00100957 (W 0.000262011) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.075148 ± 0.000680941 (W 0.0018585) | 0.199453 ± 0.000962672 (W 0.0109182) | 0.119836 ± 0.0112706 (W 0.00549943) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.035978 ± 0.000552286 (W 0.00133537) | 0.050169 ± 0.00192013 (W 0.00165685) | 0.067448 ± 0.00105216 (W 0.000639619) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037639 ± 0.000470779 (W 0.00235629) | 0.156445 ± 0.0143662 (W 0.0147252) | 0.056538 ± 0.000137961 (W 0.000331617) | 🔵 colmat 4.16× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00225 ± 4.6188e-05 (W 4.22398e-05) | 0.00331 ± 1.52753e-05 (W 2.39625e-05) | 0.00455 ± 1.52753e-05 (W 2.34563e-05) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00585 ± 2.02567e-05 (W 0.000133885) | 0.01276 ± 0.000174738 (W 0.000476324) | 0.01077 ± 0.000154457 (W 0.000366119) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00949 ± 0.000172143 (W 0.000263619) | 0.0174 ± 0.000734711 (W 0.000674132) | 0.02282 ± 0.000107503 (W 0.000235691) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016559 ± 0.000107503 (W 0.000259593) | 0.022019 ± 0.000144222 (W 0.000526655) | 0.038058 ± 0.000438258 (W 0.00025428) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045329 ± 0.000162543 (W 0.00010955) | 0.058078 ± 0.000242034 (W 0.000688229) | 0.073258 ± 0.000286438 (W 0.000673514) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.101377 ± 0.000992259 (W 0.000266515) | 0.396888 ± 0.00298547 (W 0.0227753) | 0.153475 ± 0.000384751 (W 0.00145576) | 🔵 colmat 3.91× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.655909 ± 0.00313695 (W 0.00482284) | 0.92803 ± 0.00953843 (W 0.00536979) | 0.461745 ± 0.00112067 (W 0.00174385) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.16585 ± 0.00535693 (W 0.00916721) | 1.35879 ± 0.165284 (W 0.0931042) | 1.06635 ± 0.00253151 (W 0.004196) | · | 🔴 colmat 1.09× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.20173 ± 0.00958089 (W 0.0702984) | 3.20912 ± 0.0221455 (W 0.0767079) | 3.31861 ± 0.0010651 (W 0.00437687) | · | · |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.111207 ± 0.000791223 (W 0.000462173) | 0.31365 ± 0.00221929 (W 0.00282354) | 0.375018 ± 0.00377977 (W 0.00096959) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.138166 ± 0.00118926 (W 0.00185888) | 0.271241 ± 0.00177314 (W 0.00371948) | 0.268472 ± 0.0112566 (W 0.00339635) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.099167 ± 0.000447474 (W 0.000673513) | 0.247962 ± 0.00242077 (W 0.0125047) | 0.177934 ± 5.56776e-05 (W 0.00034821) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100686 ± 0.000327537 (W 0.000292831) | 0.116376 ± 0.00190838 (W 0.000914579) | 0.204534 ± 0.00311664 (W 0.00188826) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00218 ± 3.51188e-05 (W 0.000624203) | 0.0033 ± 1.52753e-05 (W 2.68328e-05) | 0.004569 ± 1.00167e-05 (W 2.08135e-05) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00622 ± 0.000107503 (W 9.46795e-05) | 0.012509 ± 0.000163157 (W 0.000495577) | 0.01076 ± 2.08167e-05 (W 0.000166464) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009179 ± 0.000170647 (W 0.000229772) | 0.017299 ± 0.000593217 (W 0.000743299) | 0.022649 ± 0.00011622 (W 0.00014382) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016459 ± 9.00019e-05 (W 0.000125815) | 0.02204 ± 0.000215144 (W 0.000455558) | 0.037369 ± 0.000218152 (W 0.000258086) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043609 ± 0.00030654 (W 0.000221608) | 0.058059 ± 0.000440065 (W 0.000592647) | 0.072638 ± 0.000417465 (W 0.000396395) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.099997 ± 0.000415251 (W 0.000425112) | 0.400127 ± 0.00257848 (W 0.00367359) | 0.152985 ± 0.00141005 (W 0.00110373) | 🔵 colmat 4.00× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.658609 ± 0.00205352 (W 0.00295297) | 0.931501 ± 0.00514821 (W 0.0127207) | 0.461985 ± 0.00091817 (W 0.00213564) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.1634 ± 0.00488808 (W 0.00538048) | 1.24238 ± 0.0615576 (W 0.100994) | 1.06598 ± 0.00402677 (W 0.00172314) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.09× slower than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.13672 ± 0.0312156 (W 0.0930365) | 3.14139 ± 0.0194125 (W 0.0550958) | 3.31624 ± 0.000612563 (W 0.0067469) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.104057 ± 0.000985444 (W 0.000488561) | 1.87578 ± 0.0852396 (W 0.0901122) | 0.188804 ± 0.000941754 (W 0.00227964) | 🔵 colmat 18.03× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.149145 ± 0.00414382 (W 0.00234027) | 0.337229 ± 0.00381661 (W 0.0100769) | 0.32195 ± 0.0168822 (W 0.0149709) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.101897 ± 0.00132159 (W 0.000451678) | 0.115697 ± 0.0220484 (W 0.00180171) | 0.203523 ± 0.00259831 (W 0.00226826) | · | 🔵 colmat 2.00× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099157 ± 0.000265016 (W 0.000432261) | 0.252442 ± 0.003336 (W 0.00799551) | 0.178024 ± 0.000211266 (W 0.00102459) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 5.7735e-06 (W 3.08221e-05) | 0.00495 ± 0.000362418 (W 0.000342539) | 0.00043 ± 0 (W 1.8061e-05) | 🔵 colmat 7.73× faster than `faer` | 🔴 colmat 1.49× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00245 ± 4.3589e-05 (W 0.000550164) | 0.00498 ± 0.00015019 (W 0.000452326) | 0.002879 ± 5.7735e-07 (W 2.4499e-05) | 🔵 colmat 2.03× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00444 ± 5.56776e-05 (W 4.17157e-05) | 0.007229 ± 0.000261024 (W 0.000692304) | 0.00959 ± 2.5697e-05 (W 3.99912e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0073 ± 0.000317543 (W 0.000250697) | 0.010399 ± 0.000306769 (W 0.00052615) | 0.008079 ± 6.15386e-05 (W 0.000294096) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` (marginal: spread 0.71 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.008989 ± 6.82422e-05 (W 0.000150746) | 0.020419 ± 0.00049553 (W 0.000975598) | 0.019149 ± 0.0010509 (W 0.000607746) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01854 ± 0.000120403 (W 0.000374098) | 0.394147 ± 0.00803718 (W 0.00864231) | 0.027149 ± 9.80833e-05 (W 0.000585508) | 🔵 colmat 21.26× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045849 ± 0.000155349 (W 0.000828646) | 0.6418 ± 0.00188263 (W 0.00535964) | 0.064038 ± 0.000444335 (W 0.00149008) | 🔵 colmat 14.00× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.105426 ± 0.000372138 (W 0.000393781) | 0.793445 ± 0.0251944 (W 0.105185) | 0.138456 ± 0.00159603 (W 0.00177457) | 🔵 colmat 7.53× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.680648 ± 0.00775147 (W 0.0399522) | 1.15364 ± 0.00566719 (W 0.0311414) | 0.375398 ± 0.00122786 (W 0.00232261) | 🔵 colmat 1.69× faster than `faer` | 🔴 colmat 1.81× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031659 ± 0.000337787 (W 0.000475552) | 0.199794 ± 0.00114497 (W 0.00283142) | 0.063778 ± 5.03322e-05 (W 0.00104897) | 🔵 colmat 6.31× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.053428 ± 0.00033978 (W 0.000267619) | 0.084148 ± 0.000851058 (W 0.00365831) | 0.055388 ± 0.000100167 (W 0.000621031) | 🔵 colmat 1.57× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.02026 ± 0.000343842 (W 0.000652713) | 0.081997 ± 0.000657245 (W 0.00246331) | 0.030389 ± 0.000106927 (W 0.000350114) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.023159 ± 0.000385007 (W 0.000520716) | 0.026219 ± 0.00056748 (W 0.000718552) | 0.052408 ± 0.00188518 (W 0.00358125) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 0 (W 3.20936e-05) | 0.00492 ± 2.0502e-05 (W 0.000491041) | 0.00044 ± 0 (W 1.64317e-05) | 🔵 colmat 7.69× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00246 ± 2.64575e-05 (W 7.81025e-05) | 0.005119 ± 0.000571078 (W 0.000339603) | 0.002909 ± 3.00056e-05 (W 2.41081e-05) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00334 ± 7.93725e-05 (W 2.80393e-05) | 0.00665 ± 8.0829e-05 (W 0.000571833) | 0.00951 ± 2.82902e-05 (W 2.47245e-05) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.005979 ± 8.05005e-05 (W 0.000205758) | 0.010919 ± 0.00048775 (W 0.000459547) | 0.00832 ± 0.000470035 (W 0.000421628) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00894 ± 0.000206568 (W 0.000228353) | 0.01962 ± 0.000228386 (W 0.000392012) | 0.018279 ± 0.000345881 (W 0.00134245) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017229 ± 0.000307761 (W 0.000231349) | 0.391578 ± 0.00140022 (W 0.00736156) | 0.02637 ± 0.000234429 (W 0.000471826) | 🔵 colmat 22.73× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045328 ± 0.000436979 (W 0.000352684) | 0.64526 ± 0.00213253 (W 0.0105735) | 0.062828 ± 6.80686e-05 (W 0.000619661) | 🔵 colmat 14.24× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.105076 ± 0.000259731 (W 0.000166022) | 0.764676 ± 0.0274601 (W 0.106552) | 0.135156 ± 0.00121022 (W 0.00160047) | 🔵 colmat 7.28× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.677138 ± 0.00249998 (W 0.00740031) | 1.15659 ± 0.00607565 (W 0.00718781) | 0.373538 ± 0.000191398 (W 0.0019168) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.81× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02718 ± 0.000176315 (W 0.00024225) | 0.483825 ± 0.0243523 (W 0.0371212) | 0.030689 ± 0.000927308 (W 0.000853268) | 🔵 colmat 17.80× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.057738 ± 0.0032851 (W 0.000530688) | 0.070648 ± 0.00163087 (W 0.00513108) | 0.115196 ± 0.0100449 (W 0.00968096) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.023249 ± 0.00119218 (W 0.000428563) | 0.02587 ± 0.00213074 (W 0.00120778) | 0.051648 ± 0.00217455 (W 0.00138745) | · | 🔵 colmat 2.22× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.019739 ± 0.000136137 (W 0.000367603) | 0.082197 ± 0.00174952 (W 0.00193578) | 0.030669 ± 0.000313741 (W 0.00039323) | 🔵 colmat 4.16× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00203 ± 3.78594e-05 (W 5.07937e-05) | 0.00551 ± 0.000219393 (W 0.000599935) | 0.00225 ± 4.04145e-05 (W 1.94936e-05) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004859 ± 2.51661e-05 (W 7.09803e-05) | 0.0095 ± 0.000480312 (W 0.000656772) | 0.0053 ± 0.00020664 (W 0.000171704) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` (marginal: spread 0.91 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00975 ± 0.000221518 (W 0.00023699) | 0.01676 ± 0.000262444 (W 0.000637156) | 0.011 ± 6.1101e-05 (W 9.38845e-05) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01064 ± 0.000126295 (W 0.000280755) | 0.021659 ± 0.000183222 (W 0.0005976) | 0.017969 ± 0.000155725 (W 0.000297643) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024459 ± 5.1316e-05 (W 0.000244113) | 0.031049 ± 0.000185086 (W 0.00055908) | 0.036509 ± 0.000177371 (W 0.000340367) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052298 ± 0.000202978 (W 0.000338537) | 0.352609 ± 0.00172314 (W 0.00580765) | 0.067978 ± 0.000362951 (W 0.000442943) | 🔵 colmat 6.74× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.161575 ± 0.00020232 (W 0.00046984) | 0.549042 ± 0.00128517 (W 0.00446446) | 0.196083 ± 0.000537863 (W 0.00133165) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.668139 ± 0.0003995 (W 0.00473823) | 0.965559 ± 0.00594124 (W 0.043558) | 0.515124 ± 0.00298803 (W 0.00192562) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.94458 ± 0.0200719 (W 0.0296761) | 2.5113 ± 0.00700251 (W 0.0400427) | 1.37508 ± 0.00701307 (W 0.00432855) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063958 ± 0.000259294 (W 0.00026224) | 0.306011 ± 0.00300856 (W 0.00543699) | 0.158405 ± 0.000409512 (W 0.00101928) | 🔵 colmat 4.78× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.072048 ± 0.000166794 (W 0.000881402) | 0.155715 ± 0.0868554 (W 0.00856083) | 0.132665 ± 0.00684886 (W 0.00126496) | · | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.053978 ± 0.0520014 (W 0.000248196) | 0.178315 ± 0.00124349 (W 0.0128084) | 0.084268 ± 0.000223786 (W 0.000920565) | 🔵 colmat 3.30× faster than `faer` (marginal: spread 0.73 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052848 ± 0.000331713 (W 0.000312236) | 0.062968 ± 0.0017906 (W 0.000706173) | 0.100137 ± 0.00348218 (W 0.00114876) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00174 ± 2e-05 (W 4.20714e-05) | 0.005069 ± 0.000164885 (W 0.000460565) | 0.00227 ± 2.51661e-05 (W 2.16795e-05) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00369 ± 4e-05 (W 1.14018e-05) | 0.009739 ± 0.000304894 (W 0.000457214) | 0.00527 ± 0.000177371 (W 0.000133304) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00693 ± 2.58908e-05 (W 0.00012112) | 0.01723 ± 0.000126083 (W 0.000763625) | 0.01088 ± 8.02081e-05 (W 0.000159982) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00999 ± 0.000507116 (W 0.000253459) | 0.021569 ± 0.0731925 (W 0.00047818) | 0.017609 ± 3.17857e-05 (W 0.000165476) | · | 🔵 colmat 1.76× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023849 ± 0.000291433 (W 0.00023586) | 0.030539 ± 0.00042595 (W 0.000346944) | 0.036198 ± 0.000109911 (W 0.00154801) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051889 ± 0.000487316 (W 0.000179238) | 0.352739 ± 0.00406125 (W 0.00902002) | 0.065928 ± 0.000173877 (W 0.000414391) | 🔵 colmat 6.80× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.158625 ± 0.000307896 (W 0.000239165) | 0.550952 ± 0.000457111 (W 0.00338051) | 0.193664 ± 0.000311929 (W 0.00166432) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.670249 ± 0.00157281 (W 0.00392818) | 0.968739 ± 0.00713744 (W 0.0350098) | 0.494965 ± 0.0522945 (W 0.0022569) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.94524 ± 0.0065092 (W 0.00736941) | 2.50509 ± 0.0326032 (W 0.0955483) | 1.35707 ± 0.00603338 (W 0.00204642) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.060399 ± 0.000176693 (W 0.00065963) | 0.982619 ± 0.0257726 (W 0.0843549) | 0.088667 ± 0.000259828 (W 0.00129702) | 🔵 colmat 16.27× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.075138 ± 9.25041e-05 (W 0.00108874) | 0.195863 ± 0.0817735 (W 0.0213789) | 0.193634 ± 0.00546153 (W 0.00545364) | · | 🔵 colmat 2.58× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.053658 ± 0.000433167 (W 0.000385179) | 0.062158 ± 0.000958245 (W 0.0205787) | 0.101937 ± 0.000881769 (W 0.00228626) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.90× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053218 ± 0.000242693 (W 0.000184272) | 0.177925 ± 0.00236607 (W 0.0176254) | 0.084867 ± 0.000625705 (W 0.000220749) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00455 ± 1.58219e-05 (W 3.77121e-05) | 0.00522 ± 6.08276e-05 (W 3.49027e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00576 ± 0.000121533 (W 6.69328e-05) | 0.00495 ± 5.56776e-05 (W 0.000156109) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01784 ± 0.000119709 (W 0.000281326) | 0.02655 ± 0.0017376 (W 0.00195067) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020119 ± 0.00011682 (W 0.000141786) | 0.022759 ± 0.00382435 (W 0.00308421) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.042928 ± 0.000677569 (W 0.000886537) | 0.073318 ± 0.00397657 (W 0.0072677) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.046918 ± 4.51331e-05 (W 0.00126212) | 0.060308 ± 0.00317788 (W 0.00786851) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077497 ± 0.000580431 (W 0.00156706) | 0.193774 ± 0.00856317 (W 0.0061665) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.070407 ± 0.00148697 (W 0.000265049) | 0.124006 ± 0.00654806 (W 0.0113606) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.261292 ± 0.00403503 (W 0.00296937) | 1.54318 ± 0.0119494 (W 0.024453) | - | 🔵 colmat 5.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.479724 ± 0.00522788 (W 0.00342301) | 0.665099 ± 0.0245489 (W 0.0155325) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.97748 ± 0.00497089 (W 0.00511744) | 9.17075 ± 0.224847 (W 0.58225) | - | 🔵 colmat 9.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.03795 ± 0.00337012 (W 0.00692012) | 4.81069 ± 0.0182827 (W 0.0571047) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.220213 ± 0.000761599 (W 0.00235499) | 0.724037 ± 0.00391906 (W 0.0113519) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.201804 ± 0.00389766 (W 0.00204667) | 0.351719 ± 0.0036874 (W 0.00761409) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.48757 ± 0.122187 (W 0.0264614) | 22.7648 ± 0.0994611 (W 0.265921) | - | 🔵 colmat 9.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 3.33914 ± 0.0490713 (W 0.0551589) | 8.73217 ± 0.0764875 (W 0.121416) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.05421 ± 0.019785 (W 0.0109004) | 12.7065 ± 0.592458 (W 1.73589) | - | 🔵 colmat 12.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.01855 ± 4.18374 (W 0.568498) | 8.24339 ± 0.510728 (W 0.213249) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.098317 ± 0.000999016 (W 0.00179899) | 0.440336 ± 0.00797911 (W 0.0504605) | - | 🔵 colmat 4.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.127346 ± 0.00544168 (W 0.000654072) | 0.263161 ± 0.0100983 (W 0.00586545) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00258 ± 0.000124231 (W 1.22474e-05) | 0.00273 ± 6.08276e-05 (W 1.747e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0022 ± 1.73205e-05 (W 0.00014943) | 0.002319 ± 2.51064e-05 (W 2.4499e-05) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00858 ± 8.52467e-05 (W 3.68551e-05) | 0.019459 ± 7.81025e-05 (W 1.85822e-05) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00756 ± 3.4641e-05 (W 6.30175e-05) | 0.01133 ± 3.51188e-05 (W 5.43535e-05) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.019189 ± 0.000171144 (W 7.21686e-05) | 0.040469 ± 0.000364797 (W 0.00286965) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01826 ± 0.000104245 (W 7.99018e-05) | 0.034739 ± 0.00177348 (W 0.00203778) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029179 ± 2.08167e-05 (W 6.53452e-05) | 0.074318 ± 0.00124224 (W 0.0287113) | - | 🔵 colmat 2.55× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.035108 ± 0.000287293 (W 0.000217973) | 0.055248 ± 0.00223001 (W 0.0049893) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.100326 ± 0.000911707 (W 0.000479073) | 0.412557 ± 0.00683582 (W 0.0259002) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.135236 ± 0.000589966 (W 0.00105598) | 0.280191 ± 0.0127103 (W 0.0131239) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.362609 ± 0.00191607 (W 0.00303317) | 1.571 ± 0.0233185 (W 0.0404919) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.539763 ± 0.0199011 (W 0.00210754) | 1.81834 ± 0.0221484 (W 0.0204762) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004759 ± 2.51064e-05 (W 3.50457e-05) | 0.005649 ± 2.66521e-05 (W 4.65747e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006609 ± 1.51767e-05 (W 3.90154e-05) | 0.005729 ± 5.45619e-05 (W 7.49747e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01658 ± 3.10966e-05 (W 0.000287387) | 0.027599 ± 0.00230353 (W 0.00210654) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02148 ± 7.47685e-05 (W 9.88701e-05) | 0.023409 ± 0.00141001 (W 0.00371733) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.034509 ± 0.000236073 (W 0.000462536) | 0.068608 ± 0.00531434 (W 0.00655387) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.041798 ± 0.000130424 (W 0.000196836) | 0.059938 ± 0.00781918 (W 0.00394641) | - | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.060958 ± 0.00023516 (W 0.000408681) | 0.159945 ± 0.00328699 (W 0.0114029) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071298 ± 0.000269945 (W 0.000331186) | 0.112036 ± 0.0110703 (W 0.0117422) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.254842 ± 0.00247397 (W 0.00142666) | 1.10772 ± 0.0106129 (W 0.0116263) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30299 ± 0.00506995 (W 0.00212692) | 0.564492 ± 0.0215923 (W 0.0340558) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.914611 ± 0.00524472 (W 0.00619434) | 6.9716 ± 0.280195 (W 0.047331) | - | 🔵 colmat 7.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.2375 ± 0.0160326 (W 0.00290277) | 4.49 ± 0.0303901 (W 0.124584) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00367 ± 1.00167e-05 (W 5.45637e-05) | 0.00398 ± 3e-05 (W 4.74363e-05) | 0.00482 ± 9.53939e-05 (W 7.65193e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00462 ± 3.72872e-05 (W 9.82344e-05) | 0.00485 ± 5.7735e-05 (W 2.91548e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01434 ± 8.5049e-05 (W 9.94651e-05) | 0.018679 ± 0.000347175 (W 0.00224026) | 0.018609 ± 0.000220303 (W 7.83409e-05) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01661 ± 3.04467e-05 (W 0.00015857) | 0.028619 ± 0.00388541 (W 0.00357784) | - | 🔵 colmat 1.72× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027329 ± 0.000181475 (W 0.000148486) | 0.050758 ± 0.00487457 (W 0.00547024) | 0.040809 ± 0.0002007 (W 0.000111858) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.038789 ± 0.000255278 (W 0.00158172) | 0.053878 ± 0.00490359 (W 0.00595149) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050419 ± 0.000267644 (W 0.0002245) | 0.093907 ± 0.00881058 (W 0.0133352) | 0.078588 ± 0.000129152 (W 0.000864586) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.057318 ± 0.000130128 (W 0.000655269) | 0.105357 ± 0.00689479 (W 0.0140128) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.203083 ± 0.000623515 (W 0.00121141) | 0.539553 ± 0.0361182 (W 0.0284757) | 0.215233 ± 0.000785005 (W 0.0011361) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.432806 ± 0.00147707 (W 0.00263029) | 0.589791 ± 0.0103216 (W 0.0235108) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.835024 ± 0.00461545 (W 0.00413572) | 2.66009 ± 0.0304701 (W 0.0464514) | 1.90147 ± 0.00598494 (W 0.0107929) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.82105 ± 0.00488253 (W 0.00712686) | 2.86751 ± 0.243186 (W 0.104354) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.124626 ± 0.00100585 (W 0.00113708) | 0.276372 ± 0.000495076 (W 0.0049781) | 0.105697 ± 0.000298714 (W 0.000822221) | 🔵 colmat 2.22× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.149976 ± 0.00106607 (W 0.00161748) | 0.333639 ± 0.00510425 (W 0.00535756) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.90939 ± 0.0487612 (W 0.00695668) | 4.41696 ± 0.302589 (W 0.0629381) | 2.30661 ± 0.0330061 (W 0.011718) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.80624 ± 0.0223858 (W 0.0242138) | 5.0834 ± 0.0200499 (W 0.112244) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.62278 ± 0.107564 (W 0.00141687) | 1.71708 ± 0.0694391 (W 0.12782) | 5.23197 ± 0.125682 (W 0.271994) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 8.40× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.07026 ± 0.0131332 (W 0.00752331) | 2.6608 ± 0.0434829 (W 0.0657378) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.045598 ± 0.000737103 (W 0.00127951) | 0.096487 ± 0.0073279 (W 0.00678783) | 0.258762 ± 0.0026583 (W 0.00154452) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 5.67× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.073648 ± 0.00034644 (W 0.00160925) | 0.140516 ± 0.00720811 (W 0.00857749) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00171 ± 0.00013 (W 1.67332e-05) | 0.00193 ± 1.52753e-05 (W 3.25146e-05) | 0.00191 ± 2.64575e-05 (W 2.19089e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00215 ± 1.52753e-05 (W 4.12311e-05) | 0.00231 ± 1.67432e-05 (W 4.42854e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00622 ± 7.81025e-05 (W 3.22986e-05) | 0.01026 ± 0.000115902 (W 4.25241e-05) | 0.007839 ± 1.0504e-05 (W 7.57318e-05) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00752 ± 4.2194e-05 (W 6.12389e-05) | 0.01138 ± 3.00056e-05 (W 4.71731e-05) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.014849 ± 0.000377002 (W 0.000140625) | 0.028089 ± 0.0016398 (W 0.00234179) | 0.017729 ± 5.05008e-05 (W 0.000117223) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01786 ± 0.000456794 (W 0.00017806) | 0.034569 ± 0.00143546 (W 0.00195717) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.024749 ± 0.000703911 (W 0.000138889) | 0.040169 ± 0.00614083 (W 0.00484248) | 0.038508 ± 0.00040928 (W 0.00061702) | 🔵 colmat 1.62× faster than `faer` (marginal: spread 0.70 of the difference) | 🔵 colmat 1.56× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.030619 ± 9.45163e-05 (W 0.000165922) | 0.052058 ± 0.00113143 (W 0.00738229) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.078947 ± 0.00048325 (W 0.000253776) | 0.194944 ± 0.0126668 (W 0.0155721) | 0.128496 ± 0.00130215 (W 0.00238313) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.111226 ± 0.00181268 (W 0.000965448) | 0.237263 ± 0.00419598 (W 0.0107842) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.283941 ± 0.000439811 (W 0.0015768) | 0.902481 ± 0.0731076 (W 0.0111786) | 0.582391 ± 0.00308487 (W 0.00298358) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.452975 ± 0.00292324 (W 0.00352186) | 1.09732 ± 0.0224269 (W 0.0256842) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00426 ± 2.51661e-05 (W 4.73202e-05) | 0.00431 ± 5.7735e-07 (W 2.42322e-05) | 0.00488 ± 4.50925e-05 (W 5.67027e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005369 ± 6.16468e-05 (W 4.32574e-05) | 0.00539 ± 6e-05 (W 7.1737e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01502 ± 6.45781e-05 (W 6.41116e-05) | 0.018969 ± 0.000465206 (W 0.00231978) | 0.01786 ± 0.000278173 (W 6.11498e-05) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017359 ± 7.80833e-05 (W 7.16052e-05) | 0.022299 ± 0.000805047 (W 0.00335909) | - | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029969 ± 0.000370045 (W 0.000188733) | 0.040519 ± 0.000387986 (W 0.00475841) | 0.040939 ± 0.000196291 (W 6.91108e-05) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033359 ± 0.000166533 (W 0.000114586) | 0.053478 ± 0.00258109 (W 0.00447632) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051569 ± 0.000389123 (W 0.000343016) | 0.087787 ± 0.00488126 (W 0.00759514) | 0.362599 ± 0.00174176 (W 0.00482442) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 7.03× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.057098 ± 0.000205183 (W 0.000249382) | 0.100107 ± 0.00606126 (W 0.0122462) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.186075 ± 0.00226357 (W 0.00116133) | 0.422597 ± 0.00972734 (W 0.0110433) | 0.823074 ± 0.00713122 (W 0.00978326) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 4.42× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.441726 ± 0.00186176 (W 0.00196666) | 0.498474 ± 0.0384883 (W 0.0226354) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.683568 ± 0.00101203 (W 0.00376963) | 2.13209 ± 0.0683189 (W 0.0433568) | 1.85251 ± 0.00660323 (W 0.00858679) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.7572 ± 0.00585513 (W 0.00904659) | 2.56574 ± 0.0143413 (W 0.110381) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00942 ± 5.50757e-05 (W 0.000100316) | 0.00735 ± 1.09697e-05 (W 4.85819e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01104 ± 5.9808e-05 (W 9.29156e-05) | 0.00792 ± 6.84617e-05 (W 6.8719e-05) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.037849 ± 0.000317648 (W 0.000255247) | 0.033109 ± 0.000268514 (W 0.000157099) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039349 ± 8.62168e-05 (W 0.000106851) | 0.031999 ± 0.000131721 (W 0.000151427) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.081097 ± 0.00104415 (W 0.000456598) | 0.084878 ± 0.000541394 (W 0.00914263) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.121016 ± 0.000452106 (W 0.000954343) | 0.084247 ± 0.0157154 (W 0.015458) | - | 🔴 colmat 1.44× slower than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.164255 ± 0.00223869 (W 0.00435073) | 0.373268 ± 0.0136718 (W 0.0104062) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.239043 ± 0.000713328 (W 0.00221623) | 0.235412 ± 0.00148113 (W 0.0272011) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.575522 ± 0.0187907 (W 0.00257328) | 2.7739 ± 0.0311436 (W 0.0274238) | - | 🔵 colmat 4.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 1.04439 ± 0.00537231 (W 0.0984578) | 1.30571 ± 0.0103952 (W 0.0520349) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.10911 ± 0.00311925 (W 0.00749029) | 9.51837 ± 0.155112 (W 0.468551) | - | 🔵 colmat 4.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.99416 ± 0.0396299 (W 0.0128309) | 5.82021 ± 0.0241214 (W 0.0483983) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.475185 ± 0.000702875 (W 0.00282474) | 0.974539 ± 0.0430381 (W 0.0182892) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.447796 ± 0.000181751 (W 0.0026787) | 0.568252 ± 0.00142791 (W 0.00583263) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.47609 ± 0.0352505 (W 0.0142704) | 41.321 ± 0.0983435 (W 0.568229) | - | 🔵 colmat 6.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.49985 ± 0.164927 (W 0.045926) | 17.838 ± 0.35457 (W 0.170069) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.02865 ± 0.0667938 (W 0.00621196) | 13.9756 ± 1.17119 (W 0.287012) | - | 🔵 colmat 6.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.76918 ± 0.0730527 (W 0.0217541) | 12.3013 ± 4.10823 (W 0.200475) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.132096 ± 0.00256975 (W 0.00185383) | 0.476394 ± 0.0126651 (W 0.00656272) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.204883 ± 0.00114349 (W 0.00248154) | 0.281932 ± 0.00409617 (W 0.00606049) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00396 ± 4.45758e-05 (W 2.70777e-05) | 0.00689 ± 2.09841e-05 (W 2.62336e-05) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00342 ± 1.73205e-05 (W 0.000136529) | 0.0035 ± 4.16333e-05 (W 3.71484e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01866 ± 0.00011415 (W 8.26819e-05) | 0.050109 ± 0.000321155 (W 0.000711474) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01821 ± 4.89932e-05 (W 0.000125221) | 0.020429 ± 4.38216e-05 (W 6.51176e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.045289 ± 0.00028746 (W 0.00017739) | 0.087207 ± 0.00150003 (W 0.00209182) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.045909 ± 0.00031716 (W 0.000215941) | 0.061978 ± 0.00256165 (W 0.00394755) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077898 ± 0.000139965 (W 0.000282013) | 0.178065 ± 0.00316135 (W 0.00518262) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.086697 ± 0.00014 (W 0.000234735) | 0.114067 ± 0.0107229 (W 0.00631165) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.262101 ± 0.000215019 (W 0.00128054) | 0.850813 ± 0.0780653 (W 0.126107) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.32867 ± 0.00155776 (W 0.00242286) | 0.563192 ± 0.0410518 (W 0.0127727) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.792735 ± 0.00681076 (W 0.00365567) | 2.45731 ± 0.106093 (W 0.135446) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.3338 ± 0.00652446 (W 0.0322669) | 2.42378 ± 0.39981 (W 0.0479809) | - | 🔵 colmat 1.82× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00954 ± 3.21455e-05 (W 2.24767e-05) | 0.00798 ± 4.58258e-05 (W 4.61649e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0124 ± 0.000150334 (W 0.000234146) | 0.008689 ± 3.04467e-05 (W 6.13775e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033459 ± 0.000152306 (W 0.000290861) | 0.034299 ± 0.000286497 (W 7.76531e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040829 ± 0.000296615 (W 9.25213e-05) | 0.033559 ± 0.000140475 (W 6.35547e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.064888 ± 8e-05 (W 0.000507671) | 0.086337 ± 0.00124829 (W 0.00817572) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080268 ± 0.000367392 (W 0.000284134) | 0.111717 ± 0.0145652 (W 0.0147024) | - | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.122976 ± 0.0011397 (W 0.00114478) | 0.268412 ± 0.0124108 (W 0.0213419) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.155865 ± 0.000380044 (W 0.000380881) | 0.182505 ± 0.0195135 (W 0.0138905) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.552922 ± 0.00244771 (W 0.00377797) | 2.0637 ± 0.0278267 (W 0.0305534) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.648719 ± 0.00150874 (W 0.00318572) | 1.12549 ± 0.0405991 (W 0.0271969) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.89912 ± 0.040769 (W 0.0144681) | 7.86192 ± 0.0930152 (W 0.122925) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.62177 ± 0.0223866 (W 0.0172619) | 5.4993 ± 0.468691 (W 0.10839) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00844 ± 1.09697e-05 (W 5.24805e-05) | 0.00683 ± 3.82143e-05 (W 4.15716e-05) | 0.006899 ± 6.71342e-05 (W 7.65585e-05) | 🔴 colmat 1.24× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00994 ± 0.00016563 (W 0.000122034) | 0.008 ± 0.000116762 (W 0.000119181) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.031089 ± 4.6188e-05 (W 0.00028775) | 0.027869 ± 5.82266e-05 (W 8.46593e-05) | 0.030159 ± 0.000157162 (W 8.67179e-05) | 🔴 colmat 1.12× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034939 ± 0.000173877 (W 0.000229826) | 0.030759 ± 8.7178e-05 (W 6.33972e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061098 ± 0.000241199 (W 0.000345543) | 0.074368 ± 0.00010065 (W 0.00987226) | 0.077527 ± 0.000125301 (W 0.000986039) | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.74 of the difference) | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108947 ± 0.00156032 (W 0.000981587) | 0.108997 ± 0.0164223 (W 0.0159168) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.122996 ± 0.000473533 (W 0.00116859) | 0.181905 ± 0.0229793 (W 0.0218407) | 0.364288 ± 0.0013943 (W 0.00563931) | 🔵 colmat 1.48× faster than `faer` (marginal: spread 0.76 of the difference) | 🔵 colmat 2.96× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.227662 ± 0.000874986 (W 0.00197792) | 0.187014 ± 0.00771779 (W 0.0214226) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.469305 ± 0.00344002 (W 0.00275717) | 0.997909 ± 0.0291667 (W 0.0353848) | 0.990059 ± 0.00283319 (W 0.00732701) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.978489 ± 0.00726648 (W 0.00437427) | 1.08377 ± 0.0192157 (W 0.0301417) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.78994 ± 0.00828076 (W 0.00488631) | 3.81807 ± 0.0820124 (W 0.105374) | 2.27172 ± 0.00688042 (W 0.0231018) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.61596 ± 0.0465331 (W 0.00770207) | 4.31517 ± 0.0122239 (W 0.0893655) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.332709 ± 0.000669821 (W 0.00214704) | 0.453366 ± 0.265018 (W 0.00749924) | 0.382158 ± 0.00144128 (W 0.00697412) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.406577 ± 0.0010123 (W 0.00120558) | 0.540413 ± 0.00483965 (W 0.00550105) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.61391 ± 0.212015 (W 0.0222653) | 7.97078 ± 0.254537 (W 0.0401902) | 6.31661 ± 0.579518 (W 0.150859) | 🔵 colmat 1.42× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 7.16894 ± 0.0816601 (W 0.0122608) | 9.59122 ± 0.579039 (W 0.0730476) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.66486 ± 0.104821 (W 0.093239) | 3.46379 ± 0.0368378 (W 0.160217) | 10.99 ± 0.117317 (W 0.12397) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 6.60× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.04916 ± 0.00698572 (W 0.00864766) | 5.27727 ± 0.0844516 (W 0.133535) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.092077 ± 0.000727942 (W 0.00060597) | 0.139076 ± 0.00554745 (W 0.00653046) | 0.453135 ± 0.00334734 (W 0.00418819) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 4.92× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.167645 ± 0.000676558 (W 0.00103339) | 0.239282 ± 0.010554 (W 0.0131282) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00283 ± 3.05505e-05 (W 2.83584e-05) | 0.00302 ± 1.1547e-05 (W 2.24767e-05) | 0.00323 ± 1.78979e-05 (W 4.75836e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00341 ± 3.05505e-05 (W 4.53343e-05) | 0.00348 ± 2.88675e-05 (W 3.70135e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015959 ± 0.000112398 (W 0.000107239) | 0.018709 ± 4.56107e-05 (W 4.63929e-05) | 0.030929 ± 0.000880587 (W 0.00169504) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018049 ± 0.000141774 (W 0.000133395) | 0.02022 ± 6.12127e-05 (W 7.41701e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039249 ± 4.3589e-05 (W 0.000134812) | 0.047478 ± 0.00182226 (W 0.00190751) | 0.062278 ± 0.000587736 (W 0.00195406) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.045609 ± 0.000194672 (W 0.000120906) | 0.055978 ± 0.000482473 (W 0.00370494) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.066208 ± 0.000368963 (W 0.000180831) | 0.094177 ± 0.00436739 (W 0.00555331) | 0.104027 ± 0.0015393 (W 0.00140975) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.078427 ± 0.000172917 (W 0.000146046) | 0.093737 ± 0.000586507 (W 0.00326458) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.226463 ± 0.00129395 (W 0.00139265) | 0.398767 ± 0.00844924 (W 0.0128577) | 0.475065 ± 0.00182938 (W 0.00253388) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.299691 ± 0.00298618 (W 0.00161511) | 0.479045 ± 0.0132804 (W 0.0152099) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.714468 ± 0.00176439 (W 0.00309908) | 1.46587 ± 0.0229645 (W 0.0433441) | 1.16054 ± 0.0125288 (W 0.0049632) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.18321 ± 0.0020721 (W 0.0127466) | 1.7718 ± 0.037798 (W 0.366333) | - | 🔵 colmat 1.50× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009189 ± 9.50438e-06 (W 4.3166e-05) | 0.0074 ± 5.82266e-05 (W 3.93357e-05) | 0.00765 ± 1.52753e-05 (W 3.30333e-05) | 🔴 colmat 1.24× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01065 ± 7.17658e-05 (W 0.000151929) | 0.00867 ± 2e-05 (W 0.000153089) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032319 ± 0.000112694 (W 0.000159901) | 0.029409 ± 0.000145258 (W 5.02991e-05) | 0.032709 ± 0.000185203 (W 0.000132552) | 🔴 colmat 1.10× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035829 ± 0.000174356 (W 0.000236572) | 0.032219 ± 0.000931504 (W 0.000111669) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.059618 ± 0.000391089 (W 0.000216633) | 0.076277 ± 0.0120995 (W 0.0095911) | 0.082578 ± 0.000171144 (W 0.00118968) | · | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.112367 ± 0.00257661 (W 0.00164838) | 0.084378 ± 0.0158545 (W 0.0126261) | - | 🔴 colmat 1.33× slower than `faer` (marginal: spread 0.99 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.114316 ± 0.00103055 (W 0.00105214) | 0.153005 ± 0.00832339 (W 0.0213931) | 0.347719 ± 0.00192729 (W 0.00292058) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 3.04× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.223793 ± 0.000642231 (W 0.00191003) | 0.189144 ± 0.01476 (W 0.18138) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.437816 ± 0.00190647 (W 0.00344191) | 0.757776 ± 0.00367451 (W 0.0213298) | 0.927001 ± 0.00677123 (W 0.00684262) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.95454 ± 0.00242304 (W 0.00354997) | 0.923161 ± 0.0110744 (W 0.0180658) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.4818 ± 0.00914359 (W 0.00605026) | 3.16056 ± 0.0398779 (W 0.0263597) | 2.04139 ± 0.00576326 (W 0.00771503) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.33972 ± 0.0126445 (W 0.365228) | 3.98313 ± 0.124581 (W 0.0607661) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00426 ± 2.64575e-05 (W 3.14038e-05) | 0.00508 ± 1.52753e-05 (W 2.77489e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00558 ± 3e-05 (W 8.6621e-05) | 0.0047 ± 6.4291e-05 (W 9.73139e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013249 ± 0.000127555 (W 2.93649e-05) | 0.027469 ± 0.00888481 (W 0.00133577) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017459 ± 0.000105642 (W 0.00014488) | 0.020129 ± 0.000399863 (W 0.00266836) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 1.00 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.036039 ± 0.00015695 (W 0.000474584) | 0.072378 ± 0.00609238 (W 0.00433422) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.036539 ± 0.000235727 (W 0.00012367) | 0.058098 ± 0.00286552 (W 0.00483518) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.057228 ± 0.00186698 (W 0.00176545) | 0.143175 ± 0.00289268 (W 0.00855683) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.060008 ± 0.000728858 (W 0.00031361) | 0.107457 ± 0.000580543 (W 0.0115761) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.172555 ± 0.000919101 (W 0.00128641) | 1.14047 ± 0.00978451 (W 0.0273683) | - | 🔵 colmat 6.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.30602 ± 0.00188171 (W 0.00171384) | 0.521873 ± 0.00531138 (W 0.0206063) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.671799 ± 0.0278965 (W 0.0042704) | 5.66596 ± 0.0587226 (W 0.0711479) | - | 🔵 colmat 8.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.31642 ± 0.00319149 (W 0.0025291) | 2.87998 ± 0.161569 (W 0.0713605) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.169745 ± 0.000770556 (W 0.000634156) | 0.63744 ± 0.00185429 (W 0.00621589) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160804 ± 0.000807668 (W 0.00101157) | 0.261542 ± 0.00523479 (W 0.00803998) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.96507 ± 0.00709069 (W 0.0127895) | 17.423 ± 0.243106 (W 0.365252) | - | 🔵 colmat 8.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.9085 ± 0.0429869 (W 0.281905) | 5.33558 ± 0.0694587 (W 0.0174244) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.698038 ± 0.00724254 (W 0.00665633) | 8.40974 ± 0.0198756 (W 0.108739) | - | 🔵 colmat 12.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.79648 ± 0.0203933 (W 0.0544393) | 7.23181 ± 2.20979 (W 0.0859623) | - | 🔵 colmat 2.59× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.053438 ± 0.0027908 (W 0.00367175) | 0.444856 ± 0.00880603 (W 0.0609775) | - | 🔵 colmat 8.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.118506 ± 0.00122153 (W 0.000563363) | 0.240902 ± 0.00176066 (W 0.00262047) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00224 ± 0.000160728 (W 2.07364e-05) | 0.00268 ± 4.93288e-05 (W 1.95755e-05) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00181 ± 2.51661e-05 (W 0.000153199) | 0.00171 ± 3.21455e-05 (W 3.33796e-05) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00923 ± 0.000274044 (W 2.85517e-05) | 0.01932 ± 0.000225227 (W 2.30933e-05) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0068 ± 1.48436e-05 (W 0.000141761) | 0.00679 ± 3.27159e-05 (W 3.22831e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01698 ± 2.51661e-05 (W 5.06685e-05) | 0.037729 ± 0.00130539 (W 0.00171787) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01349 ± 2.58908e-05 (W 0.00016576) | 0.024649 ± 0.0010504 (W 0.00213206) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029279 ± 0.00016563 (W 0.000152217) | 0.074528 ± 0.00263448 (W 0.0031733) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024649 ± 6.96443e-05 (W 0.000145953) | 0.046368 ± 0.00375677 (W 0.00331974) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.088077 ± 0.000571761 (W 0.000322935) | 0.30848 ± 0.0260059 (W 0.0331588) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.106717 ± 0.00137046 (W 0.00128062) | 0.249042 ± 0.00674167 (W 0.0121524) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.360739 ± 0.00293045 (W 0.00118879) | 1.34606 ± 0.00244265 (W 0.0380617) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.406708 ± 0.000979378 (W 0.00138473) | 1.29361 ± 0.00748557 (W 0.0724692) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00493 ± 6.4291e-05 (W 3.73925e-05) | 0.00554 ± 2.51661e-05 (W 2.09332e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006609 ± 3.49333e-05 (W 0.000143949) | 0.00546 ± 1.1547e-05 (W 5.09902e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0131 ± 8.27063e-05 (W 5.70465e-05) | 0.027429 ± 0.00098475 (W 0.00132724) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018789 ± 0.000105987 (W 0.000127594) | 0.021309 ± 0.00183939 (W 0.00218924) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029199 ± 0.000322542 (W 0.000548151) | 0.070118 ± 0.00311272 (W 0.00422971) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.038028 ± 9.26661e-05 (W 0.00027228) | 0.057708 ± 0.00147886 (W 0.00419462) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046289 ± 0.000564562 (W 0.000550574) | 0.137056 ± 0.00332022 (W 0.00375005) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.061968 ± 0.000205994 (W 0.00031132) | 0.110036 ± 0.00383957 (W 0.00726533) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.187554 ± 0.00141481 (W 0.00176888) | 0.830184 ± 0.0610867 (W 0.098878) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.227993 ± 0.0007493 (W 0.00158082) | 0.514464 ± 0.0143994 (W 0.0294441) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.63517 ± 0.00122585 (W 0.00306347) | 4.62949 ± 0.121272 (W 0.0282952) | - | 🔵 colmat 7.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.921791 ± 0.00412553 (W 0.00493591) | 3.28862 ± 0.271706 (W 0.43971) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00336 ± 3.60555e-05 (W 2.57721e-05) | 0.00368 ± 1e-05 (W 3.36333e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00426 ± 4.58258e-05 (W 5.4765e-05) | 0.00443 ± 3.45977e-05 (W 6.14003e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011549 ± 3.05014e-05 (W 0.000114967) | 0.017059 ± 0.00149843 (W 0.00121644) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013279 ± 1.18462e-05 (W 0.000117466) | 0.019249 ± 0.00260678 (W 0.00250748) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024059 ± 7.0946e-05 (W 0.000161757) | 0.055098 ± 0.00223974 (W 0.00502303) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.026809 ± 1.52753e-05 (W 0.000235494) | 0.054049 ± 0.00331459 (W 0.00442279) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039538 ± 0.000137588 (W 0.00051351) | 0.098557 ± 0.0186617 (W 0.0923955) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.044028 ± 0.00037027 (W 0.000450918) | 0.108437 ± 0.00378012 (W 0.00939605) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.138846 ± 0.000800021 (W 0.000556831) | 0.445186 ± 0.0226081 (W 0.0249953) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.252382 ± 0.000979439 (W 0.00206732) | 0.501875 ± 0.0178485 (W 0.0141738) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.556572 ± 0.00240233 (W 0.0035397) | 2.10205 ± 0.0273129 (W 0.00978619) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.04087 ± 0.00374407 (W 0.00469416) | 2.24311 ± 0.326358 (W 0.0833397) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086828 ± 0.000566428 (W 0.000570031) | 0.209354 ± 0.0030788 (W 0.00620202) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095117 ± 0.000616144 (W 0.000732803) | 0.231843 ± 0.00691082 (W 0.0044409) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.39698 ± 0.00721004 (W 0.00329966) | 2.99898 ± 0.0282078 (W 0.0172969) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.9272 ± 0.00271157 (W 0.00686592) | 3.52856 ± 0.014121 (W 0.0231488) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.401258 ± 0.00231157 (W 0.00294204) | 1.29568 ± 0.0236608 (W 0.0565491) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.624031 ± 0.00391481 (W 0.00355004) | 1.98092 ± 0.0546489 (W 0.130034) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.042509 ± 0.000432412 (W 0.00100885) | 0.092467 ± 0.000439587 (W 0.006291) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.052988 ± 0.000276243 (W 0.00117088) | 0.112316 ± 0.00378775 (W 0.00684238) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00115 ± 2e-05 (W 1.15412e-05) | 0.0013 ± 5.7735e-06 (W 2.94958e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.001759 ± 0.0001355 (W 0.000119708) | 0.00163 ± 9.50438e-06 (W 3.4641e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00563 ± 0.000469937 (W 2.09093e-05) | 0.00574 ± 6.26126e-05 (W 3.56258e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00672 ± 2.95014e-05 (W 5.12367e-05) | 0.00654 ± 1.52753e-05 (W 4.17516e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01114 ± 2.64575e-05 (W 2.30499e-05) | 0.0227 ± 0.00150143 (W 0.00153532) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01323 ± 2.58908e-05 (W 9.63084e-05) | 0.025089 ± 0.00154767 (W 0.00190929) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.020199 ± 7.14866e-05 (W 8.20689e-05) | 0.041419 ± 0.000511892 (W 0.00342875) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024179 ± 6.02771e-05 (W 0.000158771) | 0.041978 ± 0.00110163 (W 0.00282754) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.062998 ± 0.000301054 (W 0.000437299) | 0.206544 ± 0.00711717 (W 0.0100043) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.081387 ± 6.02246e-05 (W 0.000429769) | 0.230553 ± 0.00525572 (W 0.0101954) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.199523 ± 0.000998439 (W 0.00156278) | 0.911082 ± 0.00450426 (W 0.0347949) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.30563 ± 0.00164804 (W 0.00237442) | 1.03365 ± 0.00688249 (W 0.0149032) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00413 ± 3.21455e-05 (W 3.15785e-05) | 0.00399 ± 1.52753e-05 (W 3.39116e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00527 ± 5e-05 (W 5.38721e-05) | 0.00489 ± 3.05505e-05 (W 2.28035e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01249 ± 8.62168e-05 (W 0.00012982) | 0.017669 ± 0.000200525 (W 0.00114476) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01407 ± 3.55949e-05 (W 0.000109924) | 0.01973 ± 0.00026709 (W 0.00225831) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025249 ± 9.2376e-05 (W 0.000114866) | 0.053189 ± 0.00255451 (W 0.00292843) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.028089 ± 2.64575e-05 (W 0.000271238) | 0.051948 ± 0.00370942 (W 0.00413533) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040469 ± 0.000791979 (W 0.000224259) | 0.095657 ± 0.00189593 (W 0.00603198) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044858 ± 0.000555257 (W 0.000375196) | 0.108647 ± 0.00646109 (W 0.00940494) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.143395 ± 0.000540673 (W 0.000982477) | 0.434396 ± 0.0170519 (W 0.020837) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.254052 ± 0.00194016 (W 0.00207714) | 0.481345 ± 0.0113369 (W 0.0912921) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.485035 ± 0.00073497 (W 0.00321811) | 1.92154 ± 0.229595 (W 0.0989919) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.02095 ± 0.00447453 (W 0.00361659) | 2.18646 ± 0.137604 (W 0.418199) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00691 ± 2.3094e-05 (W 3.11657e-05) | 0.00655 ± 1.47309e-05 (W 2.63666e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00832 ± 2.08167e-05 (W 5.61008e-05) | 0.00627 ± 2.64575e-05 (W 0.000162571) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029239 ± 0.000194706 (W 0.000530349) | 0.031949 ± 0.00256242 (W 0.00148417) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.028829 ± 0.000355293 (W 0.000274024) | 0.035429 ± 0.00440896 (W 0.00433829) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.061158 ± 0.000217332 (W 0.000783888) | 0.086278 ± 0.00829535 (W 0.00765654) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.065208 ± 0.000715146 (W 0.000389012) | 0.067757 ± 0.00997393 (W 0.00926457) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100307 ± 0.00106463 (W 0.000902365) | 0.215124 ± 0.0101479 (W 0.00550844) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.098017 ± 0.000817455 (W 0.00050438) | 0.138476 ± 0.00838556 (W 0.0125827) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.390727 ± 0.00230084 (W 0.00266245) | 1.61436 ± 0.118687 (W 0.3731) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.607701 ± 0.00264321 (W 0.00261134) | 0.708208 ± 0.0185231 (W 0.0355536) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.37167 ± 10.0065 (W 0.00438563) | 8.71875 ± 0.126497 (W 0.152801) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.54009 ± 0.00221546 (W 0.0081242) | 4.81151 ± 0.0360582 (W 0.122146) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.342789 ± 0.0014382 (W 0.00144562) | 0.738287 ± 0.00204443 (W 0.00883866) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.329579 ± 0.000883174 (W 0.00153454) | 0.393658 ± 0.00329897 (W 0.00501236) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.72241 ± 0.00796194 (W 0.00684767) | 22.3778 ± 0.116279 (W 0.130502) | - | 🔵 colmat 4.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.03284 ± 0.0248621 (W 0.0821292) | 9.2293 ± 0.189359 (W 0.106295) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.36386 ± 0.00759172 (W 0.00906633) | 13.4396 ± 2.31469 (W 0.639377) | - | 🔵 colmat 9.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.97617 ± 0.0139408 (W 0.0113625) | 22.576 ± 16.8429 (W 2.12413) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.088518 ± 0.000589526 (W 0.00223703) | 0.476295 ± 0.0119635 (W 0.0091907) | - | 🔵 colmat 5.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.155115 ± 0.000980833 (W 0.000576611) | 0.281431 ± 0.0056046 (W 0.00337283) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00855 ± 2.08167e-05 (W 3.26221e-05) | 0.006 ± 2.0502e-05 (W 2.07894e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00814 ± 3.17857e-05 (W 4.81477e-05) | 0.008029 ± 1.48436e-05 (W 4.48241e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047228 ± 7.97308e-05 (W 0.000111024) | 0.046409 ± 0.000190875 (W 2.33517e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044789 ± 3.4356e-05 (W 0.000211991) | 0.044479 ± 0.000187705 (W 0.000111208) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071418 ± 7.56329e-05 (W 0.000288202) | 0.083197 ± 0.00454855 (W 0.00378268) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.068768 ± 0.000141067 (W 0.000194073) | 0.083738 ± 0.00185304 (W 0.00348189) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122156 ± 0.000206083 (W 0.000188361) | 0.140046 ± 0.00226396 (W 0.00473932) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.122257 ± 0.00027214 (W 0.000854067) | 0.136016 ± 0.00392824 (W 0.00742067) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.391907 ± 0.00466277 (W 0.00283963) | 0.523613 ± 0.0336698 (W 0.0761159) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.372298 ± 0.000373229 (W 0.00196197) | 0.487405 ± 0.0201788 (W 0.0116413) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.0195 ± 0.00162189 (W 0.0020586) | 2.14711 ± 0.111785 (W 0.152294) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.08818 ± 0.00246941 (W 0.00284141) | 2.22104 ± 0.0353014 (W 0.0184329) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00767 ± 4.53909e-05 (W 4.27808e-05) | 0.00738 ± 0.000118154 (W 4.41611e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009489 ± 8.41249e-05 (W 0.000129562) | 0.00715 ± 4e-05 (W 9.46747e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026989 ± 0.000245832 (W 0.000494944) | 0.033778 ± 0.00265149 (W 0.00288897) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.030169 ± 0.0001823 (W 9.67988e-05) | 0.029469 ± 0.00365844 (W 0.00397982) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.054069 ± 0.000305396 (W 0.000431143) | 0.087907 ± 0.00115593 (W 0.00868202) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067038 ± 0.00018 (W 0.000423226) | 0.083407 ± 0.00231589 (W 0.00475985) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.085717 ± 0.000222785 (W 0.00047816) | 0.163775 ± 0.00895792 (W 0.0116333) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.099157 ± 0.000383141 (W 0.000424635) | 0.134705 ± 0.00753305 (W 0.012497) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.384928 ± 0.00149559 (W 0.00165206) | 1.16745 ± 0.00822224 (W 0.0143519) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.421556 ± 0.00324189 (W 0.00156938) | 0.63468 ± 0.00480884 (W 0.0196221) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.30707 ± 0.00196409 (W 0.00537719) | 6.83583 ± 0.0528617 (W 0.0694718) | - | 🔵 colmat 5.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.62953 ± 0.00340602 (W 0.00892276) | 4.53238 ± 0.102046 (W 0.0656498) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006 ± 3.51188e-05 (W 4.30836e-05) | 0.005299 ± 1.95021e-05 (W 3.67859e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00714 ± 8.11193e-05 (W 0.000162681) | 0.006199 ± 2.85832e-05 (W 6.06647e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021349 ± 0.000195533 (W 0.000180023) | 0.023939 ± 0.00018037 (W 0.0026042) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02396 ± 0.000278891 (W 0.000161159) | 0.027219 ± 0.00505472 (W 0.00449059) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.044109 ± 5.50757e-05 (W 0.000329483) | 0.062978 ± 0.00566263 (W 0.0100594) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.055098 ± 0.000879621 (W 0.00147889) | 0.066148 ± 0.0072674 (W 0.00870277) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073597 ± 0.000478223 (W 0.000374161) | 0.115406 ± 0.00525529 (W 0.0142412) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.081317 ± 0.000810329 (W 0.000305575) | 0.127936 ± 0.0188496 (W 0.0129207) | - | 🔵 colmat 1.57× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.308961 ± 3.17857e-05 (W 0.00178178) | 0.601761 ± 0.0292146 (W 0.0248746) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.545302 ± 0.0074535 (W 0.00277961) | 0.62608 ± 0.0289717 (W 0.0416361) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.22068 ± 0.00465608 (W 0.00477315) | 2.61428 ± 0.0396073 (W 0.0657987) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.24129 ± 0.0131134 (W 0.00856441) | 2.90498 ± 0.160477 (W 0.0744571) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.245932 ± 0.00144618 (W 0.00216334) | 0.31704 ± 0.00496993 (W 0.00412206) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.273621 ± 0.000977088 (W 0.00172212) | 0.365708 ± 0.00129116 (W 0.00540435) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.93072 ± 0.0119284 (W 0.0112275) | 4.80295 ± 0.0776636 (W 0.0542891) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.92606 ± 0.0262458 (W 0.351503) | 5.90809 ± 0.247326 (W 0.105078) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.986919 ± 0.00126787 (W 0.00256416) | 1.96626 ± 0.0751504 (W 0.135505) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.422 ± 0.0528712 (W 0.130123) | 2.9257 ± 0.00465764 (W 0.10164) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.066388 ± 0.000555068 (W 0.000550304) | 0.117817 ± 0.00174023 (W 0.00618972) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.102867 ± 0.00196197 (W 0.00145392) | 0.157725 ± 0.00528504 (W 0.00929322) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.007709 ± 2.00083e-05 (W 3.88368e-05) | 0.00769 ± 3.21455e-05 (W 4.3108e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008119 ± 1.51767e-05 (W 6.03092e-05) | 0.008 ± 5.7735e-06 (W 4.90133e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043649 ± 0.000252389 (W 9.8419e-05) | 0.043518 ± 0.000207823 (W 0.000109477) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044528 ± 0.0001345 (W 0.000254394) | 0.044339 ± 7.44782e-05 (W 0.000145644) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.065608 ± 0.000187705 (W 0.000197661) | 0.073168 ± 0.00101268 (W 0.00269955) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068338 ± 4.72582e-05 (W 0.000116744) | 0.078238 ± 0.00192927 (W 0.00294036) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111867 ± 0.000113006 (W 0.00017115) | 0.126616 ± 0.00268684 (W 0.00548857) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.118246 ± 0.000407775 (W 0.000206778) | 0.134116 ± 0.00239646 (W 0.00573948) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.30942 ± 0.00211169 (W 0.001465) | 0.401348 ± 0.00504328 (W 0.01673) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.343319 ± 0.000713185 (W 0.00153242) | 0.447356 ± 0.0432551 (W 0.0225995) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.780235 ± 0.00078143 (W 0.00187869) | 1.30877 ± 0.00550594 (W 0.0134992) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.96325 ± 0.00504794 (W 0.00166591) | 1.52034 ± 0.0181703 (W 0.00988565) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00681 ± 2.51661e-05 (W 2.71514e-05) | 0.0059 ± 3.60555e-05 (W 3.44267e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00803 ± 3.51188e-05 (W 0.000125276) | 0.00695 ± 9.50438e-06 (W 0.000105244) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022949 ± 0.000319531 (W 0.000187217) | 0.025309 ± 0.00183567 (W 0.00236665) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.025149 ± 9.29157e-05 (W 0.000117014) | 0.027729 ± 0.00039145 (W 0.000460467) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045569 ± 0.000447828 (W 0.000267973) | 0.061358 ± 0.00403035 (W 0.00531943) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.057028 ± 0.00110851 (W 0.00175642) | 0.074818 ± 0.00447613 (W 0.00771719) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.075358 ± 0.000586788 (W 0.00041347) | 0.120386 ± 0.0108355 (W 0.0103171) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.082127 ± 0.000422532 (W 0.000333875) | 0.126736 ± 0.0133284 (W 0.0103923) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.287691 ± 0.000598047 (W 0.00159657) | 0.491284 ± 0.00522097 (W 0.0122736) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.538013 ± 0.00271949 (W 0.00326421) | 0.550392 ± 0.0237252 (W 0.0152578) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.04282 ± 0.00300294 (W 0.00553389) | 2.19055 ± 0.0363589 (W 0.0532914) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.10192 ± 0.0134691 (W 0.00832759) | 2.80699 ± 0.0606162 (W 0.537147) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `solve/1024x64`, `solve/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `solve/256x4096`, `solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `eab1664171b787e4d261ab3f5bdc619951092dfdd58c785f96aea2e60a0465d5`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/extern/upstream-faer --label evo2-small-openblas-j8582 --reps 5 --aa 3 --prime-ms 250 --threads 16 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T090205Z-evo2-small-openblas-j8582/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`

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
  - 16T: min 2000000 kHz, mean 2937580.538 kHz, median 2970959.0 kHz; max 55.5 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (24 cell(s), 4195 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (337 sample(s) across 22 cell(s); recorded; run kept).**
</details>

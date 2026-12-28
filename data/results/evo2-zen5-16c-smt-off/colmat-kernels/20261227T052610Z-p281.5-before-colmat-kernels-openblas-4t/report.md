# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T05:32:33.777928Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.95%, worst 61.46% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 41 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00093 ± 4.04145e-05 (W 4.27785e-05) | 0.002139 ± 0.000111447 (W 0.000113412) | 0.00078 ± 0 (W 2.86356e-05) | 🔵 colmat 2.30× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002449 ± 4.52806e-05 (W 8.38761e-05) | 0.010849 ± 8.34286e-05 (W 0.00115313) | 0.00576 ± 1.21244e-05 (W 2.04744e-05) | 🔵 colmat 4.43× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006009 ± 0.000126532 (W 9.54317e-05) | 0.038039 ± 0.000433221 (W 0.00845709) | 0.019599 ± 0.000100583 (W 5.5779e-05) | 🔵 colmat 6.33× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013729 ± 2.60832e-05 (W 9.17404e-05) | 0.047058 ± 0.00656647 (W 0.00942804) | 0.02091 ± 6.76782e-05 (W 0.000590024) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041619 ± 0.0001249 (W 0.000108744) | 0.077298 ± 0.00172634 (W 0.00391248) | 0.057768 ± 0.00045975 (W 0.00125103) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.097017 ± 0.000324191 (W 0.000205256) | 0.112896 ± 0.0142967 (W 0.0147802) | 0.132726 ± 0.00051449 (W 0.0013507) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.31973 ± 0.00194042 (W 0.00125601) | 0.331249 ± 0.00198351 (W 0.00284952) | 0.406418 ± 0.00184015 (W 0.00305795) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.783775 ± 0.00125123 (W 0.00196937) | 0.785086 ± 0.00292631 (W 0.0035248) | 0.93802 ± 0.00239471 (W 0.00369676) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.60628 ± 0.00238089 (W 0.00560758) | 2.59478 ± 0.0078313 (W 0.00672797) | 3.0505 ± 0.00788088 (W 0.0072853) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133535 ± 0.00063859 (W 0.000348167) | 0.186174 ± 0.000329697 (W 0.000468583) | 0.205484 ± 0.000354918 (W 0.00110227) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.148446 ± 0.00900168 (W 0.00217074) | 0.209214 ± 0.000631374 (W 0.0142985) | 0.208444 ± 0.000785462 (W 0.00790644) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097967 ± 0.00127673 (W 0.000379842) | 0.121676 ± 0.00204363 (W 0.000958629) | 0.139076 ± 0.000244848 (W 0.000778974) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106757 ± 0.000973704 (W 0.000197535) | 0.119206 ± 0.000371896 (W 0.000838612) | 0.145085 ± 0.000266333 (W 0.000942415) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00089 ± 3.55012e-05 (W 4.9952e-05) | 0.00204 ± 3.751e-05 (W 6.54767e-05) | 0.00077 ± 1.47309e-05 (W 3.04959e-05) | 🔵 colmat 2.29× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00236 ± 1.18462e-05 (W 4.751e-05) | 0.011049 ± 0.000569816 (W 0.00115061) | 0.00575 ± 1e-05 (W 2.58109e-05) | 🔵 colmat 4.68× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00588 ± 3.00056e-05 (W 5.71769e-05) | 0.037289 ± 0.00112077 (W 0.00892122) | 0.019539 ± 8.88819e-05 (W 4.78362e-05) | 🔵 colmat 6.34× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0137 ± 7.02377e-05 (W 9.48641e-05) | 0.037398 ± 0.00813187 (W 0.0111819) | 0.020939 ± 0.000243222 (W 0.000502294) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041718 ± 0.000276491 (W 0.000108279) | 0.078028 ± 0.000386954 (W 0.00282346) | 0.058748 ± 0.000519856 (W 0.00055038) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.097247 ± 0.000415492 (W 0.000326527) | 0.133276 ± 0.0124953 (W 0.0134329) | 0.133255 ± 8.50314e-05 (W 0.0016299) | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32212 ± 0.00761295 (W 0.00125783) | 0.32751 ± 0.000193667 (W 0.00441134) | 0.404517 ± 0.00071905 (W 0.00447695) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.784675 ± 0.00126729 (W 0.00185926) | 0.784005 ± 0.000786193 (W 0.00259643) | 0.938411 ± 0.00296348 (W 0.00164572) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.60506 ± 0.00940722 (W 0.00450267) | 2.59927 ± 0.00609505 (W 0.00542865) | 3.05928 ± 0.0215772 (W 0.0168844) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095567 ± 0.000338674 (W 0.000241516) | 0.404597 ± 0.00223625 (W 0.00676606) | 0.171145 ± 0.000391485 (W 0.00104167) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.163195 ± 0.0100929 (W 0.0111086) | 0.183824 ± 0.000656531 (W 0.000956037) | 0.271182 ± 8.71799e-05 (W 0.0263081) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 1.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.109277 ± 0.00172222 (W 0.000278527) | 0.118656 ± 0.000651639 (W 0.000284393) | 0.146766 ± 0.000603849 (W 0.00124376) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097527 ± 0.00115724 (W 0.0002955) | 0.120936 ± 0.00147944 (W 0.000848585) | 0.139285 ± 0.000715206 (W 0.000911279) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00151 ± 5.1316e-05 (W 2.50998e-05) | 0.00329 ± 4.16333e-05 (W 3.63208e-05) | 0.00449 ± 0 (W 2.1822e-05) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00697 ± 5.1316e-05 (W 5.52105e-05) | 0.019059 ± 0.00209546 (W 0.00151059) | 0.01094 ± 4.3589e-05 (W 0.000270404) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020509 ± 2.51661e-05 (W 4.88191e-05) | 0.041098 ± 0.000489446 (W 0.00256793) | 0.031139 ± 0.000138924 (W 0.00037027) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046828 ± 5.57704e-05 (W 0.000100186) | 0.061488 ± 0.00290338 (W 0.00231493) | 0.068768 ± 0.000597188 (W 0.000305483) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.155335 ± 0.000273381 (W 0.000322444) | 0.159695 ± 0.000374477 (W 0.000707298) | 0.208513 ± 0.00129621 (W 0.000980505) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.370848 ± 0.000878711 (W 0.00109472) | 0.382038 ± 0.00081265 (W 0.00144215) | 0.495715 ± 0.00120449 (W 0.00130769) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23491 ± 0.00138867 (W 0.00269284) | 1.23471 ± 0.00353213 (W 0.00363131) | 1.60059 ± 0.00181511 (W 0.00384428) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.92938 ± 0.00797551 (W 0.0059405) | 2.92302 ± 0.0108174 (W 0.00492876) | 3.76116 ± 0.0275332 (W 0.00795995) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.96519 ± 0.116908 (W 0.0148494) | 9.98908 ± 0.00621618 (W 0.0105801) | 12.6268 ± 0.0406685 (W 0.0201797) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.395957 ± 0.00499023 (W 0.00172455) | 0.557472 ± 0.0027722 (W 0.00147813) | 0.657449 ± 0.0016142 (W 0.00260547) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.409068 ± 0.0018995 (W 0.00294708) | 0.490635 ± 0.00303274 (W 0.00442416) | 0.714348 ± 0.0403216 (W 0.00150609) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.376009 ± 0.00184705 (W 0.00157193) | 0.410107 ± 0.00445433 (W 0.00454252) | 0.500095 ± 0.000513787 (W 0.00118824) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385348 ± 0.00162463 (W 0.00183494) | 0.396927 ± 0.00194701 (W 0.00135477) | 0.554173 ± 0.00217693 (W 0.002612) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00155 ± 2.51661e-05 (W 3.56371e-05) | 0.00329 ± 4.3589e-05 (W 0.000770792) | 0.00453 ± 2e-05 (W 1.51658e-05) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00683 ± 4.93288e-05 (W 3.59054e-05) | 0.02003 ± 0.000205695 (W 0.00129132) | 0.010859 ± 6.86319e-05 (W 0.000225675) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020499 ± 2.08167e-05 (W 3.14038e-05) | 0.041469 ± 0.00117738 (W 0.00256014) | 0.031459 ± 6.80686e-05 (W 0.000510911) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046768 ± 0.00017493 (W 9.37779e-05) | 0.063458 ± 0.00192282 (W 0.00221471) | 0.068727 ± 0.000165016 (W 0.000340632) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.155935 ± 0.000320208 (W 0.00033447) | 0.159575 ± 0.00101 (W 0.000886793) | 0.208103 ± 0.000991161 (W 0.000834632) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.370078 ± 0.00134267 (W 0.00173492) | 0.383268 ± 0.00146923 (W 0.00146282) | 0.494264 ± 0.00123617 (W 0.00190397) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23374 ± 0.00180001 (W 0.00345104) | 1.23342 ± 0.00188563 (W 0.00210715) | 1.61111 ± 0.00790607 (W 0.0040005) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.91935 ± 0.00298007 (W 0.00635268) | 2.91754 ± 0.00156724 (W 0.00515585) | 3.78684 ± 0.0317248 (W 0.00628466) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.98354 ± 0.0317058 (W 0.00868879) | 9.93104 ± 0.0373133 (W 0.00663819) | 12.6411 ± 0.0185325 (W 0.00930142) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.34425 ± 0.00145935 (W 0.00156665) | 0.989449 ± 0.00180223 (W 0.00546729) | 0.546952 ± 0.00298129 (W 0.00242157) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.408257 ± 0.00160635 (W 0.00296123) | 0.467656 ± 0.000779404 (W 0.00384086) | 0.823754 ± 0.000335609 (W 0.00334225) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.384588 ± 0.00239689 (W 0.00118263) | 0.400158 ± 0.00174102 (W 0.00134033) | 0.552353 ± 0.000923042 (W 0.00173575) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.373898 ± 0.00291974 (W 0.00156768) | 0.410038 ± 0.00250588 (W 0.00458155) | 0.499285 ± 0.00152721 (W 0.00168248) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 2.96648e-05) | 0.00181 ± 1.18462e-05 (W 0.000158752) | 0.00044 ± 2.08167e-05 (W 2.07364e-05) | 🔵 colmat 2.92× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00182 ± 6.02771e-05 (W 6.46529e-05) | 0.005589 ± 0.000366866 (W 0.00172283) | 0.00287 ± 1e-05 (W 2.62145e-05) | 🔵 colmat 3.07× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00369 ± 0.000342667 (W 0.000177427) | 0.019589 ± 0.000205013 (W 0.000566266) | 0.0096 ± 5.7735e-07 (W 2.14079e-05) | 🔵 colmat 5.31× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0066 ± 4.04145e-05 (W 6.64169e-05) | 0.044448 ± 0.00440151 (W 0.00444396) | 0.01099 ± 0.000323471 (W 0.000325901) | 🔵 colmat 6.73× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020849 ± 4.2194e-05 (W 3.27292e-05) | 0.072778 ± 0.025375 (W 0.0243855) | 0.028979 ± 0.00016563 (W 0.000274918) | 🔵 colmat 3.49× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050898 ± 0.000129642 (W 0.000185761) | 0.119726 ± 0.00445237 (W 0.0121468) | 0.062228 ± 0.000650333 (W 0.000682774) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158055 ± 0.00312865 (W 0.000398662) | 0.229852 ± 0.00283114 (W 0.00334871) | 0.186075 ± 0.00113175 (W 0.00112364) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.372128 ± 0.0150392 (W 0.00164682) | 0.446476 ± 0.0247844 (W 0.0177092) | 0.421377 ± 0.00418464 (W 0.00423204) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.13× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.29111 ± 0.00463937 (W 0.00512205) | 1.29634 ± 0.0066775 (W 0.00767064) | 1.315 ± 0.00848705 (W 0.00638875) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063908 ± 0.000831625 (W 0.000343482) | 0.178014 ± 0.000761665 (W 0.000440316) | 0.106977 ± 0.000828336 (W 0.000640383) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.049619 ± 0.000555908 (W 9.45161e-05) | 0.085797 ± 0.00239669 (W 0.00088021) | 0.074568 ± 0.000386954 (W 0.00113586) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.046768 ± 0.00104476 (W 0.000179489) | 0.061068 ± 0.000958454 (W 0.000697986) | 0.062038 ± 0.000226495 (W 0.000228517) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051818 ± 0.000203814 (W 0.000185284) | 0.065428 ± 0.000672632 (W 0.00162381) | 0.082058 ± 0.000979311 (W 0.00118809) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.52753e-05 (W 2.80036e-05) | 0.00161 ± 0.000126623 (W 0.000408693) | 0.00044 ± 1e-05 (W 2.38747e-05) | 🔵 colmat 2.64× faster than `faer` | 🔴 colmat 1.39× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00187 ± 6.08276e-05 (W 0.000401207) | 0.00578 ± 0.000420817 (W 0.000610475) | 0.00287 ± 1e-05 (W 2.91548e-05) | 🔵 colmat 3.09× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00371 ± 0.000130512 (W 0.00017726) | 0.019629 ± 3.98372e-05 (W 0.000758208) | 0.00965 ± 2.3094e-05 (W 2.58128e-05) | 🔵 colmat 5.29× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0066 ± 4.72582e-05 (W 8.76482e-05) | 0.045208 ± 0.0015323 (W 0.00399408) | 0.01087 ± 0.000548847 (W 0.000612384) | 🔵 colmat 6.85× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020889 ± 5.80259e-05 (W 6.14028e-05) | 0.114867 ± 0.000241737 (W 0.0196712) | 0.028609 ± 0.000262298 (W 0.000575604) | 🔵 colmat 5.50× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.050688 ± 6.94286e-05 (W 0.000109486) | 0.121096 ± 0.00312342 (W 0.0067573) | 0.062808 ± 0.000459239 (W 0.00100086) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.157925 ± 0.000126242 (W 0.000313146) | 0.226483 ± 0.00289876 (W 0.00431635) | 0.186234 ± 0.00197794 (W 0.00306265) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.379039 ± 0.00906986 (W 0.00190291) | 0.440186 ± 0.00401343 (W 0.014565) | 0.424037 ± 0.00507697 (W 0.00673478) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.28934 ± 0.00276147 (W 0.00553661) | 1.28803 ± 0.0071045 (W 0.00294323) | 1.31789 ± 0.00330529 (W 0.00951086) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084678 ± 0.000523132 (W 0.000125085) | 0.240703 ± 0.00152489 (W 0.00366107) | 0.086707 ± 8.96289e-05 (W 0.000236711) | 🔵 colmat 2.84× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.056398 ± 0.000715472 (W 0.00012836) | 0.067108 ± 0.000404599 (W 0.000742694) | 0.088608 ± 0.00509344 (W 0.00218071) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.051858 ± 0.000425465 (W 0.000148994) | 0.066318 ± 0.00122146 (W 0.0006502) | 0.082008 ± 0.000696211 (W 0.000995586) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046849 ± 0.000100664 (W 0.000112966) | 0.061169 ± 0.000913532 (W 0.000524376) | 0.061898 ± 9.60902e-05 (W 0.000158405) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 5.7735e-06 (W 4.71169e-05) | 0.002749 ± 1.47309e-05 (W 9.81336e-05) | 0.00227 ± 5.7735e-06 (W 2.96513e-05) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00394 ± 0.000141905 (W 0.000674926) | 0.013139 ± 0.000625788 (W 0.0007466) | 0.00493 ± 5.7735e-05 (W 8.01511e-05) | 🔵 colmat 3.33× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` (marginal: spread 0.68 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010579 ± 5.08626e-05 (W 8.42811e-05) | 0.044128 ± 0.000702937 (W 0.000863123) | 0.014829 ± 7.80833e-05 (W 0.000199796) | 🔵 colmat 4.17× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024629 ± 3.56417e-05 (W 8.26819e-05) | 0.045318 ± 0.00410012 (W 0.0072946) | 0.031429 ± 0.000257358 (W 0.000459402) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077617 ± 6.08276e-05 (W 7.04152e-05) | 0.110246 ± 0.0012278 (W 0.00169718) | 0.089047 ± 0.000443772 (W 0.00116125) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.182665 ± 0.000634182 (W 0.000718309) | 0.213133 ± 0.000572393 (W 0.00198303) | 0.209304 ± 0.00168184 (W 0.000954718) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.615921 ± 0.000662294 (W 0.00143857) | 0.617241 ± 0.00204852 (W 0.00206245) | 0.661619 ± 0.00138487 (W 0.00126158) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47915 ± 0.00455557 (W 0.00258847) | 1.47557 ± 0.00468489 (W 0.00384925) | 1.68874 ± 0.0145715 (W 0.0052429) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.96275 ± 0.00491681 (W 0.00707661) | 4.95274 ± 0.00917978 (W 0.00508418) | 5.19459 ± 0.0186211 (W 0.00706557) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.208863 ± 0.000761512 (W 0.00128669) | 0.280882 ± 0.000471721 (W 0.00107764) | 0.270531 ± 0.00409956 (W 0.00175889) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.205624 ± 0.000973299 (W 0.00148164) | 0.263882 ± 0.00117772 (W 0.0107329) | 0.347359 ± 0.0072932 (W 0.00874993) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.194694 ± 0.00144938 (W 0.00100016) | 0.216093 ± 0.000837377 (W 0.00187306) | 0.224723 ± 0.000255343 (W 0.00120128) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193904 ± 0.0013402 (W 0.0012012) | 0.204324 ± 0.000457384 (W 0.000966168) | 0.242783 ± 0.00103104 (W 0.00153073) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00117 ± 4.93288e-05 (W 5.94138e-05) | 0.00269 ± 3.51188e-05 (W 0.000165167) | 0.00227 ± 1e-05 (W 3.29272e-05) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00394 ± 9.2376e-05 (W 0.000196392) | 0.013529 ± 0.000202007 (W 0.000911248) | 0.005 ± 7.50555e-05 (W 6.40312e-05) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010599 ± 6.09945e-05 (W 6.91252e-05) | 0.043009 ± 0.000477528 (W 0.00109045) | 0.01473 ± 0.000145041 (W 0.000171949) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024679 ± 6.02771e-05 (W 6.30079e-05) | 0.048279 ± 0.00747573 (W 0.00838098) | 0.030929 ± 0.000251661 (W 0.000572687) | 🔵 colmat 1.96× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.25× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077717 ± 0.000121903 (W 9.81035e-05) | 0.108677 ± 0.00107353 (W 0.00178484) | 0.088948 ± 0.000537299 (W 0.000574003) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.181784 ± 0.000751732 (W 0.00107045) | 0.211183 ± 0.00553761 (W 0.00663829) | 0.207873 ± 0.000884828 (W 0.00115232) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.616291 ± 0.000969347 (W 0.00127815) | 0.617621 ± 0.000516759 (W 0.00333148) | 0.657529 ± 0.00324834 (W 0.00193897) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.48062 ± 0.00369606 (W 0.00424946) | 1.47844 ± 0.00126977 (W 0.00471444) | 1.61557 ± 0.00351925 (W 0.00417521) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.9554 ± 0.00693521 (W 0.00541327) | 4.95176 ± 0.0133696 (W 0.00856995) | 5.17856 ± 0.0193882 (W 0.0125627) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202434 ± 0.000150965 (W 0.00135834) | 0.513354 ± 0.00151753 (W 0.0032845) | 0.245232 ± 0.00065493 (W 0.00139114) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.204933 ± 0.00120551 (W 0.000977997) | 0.233693 ± 0.000947722 (W 0.00300813) | 0.387748 ± 0.0284059 (W 0.0193302) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.193364 ± 0.00142117 (W 0.00114805) | 0.204424 ± 0.000660387 (W 0.000757223) | 0.240873 ± 0.00092364 (W 0.00153411) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193364 ± 0.00050659 (W 0.0010128) | 0.215024 ± 0.00177871 (W 0.00132012) | 0.225223 ± 0.000359073 (W 0.00128966) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `8237bb8201f196ad799a0f0598a8930057ef8da7`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `a228dd5bb8ec91317f3c91378d5011ab0b6e31904dc83b62b1d55088597e152b`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-openblas-4t --job-id 4617 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T052610Z-p281.5-before-colmat-kernels-openblas-4t/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2940461.009 kHz, median 2968130.5 kHz; max 40.375 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1213 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (52 sample(s) across 6 cell(s); recorded; run kept).**
</details>

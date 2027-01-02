# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T03:45:41.144711Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.61%, worst 18.37% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 3 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.27%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 1.1547e-05 (W 2.12132e-05) | 0.00094 ± 5.7735e-06 (W 2.44786e-05) | 0.00086 ± 5.7735e-06 (W 3.56371e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00622 ± 2.08167e-05 (W 3.74326e-05) | 0.00626 ± 1.21244e-05 (W 4.51575e-05) | 0.00578 ± 2.08167e-05 (W 3.52023e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01984 ± 3.751e-05 (W 3.03842e-05) | 0.01993 ± 0.000277039 (W 3.03364e-05) | 0.019249 ± 7.08543e-05 (W 6.41038e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047928 ± 0.000121985 (W 0.000424736) | 0.047908 ± 0.000262127 (W 0.000796844) | 0.048999 ± 0.000106444 (W 0.000103616) | · | · |  |
| `gemm/192x192x192/b1` | 0.159685 ± 7.57188e-05 (W 0.000873363) | 0.159165 ± 0.0006354 (W 0.000968313) | 0.167235 ± 0.00125857 (W 0.000916496) | · | · |  |
| `gemm/256x256x256/b1` | 0.377698 ± 0.000366924 (W 0.00141159) | 0.376518 ± 0.00342667 (W 0.001221) | 0.402717 ± 0.00284004 (W 0.00124669) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.25309 ± 0.00336595 (W 0.00113613) | 1.24625 ± 0.00705907 (W 0.000979904) | 1.53153 ± 0.00700526 (W 0.00468836) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.94216 ± 0.00223107 (W 0.00521263) | 2.93827 ± 0.00123935 (W 0.00141596) | 6.01317 ± 0.0138341 (W 0.00642396) | · | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0795 ± 0.0510784 (W 0.00594238) | 10.0517 ± 0.0166936 (W 0.00302198) | 11.5741 ± 1.06399 (W 0.012801) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.534773 ± 0.001485 (W 0.00181532) | 0.533593 ± 0.00387129 (W 0.00189702) | 0.359918 ± 0.000149701 (W 0.00195554) | · | 🔴 colmat 1.49× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.495664 ± 0.00291558 (W 0.0034601) | 0.499554 ± 0.00139861 (W 0.00195758) | 0.600971 ± 0.0118173 (W 0.0151953) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.384408 ± 0.000655769 (W 0.00174006) | 0.383388 ± 0.000477061 (W 0.00130984) | 0.389708 ± 0.00118728 (W 0.0016564) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.414807 ± 0.000702922 (W 0.00171015) | 0.411917 ± 0.00144504 (W 0.00168185) | 0.580431 ± 0.00364784 (W 0.00278561) | · | 🔵 colmat 1.40× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 5.7735e-06 (W 1.92354e-05) | 0.00096 ± 1.52753e-05 (W 2.88097e-05) | 0.00086 ± 1.1547e-05 (W 3.28634e-05) | · | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00623 ± 1.1547e-05 (W 3.41789e-05) | 0.00621 ± 5.7735e-06 (W 4.16437e-05) | 0.00577 ± 1.1547e-05 (W 4.11971e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01982 ± 9.20887e-05 (W 3.40632e-05) | 0.019779 ± 3e-05 (W 5.56354e-05) | 0.019069 ± 9.03715e-05 (W 4.40375e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047948 ± 0.000188247 (W 8.32364e-05) | 0.047958 ± 0.000336765 (W 0.000169214) | 0.045279 ± 6.46555e-05 (W 0.000762) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.160115 ± 0.000652396 (W 0.00133971) | 0.159795 ± 0.000423596 (W 0.000226504) | 0.151116 ± 0.000210761 (W 0.000843786) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.377898 ± 0.00019 (W 0.00130475) | 0.378968 ± 0.00228264 (W 0.00111021) | 0.362018 ± 0.00144795 (W 0.00123847) | · | · |  |
| `gemm/384x384x384/b1` | 1.24869 ± 0.0036319 (W 0.00168726) | 1.2493 ± 0.00150611 (W 0.00148489) | 1.35618 ± 0.0143876 (W 0.00295195) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.94956 ± 0.0163537 (W 0.00282676) | 2.94185 ± 0.0114781 (W 0.00461647) | 5.33677 ± 0.124031 (W 0.0214578) | · | 🔵 colmat 1.81× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0787 ± 0.0165197 (W 0.00485825) | 10.0842 ± 0.0258972 (W 0.00341) | 10.3186 ± 0.541868 (W 0.00664987) | · | · | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.347329 ± 0.000691689 (W 0.00148512) | 0.356089 ± 0.00416536 (W 0.00196203) | 0.365348 ± 0.000930892 (W 0.00155331) | · | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.505674 ± 0.000529748 (W 0.00354166) | 0.521444 ± 0.00676989 (W 0.0105182) | 0.541113 ± 0.00633315 (W 0.0287234) | · | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.81 of the difference) |  |
| `gemm/4096x64x64/b1` | 0.413477 ± 0.00567284 (W 0.00126223) | 0.414077 ± 0.000224982 (W 0.00135827) | 0.503564 ± 0.00105235 (W 0.00381636) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.383648 ± 0.006171 (W 0.00152004) | 0.383088 ± 0.000382466 (W 0.00181783) | 0.386508 ± 0.00103264 (W 0.00132587) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00329 ± 5.7735e-06 (W 2.07364e-05) | 0.00325 ± 1.1547e-05 (W 2.9278e-05) | 0.00299 ± 1.52753e-05 (W 2.44949e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0235 ± 7.42765e-05 (W 3.13241e-05) | 0.023379 ± 5.05008e-05 (W 3.99412e-05) | 0.02383 ± 0.000138553 (W 5.62868e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077537 ± 4.72582e-05 (W 0.000120176) | 0.077438 ± 4.00042e-05 (W 7.91473e-05) | 0.076428 ± 0.000568583 (W 0.000507951) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185774 ± 0.000568888 (W 0.000686491) | 0.185594 ± 0.00101239 (W 0.001031) | 0.181224 ± 0.000323161 (W 0.00158061) | · | · |  |
| `gemm/192x192x192/b1` | 0.61776 ± 0.00363189 (W 0.00133245) | 0.61639 ± 0.00212806 (W 0.000909451) | 0.61028 ± 0.00173276 (W 0.00145511) | · | · |  |
| `gemm/256x256x256/b1` | 1.46527 ± 0.00144108 (W 0.00140079) | 1.4661 ± 0.00978092 (W 0.00152526) | 1.96803 ± 0.00859547 (W 0.00176356) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.85835 ± 0.00213137 (W 0.00195277) | 4.86497 ± 0.0137491 (W 0.00179485) | 5.42249 ± 0.0265671 (W 0.00227828) | · | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5142 ± 0.0167052 (W 0.00455716) | 11.5295 ± 0.00468647 (W 0.0222571) | 15.5032 ± 0.0398075 (W 0.0279473) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.6845 ± 0.0087526 (W 0.0381587) | 39.645 ± 0.0499055 (W 0.0239166) | 51.8549 ± 0.124265 (W 0.0289346) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.50862 ± 0.013208 (W 0.00191794) | 1.49479 ± 0.0111849 (W 0.0027183) | 1.44306 ± 0.00604604 (W 0.00238014) | · | · |  |
| `gemm/4096x16x240/b1` | 1.63124 ± 0.0219791 (W 0.00372947) | 1.5998 ± 0.00230895 (W 0.00590208) | 1.44978 ± 0.00437532 (W 0.00359607) | · | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.48548 ± 0.00130257 (W 0.00126714) | 1.49441 ± 0.00997289 (W 0.00117698) | 1.57716 ± 0.00726383 (W 0.0340151) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51463 ± 0.0015012 (W 0.00193561) | 1.52839 ± 0.0112434 (W 0.00119747) | 1.86599 ± 0.00939012 (W 0.00304479) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.003279 ± 1.0504e-05 (W 2.95669e-05) | 0.00327 ± 1.48436e-05 (W 3.22056e-05) | 0.00298 ± 5.7735e-06 (W 2.94958e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023389 ± 5.64535e-05 (W 3.0971e-05) | 0.02341 ± 6.78994e-05 (W 4.205e-05) | 0.022899 ± 7.05006e-05 (W 3.68266e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077438 ± 0.000100167 (W 8.72084e-05) | 0.077437 ± 0.00017091 (W 6.68229e-05) | 0.075298 ± 1.1547e-05 (W 6.39789e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186164 ± 0.000935211 (W 0.000847567) | 0.185284 ± 0.00061922 (W 0.000802963) | 0.178004 ± 0.000334515 (W 0.00073449) | · | · |  |
| `gemm/192x192x192/b1` | 0.61659 ± 0.00408052 (W 0.00192151) | 0.613491 ± 0.0038388 (W 0.00136477) | 0.603021 ± 0.00272298 (W 0.00170494) | · | · |  |
| `gemm/256x256x256/b1` | 1.47178 ± 0.00526711 (W 0.00151256) | 1.46637 ± 0.00190049 (W 0.00141915) | 1.74707 ± 0.00635329 (W 0.00245777) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.85131 ± 0.00943811 (W 0.00160672) | 4.8525 ± 0.0170653 (W 0.00274364) | 5.15415 ± 0.0183855 (W 0.00408518) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.516 ± 0.0116143 (W 0.0156679) | 11.5232 ± 0.0124129 (W 0.00355163) | 13.9143 ± 0.0225951 (W 0.00818377) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.7144 ± 0.0488812 (W 0.0345266) | 39.7125 ± 0.0371982 (W 0.0266358) | 51.7594 ± 0.0880688 (W 0.0318753) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35165 ± 0.00072762 (W 0.00098504) | 1.35204 ± 0.000654319 (W 0.00149029) | 1.49283 ± 0.00923333 (W 0.00254256) | · | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.6108 ± 0.0143233 (W 0.00204766) | 1.59903 ± 0.00226902 (W 0.00375314) | 1.50423 ± 0.00350409 (W 0.00235863) | · | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.51049 ± 0.00560814 (W 0.00182546) | 1.52645 ± 0.0116838 (W 0.00260282) | 1.64374 ± 0.00781236 (W 0.0112796) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48483 ± 0.0047927 (W 0.00181971) | 1.49811 ± 0.011762 (W 0.00351156) | 1.49294 ± 0.00179207 (W 0.00132242) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 1e-05 (W 2.50998e-05) | 0.00053 ± 1.1547e-05 (W 2.77489e-05) | 0.00132 ± 1.1547e-05 (W 5.07937e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.92 of the difference) | 🔵 colmat 2.36× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 1.21244e-05 (W 2.05961e-05) | 0.00304 ± 1.52753e-05 (W 2.60768e-05) | 0.003789 ± 5.50757e-06 (W 3.22211e-05) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00986 ± 6.37207e-05 (W 3.4135e-05) | 0.009819 ± 3e-05 (W 3.2912e-05) | 0.01048 ± 1.73205e-05 (W 4.76477e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0245 ± 7.71168e-05 (W 0.000132522) | 0.024629 ± 0.000128415 (W 7.82835e-05) | 0.02485 ± 4.67654e-05 (W 7.05847e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077577 ± 0.000125819 (W 5.76654e-05) | 0.077587 ± 0.000182812 (W 5.58865e-05) | 0.078088 ± 0.000106927 (W 0.000359367) | · | · |  |
| `gemm/256x256x256/b1` | 0.186354 ± 0.000115326 (W 0.000832568) | 0.185764 ± 6.50641e-05 (W 0.000997838) | 0.187624 ± 0.000359073 (W 0.000857572) | · | · |  |
| `gemm/384x384x384/b1` | 0.62043 ± 0.0024891 (W 0.00128897) | 0.61842 ± 0.00250234 (W 0.00163537) | 0.62211 ± 0.00145981 (W 0.00120746) | · | · |  |
| `gemm/512x512x512/b1` | 1.46236 ± 0.00213423 (W 0.00204712) | 1.46214 ± 0.00678519 (W 0.00109908) | 1.45978 ± 0.00113204 (W 0.00132557) | · | · |  |
| `gemm/768x768x768/b1` | 4.97586 ± 0.0611777 (W 0.00911401) | 5.03033 ± 0.0396924 (W 0.007864) | 5.17826 ± 0.0287552 (W 0.00976506) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.232113 ± 0.00494246 (W 0.000995929) | 0.234962 ± 0.00151579 (W 0.0013629) | 0.193584 ± 0.000245832 (W 0.000928768) | · | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.193734 ± 0.00079 (W 0.000888915) | 0.203583 ± 0.00968123 (W 0.00109975) | 0.193304 ± 0.000575007 (W 0.00124618) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.184364 ± 0.00331573 (W 0.0010753) | 0.185924 ± 0.00274037 (W 0.00150268) | 0.184764 ± 0.000743797 (W 0.00122359) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.206714 ± 0.000756618 (W 0.00110608) | 0.206783 ± 0.0024244 (W 0.00124144) | 0.229243 ± 0.000445234 (W 0.00162245) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00054 ± 0 (W 2.16795e-05) | 0.00053 ± 1e-05 (W 3.53553e-05) | 0.00133 ± 5.7735e-06 (W 4.20714e-05) | · | 🔵 colmat 2.46× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00305 ± 1e-05 (W 1.81659e-05) | 0.00307 ± 2.64575e-05 (W 2.35415e-05) | 0.003809 ± 2.28108e-05 (W 3.43511e-05) | · | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00983 ± 2.51661e-05 (W 2.74099e-05) | 0.00984 ± 3e-05 (W 3.999e-05) | 0.010429 ± 1e-05 (W 4.00649e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024349 ± 8.88819e-05 (W 6.25875e-05) | 0.024359 ± 8.96289e-05 (W 0.000213921) | 0.023799 ± 2.5697e-05 (W 0.000665894) | · | · |  |
| `gemm/192x192x192/b1` | 0.077458 ± 0.000162891 (W 0.000181569) | 0.077698 ± 0.000230651 (W 5.79422e-05) | 0.076167 ± 4.16333e-05 (W 0.000674209) | · | · |  |
| `gemm/256x256x256/b1` | 0.185964 ± 0.000826559 (W 0.00103985) | 0.186124 ± 0.000579741 (W 0.000857421) | 0.186314 ± 0.000315013 (W 0.00102349) | · | · |  |
| `gemm/384x384x384/b1` | 0.62124 ± 0.000339956 (W 0.00128091) | 0.622481 ± 0.00239968 (W 0.0013533) | 0.61877 ± 0.00123387 (W 0.00105287) | · | · |  |
| `gemm/512x512x512/b1` | 1.45713 ± 0.00172709 (W 0.00112751) | 1.45519 ± 0.00343084 (W 0.00126017) | 1.45384 ± 0.00145108 (W 0.00169589) | · | · |  |
| `gemm/768x768x768/b1` | 5.01048 ± 0.0205799 (W 0.000912467) | 4.97199 ± 0.0571097 (W 0.00357866) | 5.13922 ± 0.0156391 (W 0.00285182) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.33403 ± 0.000732992 (W 0.0013625) | 0.332769 ± 0.000969381 (W 0.00210294) | 0.244732 ± 0.000389744 (W 0.00100165) | · | 🔴 colmat 1.36× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.218333 ± 0.00100317 (W 0.00147921) | 0.216223 ± 0.000391761 (W 0.00133204) | 0.218083 ± 0.00257314 (W 0.00135798) | · | · |  |
| `gemm/4096x64x64/b1` | 0.207183 ± 0.000768236 (W 0.00137975) | 0.205533 ± 0.00160559 (W 0.0012678) | 0.218883 ± 0.00126891 (W 0.00170387) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184574 ± 0.00080646 (W 0.00102498) | 0.185744 ± 0.00324888 (W 0.00140064) | 0.184114 ± 0.000205508 (W 0.00131431) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00161 ± 1.1547e-05 (W 2.30217e-05) | 0.0016 ± 1.1547e-05 (W 3.20936e-05) | 0.00166 ± 1e-05 (W 3.27109e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012199 ± 0.000111132 (W 2.66139e-05) | 0.01218 ± 3.5171e-05 (W 2.93462e-05) | 0.01136 ± 9.96009e-05 (W 2.78801e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038759 ± 1.58219e-05 (W 4.41271e-05) | 0.038689 ± 3.45977e-05 (W 3.19092e-05) | 0.039079 ± 4.58258e-05 (W 6.3065e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090957 ± 0.000135525 (W 4.83146e-05) | 0.090907 ± 6.4291e-05 (W 7.7397e-05) | 0.093107 ± 0.000306159 (W 0.000219727) | · | · |  |
| `gemm/192x192x192/b1` | 0.30535 ± 0.000416221 (W 0.00114893) | 0.305491 ± 0.000397274 (W 0.00105103) | 0.30418 ± 0.00115051 (W 0.0013446) | · | · |  |
| `gemm/256x256x256/b1` | 0.731267 ± 0.00232235 (W 0.000991546) | 0.731197 ± 0.00207052 (W 0.00112349) | 0.745156 ± 0.0125637 (W 0.00151739) | · | · |  |
| `gemm/384x384x384/b1` | 2.42909 ± 0.000723948 (W 0.00204416) | 2.43452 ± 0.000531131 (W 0.000973979) | 2.42435 ± 0.0156823 (W 0.00289026) | · | · |  |
| `gemm/512x512x512/b1` | 5.73845 ± 0.0056681 (W 0.00506467) | 5.74195 ± 0.0111195 (W 0.0131857) | 14.5437 ± 0.0606625 (W 0.0101384) | · | 🔵 colmat 2.53× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5469 ± 0.0225902 (W 0.0198252) | 19.5906 ± 0.0181436 (W 0.0159303) | 19.7864 ± 0.0258116 (W 0.0183521) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.763995 ± 0.00179751 (W 0.00121591) | 0.763535 ± 0.00120722 (W 0.00250583) | 0.688738 ± 0.00458504 (W 0.00124637) | · | 🔴 colmat 1.11× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.799185 ± 0.000640937 (W 0.00100123) | 0.800085 ± 0.00367334 (W 0.00137092) | 0.751845 ± 0.000809698 (W 0.001197) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.773655 ± 0.00650486 (W 0.00110957) | 0.769765 ± 0.00107949 (W 0.00135318) | 0.747206 ± 0.00761376 (W 0.00123894) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.754316 ± 0.00535359 (W 0.00119997) | 0.771965 ± 0.00597799 (W 0.00127282) | 0.909231 ± 0.000827103 (W 0.00347214) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 5.7735e-06 (W 2.50998e-05) | 0.0016 ± 1.1547e-05 (W 3.20936e-05) | 0.00167 ± 1e-05 (W 2.86356e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012179 ± 5.68624e-05 (W 3.23929e-05) | 0.01216 ± 4.62637e-05 (W 2.98044e-05) | 0.011269 ± 7.83603e-05 (W 3.23156e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038769 ± 0.000148863 (W 2.14079e-05) | 0.038699 ± 3.51188e-05 (W 4.22043e-05) | 0.038969 ± 4.03361e-05 (W 5.1305e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090887 ± 0.000432666 (W 6.36396e-05) | 0.090627 ± 0.00015695 (W 0.000718032) | 0.091747 ± 0.000366924 (W 8.08084e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.30519 ± 0.00101792 (W 0.001331) | 0.30528 ± 0.000150444 (W 0.000928359) | 0.30262 ± 0.000122639 (W 0.00141146) | · | · |  |
| `gemm/256x256x256/b1` | 0.730256 ± 0.00230747 (W 0.0010112) | 0.731267 ± 0.00261023 (W 0.00151032) | 0.721447 ± 0.00139925 (W 0.00110424) | · | · |  |
| `gemm/384x384x384/b1` | 2.43159 ± 0.00732519 (W 0.0016443) | 2.43149 ± 0.00789658 (W 0.00198538) | 2.42203 ± 0.00620662 (W 0.00123421) | · | · |  |
| `gemm/512x512x512/b1` | 5.73147 ± 0.00819421 (W 0.00175939) | 5.73014 ± 0.0057582 (W 0.000880755) | 8.19485 ± 0.194819 (W 0.0232802) | · | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5542 ± 0.00647868 (W 0.0126995) | 19.5873 ± 0.024883 (W 0.0203899) | 19.6289 ± 0.0288444 (W 0.0142192) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.794575 ± 0.00139518 (W 0.0013566) | 0.794684 ± 0.0047711 (W 0.00190465) | 0.687418 ± 0.00351469 (W 0.00341986) | · | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.807794 ± 0.0065028 (W 0.00156409) | 0.800255 ± 0.000555425 (W 0.00430143) | 0.793125 ± 0.00702019 (W 0.00133407) | · | · |  |
| `gemm/4096x64x64/b1` | 0.762026 ± 0.00728367 (W 0.00172362) | 0.769786 ± 0.00764386 (W 0.00156945) | 0.862052 ± 0.0122952 (W 0.00119791) | · | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.769885 ± 0.000878201 (W 0.00148573) | 0.770145 ± 0.00428104 (W 0.00160925) | 0.732367 ± 0.007976 (W 0.00116981) | · | · |  |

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
- measured binary SHA-256: `a657ce4a8327eb01e5cad651a9c2bae4b5ccdb92f566c63f81ee074ffdd1a891`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-aocl-1t --job-id 10954 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T033850Z-p281.6-before-colmat-kernels-aocl-1t/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2958747 kHz, mean 2978081.875 kHz, median 2977501.0 kHz; max 43.5 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1347 sample(s))
</details>

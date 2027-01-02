# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T02:44:49.555301Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.58%, worst 7.68% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 5 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.27%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 5.7735e-06 (W 2.54008e-05) | 0.00096 ± 5.7735e-06 (W 2.77489e-05) | 0.00077 ± 5.7735e-06 (W 2.23607e-05) | · | 🔴 colmat 1.23× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00622 ± 4.3589e-05 (W 3.96257e-05) | 0.0062 ± 5.50757e-05 (W 6.74996e-05) | 0.00578 ± 3.21455e-05 (W 2.59654e-05) | · | 🔴 colmat 1.08× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0198 ± 0.000119081 (W 5.19163e-05) | 0.019979 ± 8.60252e-05 (W 4.32123e-05) | 0.019239 ± 0.000120583 (W 5.04411e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047839 ± 0.000421228 (W 0.000104452) | 0.047848 ± 0.000185518 (W 0.0001885) | 0.059839 ± 6.28517e-05 (W 6.21546e-05) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160425 ± 0.000266646 (W 0.000846209) | 0.159725 ± 0.000270617 (W 0.00118653) | 0.192904 ± 0.00020306 (W 0.00103503) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.378029 ± 0.00028613 (W 0.00127785) | 0.379078 ± 0.00311029 (W 0.00157141) | 0.451586 ± 0.0013147 (W 0.00141716) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25976 ± 0.00459011 (W 0.0017099) | 1.25171 ± 0.00229374 (W 0.0029265) | 1.49025 ± 0.00496599 (W 0.00159408) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.94638 ± 0.0107084 (W 0.00136138) | 2.93699 ± 0.0100472 (W 0.00150064) | 3.4948 ± 0.00256162 (W 0.00191433) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.0795 ± 0.0280502 (W 0.00405386) | 10.1336 ± 0.0317373 (W 0.00677368) | 11.637 ± 0.0699601 (W 0.00898401) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.531813 ± 0.00544384 (W 0.0104589) | 0.536453 ± 0.00603095 (W 0.00178037) | 0.62592 ± 0.00810378 (W 0.00124099) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.500644 ± 0.00247417 (W 0.00566279) | 0.501624 ± 0.000245153 (W 0.00111502) | 0.768956 ± 0.00274531 (W 0.0119818) | · | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.383768 ± 0.00102617 (W 0.00113886) | 0.385728 ± 0.00383218 (W 0.00128525) | 0.508973 ± 0.000502882 (W 0.00128875) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.413716 ± 0.000440931 (W 0.0013771) | 0.415447 ± 0.00288397 (W 0.00134174) | 0.515674 ± 0.00137015 (W 0.00139589) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 0 (W 2.45194e-05) | 0.00093 ± 0 (W 1.94936e-05) | 0.00077 ± 2.3094e-05 (W 2.70185e-05) | · | 🔴 colmat 1.25× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00622 ± 0.000109697 (W 3.01032e-05) | 0.00621 ± 1.51767e-05 (W 4.16197e-05) | 0.00573 ± 2.64575e-05 (W 2.78783e-05) | · | 🔴 colmat 1.09× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019849 ± 9.76746e-05 (W 6.03755e-05) | 0.01993 ± 9.95004e-05 (W 2.56768e-05) | 0.019369 ± 4.2194e-05 (W 4.0141e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047888 ± 0.000259095 (W 6.06078e-05) | 0.047708 ± 4.3589e-05 (W 0.000116307) | 0.059928 ± 9e-05 (W 5.80517e-05) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160725 ± 0.000610928 (W 0.00101643) | 0.160415 ± 0.000874605 (W 0.000939777) | 0.193444 ± 0.000298664 (W 0.000901787) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.379998 ± 0.00162549 (W 0.00140818) | 0.377038 ± 0.000801519 (W 0.00135804) | 0.453626 ± 0.00106192 (W 0.00144718) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25554 ± 0.00464036 (W 0.00117783) | 1.25165 ± 0.0148568 (W 0.001422) | 1.48497 ± 0.00744472 (W 0.001844) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.94067 ± 0.0113195 (W 0.00796878) | 2.93488 ± 0.01439 (W 0.00588715) | 3.49249 ± 0.00486656 (W 0.00280314) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.086 ± 0.0309524 (W 0.0180126) | 10.0971 ± 0.0243698 (W 0.00503848) | 11.6539 ± 0.067754 (W 0.0105837) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.355228 ± 0.00493626 (W 0.00162516) | 0.346849 ± 0.00449453 (W 0.00147392) | 0.63225 ± 0.00139321 (W 0.00117982) | · | 🔵 colmat 1.78× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.503124 ± 0.0013668 (W 0.00355899) | 0.506544 ± 0.00406013 (W 0.00348596) | 0.683869 ± 0.00960567 (W 0.00490767) | · | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.415467 ± 0.000529371 (W 0.00182471) | 0.413587 ± 0.00164427 (W 0.00114284) | 0.513674 ± 0.00113671 (W 0.00157706) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385738 ± 0.00707812 (W 0.00106752) | 0.386458 ± 0.00718282 (W 0.00144763) | 0.508504 ± 0.00214221 (W 0.00143788) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00327 ± 1.73205e-05 (W 2.96513e-05) | 0.00325 ± 2.08167e-05 (W 2.28035e-05) | 0.00448 ± 2.08167e-05 (W 2.78604e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023279 ± 3.05505e-05 (W 4.19547e-05) | 0.023339 ± 6.69104e-05 (W 4.43419e-05) | 0.032189 ± 0.000102632 (W 0.000107842) | · | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077427 ± 0.0001253 (W 7.01591e-05) | 0.077548 ± 0.000149823 (W 0.000648523) | 0.100837 ± 8.96289e-05 (W 0.000667846) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186494 ± 0.00126211 (W 0.000834704) | 0.186044 ± 0.00228172 (W 0.00113383) | 0.241082 ± 0.000673414 (W 0.00196173) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.61603 ± 0.00766976 (W 0.0011669) | 0.614601 ± 0.00288049 (W 0.00115326) | 0.782465 ± 0.000655006 (W 0.00145134) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.47001 ± 0.007836 (W 0.00234852) | 1.47105 ± 0.00400392 (W 0.00153755) | 1.87404 ± 0.00773972 (W 0.00270205) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.88414 ± 0.0200625 (W 0.00827863) | 4.8629 ± 0.00335837 (W 0.00447092) | 6.18034 ± 0.0129375 (W 0.0075623) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.543 ± 0.0134543 (W 0.00440488) | 11.5385 ± 0.0138923 (W 0.00652191) | 14.5912 ± 0.0357699 (W 0.00892434) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.6901 ± 0.0184526 (W 0.0374563) | 39.6313 ± 0.162749 (W 0.03115) | 49.3801 ± 0.0525899 (W 0.0253) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.49231 ± 0.0164633 (W 0.0023017) | 1.49193 ± 0.016859 (W 0.00230449) | 2.56616 ± 0.00883846 (W 0.00648231) | · | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.60418 ± 0.00574641 (W 0.00415387) | 1.5996 ± 0.00241078 (W 0.00297147) | 2.31315 ± 0.00360679 (W 0.00415965) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.48743 ± 0.00297375 (W 0.00109656) | 1.48753 ± 0.00186387 (W 0.00515087) | 1.94281 ± 0.00323797 (W 0.00134047) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51708 ± 0.0032094 (W 0.00175359) | 1.51806 ± 0.00741625 (W 0.00197406) | 2.10936 ± 0.00316112 (W 0.00224392) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00327 ± 5.7735e-06 (W 2.54951e-05) | 0.00324 ± 1.09697e-05 (W 2.97187e-05) | 0.0045 ± 3.00056e-05 (W 2.48998e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.02334 ± 5.50757e-06 (W 4.23946e-05) | 0.023339 ± 2.12211e-05 (W 4.98919e-05) | 0.032379 ± 8.96289e-05 (W 0.000206519) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077558 ± 0.0003154 (W 6.62888e-05) | 0.077548 ± 7.42765e-05 (W 5.4848e-05) | 0.101477 ± 0.000422398 (W 0.000607808) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185065 ± 0.000899506 (W 0.000939145) | 0.186654 ± 0.0014013 (W 0.000906653) | 0.241193 ± 0.000235479 (W 0.0012399) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.61419 ± 0.00124163 (W 0.00107111) | 0.615251 ± 0.00245426 (W 0.00113072) | 0.781966 ± 0.000889455 (W 0.00140807) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.46928 ± 0.00397447 (W 0.0019096) | 1.48761 ± 0.0157482 (W 0.0066718) | 1.87039 ± 0.013735 (W 0.00205038) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.86738 ± 0.0131972 (W 0.00321576) | 4.86033 ± 0.0151365 (W 0.00121414) | 6.19937 ± 0.0181968 (W 0.0082843) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5469 ± 0.0116012 (W 0.0113449) | 11.5227 ± 0.0141349 (W 0.00992113) | 14.6558 ± 0.0492191 (W 0.00499908) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.741 ± 0.0349107 (W 0.0299668) | 39.6513 ± 0.0534149 (W 0.0377826) | 49.4022 ± 0.030374 (W 0.0232136) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35207 ± 0.00126709 (W 0.00771124) | 1.35216 ± 0.00168848 (W 0.00187253) | 2.02292 ± 0.00711757 (W 0.00213035) | · | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.59571 ± 0.00232816 (W 0.00341165) | 1.62709 ± 0.0133614 (W 0.0168169) | 2.32728 ± 0.00191718 (W 0.00868105) | · | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.51847 ± 0.0012559 (W 0.00235085) | 1.51991 ± 0.00995211 (W 0.00236412) | 2.11118 ± 0.00280941 (W 0.00253555) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48481 ± 0.0107767 (W 0.00152169) | 1.49855 ± 0.00871838 (W 0.00168401) | 1.94452 ± 0.00177905 (W 0.000855295) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 3.78594e-05 (W 2.23607e-05) | 0.00054 ± 1.1547e-05 (W 1.87083e-05) | 0.00045 ± 5.7735e-06 (W 1.30384e-05) | · | 🔴 colmat 1.27× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00304 ± 5.7735e-06 (W 2.77489e-05) | 0.00301 ± 2.3388e-05 (W 2.07364e-05) | 0.00288 ± 1e-05 (W 2.35627e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00977 ± 5.50757e-06 (W 2.70777e-05) | 0.00974 ± 9.50438e-06 (W 2.78604e-05) | 0.009539 ± 2.62742e-05 (W 3.50457e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024219 ± 0.000105987 (W 0.000129785) | 0.024399 ± 4.93288e-05 (W 0.000856718) | 0.026819 ± 0.000110151 (W 0.00020511) | · | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077777 ± 0.000287211 (W 0.000642819) | 0.077877 ± 0.000115326 (W 0.000964396) | 0.084108 ± 0.000640898 (W 0.000255175) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.186434 ± 0.000126623 (W 0.00123808) | 0.186654 ± 0.00127884 (W 0.000851528) | 0.196764 ± 0.00048695 (W 0.000996772) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.62053 ± 0.00562339 (W 0.00224734) | 0.627141 ± 0.000629762 (W 0.00175014) | 0.656499 ± 0.00346477 (W 0.00155349) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46355 ± 0.00259278 (W 0.0019278) | 1.46348 ± 0.0022309 (W 0.00135774) | 1.52458 ± 0.00166176 (W 0.00163957) | · | · |  |
| `gemm/768x768x768/b1` | 5.05831 ± 0.0538914 (W 0.00588838) | 5.01343 ± 0.0163522 (W 0.00786377) | 5.04611 ± 0.0140991 (W 0.00140893) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.237382 ± 0.00596681 (W 0.00159355) | 0.233413 ± 0.00470512 (W 0.00210427) | 0.297201 ± 0.000595063 (W 0.00143128) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.199344 ± 0.00776883 (W 0.000783233) | 0.198443 ± 0.00276383 (W 0.00122522) | 0.256932 ± 0.00845922 (W 0.000830825) | · | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.184724 ± 0.00278124 (W 0.00117219) | 0.186364 ± 0.00133551 (W 0.00128144) | 0.222113 ± 0.00489846 (W 0.00180354) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.206354 ± 0.000711323 (W 0.00118155) | 0.206874 ± 0.00146886 (W 0.00155511) | 0.293831 ± 0.00106927 (W 0.00102108) | · | 🔵 colmat 1.42× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 1e-05 (W 1.73205e-05) | 0.00053 ± 1e-05 (W 2.30217e-05) | 0.00044 ± 1e-05 (W 1.78885e-05) | · | 🔴 colmat 1.25× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00303 ± 1e-05 (W 2.1312e-05) | 0.00301 ± 1.12694e-05 (W 2.23652e-05) | 0.00289 ± 0 (W 2.50998e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009779 ± 6.08276e-06 (W 2.70592e-05) | 0.00977 ± 1.12694e-05 (W 2.70592e-05) | 0.009539 ± 2.25167e-05 (W 3.20656e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024289 ± 0.000115327 (W 0.000953038) | 0.024349 ± 0.000164531 (W 0.000176916) | 0.02681 ± 8.55005e-05 (W 5.06952e-05) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077548 ± 0.000159615 (W 6.24444e-05) | 0.077737 ± 0.000280018 (W 7.81108e-05) | 0.084447 ± 0.000600583 (W 0.000389568) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.186304 ± 0.000395011 (W 0.000734078) | 0.185824 ± 0.000708684 (W 0.000967368) | 0.197003 ± 0.000521671 (W 0.000937187) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.62258 ± 0.0137075 (W 0.00122933) | 0.62084 ± 0.00282929 (W 0.00131575) | 0.656409 ± 0.00524073 (W 0.00113063) | · | 🔵 colmat 1.05× faster than `lapack-openblas` (marginal: spread 0.75 of the difference) |  |
| `gemm/512x512x512/b1` | 1.46132 ± 0.000721517 (W 0.00189535) | 1.46175 ± 0.00356421 (W 0.00204961) | 1.5334 ± 0.00517092 (W 0.00263963) | · | · |  |
| `gemm/768x768x768/b1` | 5.00146 ± 0.0394478 (W 0.00401944) | 5.02042 ± 0.0410583 (W 0.00538752) | 5.05678 ± 0.0115385 (W 0.0025131) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.33674 ± 0.00138393 (W 0.00159827) | 0.33645 ± 0.000617938 (W 0.00132211) | 0.271901 ± 0.0038549 (W 0.00144342) | · | 🔴 colmat 1.24× slower than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.217133 ± 0.000496017 (W 0.00124218) | 0.218293 ± 0.000767398 (W 0.00121298) | 0.448796 ± 0.00998783 (W 0.00210845) | · | 🔵 colmat 2.07× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.206694 ± 0.00145887 (W 0.00125747) | 0.205703 ± 0.000417612 (W 0.000742845) | 0.298831 ± 0.0115734 (W 0.00204174) | · | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184994 ± 0.00106588 (W 0.0010666) | 0.185614 ± 0.000108167 (W 0.00127812) | 0.222183 ± 0.00416392 (W 0.00135173) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 1.1547e-05 (W 2.07364e-05) | 0.0016 ± 5.7735e-06 (W 2.30217e-05) | 0.00218 ± 2.88675e-05 (W 3.27109e-05) | · | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012129 ± 1.53948e-05 (W 3.60181e-05) | 0.01213 ± 1.70392e-05 (W 3.53313e-05) | 0.01463 ± 2.91605e-05 (W 5.31253e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038649 ± 2.08167e-05 (W 2.81638e-05) | 0.038569 ± 6.5041e-05 (W 3.26221e-05) | 0.044529 ± 8.45596e-05 (W 9.81341e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090797 ± 0.000159478 (W 4.61519e-05) | 0.090657 ± 0.00023516 (W 7.09225e-05) | 0.102747 ± 0.000255343 (W 0.000544161) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.305051 ± 0.000580437 (W 0.00124175) | 0.305351 ± 0.000409537 (W 0.00114093) | 0.331989 ± 0.000343245 (W 0.00164643) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.730387 ± 0.000462313 (W 0.00101916) | 0.729407 ± 0.000915369 (W 0.00122169) | 0.785155 ± 0.00513114 (W 0.00137169) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43817 ± 0.00851104 (W 0.00190546) | 2.43245 ± 0.0197689 (W 0.00147099) | 2.5453 ± 0.0148087 (W 0.00200794) | · | · |  |
| `gemm/512x512x512/b1` | 5.73925 ± 0.00633196 (W 0.00244282) | 5.73129 ± 0.00326702 (W 0.00240608) | 6.02558 ± 0.0193684 (W 0.00178894) | · | · |  |
| `gemm/768x768x768/b1` | 19.5662 ± 0.0729739 (W 0.0117226) | 19.5574 ± 0.08467 (W 0.00954505) | 19.9932 ± 0.0375634 (W 0.0124012) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.765806 ± 0.00299012 (W 0.0016956) | 0.763186 ± 0.00115547 (W 0.00143288) | 0.912031 ± 0.00102065 (W 0.00217693) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.802044 ± 0.0139887 (W 0.00112056) | 0.799254 ± 0.000243982 (W 0.00126503) | 1.10691 ± 0.000801686 (W 0.00201041) | · | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.769686 ± 0.00053799 (W 0.00121298) | 0.767595 ± 0.000476802 (W 0.00118961) | 0.893071 ± 0.00197168 (W 0.00142294) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.766306 ± 0.00700324 (W 0.0011877) | 0.756316 ± 0.00381183 (W 0.000853915) | 1.01952 ± 0.00379222 (W 0.00312181) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 2.64575e-05 (W 2.70185e-05) | 0.00161 ± 1.73205e-05 (W 1.30384e-05) | 0.00222 ± 1.52753e-05 (W 2.78604e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012149 ± 3.01164e-05 (W 3.03513e-05) | 0.01212 ± 1.52753e-05 (W 5.36684e-05) | 0.014689 ± 1.57162e-05 (W 4.3397e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038678 ± 5.74485e-05 (W 0.000762764) | 0.038649 ± 6e-05 (W 4.16209e-05) | 0.044289 ± 2.0664e-05 (W 0.0001075) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090937 ± 0.000185831 (W 0.000749427) | 0.090937 ± 0.00010116 (W 0.000102567) | 0.102896 ± 0.000185041 (W 0.000851763) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.305571 ± 0.000207926 (W 0.00100613) | 0.305351 ± 0.000235245 (W 0.0011997) | 0.332259 ± 0.000348794 (W 0.00106282) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.732067 ± 0.00402823 (W 0.00141609) | 0.730316 ± 0.00394081 (W 0.0013402) | 0.795355 ± 0.000557704 (W 0.00199219) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43505 ± 0.0192282 (W 0.00123571) | 2.43144 ± 0.0205977 (W 0.00163617) | 2.54854 ± 0.00339706 (W 0.0018194) | · | · |  |
| `gemm/512x512x512/b1` | 5.7349 ± 0.00712208 (W 0.00197597) | 5.73073 ± 0.00813484 (W 0.00202589) | 6.06632 ± 0.0346217 (W 0.00355081) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 19.555 ± 0.031467 (W 0.0264191) | 19.5648 ± 0.00865393 (W 0.0126038) | 19.9749 ± 0.0381193 (W 0.0200646) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.795435 ± 0.00211445 (W 0.00125752) | 0.795104 ± 0.000608835 (W 0.00192206) | 0.9334 ± 0.00166952 (W 0.000553047) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.801105 ± 0.00223191 (W 0.00468469) | 0.799475 ± 0.00466569 (W 0.00229435) | 1.1374 ± 0.00106334 (W 0.00199366) | · | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.763436 ± 0.00562622 (W 0.00109228) | 0.754196 ± 0.00374237 (W 0.00150272) | 1.01818 ± 0.00306162 (W 0.00247961) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.767126 ± 0.00200847 (W 0.00145765) | 0.770216 ± 0.000401568 (W 0.00160514) | 0.893952 ± 0.000479823 (W 0.00107139) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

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
- measured binary SHA-256: `0d18e608948629055c717d52be3aa967871fe6513222a93888212cab416f772f`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-openblas-1t --job-id 10950 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T023804Z-p281.6-after-colmat-kernels-openblas-1t/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2959061 kHz, mean 2978450.711 kHz, median 2978334.0 kHz; max 44 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1323 sample(s))
</details>

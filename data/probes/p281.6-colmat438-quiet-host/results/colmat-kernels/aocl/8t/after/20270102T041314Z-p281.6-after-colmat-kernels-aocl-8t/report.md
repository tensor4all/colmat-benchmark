# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T04:19:16.399001Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.35%, worst 139.45% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 51 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.90%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00125 ± 2.08167e-05 (W 1.93442e-05) | 0.00232 ± 5.7735e-05 (W 0.000202163) | 0.0009 ± 6.35085e-06 (W 4.22871e-05) | 🔵 colmat 1.86× faster than `faer` | 🔴 colmat 1.39× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00284 ± 0.000118955 (W 0.000157681) | 0.00461 ± 1.52753e-05 (W 0.000148813) | 0.003219 ± 4.74377e-05 (W 0.000139776) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00397 ± 2.88675e-05 (W 2.65744e-05) | 0.00872 ± 0.000174701 (W 0.000136361) | 0.00498 ± 4.04145e-05 (W 8.32466e-05) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007589 ± 5.00033e-05 (W 3.95259e-05) | 0.064938 ± 0.0151945 (W 0.0156274) | 0.00897 ± 6.1101e-05 (W 4.51575e-05) | 🔵 colmat 8.56× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021459 ± 4.72582e-05 (W 5.31526e-05) | 0.123866 ± 0.00160004 (W 0.00259158) | 0.021789 ± 0.000167432 (W 0.000108135) | 🔵 colmat 5.77× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.052438 ± 0.000179862 (W 0.000123622) | 0.152485 ± 0.0316457 (W 0.0355246) | 0.053468 ± 0.00386109 (W 0.00026674) | 🔵 colmat 2.91× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.160994 ± 0.000280048 (W 0.00103693) | 0.245352 ± 0.00209746 (W 0.0028286) | 0.163475 ± 0.00129253 (W 0.000483498) | 🔵 colmat 1.52× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.417666 ± 0.00403527 (W 0.00405052) | 0.469915 ± 0.00493214 (W 0.0105899) | 0.668019 ± 0.0165842 (W 0.0202453) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.33848 ± 0.00247956 (W 0.00517609) | 1.3445 ± 0.00459987 (W 0.00378322) | 1.55833 ± 0.00669046 (W 0.00340242) | · | 🔵 colmat 1.16× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068448 ± 0.000334066 (W 0.00038885) | 0.189074 ± 0.000200083 (W 0.00169482) | 0.071477 ± 0.00132121 (W 0.000384857) | 🔵 colmat 2.76× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.137805 ± 0.00595913 (W 0.00145611) | 0.141596 ± 0.000202237 (W 0.00194141) | 0.139436 ± 7.83603e-05 (W 0.0120286) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.050748 ± 9.29157e-05 (W 0.000724034) | 0.095157 ± 0.00107565 (W 0.00475271) | 0.050728 ± 0.000242143 (W 0.0003061) | 🔵 colmat 1.88× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053019 ± 0.0002255 (W 0.000197127) | 0.075877 ± 0.000578619 (W 0.000311159) | 0.064118 ± 0.000897591 (W 0.000515994) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00128 ± 1.52753e-05 (W 1.34164e-05) | 0.00226 ± 5.50757e-05 (W 9.20869e-05) | 0.0009 ± 9.50438e-06 (W 3.67451e-05) | 🔵 colmat 1.77× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00288 ± 3.21455e-05 (W 6.83389e-05) | 0.0047 ± 4.72582e-05 (W 0.000161957) | 0.0033 ± 2.08167e-05 (W 4.30372e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00384 ± 3.95011e-05 (W 2.68328e-05) | 0.00966 ± 0.000104403 (W 0.000188019) | 0.005029 ± 2.51064e-05 (W 6.67473e-05) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00832 ± 5.56776e-05 (W 3.94233e-05) | 0.068327 ± 0.0143089 (W 0.0167983) | 0.008959 ± 9.33292e-05 (W 0.000153471) | 🔵 colmat 8.21× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022859 ± 5.18684e-05 (W 3.35306e-05) | 0.121366 ± 0.00112884 (W 0.0042055) | 0.021789 ± 2.64575e-05 (W 0.000185823) | 🔵 colmat 5.31× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.051698 ± 0.000258496 (W 0.00013791) | 0.136156 ± 0.0298883 (W 0.0340057) | 0.053878 ± 0.00273834 (W 0.000256662) | 🔵 colmat 2.63× faster than `faer` (marginal: spread 0.70 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.168695 ± 0.00197289 (W 0.00123362) | 0.244312 ± 0.00141132 (W 0.00332189) | 0.160405 ± 0.00137158 (W 0.00560681) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` (marginal: spread 0.68 of the difference) |  |
| `gemm/512x512x512/b1` | 0.416366 ± 0.00181897 (W 0.00417423) | 0.470805 ± 0.00174422 (W 0.0107809) | 0.652109 ± 0.0107225 (W 0.0101301) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.33922 ± 0.00437361 (W 0.00825608) | 1.34219 ± 0.00220093 (W 0.00399353) | 1.54339 ± 0.14015 (W 0.00456613) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052849 ± 0.00031513 (W 0.000285155) | 0.747426 ± 0.0111096 (W 0.0110512) | 0.055878 ± 0.00109473 (W 0.000263314) | 🔵 colmat 14.14× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` (marginal: spread 0.69 of the difference) |  |
| `gemm/4096x16x240/b1` | 0.140145 ± 0.000379548 (W 0.00208117) | 0.167765 ± 0.0143159 (W 0.00167001) | 0.169955 ± 0.0125523 (W 0.00547055) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.92 of the difference) | 🔵 colmat 1.21× faster than `lapack-aocl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.053008 ± 0.000396796 (W 8.64945e-05) | 0.075678 ± 0.00044423 (W 0.000245906) | 0.063758 ± 0.000475955 (W 0.000405426) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050978 ± 0.000181843 (W 0.000344541) | 0.091807 ± 0.00587996 (W 0.00700877) | 0.050859 ± 0.000232659 (W 0.000971777) | 🔵 colmat 1.80× faster than `faer` | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00193 ± 2.08167e-05 (W 3.89872e-05) | 0.003289 ± 2.36714e-05 (W 3.71484e-05) | 0.00281 ± 5.85947e-05 (W 5.45894e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00435 ± 1e-05 (W 4.82701e-05) | 0.010449 ± 8.36082e-05 (W 0.000152598) | 0.00578 ± 4.3589e-05 (W 7.73511e-05) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011449 ± 2.91605e-05 (W 3.29439e-05) | 0.015179 ± 8.27063e-05 (W 0.000153884) | 0.012749 ± 8.12219e-05 (W 0.000116912) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025659 ± 5.08626e-05 (W 6.84858e-05) | 0.061838 ± 0.00622885 (W 0.00471623) | 0.028889 ± 0.000715006 (W 0.000107145) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078647 ± 0.000296704 (W 0.000311045) | 0.116676 ± 0.000965971 (W 0.00180457) | 0.085587 ± 0.000442869 (W 0.000339076) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.186555 ± 0.000839774 (W 0.00104512) | 0.219523 ± 0.00171349 (W 0.00337591) | 0.255172 ± 0.00114769 (W 0.00113899) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.63041 ± 0.00135316 (W 0.00229616) | 0.63046 ± 0.00152765 (W 0.00194684) | 0.675368 ± 0.00461331 (W 0.00131721) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49578 ± 0.000813572 (W 0.00437631) | 1.49783 ± 0.00117798 (W 0.00271375) | 1.96096 ± 0.00793778 (W 0.0034993) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.01429 ± 0.00318231 (W 0.00348386) | 5.02246 ± 0.00628926 (W 0.00498589) | 6.4965 ± 0.00530986 (W 0.00683485) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.215863 ± 0.00385734 (W 0.00141713) | 0.288101 ± 0.000748086 (W 0.00195851) | 0.246012 ± 0.00924353 (W 0.0017434) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.31817 ± 0.0016065 (W 0.0290522) | 0.288951 ± 0.0112749 (W 0.00362361) | 0.32891 ± 0.0261418 (W 0.00355027) | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.99 of the difference) | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.189774 ± 0.000345302 (W 0.0010124) | 0.246202 ± 0.0192283 (W 0.0139638) | 0.197724 ± 0.00136319 (W 0.000800277) | 🔵 colmat 1.30× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195334 ± 0.00152159 (W 0.00113968) | 0.201734 ± 0.000977565 (W 0.00133216) | 0.241692 ± 0.00350785 (W 0.0010206) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00204 ± 0.000104403 (W 5.12835e-05) | 0.0033 ± 1.1547e-05 (W 3.79895e-05) | 0.00286 ± 0 (W 0.000157427) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00452 ± 0.00010504 (W 3.82126e-05) | 0.0105 ± 7.54983e-05 (W 0.000141631) | 0.005729 ± 3.17857e-05 (W 9.76842e-05) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0115 ± 6.9282e-05 (W 5.20413e-05) | 0.01506 ± 0.000113931 (W 0.000141649) | 0.012609 ± 0.000127189 (W 0.000181822) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024759 ± 0.000112398 (W 5.59464e-05) | 0.062468 ± 0.00317006 (W 0.00791463) | 0.0286 ± 0.000170432 (W 0.000127083) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080227 ± 0.000245425 (W 0.000212697) | 0.114406 ± 0.00241017 (W 0.00422488) | 0.085938 ± 0.000675048 (W 0.000706429) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.196694 ± 0.00329647 (W 0.00125823) | 0.220373 ± 0.00208907 (W 0.00419736) | 0.255622 ± 0.000900074 (W 0.000775164) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.6298 ± 0.000696587 (W 0.00162949) | 0.6303 ± 0.00233686 (W 0.00341709) | 0.681919 ± 0.00303679 (W 0.00313104) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49521 ± 0.00227158 (W 0.00282026) | 1.49752 ± 0.00244504 (W 0.00282772) | 1.95916 ± 0.0110335 (W 0.00440627) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.01755 ± 0.00451401 (W 0.00652464) | 5.02058 ± 2.20725 (W 0.0181244) | 6.51924 ± 0.0285317 (W 0.00651311) | · | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.187374 ± 0.000806344 (W 0.00105506) | 1.59742 ± 0.0140713 (W 0.0219279) | 0.222713 ± 0.00557009 (W 0.00134657) | 🔵 colmat 8.53× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.31149 ± 0.0219877 (W 0.0165942) | 0.32484 ± 0.000867717 (W 0.0110848) | 0.337329 ± 0.000183358 (W 0.0151841) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.194934 ± 0.00143377 (W 0.000814052) | 0.200583 ± 0.000640133 (W 0.000267111) | 0.241162 ± 0.00126251 (W 0.00226821) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.191244 ± 0.00184366 (W 0.00114897) | 0.215733 ± 0.0182643 (W 0.0157588) | 0.199273 ± 0.00148522 (W 0.00139346) | · | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 2.3094e-05 (W 3.1305e-05) | 0.00221 ± 0.000119654 (W 0.000245601) | 0.00245 ± 2.08167e-05 (W 9.98499e-05) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 3.83× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00209 ± 5.74195e-05 (W 4.50555e-05) | 0.00312 ± 4.58258e-05 (W 0.000117619) | 0.00311 ± 0.000156312 (W 0.000126017) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00428 ± 5.50757e-05 (W 4.51796e-05) | 0.00505 ± 0.000166433 (W 0.000134827) | 0.00389 ± 3.78594e-05 (W 7.72658e-05) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00476 ± 1.1547e-05 (W 6.68147e-05) | 0.045858 ± 0.000614351 (W 0.00536971) | 0.00569 ± 9.0185e-05 (W 8.87986e-05) | 🔵 colmat 9.63× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01176 ± 5.45619e-05 (W 7.1661e-05) | 0.157265 ± 0.0405358 (W 0.0393984) | 0.01535 ± 7.50555e-05 (W 9.64743e-05) | 🔵 colmat 13.37× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025619 ± 0.000132742 (W 6.91968e-05) | 0.118986 ± 0.0297924 (W 0.0586109) | 0.02604 ± 1.51767e-05 (W 0.00012221) | 🔵 colmat 4.64× faster than `faer` (marginal: spread 0.63 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079897 ± 4.0501e-05 (W 0.000149299) | 0.31039 ± 0.0239546 (W 0.0465762) | 0.079268 ± 0.000234379 (W 0.000387234) | 🔵 colmat 3.88× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.198204 ± 0.000493231 (W 0.00137916) | 0.309641 ± 0.0489176 (W 0.0617419) | 0.270412 ± 0.00189073 (W 0.00162479) | 🔵 colmat 1.56× faster than `faer` (marginal: spread 0.85 of the difference) | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.689309 ± 0.00320615 (W 0.00290121) | 0.806034 ± 0.00452162 (W 0.0077957) | 0.62377 ± 0.000805455 (W 0.00216411) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036929 ± 0.000407962 (W 0.000368029) | 0.179384 ± 0.000144212 (W 0.00156994) | 0.054738 ± 0.00614995 (W 0.000274675) | 🔵 colmat 4.86× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` (marginal: spread 0.60 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.026949 ± 0.000367151 (W 0.00014382) | 0.058978 ± 0.00109302 (W 0.00114513) | 0.029999 ± 0.000379781 (W 0.00118371) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.025259 ± 0.00010602 (W 7.92982e-05) | 0.048069 ± 0.000809222 (W 0.0015591) | 0.025809 ± 0.000215716 (W 0.000171697) | 🔵 colmat 1.90× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027709 ± 0.000426732 (W 8.59372e-05) | 0.038479 ± 0.00110407 (W 0.00111659) | 0.030989 ± 0.00057709 (W 0.000176862) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1.73205e-05 (W 2.86356e-05) | 0.00215 ± 9.07377e-05 (W 8.66025e-05) | 0.00241 ± 8.5049e-05 (W 0.000102045) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 3.71× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00221 ± 1.52753e-05 (W 9.65919e-05) | 0.00308 ± 9.64365e-05 (W 0.000186462) | 0.00299 ± 5.68624e-05 (W 0.000103296) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00302 ± 3.21455e-05 (W 2.58844e-05) | 0.005039 ± 7.50355e-05 (W 0.000117001) | 0.00388 ± 8.5049e-05 (W 0.0001127) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.004449 ± 3.4356e-05 (W 2.58109e-05) | 0.037848 ± 0.00494864 (W 0.006783) | 0.005569 ± 1.00167e-05 (W 9.44415e-05) | 🔵 colmat 8.51× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011699 ± 6.82422e-05 (W 4.70978e-05) | 0.159425 ± 0.0423981 (W 0.0330898) | 0.01538 ± 9.48174e-05 (W 0.000130512) | 🔵 colmat 13.63× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027129 ± 0.000160894 (W 0.000104261) | 0.097887 ± 0.077246 (W 0.0616516) | 0.02603 ± 8.07486e-05 (W 0.000144759) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082017 ± 0.000134536 (W 0.000190482) | 0.271722 ± 0.0540894 (W 0.0283232) | 0.079077 ± 0.000164895 (W 0.00084387) | 🔵 colmat 3.31× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.194314 ± 0.000595735 (W 0.0010978) | 0.389308 ± 0.0645991 (W 0.0558658) | 0.261212 ± 0.0143001 (W 0.0015313) | 🔵 colmat 2.00× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.686758 ± 0.00406977 (W 0.00548849) | 0.807204 ± 0.00118766 (W 0.00529866) | 0.62229 ± 0.00238152 (W 0.00232745) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045908 ± 0.00049015 (W 6.67855e-05) | 0.384778 ± 0.00248396 (W 0.0062288) | 0.065198 ± 0.00102456 (W 0.000206228) | 🔵 colmat 8.38× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.0295 ± 0.000584731 (W 0.000296319) | 0.047659 ± 0.000618814 (W 0.000718789) | 0.034598 ± 0.000640032 (W 0.00052857) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.028439 ± 0.000161658 (W 0.000115318) | 0.039009 ± 0.000850706 (W 0.000925957) | 0.031289 ± 0.000531633 (W 0.000757146) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024759 ± 0.000325833 (W 0.00014625) | 0.048508 ± 0.00108002 (W 0.000999041) | 0.025709 ± 0.000155027 (W 0.000669791) | 🔵 colmat 1.96× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00187 ± 4.04145e-05 (W 1.81659e-05) | 0.00294 ± 9.0185e-05 (W 0.000136866) | 0.00264 ± 9.29157e-05 (W 9.86408e-05) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00465 ± 6.4291e-05 (W 2.79285e-05) | 0.00757 ± 6.245e-05 (W 0.00012554) | 0.003919 ± 1.00167e-05 (W 9.71082e-05) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00609 ± 3.21455e-05 (W 2.22081e-05) | 0.01466 ± 0.00011 (W 0.000105865) | 0.00731 ± 3.60555e-05 (W 7.78479e-05) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01291 ± 2e-05 (W 3.06464e-05) | 0.076347 ± 0.000871279 (W 0.0136577) | 0.01429 ± 7.05715e-05 (W 0.000102885) | 🔵 colmat 5.91× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039869 ± 0.00012644 (W 4.76896e-05) | 0.139306 ± 0.00506221 (W 0.0096948) | 0.040999 ± 0.000100664 (W 0.00014815) | 🔵 colmat 3.49× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.096647 ± 8.1304e-05 (W 0.00024733) | 0.163774 ± 0.023627 (W 0.0236895) | 0.093857 ± 0.00316564 (W 0.00104579) | 🔵 colmat 1.69× faster than `faer` (marginal: spread 0.70 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.30849 ± 0.000341174 (W 0.0013751) | 0.376388 ± 0.00168387 (W 0.00261273) | 0.3142 ± 0.0010289 (W 0.0015277) | 🔵 colmat 1.22× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.764106 ± 0.00203362 (W 0.00187706) | 0.789464 ± 0.00424325 (W 0.00581626) | 1.7046 ± 0.0073197 (W 0.0344222) | · | 🔵 colmat 2.23× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50697 ± 0.00220928 (W 0.00500096) | 2.50638 ± 0.00298099 (W 0.00686673) | 2.67427 ± 0.0292424 (W 0.00903229) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102587 ± 0.000208407 (W 0.000255729) | 0.28686 ± 0.000877924 (W 0.00173217) | 0.109267 ± 0.000672971 (W 0.00110941) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.161125 ± 0.00077242 (W 0.00232754) | 0.172334 ± 0.000229761 (W 0.00148898) | 0.173794 ± 0.00193175 (W 0.00258732) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.097997 ± 0.000161658 (W 0.00011172) | 0.134075 ± 0.00369395 (W 0.0052718) | 0.094037 ± 0.000470319 (W 0.000202781) | 🔵 colmat 1.37× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096427 ± 0.00100732 (W 0.000125419) | 0.109907 ± 0.000140607 (W 0.000749936) | 0.118976 ± 0.00126875 (W 0.00154466) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00152 ± 3.51188e-05 (W 3.70135e-05) | 0.00306 ± 7.86787e-05 (W 0.000172969) | 0.00262 ± 2.64575e-05 (W 8.9119e-05) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00346 ± 8.0829e-05 (W 3.19374e-05) | 0.007709 ± 6.89952e-05 (W 0.000153861) | 0.00398 ± 6.35085e-05 (W 0.000166673) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00651 ± 3.15753e-05 (W 2.05475e-05) | 0.014709 ± 7.81025e-05 (W 0.000104725) | 0.007299 ± 5.63057e-05 (W 0.000115101) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013579 ± 4.39356e-05 (W 4.82525e-05) | 0.075838 ± 0.000381484 (W 0.00155343) | 0.014189 ± 9.65764e-05 (W 0.000146405) | 🔵 colmat 5.58× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040109 ± 5.03322e-05 (W 9.82716e-05) | 0.139665 ± 0.00842831 (W 0.0106802) | 0.040519 ± 0.000128582 (W 0.000717745) | 🔵 colmat 3.48× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.092998 ± 0.000275155 (W 8.92749e-05) | 0.180864 ± 0.011289 (W 0.00965632) | 0.093177 ± 8.88819e-05 (W 0.00129115) | 🔵 colmat 1.94× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.310401 ± 0.00174607 (W 0.0011749) | 0.379458 ± 0.0015172 (W 0.00426393) | 0.31549 ± 0.000673573 (W 0.00129991) | 🔵 colmat 1.22× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.762956 ± 0.00189374 (W 0.00307244) | 0.789935 ± 0.00181055 (W 0.00634137) | 1.69999 ± 0.00363052 (W 0.0304812) | · | 🔵 colmat 2.23× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.5028 ± 0.00346974 (W 0.00420088) | 2.50518 ± 0.00217695 (W 0.00517527) | 2.64228 ± 0.0349581 (W 0.0071988) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109397 ± 0.000153157 (W 0.000140785) | 0.788435 ± 0.00193975 (W 0.0121305) | 0.094787 ± 0.000660076 (W 0.00110049) | 🔵 colmat 7.21× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.141115 ± 0.0124835 (W 0.00134301) | 0.166805 ± 0.00205161 (W 0.00120063) | 0.163285 ± 0.00830642 (W 0.00688751) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 1.16× faster than `lapack-aocl` (marginal: spread 1.00 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096997 ± 0.000180278 (W 0.000114105) | 0.110557 ± 0.000581979 (W 0.000188799) | 0.120166 ± 0.00103452 (W 0.00145714) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098367 ± 0.000197122 (W 0.000139535) | 0.141695 ± 0.00100539 (W 0.00606115) | 0.094197 ± 0.000134288 (W 0.000618935) | 🔵 colmat 1.44× faster than `faer` | · |  |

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
- measured binary SHA-256: `202ff253f4b0ba9bd65022fa1759fd95e0b153d626c880b45981848a832799a3`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-aocl-8t --job-id 10956 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T041314Z-p281.6-after-colmat-kernels-aocl-8t/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2924543.638 kHz, median 2967696.0 kHz; max 53 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1153 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (87 sample(s) across 9 cell(s); recorded; run kept).**
</details>

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-01T23:56:06.261845Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `mkl` 2026.2, linked shared, kernel not reported by the vendor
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.64%, worst 10.33% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 4 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.33%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00099 ± 2e-05 (W 2.94958e-05) | 0.00097 ± 2e-05 (W 2.70185e-05) | 0.003 ± 1.73205e-05 (W 6.81909e-05) | · | 🔵 colmat 3.03× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00625 ± 1.73205e-05 (W 4.16317e-05) | 0.00623 ± 1.0504e-05 (W 3.4252e-05) | 0.01613 ± 2.02567e-05 (W 0.000795995) | · | 🔵 colmat 2.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019809 ± 4.6188e-05 (W 5.9492e-05) | 0.01979 ± 0.000130309 (W 1.9321e-05) | 0.041948 ± 7.60723e-05 (W 0.000671774) | · | 🔵 colmat 2.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047899 ± 0.000357226 (W 9.17077e-05) | 0.047858 ± 0.00010724 (W 0.000116161) | 0.110377 ± 3.78594e-05 (W 0.000395367) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.160625 ± 0.000545008 (W 0.00132566) | 0.160155 ± 0.000291433 (W 0.000570149) | 0.32035 ± 0.000595735 (W 0.00136491) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.380208 ± 0.000655973 (W 0.0017019) | 0.378589 ± 0.000509314 (W 0.00142896) | 0.795615 ± 0.00653101 (W 0.00152914) | · | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25738 ± 0.0173253 (W 0.00121226) | 1.2561 ± 0.00463291 (W 0.00146819) | 2.47777 ± 0.0016617 (W 0.00180126) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.95027 ± 0.00544008 (W 0.00778568) | 2.94313 ± 0.00189487 (W 0.000979267) | 6.94508 ± 0.0282519 (W 0.00879641) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.1014 ± 0.0364238 (W 0.0122554) | 10.1022 ± 0.058097 (W 0.00258028) | 19.863 ± 0.077297 (W 0.140841) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.534753 ± 0.00482282 (W 0.00158634) | 0.532213 ± 0.00190512 (W 0.00196745) | 0.891283 ± 0.00547512 (W 0.000814429) | · | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.494104 ± 0.00340404 (W 0.0056091) | 0.500874 ± 0.00510619 (W 0.00230556) | 1.12667 ± 0.00378566 (W 0.00409599) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.396557 ± 0.00481477 (W 0.00142358) | 0.386548 ± 0.00298604 (W 0.00110384) | 1.01379 ± 0.00149399 (W 0.000901372) | · | 🔵 colmat 2.56× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.412968 ± 0.00140782 (W 0.00137471) | 0.412247 ± 0.000959218 (W 0.00164798) | 0.839154 ± 0.000247266 (W 0.00150958) | · | 🔵 colmat 2.03× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 5.19615e-06 (W 2.97019e-05) | 0.00094 ± 2.88675e-05 (W 2.77489e-05) | 0.00299 ± 1.1547e-05 (W 5.82512e-05) | · | 🔵 colmat 3.05× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00626 ± 1.73205e-05 (W 3.79763e-05) | 0.00627 ± 7.84241e-05 (W 4.5091e-05) | 0.01601 ± 5.50757e-06 (W 4.50699e-05) | · | 🔵 colmat 2.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019829 ± 2e-05 (W 5.01926e-05) | 0.019929 ± 2.12211e-05 (W 5.80543e-05) | 0.041908 ± 7.47685e-05 (W 3.11978e-05) | · | 🔵 colmat 2.11× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047619 ± 0.000153461 (W 0.000741459) | 0.047909 ± 0.000290035 (W 9.78432e-05) | 0.112096 ± 0.00106149 (W 0.000738584) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.160635 ± 0.000380701 (W 0.00111933) | 0.159595 ± 0.000548361 (W 0.00105233) | 0.32124 ± 0.000140119 (W 0.00094397) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.380198 ± 0.00236504 (W 0.00124011) | 0.381978 ± 0.00332422 (W 0.00138594) | 0.803065 ± 0.00192864 (W 0.00191235) | · | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.26 ± 0.00722807 (W 0.00131815) | 1.25059 ± 0.00304198 (W 0.00114087) | 2.48364 ± 0.00622759 (W 0.00158066) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.9484 ± 0.00559302 (W 0.00383051) | 2.9466 ± 0.0673641 (W 0.00203533) | 6.95251 ± 0.0358041 (W 0.0153351) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.1667 ± 0.0321156 (W 0.00551055) | 10.0552 ± 0.0183917 (W 0.00989462) | 19.9355 ± 0.199507 (W 0.168284) | · | 🔵 colmat 1.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.355749 ± 0.00414066 (W 0.00182919) | 0.356809 ± 0.00418937 (W 0.00129474) | 1.5871 ± 0.00245415 (W 0.000859) | · | 🔵 colmat 4.46× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.505624 ± 0.00196817 (W 0.00370067) | 0.506285 ± 0.0033091 (W 0.00326335) | 1.11028 ± 0.0290947 (W 0.0268449) | · | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.416847 ± 0.00356152 (W 0.00195137) | 0.414207 ± 0.00115287 (W 0.00177507) | 0.838834 ± 0.00124263 (W 0.000796686) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.386158 ± 0.00167506 (W 0.00144451) | 0.382808 ± 0.00193269 (W 0.00141417) | 1.01135 ± 0.000185041 (W 0.000992026) | · | 🔵 colmat 2.62× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00328 ± 8.96289e-05 (W 3.49285e-05) | 0.003349 ± 5.48361e-05 (W 2.96176e-05) | 0.007529 ± 7.40968e-05 (W 0.000101746) | · | 🔵 colmat 2.30× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.02345 ± 4.0501e-05 (W 5.10803e-05) | 0.02341 ± 7.44782e-05 (W 5.3937e-05) | 0.054939 ± 0.00068662 (W 0.000118875) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077528 ± 0.000281603 (W 0.000679331) | 0.077487 ± 0.000335286 (W 6.41194e-05) | 0.186815 ± 0.00517354 (W 0.00428026) | · | 🔵 colmat 2.41× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187054 ± 0.00138391 (W 0.00114571) | 0.185185 ± 0.00122861 (W 0.000883481) | 0.430527 ± 0.00425743 (W 0.00301439) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.614501 ± 0.000935432 (W 0.00147502) | 0.618691 ± 0.00335934 (W 0.00121456) | 1.42088 ± 0.00272911 (W 0.00952913) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.47302 ± 0.00310901 (W 0.00209722) | 1.47013 ± 0.00265838 (W 0.00211147) | 3.39702 ± 0.00958126 (W 0.0201608) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.86502 ± 0.0131792 (W 0.00247848) | 4.86468 ± 0.0143825 (W 0.0150594) | 11.284 ± 0.0109243 (W 0.0391607) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5423 ± 0.024243 (W 0.0132774) | 11.5499 ± 0.00784554 (W 0.00981085) | 26.7344 ± 0.0216313 (W 0.0353524) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.6324 ± 0.0415179 (W 0.0257525) | 39.7411 ± 0.0160596 (W 0.0385639) | 91.1869 ± 0.0607434 (W 0.0991192) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.47911 ± 0.00622674 (W 0.00309086) | 1.47596 ± 0.0126694 (W 0.00226786) | 3.64867 ± 0.00281365 (W 0.0123891) | · | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.60207 ± 0.0151527 (W 0.00397586) | 1.60364 ± 0.00333362 (W 0.00502154) | 3.91935 ± 0.00207052 (W 0.0118898) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.48889 ± 0.00886807 (W 0.00137557) | 1.49485 ± 0.00578101 (W 0.00118992) | 3.43336 ± 0.00700098 (W 0.00813457) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.5161 ± 0.00311428 (W 0.00204366) | 1.52159 ± 0.00700483 (W 0.0015386) | 3.57637 ± 0.00191996 (W 0.010058) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00329 ± 6.65833e-05 (W 3.1305e-05) | 0.0033 ± 1.52753e-05 (W 2.87263e-05) | 0.007469 ± 5.57704e-05 (W 8.07849e-05) | · | 🔵 colmat 2.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023559 ± 0.000135192 (W 5.18286e-05) | 0.02342 ± 2.28108e-05 (W 4.42188e-05) | 0.055308 ± 0.0010562 (W 0.00100943) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077567 ± 0.000132666 (W 8.13345e-05) | 0.077708 ± 0.000134288 (W 5.93911e-05) | 0.182254 ± 0.00281837 (W 0.00314649) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187344 ± 0.00173229 (W 0.00149589) | 0.186514 ± 0.000293995 (W 0.00074824) | 0.434687 ± 0.004872 (W 0.00318879) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.615761 ± 0.000509922 (W 0.00137569) | 0.615081 ± 0.00262214 (W 0.00158369) | 1.43056 ± 0.00765535 (W 0.00989792) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.47457 ± 0.00226791 (W 0.00121269) | 1.46817 ± 0.0015932 (W 0.00168007) | 3.44492 ± 0.0131656 (W 0.0132013) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.87666 ± 0.0123995 (W 0.00290917) | 4.85575 ± 0.00411918 (W 0.00763704) | 11.3167 ± 0.0133127 (W 0.0155874) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5517 ± 0.015714 (W 0.00463136) | 11.5471 ± 0.0204022 (W 0.0321815) | 27.1343 ± 0.0320114 (W 0.0359594) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.6881 ± 0.071311 (W 0.0409963) | 39.7575 ± 0.0369374 (W 0.0259896) | 91.2782 ± 0.122567 (W 0.0843898) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35417 ± 0.00122282 (W 0.00178652) | 1.35399 ± 0.00238384 (W 0.00197458) | 3.48893 ± 0.00981452 (W 0.00894251) | · | 🔵 colmat 2.58× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.59681 ± 0.00456034 (W 0.00143675) | 1.59903 ± 0.0125556 (W 0.00431532) | 3.86757 ± 0.0177224 (W 0.0194887) | · | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.51769 ± 0.00139689 (W 0.00186227) | 1.53011 ± 0.0119689 (W 0.00185027) | 3.78574 ± 0.00417006 (W 0.00984346) | · | 🔵 colmat 2.49× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.49307 ± 0.00501923 (W 0.0022113) | 1.49332 ± 0.00359865 (W 0.00157557) | 3.42851 ± 0.00377272 (W 0.00673465) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 5.7735e-06 (W 3.20936e-05) | 0.00053 ± 5.7735e-06 (W 3.22831e-05) | 0.00115 ± 2.08167e-05 (W 4.70765e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.81 of the difference) | 🔵 colmat 2.02× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00309 ± 1.73205e-05 (W 2.91548e-05) | 0.00306 ± 4.30155e-05 (W 3.04828e-05) | 0.007439 ± 3.01164e-05 (W 5.25195e-05) | · | 🔵 colmat 2.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00986 ± 8.18535e-05 (W 3.78153e-05) | 0.00981 ± 1.57162e-05 (W 3.9119e-05) | 0.024059 ± 0.000272213 (W 0.000337946) | · | 🔵 colmat 2.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02458 ± 0.00146301 (W 0.000119429) | 0.024429 ± 7.14866e-05 (W 0.000253534) | 0.054469 ± 0.000668835 (W 0.00106027) | · | 🔵 colmat 2.22× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077808 ± 0.000199951 (W 0.000560415) | 0.077527 ± 6.30106e-05 (W 0.000102885) | 0.183204 ± 0.00143105 (W 0.00329048) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186054 ± 0.000588685 (W 0.000999235) | 0.186314 ± 0.000722272 (W 0.000861696) | 0.429377 ± 0.00199455 (W 0.00475768) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.620391 ± 0.00508089 (W 0.00184675) | 0.6233 ± 0.000952917 (W 0.00162736) | 1.42539 ± 0.00976622 (W 0.0106001) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.46282 ± 0.000710023 (W 0.00115364) | 1.46777 ± 0.00852635 (W 0.00171476) | 3.36083 ± 0.00571794 (W 0.00997252) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.99011 ± 0.00977492 (W 0.00307954) | 5.07703 ± 0.0596937 (W 0.00339294) | 11.2443 ± 0.0186929 (W 0.017521) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.234833 ± 0.00412104 (W 0.000980041) | 0.233943 ± 0.00500366 (W 0.00121083) | 0.481145 ± 0.000481698 (W 0.00200233) | · | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.195384 ± 0.00110753 (W 0.00123453) | 0.196324 ± 0.00702447 (W 0.00126202) | 0.443776 ± 0.000781601 (W 0.001994) | · | 🔵 colmat 2.27× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.184624 ± 0.000288271 (W 0.00102721) | 0.186004 ± 0.000979861 (W 0.00123679) | 0.453226 ± 0.00119411 (W 0.00807578) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.209694 ± 0.00210893 (W 0.00123203) | 0.206554 ± 0.00147122 (W 0.000887924) | 0.530253 ± 0.00140708 (W 0.0046237) | · | 🔵 colmat 2.53× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 5.7735e-06 (W 3.04959e-05) | 0.00055 ± 1e-05 (W 2.88097e-05) | 0.00115 ± 1.67432e-05 (W 4.24264e-05) | · | 🔵 colmat 2.02× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00308 ± 2.51661e-05 (W 4.61519e-05) | 0.00304 ± 2.3094e-05 (W 3.9965e-05) | 0.00745 ± 2.66521e-05 (W 6.23554e-05) | · | 🔵 colmat 2.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00985 ± 5.19615e-06 (W 2.39416e-05) | 0.00983 ± 3.78594e-05 (W 2.15476e-05) | 0.023489 ± 0.000317543 (W 0.000498606) | · | 🔵 colmat 2.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024489 ± 2.51661e-05 (W 0.000108472) | 0.024739 ± 6.35085e-05 (W 0.000153978) | 0.055288 ± 0.00050319 (W 0.000779961) | · | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077598 ± 0.000283972 (W 0.000713244) | 0.078057 ± 0.000306159 (W 0.00085741) | 0.180555 ± 0.000747855 (W 0.00258113) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186284 ± 0.000600999 (W 0.00128711) | 0.186424 ± 0.000335012 (W 0.000907807) | 0.429627 ± 0.000862456 (W 0.0022175) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.6237 ± 0.00280408 (W 0.00101404) | 0.62121 ± 0.000978841 (W 0.00245947) | 1.43081 ± 0.00322734 (W 0.00620378) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.4635 ± 0.00406326 (W 0.00556434) | 1.45944 ± 0.00412748 (W 0.00113877) | 3.3854 ± 0.00638825 (W 0.0117714) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.99408 ± 0.0241674 (W 0.00404835) | 5.01819 ± 0.0171218 (W 0.00253129) | 11.2763 ± 0.00806933 (W 0.0153026) | · | 🔵 colmat 2.26× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.335779 ± 9.20887e-05 (W 0.00152106) | 0.33605 ± 0.000391535 (W 0.00122883) | 0.507214 ± 0.0107173 (W 0.00203524) | · | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.219303 ± 0.000785192 (W 0.00161452) | 0.216914 ± 0.0008625 (W 0.00135434) | 1.05185 ± 0.0155275 (W 0.00953271) | · | 🔵 colmat 4.80× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.206953 ± 0.00063 (W 0.00110079) | 0.207283 ± 0.00134365 (W 0.000976746) | 0.529304 ± 0.00105452 (W 0.00241556) | · | 🔵 colmat 2.56× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184744 ± 0.000596015 (W 0.000918112) | 0.185254 ± 0.000690442 (W 0.000894612) | 0.453466 ± 0.00073187 (W 0.00171741) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00167 ± 1.1547e-05 (W 2.20045e-05) | 0.00163 ± 2.51661e-05 (W 3.28634e-05) | 0.00374 ± 4.04145e-05 (W 6.06894e-05) | · | 🔵 colmat 2.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012229 ± 1e-05 (W 4.35924e-05) | 0.01217 ± 2.25167e-05 (W 3.71927e-05) | 0.027269 ± 0.000368525 (W 5.78809e-05) | · | 🔵 colmat 2.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038759 ± 3.60555e-05 (W 4.95399e-05) | 0.038819 ± 8.75233e-05 (W 3.78153e-05) | 0.091367 ± 0.00114702 (W 0.00136424) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090977 ± 0.000136504 (W 0.00116129) | 0.091437 ± 0.000502129 (W 0.000797837) | 0.214963 ± 0.00275431 (W 0.00421204) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.30582 ± 0.000804885 (W 0.00115712) | 0.30522 ± 0.00117788 (W 0.00119133) | 0.717308 ± 0.00530541 (W 0.0071088) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.732297 ± 0.00313503 (W 0.00132375) | 0.731347 ± 0.00273509 (W 0.00124889) | 1.67234 ± 0.00115113 (W 0.00968846) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.44316 ± 0.00990642 (W 0.00206655) | 2.44334 ± 0.0115845 (W 0.00152851) | 5.63079 ± 0.00439269 (W 0.0163972) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.74559 ± 0.0087493 (W 0.00377445) | 5.75849 ± 0.0168551 (W 0.0297273) | 13.3655 ± 0.0870166 (W 0.0530724) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.6093 ± 0.0112998 (W 0.0247373) | 19.6016 ± 0.00551837 (W 0.0148094) | 45.0176 ± 0.0789203 (W 0.0395996) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.764106 ± 0.000334739 (W 0.001819) | 0.763546 ± 0.0015348 (W 0.00186269) | 1.73618 ± 0.0129342 (W 0.00319003) | · | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.827344 ± 0.0142873 (W 0.011993) | 0.806735 ± 0.0182413 (W 0.00429395) | 1.9515 ± 0.0191602 (W 0.00691297) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.771646 ± 0.00606033 (W 0.00190813) | 0.769646 ± 0.000863881 (W 0.000972101) | 1.72824 ± 0.00179672 (W 0.00560233) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.759176 ± 0.00604565 (W 0.00225706) | 0.757107 ± 0.00568483 (W 0.00116658) | 1.89053 ± 0.00737273 (W 0.0092389) | · | 🔵 colmat 2.49× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00165 ± 2.51661e-05 (W 3.03315e-05) | 0.001629 ± 1.51767e-05 (W 2.79285e-05) | 0.003719 ± 4.57202e-05 (W 6.84558e-05) | · | 🔵 colmat 2.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01222 ± 1.1547e-05 (W 2.39437e-05) | 0.01219 ± 3.00056e-05 (W 3.36942e-05) | 0.027359 ± 9.53939e-05 (W 0.000293513) | · | 🔵 colmat 2.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038819 ± 8.544e-05 (W 4.68209e-05) | 0.038749 ± 6.29312e-05 (W 5.17803e-05) | 0.089767 ± 0.00111312 (W 0.0012796) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090957 ± 7.02377e-05 (W 0.00121365) | 0.090977 ± 0.000245425 (W 7.69688e-05) | 0.212543 ± 0.00202381 (W 0.00235943) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.30591 ± 0.00110085 (W 0.00106015) | 0.305871 ± 0.00065677 (W 0.00114285) | 0.711008 ± 0.00654555 (W 0.00707842) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.731907 ± 0.00253737 (W 0.00243175) | 0.732417 ± 0.00162083 (W 0.00173355) | 1.68161 ± 0.0118182 (W 0.00423434) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.43341 ± 0.00306266 (W 0.00239367) | 2.43394 ± 0.00580095 (W 0.00270079) | 5.6252 ± 0.00589061 (W 0.0154093) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.74189 ± 0.0153646 (W 0.0118058) | 5.73682 ± 0.0119929 (W 0.0106264) | 13.5384 ± 0.115807 (W 0.0299622) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.6065 ± 0.0738463 (W 0.018738) | 19.6054 ± 0.0381636 (W 0.0198925) | 45.0302 ± 0.0205852 (W 0.0728085) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.798405 ± 0.00109368 (W 0.00102979) | 0.797585 ± 0.000726659 (W 0.00190917) | 1.75509 ± 0.0648146 (W 0.00519942) | · | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.802045 ± 0.00574164 (W 0.0013881) | 0.799956 ± 0.00212008 (W 0.00137076) | 1.94501 ± 0.0300449 (W 0.00676943) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.762276 ± 0.00576512 (W 0.0015624) | 0.755836 ± 0.000845044 (W 0.00146107) | 1.88829 ± 0.00304882 (W 0.0104022) | · | 🔵 colmat 2.48× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.772296 ± 0.00563107 (W 0.00107471) | 0.770386 ± 0.000725695 (W 0.00124573) | 1.72729 ± 0.00228303 (W 0.00422675) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `b03651e2f9b310bfa3c4a0ea453de544ad9d5ce18c7f91307d22650c80f7e781`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-mkl-1t --job-id 10946 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270101T234904Z-p281.6-after-colmat-kernels-mkl-1t/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2026.2; kernel not reported by the vendor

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
  - 1T: min 2954715 kHz, mean 2974960.373 kHz, median 2975212.0 kHz; max 40 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1395 sample(s))
</details>

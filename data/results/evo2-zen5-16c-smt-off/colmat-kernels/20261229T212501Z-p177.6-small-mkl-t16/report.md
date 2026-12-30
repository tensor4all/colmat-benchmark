# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-29T22:32:29.976904Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.45%, worst 797.60% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 558 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.95%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00139 ± 2.64575e-05 (W 2.91548e-05) | 0.00485 ± 0.00025632 (W 0.000653615) | 0.005179 ± 0.000432709 (W 0.00036753) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 3.73× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003 ± 6.4291e-05 (W 4.11607e-05) | 0.00729 ± 0.00028335 (W 0.000649197) | 0.007819 ± 0.000389616 (W 0.000373879) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00583 ± 0.000145717 (W 0.00012498) | 0.01131 ± 0.000270617 (W 0.000868354) | 0.008919 ± 0.000567601 (W 0.000452918) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00791 ± 0.000245832 (W 0.000395957) | 0.01454 ± 0.000321155 (W 0.000599001) | 0.017579 ± 0.000219393 (W 0.000267154) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01581 ± 0.000188008 (W 0.000278047) | 0.021579 ± 0.000245153 (W 0.000502842) | 0.032809 ± 0.000259294 (W 0.00118306) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030939 ± 0.000140119 (W 0.000245153) | 0.345229 ± 0.00122623 (W 0.00435563) | 0.071847 ± 0.000425759 (W 0.000491091) | 🔵 colmat 11.16× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.089287 ± 2e-05 (W 0.000319293) | 0.490655 ± 0.0028826 (W 0.00474585) | 0.189224 ± 6.245e-05 (W 0.00169188) | 🔵 colmat 5.50× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.488515 ± 0.00236438 (W 0.00409042) | 0.788875 ± 0.0073511 (W 0.0259815) | 0.573302 ± 0.00867429 (W 0.00240172) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.37915 ± 0.0190685 (W 0.0653214) | 1.91813 ± 0.0263733 (W 0.0637674) | 1.35446 ± 0.00227119 (W 0.00370792) | 🔵 colmat 1.39× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037509 ± 0.000328462 (W 0.000253226) | 0.205713 ± 0.00664818 (W 0.00191316) | 0.127156 ± 0.00068695 (W 0.00163084) | 🔵 colmat 5.48× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.071478 ± 0.000606317 (W 0.00140589) | 0.152125 ± 0.00307315 (W 0.00428577) | 0.129875 ± 0.000479684 (W 0.0089197) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.038999 ± 0.000345977 (W 0.00111989) | 0.159345 ± 0.0153688 (W 0.00228625) | 0.094867 ± 0.000335012 (W 0.000834284) | 🔵 colmat 4.09× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035279 ± 0.000460036 (W 0.000593906) | 0.047319 ± 0.00182369 (W 0.00136447) | 0.088867 ± 0.000120666 (W 0.00064377) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 1.52753e-05 (W 1.64317e-05) | 0.004859 ± 9.15442e-05 (W 0.000516183) | 0.00517 ± 0.00035473 (W 0.00043599) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 3.64× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00313 ± 2e-05 (W 4.77493e-05) | 0.00667 ± 0.00025658 (W 0.000353504) | 0.007939 ± 0.000245358 (W 0.000294953) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0058 ± 1.57162e-05 (W 0.000136184) | 0.01152 ± 0.000505404 (W 0.000488056) | 0.0091 ± 0.000289563 (W 0.000449827) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00782 ± 5.03322e-05 (W 0.000124319) | 0.01482 ± 0.000248462 (W 0.000522373) | 0.017849 ± 0.000159061 (W 0.00136996) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01505 ± 0.000108029 (W 0.000197171) | 0.021609 ± 7.57188e-05 (W 0.000405815) | 0.032869 ± 0.000306649 (W 0.000298161) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030479 ± 0.000292062 (W 0.000195653) | 0.344929 ± 0.00192424 (W 0.00532601) | 0.072337 ± 0.000693189 (W 0.000287178) | 🔵 colmat 11.32× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.087648 ± 0.000507908 (W 0.000268394) | 0.491805 ± 0.00305064 (W 0.00469203) | 0.190924 ± 0.000581578 (W 0.000831342) | 🔵 colmat 5.61× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.487945 ± 0.000439348 (W 0.00444962) | 0.794375 ± 0.00643994 (W 0.0372759) | 0.533493 ± 0.00161604 (W 0.00239266) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.3104 ± 0.0422297 (W 0.0487439) | 1.92807 ± 0.00633075 (W 0.0176368) | 1.35976 ± 0.00126052 (W 0.00404954) | 🔵 colmat 1.47× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02825 ± 0.000263648 (W 0.000241235) | 0.079437 ± 0.00564082 (W 0.00661938) | 0.130816 ± 0.000492375 (W 0.00133773) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 4.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074987 ± 0.000461292 (W 0.000671318) | 0.198154 ± 0.00703038 (W 0.0164167) | 0.126776 ± 0.00445319 (W 0.0011089) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.035549 ± 0.000361156 (W 0.000394215) | 0.049789 ± 0.00136009 (W 0.00127886) | 0.087858 ± 0.000737923 (W 0.000735165) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038638 ± 0.0002745 (W 0.00295954) | 0.162365 ± 0.000185562 (W 0.0154281) | 0.094407 ± 0.000635164 (W 0.000835063) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00214 ± 5.56776e-05 (W 3.64692e-05) | 0.00324 ± 2.51661e-05 (W 2.9685e-05) | 0.01234 ± 0.000742002 (W 0.000679609) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 5.77× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.005689 ± 9.15442e-05 (W 9.05991e-05) | 0.01229 ± 0.000595511 (W 0.00047725) | 0.01229 ± 0.000650723 (W 0.000467904) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009349 ± 0.000149634 (W 0.000177807) | 0.017269 ± 0.000265726 (W 0.000691324) | 0.022099 ± 0.000181751 (W 0.000260724) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01654 ± 0.000140001 (W 0.000207746) | 0.02185 ± 0.000149221 (W 0.000207063) | 0.044529 ± 0.000425993 (W 0.000439716) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045789 ± 0.000257547 (W 0.000342068) | 0.057848 ± 0.000276827 (W 0.000562634) | 0.119707 ± 0.000322351 (W 0.00132145) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.101477 ± 0.000441852 (W 0.000296766) | 0.397258 ± 0.00341499 (W 0.0191774) | 0.282701 ± 0.00366383 (W 0.00169444) | 🔵 colmat 3.91× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.65948 ± 0.00212504 (W 0.00464111) | 0.932321 ± 0.00215668 (W 0.00240836) | 0.872273 ± 0.0035957 (W 0.00268965) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.16293 ± 0.00487465 (W 0.00586312) | 1.288 ± 0.151448 (W 0.0966581) | 1.97985 ± 0.0837287 (W 0.00847779) | · | 🔵 colmat 1.70× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.11617 ± 0.0227292 (W 0.0588635) | 3.16494 ± 0.030732 (W 0.0506929) | 6.60094 ± 0.00680162 (W 0.0182011) | · | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.111456 ± 0.000671178 (W 0.000497817) | 0.31027 ± 0.0111808 (W 0.00312007) | 0.474815 ± 0.00896308 (W 0.0030236) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 4.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.139165 ± 0.00243504 (W 0.00331869) | 0.269211 ± 0.00195479 (W 0.00309352) | 0.427197 ± 0.000528003 (W 0.00497038) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 3.07× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.099577 ± 0.000183576 (W 0.000513644) | 0.256712 ± 0.00509072 (W 0.00715903) | 0.366718 ± 0.000351611 (W 0.00125705) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 3.68× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100277 ± 0.000504777 (W 0.00161755) | 0.116366 ± 0.00202508 (W 0.00145033) | 0.463595 ± 0.00944894 (W 0.0120399) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 4.62× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00212 ± 1e-05 (W 2.19089e-05) | 0.00326 ± 1e-05 (W 3.20936e-05) | 0.011109 ± 0.000541233 (W 0.000685561) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 5.24× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00608 ± 0.000130512 (W 0.000121161) | 0.01238 ± 0.000204769 (W 0.000631931) | 0.01248 ± 0.000162583 (W 0.000324323) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.008959 ± 0.000159478 (W 0.000160513) | 0.01679 ± 0.000801449 (W 0.00060171) | 0.0227 ± 0.000154457 (W 0.000448393) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01615 ± 0.000215307 (W 0.000202648) | 0.02195 ± 0.000216288 (W 0.000518312) | 0.044849 ± 0.000245832 (W 0.000622076) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044349 ± 0.000411591 (W 0.000372247) | 0.057349 ± 0.000469074 (W 0.0010087) | 0.120517 ± 0.000790633 (W 0.000901107) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.099446 ± 0.000320916 (W 0.00025783) | 0.402787 ± 0.00228929 (W 0.00358476) | 0.292261 ± 0.00177005 (W 0.00305022) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.65725 ± 0.00446368 (W 0.00334317) | 0.929501 ± 0.00814627 (W 0.00541571) | 0.874853 ± 0.00118651 (W 0.00373235) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.16192 ± 0.0378739 (W 0.0335672) | 1.29033 ± 0.148274 (W 0.135091) | 2.05538 ± 0.00493854 (W 0.00476291) | · | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.11991 ± 0.0189503 (W 0.0550558) | 3.13385 ± 0.0451396 (W 0.0582867) | 6.61693 ± 0.0457423 (W 0.0127545) | · | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102087 ± 0.000522717 (W 0.000524423) | 1.86006 ± 0.00712525 (W 0.0875779) | 1.63532 ± 0.15498 (W 0.113174) | 🔵 colmat 18.22× faster than `faer` | 🔵 colmat 16.02× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.147715 ± 0.000842823 (W 0.00445078) | 0.33896 ± 0.00234791 (W 0.0106438) | 0.516494 ± 0.00315663 (W 0.145266) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 3.50× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.100766 ± 0.000876065 (W 0.000917703) | 0.117166 ± 0.000216765 (W 0.00262074) | 0.465055 ± 0.00270275 (W 0.00564088) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 4.62× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099177 ± 0.000393107 (W 0.000616498) | 0.257992 ± 0.0033477 (W 0.00676274) | 0.366388 ± 0.00156278 (W 0.00169) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 3.69× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 0 (W 3.39116e-05) | 0.00512 ± 0.000168968 (W 0.000576828) | 0.00528 ± 0.000145717 (W 0.000247528) | 🔵 colmat 8.00× faster than `faer` | 🔵 colmat 8.25× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00217 ± 2e-05 (W 2.65744e-05) | 0.00488 ± 0.00042404 (W 0.000372999) | 0.006269 ± 0.000430988 (W 0.000300636) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.004489 ± 2.85832e-05 (W 5.07937e-05) | 0.006829 ± 0.000324546 (W 0.00073258) | 0.00809 ± 5.22526e-05 (W 0.000305022) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00725 ± 0.000141774 (W 0.000119211) | 0.01087 ± 0.000319954 (W 0.000283668) | 0.01201 ± 8.2282e-05 (W 0.000247152) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00911 ± 3.00056e-05 (W 0.000113777) | 0.02045 ± 0.000651844 (W 0.000638495) | 0.026379 ± 0.000861936 (W 0.000484759) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01846 ± 0.000381786 (W 0.00018812) | 0.393117 ± 0.00110775 (W 0.00743586) | 0.050519 ± 0.000908838 (W 0.000770802) | 🔵 colmat 21.30× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045719 ± 6.1403e-05 (W 0.000181825) | 0.642469 ± 0.00166162 (W 0.00381955) | 0.125066 ± 0.00119453 (W 0.00118873) | 🔵 colmat 14.05× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.105826 ± 0.000273825 (W 0.000493155) | 0.768316 ± 0.0319466 (W 0.135614) | 0.297051 ± 0.00146578 (W 0.00167064) | 🔵 colmat 7.26× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.676249 ± 0.00621151 (W 0.00380522) | 1.15097 ± 0.00743957 (W 0.00579717) | 0.887762 ± 0.00348563 (W 0.0057621) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031649 ± 0.000295014 (W 0.000169647) | 0.199064 ± 0.000528141 (W 0.00263526) | 0.080317 ± 0.000508996 (W 0.00151868) | 🔵 colmat 6.29× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.053649 ± 0.000329879 (W 0.000168574) | 0.082577 ± 0.00225154 (W 0.00258977) | 0.094457 ± 0.102596 (W 0.00335814) | 🔵 colmat 1.54× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.019869 ± 0.000279429 (W 0.000649202) | 0.083127 ± 0.00119505 (W 0.0019554) | 0.079867 ± 0.00412868 (W 0.00369991) | 🔵 colmat 4.18× faster than `faer` | 🔵 colmat 4.02× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02317 ± 0.000445186 (W 0.000499169) | 0.026909 ± 0.000200749 (W 0.00182366) | 0.097917 ± 0.00537614 (W 0.00232777) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 4.23× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 5.7735e-06 (W 3.03315e-05) | 0.00507 ± 0.000110151 (W 0.000277723) | 0.00488 ± 0.000175024 (W 0.000160481) | 🔵 colmat 7.92× faster than `faer` | 🔵 colmat 7.62× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00214 ± 1.52753e-05 (W 2.07364e-05) | 0.005289 ± 0.000291274 (W 0.000502018) | 0.00708 ± 0.00172402 (W 0.000490823) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` (marginal: spread 0.63 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00323 ± 7.59627e-05 (W 3.9714e-05) | 0.00672 ± 0.000378065 (W 0.000707385) | 0.00836 ± 0.000300495 (W 0.00142924) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00587 ± 9.29157e-05 (W 0.000180748) | 0.010739 ± 0.000262222 (W 0.000545127) | 0.011839 ± 0.00020204 (W 0.00136135) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.008929 ± 8.12219e-05 (W 0.000140285) | 0.02001 ± 0.000117772 (W 0.000495281) | 0.02524 ± 0.000496377 (W 0.000935591) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.0173 ± 0.000174605 (W 0.000208682) | 0.393247 ± 0.00471277 (W 0.00395308) | 0.050488 ± 0.000210072 (W 0.000904349) | 🔵 colmat 22.73× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045599 ± 0.000620178 (W 0.000289262) | 0.64423 ± 0.0264683 (W 0.0232813) | 0.126996 ± 0.00127526 (W 0.000817233) | 🔵 colmat 14.13× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.105276 ± 0.000518196 (W 0.000362887) | 0.770446 ± 0.0267016 (W 0.101063) | 0.299 ± 0.000774683 (W 0.00190071) | 🔵 colmat 7.32× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.676969 ± 0.000985038 (W 0.00309118) | 1.15521 ± 0.00162862 (W 0.00614973) | 0.889712 ± 0.00288506 (W 0.00496308) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.027089 ± 0.000222711 (W 0.000112077) | 0.492145 ± 0.0116901 (W 0.0178986) | 0.177634 ± 0.000911062 (W 0.00110043) | 🔵 colmat 18.17× faster than `faer` | 🔵 colmat 6.56× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.053648 ± 0.000631216 (W 0.000233643) | 0.068927 ± 0.00151411 (W 0.00283432) | 0.156725 ± 0.00619719 (W 0.00740166) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.02379 ± 0.000113006 (W 0.000570224) | 0.027869 ± 0.00034479 (W 0.00131423) | 0.101896 ± 0.00456792 (W 0.00294905) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 4.28× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.019619 ± 0.000311929 (W 0.000435621) | 0.082977 ± 0.00135681 (W 0.00193129) | 0.076597 ± 0.00141718 (W 0.00424077) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 3.90× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00208 ± 2.64575e-05 (W 1.34164e-05) | 0.00517 ± 0.000128582 (W 0.000603874) | 0.005359 ± 0.000236496 (W 0.000198074) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00477 ± 3e-05 (W 2.34137e-05) | 0.0097 ± 0.000365007 (W 0.000723133) | 0.00833 ± 0.000190788 (W 0.000178998) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00957 ± 0.000196554 (W 4.63702e-05) | 0.017009 ± 0.000230804 (W 0.000469162) | 0.014999 ± 0.000223786 (W 0.000153829) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01087 ± 0.000421818 (W 0.000184863) | 0.020849 ± 0.000304357 (W 0.000624633) | 0.02662 ± 0.000235026 (W 0.000628188) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024619 ± 0.000315119 (W 0.000325334) | 0.031039 ± 7.23418e-05 (W 0.000333287) | 0.062259 ± 0.000571087 (W 0.000795456) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052438 ± 0.000359212 (W 0.000301412) | 0.353529 ± 0.00201911 (W 0.00693313) | 0.147265 ± 0.000701878 (W 0.00143832) | 🔵 colmat 6.74× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.162255 ± 0.000265769 (W 0.0017444) | 0.552492 ± 0.000765975 (W 0.00237611) | 0.435327 ± 0.00188506 (W 0.0029051) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.670979 ± 0.00167655 (W 0.00387209) | 0.96872 ± 0.00460739 (W 0.00586845) | 1.00539 ± 0.00126994 (W 0.00177549) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.94061 ± 0.0127977 (W 0.0341514) | 2.50284 ± 0.0114253 (W 0.196885) | 3.34714 ± 0.00798893 (W 0.293573) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063778 ± 0.000230651 (W 0.000260519) | 0.306891 ± 0.000228014 (W 0.00313508) | 0.233903 ± 0.00353552 (W 0.0012218) | 🔵 colmat 4.81× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.071568 ± 0.00111272 (W 0.000899068) | 0.153285 ± 0.00281468 (W 0.00391658) | 0.199164 ± 0.00836437 (W 0.000930118) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.054048 ± 0.000363456 (W 0.000226454) | 0.176525 ± 0.00188654 (W 0.012341) | 0.217393 ± 0.00146193 (W 0.00804635) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 4.02× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053128 ± 0.000143272 (W 0.000234849) | 0.064558 ± 0.0034807 (W 0.00154801) | 0.274841 ± 0.00849905 (W 0.00424644) | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 5.17× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0017 ± 1.1547e-05 (W 1.92354e-05) | 0.005079 ± 0.000238761 (W 0.000448731) | 0.00554 ± 0.00037581 (W 0.000157376) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00364 ± 3.21455e-05 (W 1.81659e-05) | 0.009929 ± 0.000365965 (W 0.000580916) | 0.00821 ± 0.000152753 (W 0.000271489) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00671 ± 0.000143841 (W 0.000140033) | 0.016569 ± 9.23418e-05 (W 0.000494274) | 0.014939 ± 0.000344684 (W 0.00058968) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01006 ± 0.000115572 (W 0.000221843) | 0.02149 ± 0.000397052 (W 0.000456661) | 0.026609 ± 0.000203077 (W 0.0017618) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024019 ± 0.000249466 (W 0.00017237) | 0.030919 ± 0.000251462 (W 0.000458607) | 0.063178 ± 0.000240069 (W 0.000714374) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052079 ± 0.000111267 (W 0.000148604) | 0.350599 ± 0.00279247 (W 0.00616751) | 0.148675 ± 0.000339755 (W 0.000910842) | 🔵 colmat 6.73× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.158385 ± 0.00086954 (W 0.00126587) | 0.551642 ± 0.0012043 (W 0.00235579) | 0.433826 ± 0.00255445 (W 0.0026403) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.669679 ± 0.00363217 (W 0.00460365) | 0.97101 ± 0.00174931 (W 0.00850298) | 1.03155 ± 0.00296532 (W 0.00243959) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.94201 ± 0.0185112 (W 0.0161791) | 2.51939 ± 0.0115904 (W 0.137469) | 3.34262 ± 0.00254212 (W 0.00762371) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.060259 ± 0.000210761 (W 0.000565834) | 0.904052 ± 0.0572378 (W 0.0532173) | 0.342389 ± 0.00174202 (W 0.00391158) | 🔵 colmat 15.00× faster than `faer` | 🔵 colmat 5.68× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074378 ± 0.000660334 (W 0.000968129) | 0.194724 ± 0.00111301 (W 0.00897774) | 0.266502 ± 0.00079307 (W 0.00546783) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.053108 ± 0.000245011 (W 0.000233853) | 0.062539 ± 0.00125014 (W 0.00166756) | 0.250612 ± 0.00349618 (W 0.0103724) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 4.72× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053889 ± 0.000425508 (W 0.000156525) | 0.174175 ± 0.00359823 (W 0.0139232) | 0.214723 ± 0.00883599 (W 0.00847403) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 3.98× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00453 ± 4.04145e-05 (W 2.60038e-05) | 0.005309 ± 6.89952e-05 (W 2.93632e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00578 ± 6.08276e-05 (W 8.13523e-05) | 0.00491 ± 3.78594e-05 (W 5.75865e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01781 ± 0.000181935 (W 0.000338107) | 0.027439 ± 0.00148445 (W 0.00142953) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.02018 ± 0.000117772 (W 0.000125089) | 0.023069 ± 0.00378857 (W 0.00401896) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.043599 ± 0.00117705 (W 0.000991593) | 0.071948 ± 0.00155178 (W 0.00611152) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.048079 ± 0.00072065 (W 0.000545836) | 0.057268 ± 0.00767908 (W 0.00564661) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077508 ± 0.000826662 (W 0.00128799) | 0.195684 ± 0.0066154 (W 0.012913) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.099017 ± 0.00102627 (W 0.000492311) | 0.117076 ± 0.00360825 (W 0.009791) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.253012 ± 0.00021 (W 0.00098358) | 1.55112 ± 0.0237852 (W 0.0205957) | - | 🔵 colmat 6.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.487105 ± 0.0012303 (W 0.00201378) | 0.639161 ± 0.00332665 (W 0.0270817) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.981549 ± 0.00351914 (W 0.00477976) | 8.8783 ± 0.194398 (W 0.146183) | - | 🔵 colmat 9.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.11851 ± 0.028001 (W 0.00519514) | 4.87741 ± 0.0649476 (W 0.0816718) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.217073 ± 0.00565275 (W 0.00187317) | 0.736957 ± 0.0123557 (W 0.0496331) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.203923 ± 0.00549778 (W 0.000996352) | 0.356639 ± 0.00446595 (W 0.00476547) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.47743 ± 0.0272465 (W 0.00683122) | 23.1376 ± 0.0798638 (W 0.0500609) | - | 🔵 colmat 9.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.29964 ± 0.0489335 (W 0.0148732) | 8.69134 ± 0.208016 (W 0.593904) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.05499 ± 0.0153294 (W 0.0191345) | 12.7298 ± 0.491276 (W 0.248806) | - | 🔵 colmat 12.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.96103 ± 0.0503161 (W 0.0486454) | 7.99068 ± 0.788541 (W 0.614185) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.098647 ± 0.00151936 (W 0.00246192) | 0.433756 ± 0.00844902 (W 0.0587059) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.127306 ± 0.000915442 (W 0.000758861) | 0.286741 ± 0.0248684 (W 0.0077772) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00674 ± 4.87545e-05 (W 2.4964e-05) | 0.00604 ± 0.000119304 (W 1.8363e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008789 ± 0.000101392 (W 4.28392e-05) | 0.006929 ± 0.000349886 (W 4.48241e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030219 ± 0.000224796 (W 6.54217e-05) | 0.029949 ± 6.60076e-05 (W 3.97492e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035709 ± 0.000801311 (W 9.48683e-05) | 0.030989 ± 0.00030271 (W 8.08084e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.101266 ± 0.000387079 (W 0.000850159) | 0.086077 ± 0.000371735 (W 7.01734e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.122076 ± 0.000924711 (W 0.00060857) | 0.089757 ± 0.000471593 (W 0.00149271) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.197684 ± 0.000565184 (W 0.00125837) | 0.217523 ± 0.00151975 (W 0.000995296) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.209734 ± 7.53459e-05 (W 0.00148053) | 0.207034 ± 0.00143468 (W 0.00270779) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.739487 ± 0.00193301 (W 0.0035664) | 2.14194 ± 0.0123091 (W 0.00537653) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.93932 ± 0.0020151 (W 0.00939513) | 1.82031 ± 0.00383297 (W 0.00854132) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.35769 ± 0.0164804 (W 0.0074339) | 13.0878 ± 0.0602145 (W 0.137178) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.28378 ± 0.0214733 (W 0.00668047) | 12.4299 ± 0.0997619 (W 0.295597) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.364049 ± 0.000792549 (W 0.00190349) | 0.825374 ± 0.00286884 (W 0.00167322) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.346959 ± 0.00231975 (W 0.00307723) | 0.543103 ± 0.00679066 (W 0.00422766) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.70011 ± 0.0433087 (W 0.0186672) | 28.9009 ± 0.0860043 (W 0.168134) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.41438 ± 0.0829076 (W 0.0231971) | 11.7085 ± 0.161725 (W 0.0902231) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.63757 ± 0.0466898 (W 0.0196043) | 7.73161 ± 0.0444657 (W 0.0699065) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.53229 ± 0.258381 (W 0.0308927) | 25.6409 ± 0.799207 (W 1.26436) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.244062 ± 0.00143832 (W 0.00107295) | 0.515664 ± 0.000776497 (W 0.00141112) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.374008 ± 0.00357135 (W 0.00141912) | 0.830434 ± 0.00923841 (W 0.00290469) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00257 ± 0.000117189 (W 1.66193e-05) | 0.00264 ± 2.51661e-05 (W 2.39625e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00214 ± 3.21455e-05 (W 3.78153e-05) | 0.00231 ± 0.000115902 (W 3.03315e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00853 ± 4.3589e-05 (W 5.77001e-05) | 0.019179 ± 0.000147986 (W 0.000128029) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007589 ± 2.09841e-05 (W 5.30396e-05) | 0.01007 ± 0.000820813 (W 3.43555e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.019349 ± 9.89966e-05 (W 8.84545e-05) | 0.037389 ± 0.00281794 (W 0.00298618) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.018119 ± 9.50807e-05 (W 8.28812e-05) | 0.031799 ± 0.00109427 (W 0.00155199) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.028899 ± 0.00046694 (W 8.53229e-05) | 0.074157 ± 0.0348993 (W 0.00404732) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034699 ± 0.00020502 (W 0.000277801) | 0.055538 ± 0.0063132 (W 0.00621558) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.104346 ± 0.000450167 (W 0.000410165) | 0.409177 ± 0.026577 (W 0.0255961) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.137756 ± 0.00139882 (W 0.000902016) | 0.269172 ± 0.0134356 (W 0.0106292) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.378288 ± 0.00239638 (W 0.00215678) | 1.57361 ± 0.00570322 (W 0.0475723) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.541353 ± 0.0167013 (W 0.00322257) | 2.36212 ± 0.0378128 (W 0.0261359) | - | 🔵 colmat 4.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00051 ± 5.7735e-06 (W 1.78885e-05) | 0.00047 ± 1.1547e-05 (W 1.78885e-05) | 0.00035 ± 5.7735e-06 (W 0.000168879) | 🔴 colmat 1.09× slower than `faer` | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00113 ± 5.7735e-06 (W 0.000121161) | 0.001 ± 1.1547e-05 (W 2.16795e-05) | 0.00074 ± 5.7735e-06 (W 1.96774e-05) | 🔴 colmat 1.13× slower than `faer` (marginal: spread 0.93 of the difference) | 🔴 colmat 1.53× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00185 ± 4.04145e-05 (W 0.000139356) | 0.00174 ± 3.60555e-05 (W 3.74166e-05) | 0.00124 ± 1.52753e-05 (W 1.78885e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.49× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00303 ± 4.93288e-05 (W 5.31977e-05) | 0.00283 ± 2.08167e-05 (W 3.95752e-05) | 0.00182 ± 0 (W 1.22474e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.66× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.007979 ± 6.06658e-05 (W 8.35242e-05) | 0.00752 ± 7e-05 (W 6.52166e-05) | 0.00525 ± 3.60555e-05 (W 3.21279e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.52× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.019629 ± 0.000248429 (W 0.000155123) | 0.023189 ± 0.000368077 (W 0.000327034) | 0.020429 ± 0.000444882 (W 0.00020038) | 🔵 colmat 1.18× faster than `faer` | · | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00481 ± 2.5697e-05 (W 2.12132e-05) | 0.00571 ± 9.07377e-05 (W 2.67058e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00669 ± 1e-05 (W 0.000131599) | 0.00562 ± 1.52753e-05 (W 4.09902e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01716 ± 0.000106663 (W 0.000257652) | 0.028109 ± 0.000475009 (W 0.00186173) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021829 ± 0.000103828 (W 5.71341e-05) | 0.02338 ± 0.00011358 (W 0.0032851) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.035279 ± 0.000633798 (W 0.000602038) | 0.060719 ± 0.000584688 (W 0.00498826) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042538 ± 0.000135031 (W 8.70362e-05) | 0.065958 ± 0.00167255 (W 0.00667866) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.061628 ± 0.000257358 (W 0.000478732) | 0.159275 ± 0.00224531 (W 0.00955515) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.072057 ± 0.000347635 (W 0.00024489) | 0.111516 ± 0.00508911 (W 0.0263485) | - | 🔵 colmat 1.55× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.256072 ± 0.000430872 (W 0.00183103) | 1.10007 ± 0.0171689 (W 0.0112731) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.31411 ± 0.00673541 (W 0.00342375) | 0.60663 ± 0.0407661 (W 0.0132258) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.866932 ± 0.00277011 (W 0.00292694) | 6.92197 ± 0.0172362 (W 0.0379084) | - | 🔵 colmat 7.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.30259 ± 0.0272436 (W 0.00630677) | 4.62919 ± 0.114398 (W 0.15192) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.013509 ± 0.000174605 (W 7.82132e-05) | 0.055568 ± 0.00252513 (W 0.00162904) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.037768 ± 0.000291222 (W 0.000819388) | 0.287981 ± 0.00229585 (W 0.00577559) | - | 🔵 colmat 7.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.076548 ± 0.0015995 (W 0.000400143) | 0.607321 ± 0.00624938 (W 0.0094521) | - | 🔵 colmat 7.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.130656 ± 0.000412351 (W 0.00073671) | 0.921911 ± 0.0118293 (W 0.0112019) | - | 🔵 colmat 7.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.474175 ± 0.00367954 (W 0.0025854) | 3.34137 ± 0.0434052 (W 0.029163) | - | 🔵 colmat 7.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.67517 ± 0.0811663 (W 0.472144) | 16.1503 ± 0.0197152 (W 0.214605) | - | 🔵 colmat 9.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.410537 ± 0.00250588 (W 0.0018109) | 2.94427 ± 0.0894238 (W 0.0793887) | - | 🔵 colmat 7.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 5.13103 ± 0.0122673 (W 0.0320342) | 58.1063 ± 0.645085 (W 1.70546) | - | 🔵 colmat 11.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.63747 ± 0.0183474 (W 0.0152346) | 9.94181 ± 2.04024 (W 0.14481) | - | 🔵 colmat 2.73× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.370318 ± 0.00391611 (W 0.00185482) | 0.67088 ± 0.0104525 (W 0.00636393) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021609 ± 7.42765e-05 (W 0.000122777) | 0.063208 ± 0.00134753 (W 0.0029683) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.014069 ± 0.000150533 (W 0.000145614) | 0.057008 ± 0.02897 (W 0.00226979) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.066668 ± 0.000672483 (W 0.00066081) | 0.333649 ± 0.00543535 (W 0.00498104) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.053349 ± 8.28674e-05 (W 0.000121203) | 0.296761 ± 0.00502391 (W 0.0056698) | - | 🔵 colmat 5.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.125226 ± 0.00178023 (W 0.000642502) | 0.686888 ± 0.0245333 (W 0.00818145) | - | 🔵 colmat 5.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.136225 ± 0.000920516 (W 0.000984958) | 0.62065 ± 0.0195578 (W 0.00809226) | - | 🔵 colmat 4.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.237893 ± 0.00125901 (W 0.00231422) | 1.07945 ± 0.0187125 (W 0.0109568) | - | 🔵 colmat 4.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.267601 ± 0.000842354 (W 0.00179411) | 0.95225 ± 0.0255344 (W 0.0123023) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.64281 ± 0.0016885 (W 0.0029351) | 3.76589 ± 0.0496899 (W 0.0318333) | - | 🔵 colmat 5.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.02334 ± 0.00625637 (W 0.00284876) | 3.07597 ± 0.012142 (W 0.0184851) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.30892 ± 0.043668 (W 0.00974209) | 18.6225 ± 0.353384 (W 0.329958) | - | 🔵 colmat 8.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.70081 ± 0.209038 (W 0.330281) | 11.3851 ± 1.6985 (W 0.494555) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.731657 ± 0.00516524 (W 0.0266104) | 3.19657 ± 0.102402 (W 0.0832547) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.695148 ± 0.00199796 (W 0.00362231) | 1.37479 ± 0.0298917 (W 0.0184959) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.68219 ± 0.196581 (W 0.689679) | 68.3334 ± 5.83509 (W 2.34648) | - | 🔵 colmat 7.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 11.7116 ± 0.00699416 (W 0.0406463) | 30.0046 ± 2.27127 (W 1.15948) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.84107 ± 0.68289 (W 0.021308) | 7.99965 ± 0.144273 (W 0.297087) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.07866 ± 0.0222223 (W 0.329227) | 18.2712 ± 15.4972 (W 2.87264) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.384418 ± 0.00450152 (W 0.00331389) | 0.699408 ± 0.00212062 (W 0.00723687) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.212754 ± 0.00787235 (W 0.00123271) | 0.594502 ± 0.00373172 (W 0.00771541) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039549 ± 4.6694e-05 (W 5.52829e-05) | 0.093647 ± 0.000262742 (W 0.000246536) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039988 ± 0.000329439 (W 0.000109559) | 0.093977 ± 0.000266333 (W 0.000292455) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145195 ± 0.000850753 (W 0.000138171) | 0.34251 ± 0.000837467 (W 0.00124702) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144875 ± 0.000561456 (W 0.000661125) | 0.342989 ± 0.000935324 (W 0.000997151) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.359319 ± 0.000666808 (W 0.00159254) | 0.784586 ± 0.00347422 (W 0.000894451) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.365688 ± 0.00118267 (W 0.00151925) | 0.782506 ± 0.00132827 (W 0.00103419) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.689229 ± 0.00154973 (W 0.00147077) | 1.45058 ± 0.00602846 (W 0.0118919) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.691758 ± 0.00148291 (W 0.00431433) | 1.46386 ± 0.00855397 (W 0.00699383) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.1055 ± 0.00610066 (W 0.00608722) | 7.89442 ± 0.0403692 (W 0.0244725) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.11278 ± 0.00405032 (W 0.00588042) | 7.9103 ± 0.0225191 (W 0.0179169) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 15.1179 ± 0.0577396 (W 0.154196) | 33.6685 ± 0.135363 (W 0.408973) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 15.1061 ± 0.0382277 (W 0.044533) | 33.7394 ± 0.858858 (W 0.700102) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.606271 ± 0.000947963 (W 0.00197045) | 1.6134 ± 0.0159412 (W 0.00727168) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.603871 ± 0.000769437 (W 0.00292133) | 1.62074 ± 0.00670994 (W 0.0145195) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.9477 ± 0.0297504 (W 0.0123438) | 28.1479 ± 0.0154186 (W 0.925799) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.9444 ± 0.0845867 (W 0.0687695) | 27.9142 ± 0.208193 (W 0.332333) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.66639 ± 0.0461941 (W 0.0197242) | 23.9237 ± 0.227474 (W 1.41537) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.5991 ± 0.391461 (W 0.0186031) | 23.8023 ± 0.173916 (W 1.46903) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.562233 ± 0.00272653 (W 0.00186357) | 1.57776 ± 0.018656 (W 0.010124) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.563322 ± 0.00204919 (W 0.00255915) | 1.60755 ± 0.106386 (W 0.0503812) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095117 ± 0.000512933 (W 0.000155338) | 0.120987 ± 0.000113359 (W 0.000860196) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096007 ± 0.000136504 (W 0.000257391) | 0.122936 ± 0.00189634 (W 0.000838493) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.332349 ± 0.00118179 (W 0.00187232) | 0.62423 ± 0.00157576 (W 0.0023099) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33457 ± 0.000695138 (W 0.0021179) | 0.62852 ± 0.00159299 (W 0.0034409) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.673549 ± 0.00291001 (W 0.00192802) | 1.49949 ± 0.00287771 (W 0.0043479) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.674099 ± 0.0025146 (W 0.00276498) | 1.50429 ± 0.0103188 (W 0.00324026) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.21257 ± 0.00394691 (W 0.00419935) | 2.18278 ± 0.0531652 (W 0.0400849) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.20834 ± 0.00164366 (W 0.00433164) | 2.13917 ± 0.114816 (W 0.0519394) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1` | 4.6229 ± 0.0142394 (W 0.0120504) | 10.4232 ± 0.0427538 (W 0.0859547) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.64585 ± 0.0314693 (W 0.256699) | 10.5233 ± 0.0967303 (W 0.177186) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 19.7294 ± 0.0510368 (W 0.131939) | 44.1429 ± 1.50734 (W 0.85234) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 19.8468 ± 0.817444 (W 0.219434) | 44.9558 ± 0.863774 (W 1.22321) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.841684 ± 0.00385946 (W 0.00354463) | 2.07668 ± 0.0310647 (W 0.0119094) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.870773 ± 0.00291129 (W 0.00656592) | 2.11579 ± 0.00247089 (W 0.0089506) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.5094 ± 0.0774566 (W 0.075232) | 37.3908 ± 0.241133 (W 0.943342) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.6715 ± 0.245828 (W 0.135411) | 37.5031 ± 0.158483 (W 3.26508) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 12.4175 ± 0.00983252 (W 0.0631324) | 34.24 ± 0.249696 (W 1.67828) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 12.6386 ± 0.113836 (W 0.480597) | 34.1101 ± 0.170708 (W 1.79695) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.821344 ± 0.00609886 (W 0.00194954) | 2.04634 ± 0.00267983 (W 0.0144597) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.837034 ± 0.00474813 (W 0.00386246) | 2.08415 ± 0.014729 (W 0.039302) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.044498 ± 0.000123977 (W 0.000212686) | 0.075888 ± 0.000429302 (W 0.000964436) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.044239 ± 3.01164e-05 (W 0.000246535) | 0.075638 ± 0.00021 (W 0.0012712) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.131376 ± 0.0178535 (W 0.0016834) | 0.329829 ± 0.000742913 (W 0.00214496) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1 [api-inclusive]` | 0.141865 ± 0.000872709 (W 0.00335429) | 0.332149 ± 0.00152123 (W 0.00202298) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.245653 ± 0.000407959 (W 0.00201289) | 0.810384 ± 0.00277418 (W 0.00298434) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.246652 ± 0.00160184 (W 0.00158449) | 0.815185 ± 0.00284762 (W 0.00320181) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.411647 ± 0.00268284 (W 0.00237435) | 1.53836 ± 4.48706 (W 0.00863639) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 0.412597 ± 0.00303071 (W 0.00223637) | 1.553 ± 0.0107658 (W 0.00830191) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.42294 ± 0.0112141 (W 0.00598576) | 4.91777 ± 0.0610074 (W 0.18394) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.43929 ± 0.0109292 (W 0.0684397) | 5.05087 ± 0.106253 (W 0.17824) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.45718 ± 0.131793 (W 0.0222719) | 19.5471 ± 0.259759 (W 0.196182) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.4671 ± 0.00848815 (W 0.0164336) | 19.7693 ± 0.192137 (W 0.271875) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.189014 ± 0.000217332 (W 0.00086032) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.94349 ± 0.00177952 (W 0.00109357) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.21829 ± 0.0154448 (W 0.00734724) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.40784 ± 0.00916026 (W 0.00468765) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 24.0006 ± 0.0798636 (W 0.158097) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 158.844 ± 1.63663 (W 0.968323) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00551 ± 9.0185e-05 (W 0.000179311) | 0.005429 ± 0.000306529 (W 0.000433138) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00553 ± 0.000142945 (W 8.94774e-05) | 0.00501 ± 0.000380605 (W 0.000421817) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.011699 ± 0.000186388 (W 0.000330126) | 0.020949 ± 0.000517301 (W 0.00447226) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.011509 ± 0.000225462 (W 0.000336301) | 0.018569 ± 0.0019255 (W 0.0028153) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.028499 ± 0.0002005 (W 0.000713962) | 0.062828 ± 0.00306865 (W 0.00355652) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.029039 ± 9.71253e-05 (W 0.000488139) | 0.060389 ± 0.00179719 (W 0.00627696) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.040069 ± 0.000160104 (W 0.000476057) | 0.091298 ± 0.000938174 (W 0.0039999) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.040529 ± 0.000178979 (W 0.000565786) | 0.095747 ± 0.00586462 (W 0.00472651) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.131416 ± 0.00137522 (W 0.00162704) | 0.496144 ± 0.16648 (W 0.129404) | - | 🔵 colmat 3.78× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.133146 ± 0.000134536 (W 0.00156286) | 0.524393 ± 0.0143659 (W 0.0453675) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.65027 ± 0.00458967 (W 0.172763) | 1.64617 ± 0.0369518 (W 0.134088) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.65138 ± 0.00455745 (W 0.00520161) | 1.6083 ± 0.0337857 (W 0.0630948) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.093487 ± 0.00075162 (W 0.00242578) | 0.096807 ± 0.0022359 (W 0.00540218) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.093897 ± 0.00181249 (W 0.00596015) | 0.101617 ± 0.00239031 (W 0.00440476) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.81132 ± 0.00684962 (W 0.120329) | 3.63281 ± 0.209496 (W 0.423741) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.82197 ± 0.0130902 (W 0.0478086) | 3.86664 ± 0.0960193 (W 0.226207) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00378 ± 1.52753e-05 (W 2.91548e-05) | 0.00395 ± 3.51188e-05 (W 4.219e-05) | 0.006979 ± 1.47309e-05 (W 7.58301e-05) | · | 🔵 colmat 1.85× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00473 ± 6.02771e-05 (W 5.63915e-05) | 0.004849 ± 2.66521e-05 (W 3.34544e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01459 ± 0.000133167 (W 0.000169854) | 0.01879 ± 0.00404892 (W 0.00269362) | 0.022709 ± 0.000111355 (W 0.000118601) | · | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016569 ± 0.000136737 (W 0.000133193) | 0.0227 ± 0.00271562 (W 0.00351015) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027769 ± 0.000285832 (W 0.000214872) | 0.048809 ± 0.00539219 (W 0.00508013) | 0.050779 ± 0.000369514 (W 0.000119542) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.039448 ± 0.000207357 (W 0.00135141) | 0.060549 ± 0.00468317 (W 0.00608006) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050488 ± 0.000153646 (W 0.000361604) | 0.086328 ± 0.00797989 (W 0.00792665) | 0.092698 ± 0.000125367 (W 0.0010997) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.086128 ± 0.000467772 (W 0.000381889) | 0.104987 ± 0.0110678 (W 0.01167) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.204843 ± 0.00124228 (W 0.00106594) | 0.521364 ± 0.0273782 (W 0.0283727) | 0.273792 ± 0.00452267 (W 0.0029062) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.435377 ± 0.00150439 (W 0.00205186) | 0.591251 ± 0.0239392 (W 0.0351026) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.846004 ± 0.00362333 (W 0.00575122) | 2.56426 ± 0.0142049 (W 0.0605388) | 0.93453 ± 0.00847661 (W 0.00931081) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.82954 ± 0.0106201 (W 0.00692417) | 2.83007 ± 0.048443 (W 0.052165) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.126206 ± 0.00221618 (W 0.000574931) | 0.273541 ± 0.00235776 (W 0.00508245) | 0.164425 ± 0.00148438 (W 0.000952932) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.151605 ± 0.00101926 (W 0.000938669) | 0.32747 ± 0.00834995 (W 0.0327101) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.87786 ± 0.0110047 (W 0.00778878) | 4.07849 ± 0.240929 (W 0.0285757) | 1.47139 ± 0.0203469 (W 0.00479836) | 🔵 colmat 2.17× faster than `faer` | 🔴 colmat 1.28× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.81442 ± 0.00601721 (W 0.00649034) | 5.09262 ± 0.381251 (W 0.0249118) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.62531 ± 0.0227995 (W 0.00241856) | 1.72104 ± 0.084477 (W 0.124117) | 1.33276 ± 0.00496899 (W 0.00623823) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.0758 ± 0.0135881 (W 0.00449373) | 2.57793 ± 0.0244105 (W 0.103226) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.045888 ± 0.00216622 (W 0.00116072) | 0.096687 ± 0.0073899 (W 0.00880618) | 0.110786 ± 0.00540151 (W 0.00617991) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.075168 ± 0.000905338 (W 0.000646862) | 0.144725 ± 0.00330062 (W 0.00939698) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00652 ± 8.05005e-05 (W 1.87136e-05) | 0.00599 ± 5.68624e-05 (W 1.9804e-05) | 0.01665 ± 4.68722e-05 (W 8.50488e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00756 ± 5.7735e-05 (W 5.02514e-05) | 0.00696 ± 0.00011 (W 3.14038e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029689 ± 0.00018037 (W 5.86106e-05) | 0.030049 ± 0.000131493 (W 6.96419e-05) | 0.128216 ± 9.16515e-05 (W 0.000894444) | · | 🔵 colmat 4.32× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031619 ± 0.000415812 (W 7.63544e-05) | 0.030629 ± 0.00015695 (W 6.16441e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.102367 ± 0.000449592 (W 0.00038219) | 0.086228 ± 0.000293854 (W 0.000126619) | 0.431997 ± 0.000368411 (W 0.0016352) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 4.22× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.113316 ± 0.000372801 (W 0.00141312) | 0.088317 ± 0.000470319 (W 0.000630457) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.199684 ± 0.016755 (W 0.00208187) | 0.212623 ± 0.00025036 (W 0.00133898) | 1.03747 ± 0.000361663 (W 0.000941526) | · | 🔵 colmat 5.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.194634 ± 0.00163479 (W 0.0013081) | 0.191444 ± 0.00112 (W 0.00119655) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.739447 ± 0.0018959 (W 0.00198871) | 1.94053 ± 0.0108866 (W 0.00884195) | 8.83481 ± 0.0313095 (W 0.0128594) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 11.95× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.878063 ± 0.00157223 (W 0.00357158) | 1.74198 ± 0.00397277 (W 0.0051766) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.34517 ± 0.00964588 (W 0.00597999) | 11.2536 ± 0.201427 (W 0.272788) | 70.8089 ± 0.13958 (W 0.0574831) | 🔵 colmat 3.36× faster than `faer` | 🔵 colmat 21.17× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.04486 ± 0.0260273 (W 0.0107913) | 10.4343 ± 0.12851 (W 0.103368) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.274431 ± 0.00264179 (W 0.00269173) | 0.531643 ± 0.00247759 (W 0.00262739) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.291891 ± 0.00119411 (W 0.00142119) | 0.484655 ± 0.00337539 (W 0.00243728) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.05425 ± 0.0255917 (W 0.0192596) | 7.53737 ± 0.0637492 (W 0.027337) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.86724 ± 0.0220897 (W 0.0186418) | 8.18618 ± 0.227513 (W 0.0528609) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.72831 ± 0.00816074 (W 0.223796) | 19.6777 ± 0.151042 (W 0.818539) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.94805 ± 0.0270495 (W 0.0188553) | 18.4109 ± 0.0851449 (W 0.174121) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.3274 ± 0.0210761 (W 0.00238855) | 0.758435 ± 0.00563851 (W 0.00198554) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31907 ± 0.00180203 (W 0.00189676) | 0.686058 ± 0.0111232 (W 0.0025849) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00166 ± 3.4641e-05 (W 1.22474e-05) | 0.0017 ± 0.000142244 (W 1.94936e-05) | 0.002 ± 1e-05 (W 5.17687e-05) | · | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00211 ± 2.5697e-05 (W 4.85304e-05) | 0.00211 ± 6.08276e-06 (W 3.36333e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00624 ± 0.0002974 (W 3.37964e-05) | 0.010219 ± 0.000796166 (W 3.73269e-05) | 0.00804 ± 2.5632e-05 (W 5.1672e-05) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00749 ± 7.50555e-05 (W 4.11971e-05) | 0.01135 ± 0.000832346 (W 3.38408e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.015469 ± 9.23418e-05 (W 0.000143921) | 0.027669 ± 0.00268217 (W 0.00189515) | 0.022599 ± 0.000800131 (W 0.000124359) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01783 ± 2.3388e-05 (W 9.05003e-05) | 0.031239 ± 0.00118509 (W 0.00247123) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.024449 ± 0.00010583 (W 0.000108426) | 0.044959 ± 0.00460905 (W 0.00466505) | 0.058068 ± 0.000235018 (W 0.000922785) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.030829 ± 8.5049e-05 (W 0.000161307) | 0.052979 ± 0.0056919 (W 0.00449795) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.085948 ± 0.000432597 (W 0.000812993) | 0.186294 ± 0.0140471 (W 0.0134538) | 0.298031 ± 0.0109842 (W 0.0332922) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.114097 ± 0.000769688 (W 0.000718112) | 0.223143 ± 0.00696152 (W 0.00895663) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.31709 ± 0.00180233 (W 0.00387889) | 0.901552 ± 0.00832539 (W 0.0151038) | 0.923581 ± 0.0222599 (W 0.0758675) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.454246 ± 0.0013739 (W 0.00199456) | 1.10056 ± 0.011505 (W 0.0257356) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00059 ± 1.1547e-05 (W 4.06202e-05) | 0.00051 ± 1e-05 (W 3.20936e-05) | 0.00033 ± 5.7735e-06 (W 2.68328e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.79× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001319 ± 1.51767e-05 (W 3.97014e-05) | 0.00122 ± 5.7735e-06 (W 2.28035e-05) | 0.00069 ± 5.7735e-06 (W 1.73205e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.91× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00203 ± 5.68624e-05 (W 2.04939e-05) | 0.00189 ± 1.73205e-05 (W 2.04939e-05) | 0.00115 ± 0 (W 1.54013e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.79 of the difference) | 🔴 colmat 1.77× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00338 ± 5.7735e-06 (W 8.75054e-05) | 0.00325 ± 3e-05 (W 5.09902e-05) | 0.00172 ± 5.7735e-06 (W 2.17071e-05) | · | 🔴 colmat 1.97× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.008579 ± 3.55949e-05 (W 0.000109153) | 0.00824 ± 5.50757e-05 (W 4.11849e-05) | 0.00501 ± 1.09697e-05 (W 1.30384e-05) | · | 🔴 colmat 1.71× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02295 ± 0.000532116 (W 0.00104449) | 0.027419 ± 0.000596322 (W 0.000546278) | 0.020659 ± 0.000104644 (W 0.000163729) | 🔵 colmat 1.19× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00449 ± 1.52753e-05 (W 2.09093e-05) | 0.00427 ± 3.4641e-05 (W 4.91935e-05) | 0.00694 ± 7.19745e-05 (W 6.44919e-05) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00554 ± 2e-05 (W 5.02812e-05) | 0.00533 ± 7.2111e-05 (W 4.32805e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01559 ± 0.000105357 (W 6.88934e-05) | 0.01931 ± 0.0887338 (W 0.00212501) | 0.022299 ± 0.000138264 (W 7.86022e-05) | · | 🔵 colmat 1.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01746 ± 0.000137961 (W 7.59098e-05) | 0.023209 ± 0.00346766 (W 0.00392707) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029689 ± 0.000142244 (W 0.000128725) | 0.043109 ± 0.00420499 (W 0.003379) | 0.049688 ± 0.000181191 (W 0.000158188) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.034159 ± 0.00010583 (W 0.000138623) | 0.059488 ± 0.00269671 (W 0.00578056) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.050639 ± 0.00043542 (W 0.000275284) | 0.099007 ± 0.00616787 (W 0.00945437) | 0.091637 ± 0.00023094 (W 0.000123082) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.057668 ± 0.000247588 (W 0.000386834) | 0.094637 ± 0.0140959 (W 0.0128947) | - | 🔵 colmat 1.64× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.185634 ± 0.00115678 (W 0.00112584) | 0.418187 ± 0.0214816 (W 0.0203382) | 0.266902 ± 0.000820183 (W 0.00307742) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.437996 ± 0.000848705 (W 0.00296759) | 0.508894 ± 0.0238807 (W 0.0236593) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.696199 ± 0.00221136 (W 0.00245528) | 2.08311 ± 0.0739037 (W 0.0613164) | 0.935091 ± 0.00322754 (W 0.00788752) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.76948 ± 0.000682459 (W 0.00455293) | 2.58489 ± 0.0898085 (W 0.0811162) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00577 ± 0.000106927 (W 3.69486e-05) | 0.045869 ± 0.00221088 (W 0.00200007) | 0.007119 ± 9.06661e-05 (W 4.78769e-05) | 🔵 colmat 7.95× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02098 ± 0.000107643 (W 3.78972e-05) | 0.248612 ± 0.00308395 (W 0.00486801) | 0.035589 ± 2.47049e-05 (W 9.57601e-05) | 🔵 colmat 11.85× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.052168 ± 0.000621072 (W 7.79179e-05) | 0.483505 ± 0.0112309 (W 0.00461064) | 0.110536 ± 0.000496837 (W 0.00111799) | 🔵 colmat 9.27× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107587 ± 0.00014121 (W 0.00029749) | 0.701078 ± 0.0135643 (W 0.00823795) | 0.121126 ± 0.0026411 (W 0.00308327) | 🔵 colmat 6.52× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.414217 ± 0.000346987 (W 0.00357004) | 2.07133 ± 0.0723715 (W 0.0268288) | 0.337539 ± 0.00101635 (W 0.00594168) | 🔵 colmat 5.00× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n512/b1` | 1.3477 ± 0.0124471 (W 0.00501463) | 5.79313 ± 0.241157 (W 0.0902764) | 1.48247 ± 0.0780543 (W 0.00938597) | 🔵 colmat 4.30× faster than `faer` | · | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.324769 ± 0.0012845 (W 0.00149931) | 1.11092 ± 0.135284 (W 0.0138918) | 0.235293 ± 0.00315392 (W 0.00498927) | 🔵 colmat 3.42× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/4096x256/b1` | 4.71371 ± 0.0400764 (W 0.331116) | 14.9254 ± 0.293478 (W 0.90194) | 3.24759 ± 0.021809 (W 0.0761933) | 🔵 colmat 3.17× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.60445 ± 0.00270129 (W 0.00563433) | 4.59455 ± 0.0980246 (W 0.0812523) | 1.98138 ± 0.00485788 (W 0.0124179) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.116576 ± 5.02693e-05 (W 0.000812565) | 0.410677 ± 0.0146886 (W 0.00541272) | 0.103866 ± 0.00340728 (W 0.00489178) | 🔵 colmat 3.52× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01113 ± 3.49333e-05 (W 5.21565e-05) | 0.056009 ± 0.000580181 (W 0.00173234) | 0.01409 ± 6.30106e-05 (W 0.000173612) | 🔵 colmat 5.03× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01302 ± 0.000106522 (W 0.000136782) | 0.056068 ± 0.00090185 (W 0.00174282) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.044718 ± 0.000147807 (W 0.000139908) | 0.279731 ± 0.00133907 (W 0.00519196) | 0.059968 ± 0.000412836 (W 0.000420501) | 🔵 colmat 6.26× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.049368 ± 0.000734189 (W 0.000122545) | 0.280561 ± 0.00257971 (W 0.00441161) | - | 🔵 colmat 5.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.097137 ± 0.000585349 (W 0.00131717) | 0.585472 ± 0.0085196 (W 0.00605752) | 0.158165 ± 0.00108738 (W 0.00138458) | 🔵 colmat 6.03× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.128416 ± 0.000829237 (W 0.000986849) | 0.62376 ± 0.00499239 (W 0.0119562) | - | 🔵 colmat 4.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.183864 ± 0.00120625 (W 0.00124922) | 0.837414 ± 0.00555179 (W 0.00970296) | 0.192114 ± 0.00253935 (W 0.00616956) | 🔵 colmat 4.55× faster than `faer` | · |  |
| `qr/n128/b1 [api-inclusive]` | 0.252522 ± 0.00179106 (W 0.00163538) | 0.94513 ± 0.00963491 (W 0.0108878) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.567622 ± 0.00277728 (W 0.00346885) | 2.5987 ± 0.0465235 (W 0.0245672) | 0.572952 ± 0.00422672 (W 0.00839414) | 🔵 colmat 4.58× faster than `faer` | · |  |
| `qr/n256/b1 [api-inclusive]` | 0.983619 ± 0.00338851 (W 0.00576528) | 2.78251 ± 0.137113 (W 0.0274394) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.92541 ± 0.00744366 (W 0.00231225) | 8.71055 ± 0.614268 (W 0.0671756) | 2.77882 ± 0.0231704 (W 0.189112) | 🔵 colmat 4.52× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 3.46806 ± 0.0256797 (W 0.0416274) | 9.27991 ± 0.061103 (W 0.24952) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.402487 ± 0.00347594 (W 0.0024938) | 1.23993 ± 0.0224573 (W 0.0119607) | 0.345189 ± 0.00237367 (W 0.0036292) | 🔵 colmat 3.08× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.64671 ± 0.00195638 (W 0.00417292) | 1.33563 ± 0.018526 (W 0.0195071) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.43142 ± 0.152903 (W 0.730924) | 20.6204 ± 0.179502 (W 0.335154) | 7.17726 ± 0.0833802 (W 0.125357) | 🔵 colmat 3.21× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` (marginal: spread 0.98 of the difference) |  |
| `qr/4096x256/b1 [api-inclusive]` | 10.3362 ± 0.0155363 (W 0.0388237) | 24.2274 ± 0.829003 (W 1.18454) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.7407 ± 0.0156888 (W 0.00751758) | 5.16951 ± 0.105663 (W 0.152516) | 2.21766 ± 0.00898336 (W 0.0130381) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.44968 ± 0.000930505 (W 0.0040257) | 6.14398 ± 0.0725384 (W 0.0981235) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.131186 ± 0.0026671 (W 0.000911082) | 0.436646 ± 0.00241243 (W 0.0095488) | 0.134796 ± 0.00648338 (W 0.00514582) | 🔵 colmat 3.33× faster than `faer` | · | `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.179144 ± 0.00199534 (W 0.00129405) | 0.496294 ± 0.00901087 (W 0.00704785) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039739 ± 0.000137477 (W 6.53781e-05) | 0.094927 ± 0.000260832 (W 0.000266796) | 0.037109 ± 0.000118462 (W 0.00246633) | 🔵 colmat 2.39× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` (marginal: spread 0.94 of the difference) |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039789 ± 0.000145717 (W 0.000136067) | 0.094847 ± 0.00018735 (W 0.000260806) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146406 ± 0.000906626 (W 0.000170811) | 0.355179 ± 0.00154197 (W 0.00128408) | 0.177895 ± 0.000104532 (W 0.000918223) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146715 ± 0.000316596 (W 0.000271152) | 0.356569 ± 0.000901795 (W 0.00100076) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.364218 ± 0.00162543 (W 0.00170441) | 0.791085 ± 0.00104935 (W 0.000860854) | 0.410517 ± 0.00198643 (W 0.0014163) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.372369 ± 0.00106578 (W 0.00150114) | 0.783956 ± 0.00221413 (W 0.00114979) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.676698 ± 0.00141338 (W 0.00203071) | 1.40547 ± 0.00770372 (W 0.00537338) | 0.773296 ± 0.00129002 (W 0.00383604) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.679768 ± 0.00157157 (W 0.00281318) | 1.43578 ± 0.0117706 (W 0.0370715) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.05812 ± 0.007171 (W 0.00934311) | 7.80052 ± 0.0196304 (W 0.0434964) | 4.16833 ± 0.00648341 (W 0.00885567) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.04606 ± 0.00407115 (W 0.0037304) | 7.80073 ± 0.0186157 (W 0.0208357) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.1836 ± 0.279839 (W 0.0150923) | 32.3206 ± 0.16908 (W 1.1221) | 17.0374 ± 0.131686 (W 0.118787) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 13.1131 ± 0.092712 (W 0.033317) | 32.599 ± 0.272144 (W 0.610455) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.560372 ± 0.000638931 (W 0.00121409) | 1.5902 ± 0.0410459 (W 0.0149088) | 0.560252 ± 0.00303875 (W 0.00596091) | 🔵 colmat 2.84× faster than `faer` | · |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.561482 ± 0.000601781 (W 0.00268186) | 1.59644 ± 0.00732521 (W 0.0942502) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 9.58231 ± 0.0358212 (W 0.102723) | 23.9948 ± 0.145125 (W 0.223687) | 9.8091 ± 0.0496333 (W 0.0994527) | 🔵 colmat 2.50× faster than `faer` | · |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.79439 ± 12.9922 (W 0.296295) | 23.6214 ± 0.0723423 (W 1.51936) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.8713 ± 0.0261 (W 0.0381652) | 27.8704 ± 0.326875 (W 1.80201) | 56.5812 ± 5.895 (W 1.91064) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 4.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.8271 ± 0.254224 (W 0.0432924) | 27.8608 ± 0.0895998 (W 0.305645) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.600631 ± 0.00243315 (W 0.001514) | 1.59258 ± 0.0817604 (W 0.0157633) | 1.68453 ± 0.00717891 (W 0.00379049) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.601621 ± 0.00253385 (W 0.000831883) | 1.59587 ± 0.0149342 (W 0.00723234) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096217 ± 0.00787312 (W 0.000218704) | 0.124426 ± 0.00620909 (W 0.000310822) | 0.137666 ± 0.00117855 (W 0.000796983) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097127 ± 0.00206786 (W 0.000158997) | 0.123036 ± 0.000330051 (W 0.000898872) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.33117 ± 0.00107492 (W 0.00277432) | 0.64934 ± 0.000795343 (W 0.00351965) | 0.547063 ± 0.00506871 (W 0.0670915) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33349 ± 0.000908838 (W 0.00176751) | 0.65563 ± 0.00165756 (W 0.00347736) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.677598 ± 0.00170476 (W 0.00225357) | 1.50116 ± 0.0549263 (W 0.0124839) | 1.06666 ± 0.00469012 (W 0.00488072) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 0.679158 ± 0.00139392 (W 0.00202752) | 1.5006 ± 0.00837644 (W 0.00503633) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.19151 ± 0.00167541 (W 0.00454705) | 2.08493 ± 0.0580099 (W 0.0502826) | 1.94068 ± 0.00476082 (W 0.00394229) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.18907 ± 0.00170838 (W 0.00355845) | 2.08239 ± 0.0037861 (W 0.0191297) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.5863 ± 0.00466489 (W 0.0195458) | 10.4409 ± 0.00799819 (W 0.657681) | 8.5173 ± 0.0832752 (W 0.0240428) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.60879 ± 0.00615708 (W 0.0060632) | 10.4598 ± 0.077179 (W 0.0649704) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.0386 ± 0.0568155 (W 0.0338274) | 41.6531 ± 0.201164 (W 1.51139) | 39.0229 ± 0.0702261 (W 1.14052) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 18.0047 ± 0.0284399 (W 0.017325) | 42.6284 ± 0.375189 (W 1.28895) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.824784 ± 0.00112307 (W 0.00608896) | 2.06256 ± 0.261728 (W 0.0276251) | 1.33265 ± 0.00992663 (W 0.0347943) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.835844 ± 0.00139309 (W 0.0066001) | 2.08041 ± 0.0190842 (W 0.018627) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 12.4282 ± 0.0126227 (W 0.028849) | 34.0162 ± 0.203974 (W 0.54007) | 22.2748 ± 0.209477 (W 0.131464) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 12.696 ± 0.0402129 (W 0.0432368) | 34.0576 ± 0.373878 (W 1.80008) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.4696 ± 0.0306707 (W 0.0670672) | 37.4589 ± 0.220827 (W 0.903609) | 68.6667 ± 1.17708 (W 2.90599) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 4.44× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.6998 ± 0.184311 (W 0.569279) | 38.1891 ± 1.42107 (W 0.872434) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.848173 ± 0.000126176 (W 0.00726802) | 2.08268 ± 0.030024 (W 0.0158655) | 2.60733 ± 0.0168299 (W 0.0192824) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 3.07× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.863133 ± 0.00115508 (W 0.00734351) | 2.1159 ± 0.0234644 (W 0.013182) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.044088 ± 0.000689432 (W 0.000364942) | 0.075498 ± 0.000173494 (W 0.000704161) | 0.076898 ± 0.000627644 (W 0.000674029) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.044718 ± 0.00152582 (W 0.000470112) | 0.075488 ± 0.000270075 (W 0.00105235) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1` | 0.129556 ± 0.000812055 (W 0.000761728) | 0.32893 ± 0.000420159 (W 0.00225241) | 0.197054 ± 0.00185058 (W 0.00342888) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.141276 ± 0.000368646 (W 0.00356641) | 0.33294 ± 0.00210742 (W 0.00196934) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.242983 ± 0.00163409 (W 0.00145728) | 0.810984 ± 0.00280089 (W 0.00482994) | 0.494624 ± 0.00517635 (W 0.0062793) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.244292 ± 0.00143351 (W 0.00169991) | 0.817164 ± 0.0207681 (W 0.0897884) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.407227 ± 0.00378909 (W 0.00352908) | 1.52881 ± 0.0046722 (W 0.00435426) | 0.932271 ± 0.00267588 (W 0.00937694) | 🔵 colmat 3.75× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.411167 ± 0.00213079 (W 0.00220944) | 1.54351 ± 0.00191799 (W 0.0130239) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.33335 ± 0.00511663 (W 0.00469637) | 5.03786 ± 0.14403 (W 0.121618) | 3.34718 ± 0.00671647 (W 0.0266785) | 🔵 colmat 3.78× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 1.35821 ± 0.00788342 (W 0.00578996) | 5.02625 ± 0.0281644 (W 0.167405) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.12388 ± 0.0258021 (W 0.0124621) | 18.5018 ± 0.0642448 (W 0.528855) | 10.9147 ± 0.042853 (W 0.128345) | 🔵 colmat 3.61× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 5.12881 ± 0.0292561 (W 0.0148122) | 18.9074 ± 0.115638 (W 0.189738) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.203204 ± 0.000703243 (W 0.000891285) | - | 0.206614 ± 0.00042501 (W 0.000736888) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.932791 ± 0.00200001 (W 0.00277581) | - | 1.19732 ± 0.0014556 (W 0.00147394) | - | 🔵 colmat 1.28× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.04827 ± 0.00245476 (W 0.00534397) | - | 3.606 ± 0.00365718 (W 0.00596326) | - | 🔵 colmat 1.18× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.24654 ± 0.00923486 (W 0.00329318) | - | 7.71937 ± 0.0282274 (W 0.0143603) | - | 🔵 colmat 1.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 23.4774 ± 0.0591806 (W 0.140931) | - | 33.1412 ± 0.0886028 (W 2.15332) | - | 🔵 colmat 1.41× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 157.962 ± 1.12602 (W 0.305488) | - | 335.338 ± 0.329902 (W 1.43902) | - | 🔵 colmat 2.12× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00507 ± 5.50757e-05 (W 5.78792e-05) | 0.00462 ± 0.000536936 (W 0.000528912) | 0.069547 ± 0.00153882 (W 0.00247944) | · | 🔵 colmat 13.72× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00505 ± 3e-05 (W 8.67179e-05) | 0.00505 ± 0.000136077 (W 0.000390303) | 0.00769 ± 0.000172143 (W 1.7841e-05) | · | 🔵 colmat 1.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.010089 ± 0.000126532 (W 0.000180295) | 0.02019 ± 0.00156394 (W 0.00253127) | 0.101477 ± 0.00240367 (W 0.00276458) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 10.06× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01013 ± 8.88819e-05 (W 0.000139994) | 0.019799 ± 0.00258774 (W 0.00350748) | 0.023599 ± 0.000581979 (W 0.000842599) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.024469 ± 0.000119304 (W 0.000425904) | 0.058138 ± 0.000712835 (W 0.00271374) | 0.187554 ± 0.00108556 (W 0.00305285) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 7.66× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.025789 ± 0.000192632 (W 0.000345586) | 0.060039 ± 0.00117191 (W 0.00311477) | 0.037399 ± 0.000640859 (W 0.0015777) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.034898 ± 0.000430438 (W 0.000476426) | 0.094297 ± 0.0064129 (W 0.00600482) | 0.369269 ± 0.00412535 (W 0.00831737) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 10.58× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.035179 ± 0.000151767 (W 0.000573742) | 0.095107 ± 0.00241945 (W 0.00905581) | 0.069798 ± 0.00977018 (W 0.0012799) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.129576 ± 0.00204003 (W 0.00122751) | 0.474805 ± 0.0193864 (W 0.0640893) | 1.23631 ± 0.00903933 (W 0.00920035) | 🔵 colmat 3.66× faster than `faer` | 🔵 colmat 9.54× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.130206 ± 0.00147635 (W 0.000995048) | 0.456636 ± 0.0233613 (W 0.0273811) | 0.241343 ± 0.00180539 (W 0.0027909) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.643259 ± 0.00268387 (W 0.00465415) | 1.49548 ± 0.0819449 (W 0.0790931) | 9.13202 ± 0.0122926 (W 0.0757001) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 14.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.644989 ± 0.00301558 (W 0.00246446) | 1.56019 ± 0.0230297 (W 0.0896349) | 1.25963 ± 0.0373909 (W 0.006449) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066568 ± 0.00146124 (W 0.00127543) | 0.106017 ± 0.00243039 (W 0.00229731) | 0.300081 ± 0.00709873 (W 0.00618719) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 4.51× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.068218 ± 0.000653289 (W 0.00122453) | 0.107376 ± 0.00143501 (W 0.00318052) | 0.099417 ± 0.00142005 (W 0.00101262) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.63799 ± 0.0258579 (W 0.0706854) | 3.86719 ± 0.31279 (W 0.384952) | 4.76919 ± 2.22132 (W 0.16517) | 🔵 colmat 2.36× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.62783 ± 0.00414074 (W 0.0232323) | 3.733 ± 0.0671839 (W 0.45672) | 3.6556 ± 0.116167 (W 0.0069221) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.009349 ± 5.27289e-05 (W 4.63163e-05) | 0.0069 ± 1.52753e-05 (W 3.45427e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01092 ± 5.11892e-05 (W 7.08541e-05) | 0.007489 ± 8.63153e-05 (W 5.28886e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.038089 ± 0.0004795 (W 0.00037173) | 0.031619 ± 2.51661e-05 (W 0.000140212) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039279 ± 0.000181475 (W 0.000235521) | 0.030809 ± 7.50555e-05 (W 7.68115e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.080968 ± 0.000313449 (W 0.000832305) | 0.081218 ± 0.000675041 (W 0.000429089) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.120296 ± 0.00054026 (W 0.00108842) | 0.082437 ± 0.00176964 (W 0.0150787) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.163335 ± 0.00264687 (W 0.00316455) | 0.383758 ± 0.0019487 (W 0.00350032) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.236363 ± 0.000185257 (W 0.00231458) | 0.213493 ± 0.0293226 (W 0.0232234) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.572972 ± 0.0155116 (W 0.00362627) | 2.78383 ± 0.00353 (W 0.0236863) | - | 🔵 colmat 4.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.03098 ± 0.00151709 (W 0.00658812) | 1.50666 ± 0.0173315 (W 0.0540723) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.04391 ± 0.00196776 (W 0.00253269) | 9.75421 ± 0.130606 (W 0.188661) | - | 🔵 colmat 4.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.95368 ± 0.0127351 (W 0.00626083) | 5.72858 ± 0.00679161 (W 0.0473727) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.485465 ± 0.00222868 (W 0.00203467) | 1.03194 ± 0.0110318 (W 0.0146463) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.451606 ± 0.000114936 (W 0.0020664) | 0.539304 ± 0.00247767 (W 0.00482895) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.54113 ± 0.0212078 (W 0.0255913) | 41.5437 ± 0.252255 (W 0.642172) | - | 🔵 colmat 6.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.61882 ± 0.203722 (W 0.103031) | 16.5073 ± 0.0931845 (W 0.477998) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.11557 ± 0.0670117 (W 0.0056213) | 15.6627 ± 1.39977 (W 0.219525) | - | 🔵 colmat 7.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.73079 ± 0.0973621 (W 0.0938863) | 8.50192 ± 9.67581 (W 0.232534) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.134035 ± 0.000164621 (W 0.00129427) | 0.470806 ± 0.00831687 (W 0.00880676) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.203474 ± 0.00016773 (W 0.0015998) | 0.29692 ± 0.00723406 (W 0.00621534) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010099 ± 8.19776e-05 (W 4.58726e-05) | 0.00972 ± 0.000176163 (W 4.17636e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013219 ± 0.000101786 (W 8.60134e-05) | 0.01046 ± 4.52806e-05 (W 0.000102315) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.067318 ± 0.00037581 (W 0.00028413) | 0.059048 ± 0.000303699 (W 0.000292363) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.078378 ± 0.000277308 (W 0.000389545) | 0.060408 ± 0.000340196 (W 0.000222951) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.173624 ± 0.000528555 (W 0.00105538) | 0.173824 ± 0.000582437 (W 0.000746756) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.231852 ± 0.000832707 (W 0.00170676) | 0.175105 ± 0.00095645 (W 0.000679305) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.285391 ± 0.00204143 (W 0.00138701) | 0.544033 ± 0.00240226 (W 0.00251702) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.388827 ± 0.00260776 (W 0.00137932) | 0.510884 ± 0.00366667 (W 0.00444187) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.13156 ± 0.00716036 (W 0.00366922) | 4.41626 ± 0.0405034 (W 0.00561315) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.5235 ± 0.0112734 (W 0.00266955) | 4.13427 ± 0.0221512 (W 0.00934137) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.57392 ± 0.0744011 (W 0.100828) | 18.6334 ± 0.215723 (W 0.222993) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.10391 ± 0.0655084 (W 0.0145618) | 18.4947 ± 0.234032 (W 0.31293) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.63297 ± 0.00591307 (W 0.00224829) | 1.86911 ± 0.0158158 (W 0.0127325) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.583722 ± 0.00493146 (W 0.000982792) | 1.192 ± 0.00619153 (W 0.00303703) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.9572 ± 0.0094718 (W 0.110547) | 48.0115 ± 0.228428 (W 1.01737) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.221 ± 0.0423958 (W 1.24661) | 20.4191 ± 0.755081 (W 0.146518) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.87193 ± 0.0470663 (W 0.0299609) | 12.5508 ± 0.905119 (W 1.43608) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5431 ± 0.24399 (W 0.159781) | 38.003 ± 41.4786 (W 1.17646) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.402227 ± 0.00286534 (W 0.00476848) | 1.06886 ± 0.00981905 (W 0.00210313) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.478045 ± 0.0023547 (W 0.00249684) | 1.58148 ± 0.0291633 (W 0.00735701) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00426 ± 0.000751936 (W 2.55969e-05) | 0.00602 ± 2.08167e-05 (W 2.12415e-05) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003799 ± 4.90951e-05 (W 5.76992e-05) | 0.0035 ± 2.64575e-05 (W 2.60768e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.019149 ± 0.000157162 (W 0.000117419) | 0.046428 ± 9.16515e-05 (W 0.000177616) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018989 ± 9.50438e-06 (W 8.81436e-05) | 0.02046 ± 7e-05 (W 4.84489e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.046168 ± 0.000648056 (W 0.000252286) | 0.084417 ± 0.000635765 (W 0.00255521) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.046449 ± 3.72872e-05 (W 0.000186915) | 0.057498 ± 0.0029621 (W 0.00320741) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078967 ± 0.000786874 (W 0.000461593) | 0.170395 ± 0.0131252 (W 0.00552009) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.087377 ± 0.000168028 (W 0.000105291) | 0.112667 ± 0.000122231 (W 0.00547477) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.269101 ± 0.000895275 (W 0.00166777) | 0.859954 ± 0.00924121 (W 0.0671311) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.32839 ± 0.00396611 (W 0.00160919) | 0.591082 ± 0.0308466 (W 0.00910087) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.832424 ± 0.0270914 (W 0.00328666) | 2.40993 ± 0.143943 (W 0.0887575) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.34297 ± 0.00820349 (W 0.0207315) | 2.46717 ± 0.314458 (W 0.0675848) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00085 ± 5.7735e-06 (W 4.84582e-05) | 0.00072 ± 5.7735e-06 (W 2.19363e-05) | 0.00065 ± 5.7735e-06 (W 1.30384e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002 ± 1e-05 (W 4.39318e-05) | 0.00174 ± 1.1547e-05 (W 2.19089e-05) | 0.00166 ± 5.7735e-06 (W 1.73205e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0036 ± 1.1547e-05 (W 4.76445e-05) | 0.00318 ± 1.52753e-05 (W 3.04335e-05) | 0.00311 ± 1e-05 (W 1.73205e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00529 ± 5.50757e-05 (W 0.00015512) | 0.00477 ± 1.52753e-05 (W 3.40617e-05) | 0.00503 ± 1e-05 (W 1.64317e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.05× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.013809 ± 0.000107643 (W 8.65234e-05) | 0.01522 ± 9.60902e-05 (W 4.41848e-05) | 0.01731 ± 0.000311689 (W 7.87166e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.034599 ± 0.000400167 (W 0.000271054) | 0.042789 ± 0.00110937 (W 0.000491273) | 0.064188 ± 0.000195021 (W 0.001638) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00958 ± 1.73205e-05 (W 3.41658e-05) | 0.00764 ± 3e-05 (W 5.06577e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011969 ± 7.508e-05 (W 0.000146537) | 0.008359 ± 6.0803e-05 (W 5.29925e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033499 ± 0.000112694 (W 0.000242528) | 0.032759 ± 0.000110907 (W 0.000131849) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040529 ± 0.000160936 (W 0.000177647) | 0.032179 ± 0.00016773 (W 0.000185661) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.065448 ± 0.000285715 (W 0.000616174) | 0.081697 ± 0.00318162 (W 0.00964882) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.080227 ± 3.95011e-05 (W 0.000274203) | 0.083007 ± 0.000960417 (W 0.014176) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.123116 ± 0.00143092 (W 0.000803013) | 0.258333 ± 0.0039285 (W 0.00707987) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.153805 ± 0.00166224 (W 0.000857386) | 0.209563 ± 0.012122 (W 0.0254822) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.564012 ± 0.0145534 (W 0.00350114) | 2.12187 ± 0.0208721 (W 0.0248185) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.64999 ± 0.00261525 (W 0.00275085) | 1.29011 ± 0.0653404 (W 0.0353485) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.83645 ± 0.0480939 (W 0.0405444) | 8.19141 ± 0.0481419 (W 0.0611133) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.62477 ± 0.0280181 (W 0.059766) | 5.26772 ± 0.0676565 (W 0.0513647) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024789 ± 7.02377e-05 (W 0.00017933) | 0.065208 ± 0.00240284 (W 0.00254957) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.071198 ± 0.000213378 (W 0.000325914) | 0.33745 ± 0.00549067 (W 0.00773887) | - | 🔵 colmat 4.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.199244 ± 0.000545008 (W 0.00156097) | 0.676368 ± 0.0158325 (W 0.00849606) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.336319 ± 0.00121397 (W 0.00237133) | 1.13046 ± 0.126773 (W 0.0291475) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.02868 ± 0.000840318 (W 0.00530974) | 4.3907 ± 0.0815097 (W 0.0529737) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 3.04353 ± 0.00456034 (W 0.00562389) | 17.1335 ± 0.193246 (W 1.74213) | - | 🔵 colmat 5.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.782556 ± 0.00138971 (W 0.00360772) | 3.09044 ± 0.105836 (W 0.0623163) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 10.8571 ± 0.543102 (W 0.0687163) | 86.2741 ± 0.420114 (W 1.87726) | - | 🔵 colmat 7.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.74205 ± 0.445524 (W 0.0205354) | 10.9772 ± 0.255638 (W 0.286754) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.420187 ± 0.00111085 (W 0.00328117) | 0.759376 ± 0.00686858 (W 0.0109909) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.046608 ± 6.16468e-05 (W 0.000288016) | 0.088387 ± 0.000960278 (W 0.00254295) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024659 ± 0.000491528 (W 8.571e-05) | 0.080408 ± 0.0013742 (W 0.000468398) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.120387 ± 0.000437695 (W 0.000616417) | 0.429037 ± 0.00683255 (W 0.0126671) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.125976 ± 0.0010062 (W 0.00120355) | 0.383477 ± 0.00356675 (W 0.00541888) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.282891 ± 0.00169622 (W 0.000994319) | 0.853724 ± 0.018862 (W 0.00788911) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.337369 ± 0.000830321 (W 0.00292394) | 0.834204 ± 0.0183825 (W 0.00937841) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.512444 ± 0.000118955 (W 0.00226571) | 1.42005 ± 0.108883 (W 0.361428) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.611391 ± 0.00289187 (W 0.00323227) | 1.31446 ± 0.017812 (W 0.0108994) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.39219 ± 0.00432337 (W 0.00597969) | 5.56812 ± 0.136223 (W 0.842629) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.13347 ± 0.00446509 (W 0.00562716) | 4.55749 ± 0.372654 (W 0.0428225) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.76966 ± 0.0695568 (W 0.0425108) | 22.4353 ± 0.303944 (W 1.03826) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.49619 ± 0.0154606 (W 0.028155) | 17.9595 ± 1.40847 (W 0.835223) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.05228 ± 0.0034 (W 0.0157226) | 3.48242 ± 0.123416 (W 0.058514) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.33353 ± 0.00232646 (W 0.00490402) | 1.95185 ± 0.0212834 (W 0.0123703) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.9657 ± 0.115858 (W 0.115652) | 100.711 ± 0.784744 (W 2.30134) | - | 🔵 colmat 5.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 27.2927 ± 0.302138 (W 0.42365) | 48.6822 ± 4.09586 (W 1.92432) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.83558 ± 0.729204 (W 0.474723) | 11.3911 ± 0.475488 (W 0.180439) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 7.39165 ± 0.275864 (W 0.028335) | 16.9571 ± 1.91544 (W 0.93515) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.451086 ± 0.0012666 (W 0.00233771) | 0.816714 ± 0.0187317 (W 0.0173602) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.396048 ± 0.00125189 (W 0.00112048) | 0.790555 ± 0.0416031 (W 0.0222447) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049728 ± 0.000417361 (W 6.59265e-05) | 0.107736 ± 0.000530434 (W 0.000772706) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049939 ± 0.000190316 (W 6.62593e-05) | 0.107016 ± 0.000843997 (W 0.000631384) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.217864 ± 0.000745044 (W 0.0011862) | 0.434147 ± 0.0007295 (W 0.0024856) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.218083 ± 0.000626498 (W 0.000893679) | 0.432006 ± 0.00170299 (W 0.00117801) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.544473 ± 0.00149822 (W 0.00275485) | 1.02051 ± 0.00304162 (W 0.00237206) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.544272 ± 0.00202986 (W 0.00198777) | 1.0107 ± 0.00667611 (W 0.00302915) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.99937 ± 0.00424296 (W 0.00231816) | 2.05023 ± 0.00866483 (W 0.00879402) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.00598 ± 0.000464715 (W 0.0025663) | 2.0497 ± 0.00354661 (W 0.0114689) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.73637 ± 0.0308571 (W 0.443611) | 12.9653 ± 0.0944503 (W 0.0496384) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 4.82724 ± 0.137928 (W 0.014885) | 13.2933 ± 0.131696 (W 0.332664) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 24.4376 ± 0.589442 (W 0.785725) | 41.9597 ± 1.38693 (W 1.20035) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 24.6025 ± 0.630036 (W 0.41857) | 41.3935 ± 0.486555 (W 1.76585) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.04027 ± 0.00267569 (W 0.0015259) | 2.03752 ± 0.120022 (W 0.384128) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.04099 ± 0.00260732 (W 0.0050027) | 2.03358 ± 0.0247421 (W 0.0185788) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 24.7934 ± 0.0987795 (W 0.163164) | 47.3661 ± 0.703394 (W 2.16745) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 24.8254 ± 0.0288341 (W 0.693252) | 47.7747 ± 2.44481 (W 1.84323) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.2587 ± 0.067862 (W 0.856053) | 41.1574 ± 0.322974 (W 1.90403) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 18.2073 ± 0.00256916 (W 0.429516) | 41.7166 ± 0.239294 (W 2.13946) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.03013 ± 0.0122357 (W 0.00398924) | 2.04531 ± 0.00430161 (W 0.0110078) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.03603 ± 0.0096338 (W 0.00352443) | 2.03331 ± 0.0235604 (W 0.00899726) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.126466 ± 0.00211348 (W 0.000266214) | 0.155645 ± 0.000575702 (W 0.00078182) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126846 ± 0.000447698 (W 0.000174442) | 0.155985 ± 0.00412239 (W 0.00151707) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.457235 ± 0.00220387 (W 0.00319763) | 0.781756 ± 0.00175206 (W 0.00492244) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.458536 ± 0.000982056 (W 0.00153327) | 0.780916 ± 0.00191637 (W 0.00366084) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.95428 ± 0.00273293 (W 0.00300826) | 1.989 ± 0.00467553 (W 0.0083404) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.958101 ± 0.00527013 (W 0.00108277) | 1.99943 ± 0.00880361 (W 0.0104891) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.74306 ± 0.00441892 (W 0.00760487) | 2.97101 ± 0.0258525 (W 0.0466066) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.75209 ± 0.0133102 (W 0.00316345) | 3.00411 ± 0.0133447 (W 0.0517027) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.99983 ± 0.180658 (W 0.0203154) | 16.8092 ± 0.101528 (W 0.116594) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 6.87486 ± 0.321887 (W 0.546648) | 17.1312 ± 0.142726 (W 0.178994) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 31.9728 ± 0.690017 (W 0.920886) | 59.736 ± 2.45095 (W 1.59293) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 32.2457 ± 0.14902 (W 0.71666) | 57.4148 ± 1.0165 (W 1.00607) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.41485 ± 0.00635372 (W 0.00429447) | 2.89502 ± 0.0108072 (W 0.025969) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.44149 ± 0.00912879 (W 0.00705225) | 2.89109 ± 0.0174405 (W 0.0390944) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 32.1484 ± 0.0440637 (W 0.285942) | 65.4573 ± 3.65657 (W 2.47518) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 32.4181 ± 0.110662 (W 0.735576) | 66.0599 ± 1.2807 (W 1.83532) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 26.2325 ± 0.100162 (W 0.972297) | 60.1791 ± 0.226707 (W 1.9344) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 26.426 ± 0.0950592 (W 0.747712) | 63.7984 ± 1.27796 (W 3.45916) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.47185 ± 0.0133384 (W 0.00772802) | 2.97043 ± 0.148065 (W 0.0206153) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.4748 ± 0.00974803 (W 0.0113282) | 2.98215 ± 0.0264015 (W 0.0271254) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.054989 ± 0.000336537 (W 0.000160796) | 0.093897 ± 0.000350761 (W 0.00110389) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.055538 ± 0.00026674 (W 0.000398043) | 0.093977 ± 0.000254231 (W 0.000295686) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.186274 ± 0.00111072 (W 0.00176502) | 0.406237 ± 0.00113059 (W 0.00356463) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.187454 ± 0.000364171 (W 0.00157546) | 0.407427 ± 0.0045367 (W 0.00451489) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.360179 ± 0.000683032 (W 0.00185532) | 1.00568 ± 0.003678 (W 0.00600741) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.361249 ± 0.000906488 (W 0.00220792) | 1.00555 ± 0.00775569 (W 0.00730547) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.64461 ± 0.00984738 (W 0.00280218) | 1.96335 ± 0.0120362 (W 0.00775328) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.64408 ± 0.00781612 (W 0.00190473) | 1.97547 ± 0.0147989 (W 0.00824878) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.16475 ± 0.00372852 (W 0.00768594) | 7.57264 ± 0.208274 (W 0.056577) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.19001 ± 0.0141841 (W 0.00791225) | 7.63382 ± 0.24601 (W 0.0541178) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 8.54325 ± 0.0358515 (W 0.0172158) | 27.0544 ± 0.74123 (W 0.744889) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.70514 ± 0.0242791 (W 0.0135643) | 27.7124 ± 1.75033 (W 0.772974) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.419267 ± 0.00160288 (W 0.00188121) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.23203 ± 0.00462467 (W 0.00540205) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.93318 ± 0.00877271 (W 0.152887) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 11.0721 ± 0.102979 (W 0.0151871) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 48.0995 ± 0.155279 (W 0.0464118) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 207.416 ± 2.53952 (W 1.38964) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00976 ± 6.05007e-05 (W 0.000121298) | 0.01464 ± 0.000225958 (W 0.000547088) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0096 ± 0.000105263 (W 8.42099e-05) | 0.014019 ± 0.000153657 (W 0.000528772) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.029129 ± 0.000386264 (W 0.000814512) | 0.049148 ± 0.00377479 (W 0.00618264) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.027659 ± 0.000106927 (W 0.000451918) | 0.042899 ± 0.00705186 (W 0.00628453) | - | 🔵 colmat 1.55× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054849 ± 0.000561151 (W 0.000319519) | 0.107027 ± 0.014652 (W 0.00349613) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.054448 ± 0.000160936 (W 0.000542332) | 0.107337 ± 0.0142776 (W 0.0115112) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.082488 ± 0.000623282 (W 0.00218985) | 0.167995 ± 0.00328695 (W 0.00459267) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.084028 ± 0.0105308 (W 0.00553291) | 0.165355 ± 0.00322281 (W 0.00692957) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.379788 ± 0.000637913 (W 0.00256052) | 0.779815 ± 0.045299 (W 0.0521545) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.374408 ± 0.00279185 (W 0.00236545) | 0.766146 ± 0.00846951 (W 0.0347247) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.25694 ± 0.0099255 (W 0.157654) | 2.78706 ± 0.0170611 (W 0.0587975) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.30338 ± 0.0312052 (W 0.0973644) | 2.81378 ± 0.0425806 (W 0.0971224) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.129035 ± 0.00111244 (W 0.00289693) | 0.203754 ± 0.00214696 (W 0.00637214) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.128566 ± 0.000386355 (W 0.000968747) | 0.208283 ± 0.000897682 (W 0.0114342) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.89858 ± 0.0460321 (W 0.0707371) | 5.34673 ± 0.310725 (W 0.344239) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.99213 ± 0.0887631 (W 0.189288) | 5.64529 ± 0.18574 (W 0.305384) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00825 ± 7.2111e-05 (W 4.63498e-05) | 0.00655 ± 6.08276e-06 (W 4.19905e-05) | 0.010609 ± 4.12351e-05 (W 4.28626e-05) | 🔴 colmat 1.26× slower than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0097 ± 1.76163e-05 (W 7.33226e-05) | 0.00767 ± 5.68624e-05 (W 3.49027e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030699 ± 0.000310483 (W 0.000360652) | 0.026449 ± 0.000115902 (W 7.15626e-05) | 0.052748 ± 0.000118323 (W 0.000766515) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034649 ± 0.000104403 (W 0.000305941) | 0.029639 ± 3e-05 (W 0.00010015) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060758 ± 0.000215174 (W 0.000524065) | 0.071178 ± 0.0114196 (W 0.00841402) | 0.133226 ± 0.000245764 (W 0.000456141) | · | 🔵 colmat 2.19× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.108157 ± 0.000613297 (W 0.00106485) | 0.080857 ± 0.0163025 (W 0.0154671) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.122216 ± 0.000526783 (W 0.000865372) | 0.158555 ± 0.0295341 (W 0.0400301) | 0.285321 ± 0.000719884 (W 0.00165347) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.227503 ± 0.00111337 (W 0.00186116) | 0.188684 ± 0.0114233 (W 0.0344066) | - | 🔴 colmat 1.21× slower than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.469035 ± 0.00351718 (W 0.00538302) | 0.96292 ± 0.0874988 (W 0.0761531) | 0.533774 ± 0.00795593 (W 0.0105911) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.981409 ± 0.0072048 (W 0.0067786) | 1.08943 ± 0.0231695 (W 0.0611521) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.78826 ± 0.00607741 (W 0.00477568) | 3.55572 ± 0.062329 (W 0.088091) | 2.3771 ± 0.0991203 (W 0.0793471) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.64104 ± 0.0216636 (W 0.00838516) | 4.37252 ± 0.284566 (W 0.245629) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.340749 ± 0.00127558 (W 0.00247476) | 0.439336 ± 0.135994 (W 0.0341908) | 0.6129 ± 0.00457534 (W 0.00262256) | · | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.412117 ± 0.00193331 (W 0.00306433) | 0.513094 ± 0.0029836 (W 0.00755303) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.40493 ± 0.0610696 (W 0.0116168) | 7.33099 ± 0.0276215 (W 0.0406028) | 33.4075 ± 1.00416 (W 0.0504223) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 6.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 7.09619 ± 0.0155225 (W 0.0168917) | 9.27298 ± 0.274818 (W 0.0577307) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.66364 ± 0.0093995 (W 0.00626424) | 3.36788 ± 0.355983 (W 0.168376) | 4.61668 ± 0.0105253 (W 0.0187422) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.04263 ± 0.0143277 (W 0.00819764) | 5.1916 ± 0.0126434 (W 0.188197) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.091267 ± 0.00126012 (W 0.00120024) | 0.133515 ± 0.00226971 (W 0.0103769) | 0.157665 ± 0.00282935 (W 0.00304561) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.165325 ± 0.00190085 (W 0.0016809) | 0.236582 ± 0.0165545 (W 0.00971668) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01041 ± 8.17333e-05 (W 4.16317e-05) | 0.00966 ± 0.00010504 (W 3.99274e-05) | 0.01471 ± 4.04145e-05 (W 2.55402e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011859 ± 8.32887e-05 (W 0.000140262) | 0.01048 ± 6.97161e-05 (W 5.04212e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.069338 ± 0.000797768 (W 0.000356445) | 0.058868 ± 0.000443772 (W 0.00066838) | 0.098217 ± 0.000162891 (W 0.000785646) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.073297 ± 0.000557217 (W 0.000292946) | 0.058858 ± 0.000112385 (W 0.000270333) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.178464 ± 0.00151347 (W 0.00151236) | 0.173665 ± 0.000576617 (W 0.000863553) | 0.31117 ± 0.000656531 (W 0.000992638) | · | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.222133 ± 0.000231215 (W 0.00147398) | 0.172914 ± 0.000748933 (W 0.00129613) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.290851 ± 0.00190759 (W 0.00161514) | 0.508734 ± 0.00139747 (W 0.00299781) | 0.814476 ± 0.0015852 (W 0.00297089) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.369339 ± 0.00362144 (W 0.00256517) | 0.490505 ± 0.00336727 (W 0.00399164) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.06715 ± 0.0034071 (W 0.00275632) | 4.07037 ± 0.00323753 (W 0.00646185) | 6.66021 ± 0.0345681 (W 0.0188367) | 🔵 colmat 3.81× faster than `faer` | 🔵 colmat 6.24× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.43387 ± 0.00458567 (W 0.00416275) | 3.83922 ± 0.0266213 (W 0.00604927) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.42874 ± 0.0152448 (W 0.0144848) | 17.2172 ± 0.228555 (W 0.66719) | 49.7405 ± 0.443713 (W 0.0416224) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 9.16× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 6.74778 ± 0.0774069 (W 0.310469) | 16.0334 ± 0.183819 (W 0.112742) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.476685 ± 0.00633135 (W 0.00312126) | 1.12483 ± 0.0022736 (W 0.00288287) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.521153 ± 0.00375318 (W 0.00280166) | 1.1125 ± 0.00385549 (W 0.00454893) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.06 ± 0.318277 (W 0.497134) | 12.1694 ± 0.154802 (W 0.161147) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.9849 ± 0.287053 (W 0.0318759) | 13.9079 ± 0.23359 (W 0.443545) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.32111 ± 0.377895 (W 0.789518) | 32.6084 ± 0.340308 (W 0.867133) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.72569 ± 0.121183 (W 0.107144) | 31.2939 ± 0.274204 (W 1.43962) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.399187 ± 0.00294194 (W 0.00292871) | 1.59989 ± 0.0107286 (W 0.0036608) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.413527 ± 0.00225468 (W 0.00299355) | 1.48798 ± 0.00843566 (W 0.00595938) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00306 ± 3.60555e-05 (W 1.39714e-05) | 0.00305 ± 3.05505e-05 (W 3.09871e-05) | 0.00461 ± 2.51661e-05 (W 5.65438e-05) | · | 🔵 colmat 1.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00377 ± 5.56776e-05 (W 0.000125512) | 0.00349 ± 5.7735e-06 (W 1.92354e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01645 ± 0.000142339 (W 8.81947e-05) | 0.01899 ± 6.1101e-05 (W 4.36039e-05) | 0.027739 ± 0.000222336 (W 0.000803386) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018799 ± 5.52298e-05 (W 7.87483e-05) | 0.020229 ± 5.1316e-05 (W 7.63826e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039869 ± 0.000219393 (W 0.000122671) | 0.047969 ± 0.00034951 (W 0.00196034) | 0.079147 ± 0.000746659 (W 0.000797988) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.046169 ± 0.000185023 (W 0.000107365) | 0.056518 ± 0.000580233 (W 0.00405108) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.069168 ± 0.00016078 (W 0.000298389) | 0.094237 ± 0.00424133 (W 0.00528505) | 0.264611 ± 0.00123326 (W 0.00160018) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 3.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.079148 ± 9.20887e-05 (W 0.000190379) | 0.102197 ± 0.0109479 (W 0.00751406) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.244823 ± 0.002385 (W 0.00187961) | 0.404808 ± 0.00603583 (W 0.00984613) | 0.32325 ± 0.0111616 (W 0.0144343) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.29965 ± 0.00130411 (W 0.00201821) | 0.483475 ± 0.00641075 (W 0.0127391) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.810724 ± 0.0629439 (W 0.0382684) | 1.4789 ± 0.0616975 (W 0.0607363) | 0.925172 ± 0.0133868 (W 0.0236552) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` (marginal: spread 0.97 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.18927 ± 0.00406177 (W 0.0192213) | 1.77169 ± 0.0475073 (W 0.0302188) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00088 ± 1.1547e-05 (W 4.49444e-05) | 0.000849 ± 5.50757e-06 (W 1.63156e-05) | 0.00064 ± 5.7735e-06 (W 1.34164e-05) | · | 🔴 colmat 1.38× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00211 ± 4.58258e-05 (W 0.000107127) | 0.00208 ± 1.52753e-05 (W 2.30217e-05) | 0.00165 ± 0 (W 1.73205e-05) | · | 🔴 colmat 1.28× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00348 ± 2.47049e-05 (W 4.88385e-05) | 0.00353 ± 2.3094e-05 (W 2.38747e-05) | 0.00313 ± 0 (W 1.30077e-05) | · | 🔴 colmat 1.11× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00526 ± 2.51661e-05 (W 0.000142616) | 0.00544 ± 1.73205e-05 (W 1.92354e-05) | 0.00509 ± 1.52753e-05 (W 1.747e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.014029 ± 0.000211842 (W 0.000185419) | 0.016869 ± 6.1101e-05 (W 6.34689e-05) | 0.01769 ± 1.1547e-05 (W 3.74339e-05) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.043198 ± 0.00096479 (W 0.00151497) | 0.048109 ± 0.00120407 (W 0.000586183) | 0.066568 ± 2.64575e-05 (W 0.000141669) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009179 ± 7.05006e-05 (W 6.67098e-05) | 0.007149 ± 1.00167e-05 (W 2.30695e-05) | 0.01055 ± 3.46458e-05 (W 4.83249e-05) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01047 ± 6.55744e-05 (W 8.80239e-05) | 0.008249 ± 3.01164e-05 (W 5.04708e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032099 ± 0.000111355 (W 0.000241102) | 0.02815 ± 6.97878e-05 (W 7.24099e-05) | 0.051118 ± 0.000155017 (W 6.4663e-05) | 🔴 colmat 1.14× slower than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035439 ± 4.68722e-05 (W 0.000123277) | 0.030969 ± 1.1547e-05 (W 8.07465e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.059348 ± 0.000410727 (W 0.000221201) | 0.072607 ± 0.000295619 (W 0.0107031) | 0.128576 ± 0.000445009 (W 0.000304582) | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.81 of the difference) | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.108056 ± 0.000460858 (W 0.00145952) | 0.081188 ± 0.0141354 (W 0.012003) | - | 🔴 colmat 1.33× slower than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.114936 ± 0.000242034 (W 0.000950422) | 0.147085 ± 0.00907834 (W 0.0269067) | 0.276051 ± 0.000256028 (W 0.00114984) | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.84 of the difference) | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.224914 ± 0.00122026 (W 0.00180067) | 0.169935 ± 0.00798722 (W 0.0215523) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.438946 ± 0.00160689 (W 0.00326579) | 0.716439 ± 0.0165114 (W 0.0201421) | 0.468935 ± 0.00343551 (W 0.00486373) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.95246 ± 0.00868294 (W 0.00545024) | 0.876992 ± 0.0115793 (W 0.0408165) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.49474 ± 0.00454394 (W 0.00515903) | 3.0682 ± 0.0850087 (W 0.0544473) | 2.15105 ± 0.0268029 (W 0.0675633) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 3.33857 ± 0.00366503 (W 0.00557987) | 3.85138 ± 0.0470129 (W 0.0609491) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009999 ± 3.64737e-05 (W 3.73403e-05) | 0.057618 ± 0.000678381 (W 0.00158565) | 0.017039 ± 0.00019955 (W 4.84799e-05) | 🔵 colmat 5.76× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051988 ± 0.000265016 (W 6.10107e-05) | 0.284001 ± 0.00159549 (W 0.00155114) | 0.100377 ± 0.000875005 (W 0.000841932) | 🔵 colmat 5.46× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.168855 ± 0.000529371 (W 0.000754841) | 0.562722 ± 0.111698 (W 0.00646829) | 0.31101 ± 0.00124617 (W 0.000816209) | 🔵 colmat 3.33× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.287991 ± 0.00119571 (W 0.000883725) | 0.841293 ± 0.00749747 (W 0.00778217) | 0.222613 ± 0.00370581 (W 0.00194909) | 🔵 colmat 2.92× faster than `faer` | 🔴 colmat 1.29× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.92139 ± 0.00523042 (W 0.00377547) | 2.58992 ± 0.0219074 (W 0.0122938) | 0.743647 ± 0.00158502 (W 0.00299669) | 🔵 colmat 2.81× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 2.7777 ± 0.00149106 (W 0.00640359) | 8.25994 ± 0.0811554 (W 0.0651431) | 3.477 ± 0.0937298 (W 0.0386718) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.621821 ± 0.00706569 (W 0.00258138) | 1.44862 ± 0.0233592 (W 0.0133375) | 0.434036 ± 0.003115 (W 0.00712328) | 🔵 colmat 2.33× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 9.79373 ± 0.172868 (W 0.143264) | 26.1213 ± 0.253858 (W 1.95359) | 8.77246 ± 0.131516 (W 0.218781) | 🔵 colmat 2.67× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.75685 ± 0.0073983 (W 0.165375) | 8.53702 ± 0.212797 (W 0.184775) | 6.41747 ± 0.014367 (W 0.0260607) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.243162 ± 0.00191108 (W 0.00143502) | 0.552802 ± 0.00827198 (W 0.0161539) | 0.277051 ± 0.00105591 (W 0.00238928) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021289 ± 0.000133717 (W 2.91256e-05) | 0.079728 ± 0.00157961 (W 0.00257364) | 0.034689 ± 3.78594e-05 (W 5.63915e-05) | 🔵 colmat 3.75× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023289 ± 0.000151889 (W 5.16653e-05) | 0.080917 ± 0.00165554 (W 0.00110311) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.097277 ± 0.000546358 (W 0.000322876) | 0.348719 ± 0.00593367 (W 0.00486155) | 0.151336 ± 0.000706201 (W 0.00102226) | 🔵 colmat 3.58× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.122637 ± 0.00210335 (W 0.00145762) | 0.380828 ± 0.00484779 (W 0.00331264) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.242983 ± 0.000850823 (W 0.00139434) | 0.727617 ± 0.0260782 (W 0.00849152) | 0.438416 ± 0.0007395 (W 0.00170595) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.3262 ± 0.00161298 (W 0.00190294) | 0.826604 ± 0.0173329 (W 0.00796482) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.434456 ± 0.0048946 (W 0.00247791) | 1.11996 ± 0.0100964 (W 0.0132056) | 0.387099 ± 0.040363 (W 0.00534995) | 🔵 colmat 2.58× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.61053 ± 0.000684602 (W 0.00281628) | 1.3018 ± 0.0162424 (W 0.0928826) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.26122 ± 0.00971992 (W 0.00392907) | 3.54093 ± 0.0204653 (W 0.031165) | 1.3147 ± 0.0087623 (W 0.00402801) | 🔵 colmat 2.81× faster than `faer` | · |  |
| `qr/n256/b1 [api-inclusive]` | 2.07151 ± 0.00228687 (W 0.0567134) | 4.32899 ± 0.280077 (W 0.048915) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.17138 ± 0.0911913 (W 0.0107771) | 13.2528 ± 0.167973 (W 0.181628) | 6.80433 ± 0.110097 (W 0.0649226) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 7.18437 ± 0.0192353 (W 0.0283892) | 14.1538 ± 1.3203 (W 0.987775) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.761976 ± 0.00176322 (W 0.00316617) | 1.76504 ± 0.120496 (W 0.0185307) | 1.02115 ± 0.0298664 (W 0.0102136) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.27659 ± 0.0104719 (W 0.00648005) | 1.95306 ± 0.0410904 (W 0.0200501) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 15.0914 ± 0.568004 (W 0.851076) | 39.8047 ± 0.32445 (W 1.59954) | 19.9138 ± 0.0572456 (W 0.181104) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 24.0797 ± 0.215318 (W 1.34645) | 42.5484 ± 0.587668 (W 1.3543) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.05865 ± 0.0316301 (W 0.0140924) | 9.44466 ± 0.152629 (W 0.110138) | 6.73285 ± 0.00448574 (W 0.0222206) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 5.51279 ± 0.102117 (W 0.0564255) | 10.8511 ± 0.0869239 (W 0.208872) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.273722 ± 0.000508655 (W 0.00169661) | 0.605701 ± 0.0855825 (W 0.00836105) | 0.32354 ± 0.00102122 (W 0.00171097) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.363429 ± 0.00128889 (W 0.0034636) | 0.750967 ± 0.0609511 (W 0.0400501) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050109 ± 0.00042228 (W 8.77115e-05) | 0.105957 ± 0.000410731 (W 0.00084254) | 0.064308 ± 0.000822456 (W 0.00010616) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050518 ± 0.000232006 (W 0.000100036) | 0.105637 ± 0.000134288 (W 0.00071239) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.215374 ± 0.00018166 (W 0.000924029) | 0.417956 ± 0.0018507 (W 0.00125399) | 0.303481 ± 0.000456772 (W 0.00104468) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.217323 ± 0.00112349 (W 0.00128613) | 0.415467 ± 0.000574659 (W 0.00172341) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.541183 ± 0.000969381 (W 0.00126033) | 0.999569 ± 0.000522647 (W 0.00208907) | 0.854213 ± 0.00218749 (W 0.000397404) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.542763 ± 0.00131975 (W 0.00116313) | 1.00105 ± 0.00585104 (W 0.000818325) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.989369 ± 0.00438024 (W 0.00325846) | 2.02155 ± 0.00778765 (W 0.00357686) | 1.6958 ± 0.00872163 (W 0.00684649) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.98836 ± 0.00147435 (W 0.00330292) | 2.01194 ± 0.00184315 (W 0.00833034) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.4723 ± 0.0406057 (W 0.0374642) | 12.7509 ± 0.0445622 (W 0.045111) | 7.85745 ± 0.0208359 (W 0.0976411) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 4.47178 ± 0.0269279 (W 0.0217117) | 12.9326 ± 0.020005 (W 0.0206431) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 21.553 ± 0.151202 (W 0.466451) | 39.0751 ± 0.340504 (W 1.01004) | 32.6476 ± 0.871014 (W 0.503669) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 21.4626 ± 0.112573 (W 0.0851467) | 39.7892 ± 0.322016 (W 1.70041) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.04121 ± 0.00734911 (W 0.00423696) | 2.05647 ± 0.00162077 (W 0.0224808) | 1.39573 ± 0.0158829 (W 0.00927157) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.0433 ± 0.011334 (W 0.00369699) | 2.05544 ± 0.134509 (W 0.0139117) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 18.3176 ± 0.433125 (W 0.892225) | 40.9561 ± 0.0953285 (W 1.57827) | 18.5807 ± 0.16601 (W 0.201206) | 🔵 colmat 2.24× faster than `faer` | · |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.2272 ± 0.0581721 (W 0.146793) | 41.0222 ± 0.129279 (W 2.70431) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 24.9867 ± 0.0595847 (W 0.105061) | 47.2491 ± 2.91062 (W 1.00261) | 38.1081 ± 0.143596 (W 1.12372) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 24.9865 ± 0.0185436 (W 0.543963) | 47.9773 ± 3.15109 (W 1.35441) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.04389 ± 0.00342595 (W 0.00365788) | 1.98076 ± 0.188468 (W 0.021458) | 2.32875 ± 0.0294639 (W 0.01414) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.04612 ± 0.0978598 (W 0.0019893) | 2.0067 ± 0.235678 (W 0.0442767) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.124526 ± 0.00081941 (W 0.000233174) | 0.153676 ± 0.00276256 (W 0.000882959) | 0.190864 ± 0.00125108 (W 0.00128409) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.125906 ± 0.00129072 (W 0.000416713) | 0.154185 ± 0.0015388 (W 0.000818065) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.454846 ± 0.00123827 (W 0.00184985) | 0.798205 ± 0.00186173 (W 0.00227951) | 0.722308 ± 0.00275551 (W 0.00228841) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.457076 ± 0.0021053 (W 0.00229799) | 0.802964 ± 0.000421474 (W 0.00201438) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.94881 ± 0.000239952 (W 0.00186318) | 1.95523 ± 0.0345192 (W 0.00284253) | 1.74723 ± 0.00572227 (W 0.00967459) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.95874 ± 0.00599107 (W 0.00219972) | 1.96641 ± 0.00934292 (W 0.0070693) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.73386 ± 0.00828171 (W 0.210734) | 3.00636 ± 0.0588015 (W 0.0625069) | 3.00993 ± 0.0040632 (W 0.00522147) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.7361 ± 0.0153706 (W 0.00848311) | 3.01553 ± 0.0496169 (W 0.0430508) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.65059 ± 0.420072 (W 0.103483) | 16.5427 ± 0.0645097 (W 0.23407) | 12.6915 ± 0.17295 (W 0.845655) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 6.72362 ± 0.0388538 (W 0.0403549) | 16.6301 ± 0.0545259 (W 0.119846) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 29.0628 ± 0.0529848 (W 0.0948291) | 56.0339 ± 1.45172 (W 1.17261) | 60.2528 ± 0.183715 (W 1.14129) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 29.3606 ± 0.181779 (W 1.02937) | 55.921 ± 0.197423 (W 0.92076) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.43195 ± 0.00504056 (W 0.00581725) | 2.88123 ± 0.0132312 (W 0.0249503) | 2.96613 ± 0.0149023 (W 0.0214353) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.45176 ± 0.00114241 (W 0.00624534) | 3.03263 ± 0.203236 (W 0.540646) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 25.3721 ± 0.0490623 (W 0.0825383) | 60.0146 ± 0.33997 (W 2.0507) | 43.6891 ± 1.6998 (W 1.6738) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 25.7666 ± 1.05562 (W 0.90244) | 61.2571 ± 0.782586 (W 3.81194) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 32.7934 ± 0.112904 (W 0.663813) | 67.0557 ± 0.873038 (W 1.28871) | 72.7194 ± 0.498757 (W 1.96125) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 33.1095 ± 0.684945 (W 1.26038) | 69.0869 ± 1.3121 (W 3.86816) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.45359 ± 0.00264388 (W 0.00525254) | 3.005 ± 0.097673 (W 0.412536) | 4.40815 ± 0.154262 (W 0.019146) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.45473 ± 0.00721309 (W 0.00719174) | 2.93749 ± 0.0856088 (W 0.0350766) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.054948 ± 0.00023029 (W 0.000236159) | 0.093957 ± 0.000395011 (W 0.000122188) | 0.109956 ± 0.000771071 (W 0.000737512) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.055348 ± 0.000413482 (W 0.000453233) | 0.094107 ± 0.000438444 (W 0.000866729) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.185644 ± 0.000387986 (W 0.00149675) | 0.409797 ± 0.00143507 (W 0.00197343) | 0.386558 ± 0.00247841 (W 0.00604683) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.187255 ± 0.00103001 (W 0.00168575) | 0.411826 ± 0.00280441 (W 0.00289489) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.360449 ± 0.00159516 (W 0.00149065) | 1.01588 ± 0.0049093 (W 0.00640983) | 0.893193 ± 0.00785109 (W 0.00749797) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.359318 ± 0.00194798 (W 0.00253265) | 1.01437 ± 0.00300002 (W 0.00568825) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.62055 ± 0.00353125 (W 0.00225552) | 1.95458 ± 0.00613271 (W 0.0174101) | 1.439 ± 0.00850403 (W 0.172036) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.6287 ± 0.000771687 (W 0.00258451) | 1.972 ± 0.0164537 (W 0.0122086) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.07274 ± 0.00396659 (W 0.0032625) | 7.48632 ± 0.039591 (W 0.0285702) | 5.88186 ± 0.0189261 (W 0.0345106) | 🔵 colmat 3.61× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.10059 ± 0.0519396 (W 0.00409304) | 7.83524 ± 0.20483 (W 0.550185) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 8.31888 ± 0.321046 (W 0.026201) | 26.5724 ± 0.35051 (W 0.680985) | 23.1513 ± 0.136533 (W 0.119272) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 8.49094 ± 0.0757103 (W 0.366289) | 26.7343 ± 0.183526 (W 0.442051) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.419657 ± 0.000777436 (W 0.00110809) | - | 0.66118 ± 0.00202234 (W 0.00183817) | - | 🔵 colmat 1.58× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.21501 ± 0.00103989 (W 0.00541106) | - | 3.6674 ± 0.0207136 (W 0.00514756) | - | 🔵 colmat 1.66× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 6.08139 ± 0.00640426 (W 0.00503607) | - | 9.72147 ± 0.0288923 (W 0.0192997) | - | 🔵 colmat 1.60× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 11.1586 ± 0.0147357 (W 0.235374) | - | 18.4446 ± 0.0403378 (W 1.26817) | - | 🔵 colmat 1.65× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 47.4604 ± 0.0895072 (W 1.0635) | - | 71.235 ± 0.0965803 (W 1.95237) | - | 🔵 colmat 1.50× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 201.91 ± 0.365724 (W 0.953553) | - | 435.522 ± 2.81067 (W 2.09885) | - | 🔵 colmat 2.16× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00943 ± 2.5632e-05 (W 0.000146844) | 0.01426 ± 0.000223681 (W 0.000410692) | 0.01949 ± 0.00113987 (W 0.00128657) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00971 ± 1.95021e-05 (W 0.000116689) | 0.01433 ± 0.000610109 (W 0.000659273) | 0.021449 ± 6.80686e-05 (W 3.09403e-05) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.026979 ± 0.000378176 (W 0.000405183) | 0.051069 ± 0.00111819 (W 0.00601587) | 0.082527 ± 0.00190505 (W 0.00166825) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 3.06× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.027359 ± 9.29157e-05 (W 0.000265292) | 0.043678 ± 0.00481885 (W 0.00632264) | 0.046158 ± 0.000120403 (W 0.00125731) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.050358 ± 0.000241102 (W 0.000580577) | 0.104587 ± 0.0109492 (W 0.0095056) | 0.222473 ± 0.00237812 (W 0.0028569) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 4.42× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.050668 ± 0.000491884 (W 0.000580744) | 0.104557 ± 0.00100271 (W 0.0126519) | 0.120056 ± 0.000805067 (W 0.00169158) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.080727 ± 0.00124431 (W 0.000581365) | 0.170795 ± 0.000780833 (W 0.00862542) | 0.536243 ± 0.0045386 (W 0.00540365) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 6.64× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.080167 ± 0.00121663 (W 0.00131018) | 0.169795 ± 0.00226467 (W 0.0100976) | 0.157285 ± 0.00126729 (W 0.00219753) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.370629 ± 0.00119068 (W 0.00319913) | 0.715897 ± 0.0165954 (W 0.0203385) | 2.21563 ± 0.0153349 (W 0.00661436) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 5.98× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.371408 ± 0.00300252 (W 0.00309482) | 0.763167 ± 0.00973949 (W 0.0852461) | 0.571972 ± 0.00148224 (W 0.0041376) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.21357 ± 0.119964 (W 0.126971) | 2.78291 ± 0.0327532 (W 0.0626686) | 11.165 ± 0.230336 (W 0.0757156) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 5.04× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.22668 ± 0.0028579 (W 0.132866) | 2.80899 ± 0.052533 (W 0.0829579) | 3.64173 ± 0.00525436 (W 0.00890096) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.129086 ± 0.00160967 (W 0.00157156) | 0.232283 ± 0.00035171 (W 0.00824613) | 0.388118 ± 0.0155067 (W 0.00451725) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 3.01× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.129176 ± 0.00042336 (W 0.000976125) | 0.231213 ± 0.00767027 (W 0.0131505) | 0.595051 ± 0.0073482 (W 0.00390943) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 4.61× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.54678 ± 0.0308584 (W 0.113031) | 6.17649 ± 0.175059 (W 0.420154) | 12.2287 ± 0.159428 (W 0.101506) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.52575 ± 0.214465 (W 0.115134) | 5.80424 ± 0.250769 (W 0.357975) | 12.1061 ± 0.133038 (W 0.0769326) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00426 ± 7.05006e-05 (W 4.39318e-05) | 0.005129 ± 4.00042e-05 (W 0.000669348) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00547 ± 4.72582e-05 (W 3.72854e-05) | 0.004729 ± 6.55006e-05 (W 4.82701e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013139 ± 0.000125898 (W 4.40034e-05) | 0.027219 ± 0.00136445 (W 0.00168938) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017429 ± 0.000185041 (W 0.000148702) | 0.020369 ± 0.00277655 (W 0.00228306) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035809 ± 0.000323471 (W 0.000772503) | 0.078378 ± 0.0021888 (W 0.00442043) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.036419 ± 0.000339687 (W 0.000132831) | 0.053099 ± 0.00599923 (W 0.00568668) | - | 🔵 colmat 1.46× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055729 ± 0.000863271 (W 0.00113578) | 0.146475 ± 0.00609431 (W 0.0061784) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.060538 ± 0.00028746 (W 0.000402781) | 0.107257 ± 0.00607317 (W 0.00756835) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.178205 ± 0.00173604 (W 0.00178643) | 1.14412 ± 0.016275 (W 0.0210227) | - | 🔵 colmat 6.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.30317 ± 0.00341901 (W 0.00174135) | 0.556342 ± 0.0168725 (W 0.0448882) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.690789 ± 0.0221978 (W 0.00432179) | 5.71319 ± 0.0499602 (W 0.111522) | - | 🔵 colmat 8.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.31644 ± 0.00403231 (W 0.0509392) | 2.85566 ± 0.0669666 (W 0.186065) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.173974 ± 0.000678955 (W 0.00147805) | 0.62302 ± 0.00632447 (W 0.00606886) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161035 ± 0.000511599 (W 0.000931799) | 0.259401 ± 0.00249663 (W 0.00644101) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.99997 ± 0.0132393 (W 0.0139462) | 16.8331 ± 0.162891 (W 0.0356573) | - | 🔵 colmat 8.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.97533 ± 0.0123849 (W 0.0202918) | 5.39099 ± 0.0165789 (W 0.0467215) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.708688 ± 0.0139022 (W 0.0135806) | 8.52231 ± 3.35417 (W 0.64032) | - | 🔵 colmat 12.03× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.78069 ± 0.474641 (W 0.071562) | 7.30388 ± 1.27414 (W 0.134222) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.052899 ± 0.000770896 (W 0.00304132) | 0.438186 ± 0.0058977 (W 0.0641327) | - | 🔵 colmat 8.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.117977 ± 0.000240069 (W 0.0013018) | 0.240762 ± 0.00256858 (W 0.00443708) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00697 ± 7.02377e-05 (W 3.59054e-05) | 0.00566 ± 3.60555e-05 (W 2.81283e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00855 ± 7.63763e-05 (W 0.000147323) | 0.00685 ± 0.000125033 (W 0.000156337) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025809 ± 0.000106444 (W 2.94313e-05) | 0.023929 ± 0.0001505 (W 5.04599e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.02987 ± 0.000408241 (W 0.000155306) | 0.026199 ± 5.03322e-05 (W 0.000139022) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.063218 ± 0.000603573 (W 7.25948e-05) | 0.058639 ± 0.000303744 (W 6.53697e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071107 ± 0.000867479 (W 0.000252391) | 0.061248 ± 0.000738986 (W 0.000274864) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136076 ± 0.00116609 (W 0.000612345) | 0.124886 ± 0.00111939 (W 0.000706158) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.161895 ± 0.000962514 (W 0.000673867) | 0.134746 ± 0.00134777 (W 0.00119424) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.588141 ± 0.00215006 (W 0.0028864) | 0.886792 ± 0.00976031 (W 0.00745136) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.706928 ± 0.000351606 (W 0.00203015) | 0.844233 ± 0.0043617 (W 0.00584266) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.97564 ± 0.0107109 (W 0.0088582) | 7.59832 ± 0.136005 (W 0.302967) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.5234 ± 0.0241931 (W 0.00957534) | 7.18733 ± 0.112045 (W 0.140944) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.30094 ± 0.011678 (W 0.00298021) | 0.615691 ± 0.00164665 (W 0.00414967) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.293681 ± 0.00172425 (W 0.00542173) | 0.338579 ± 0.00172746 (W 0.00846707) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.13254 ± 0.0237057 (W 0.08662) | 18.2623 ± 0.269555 (W 0.73708) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.20533 ± 0.0292607 (W 0.0526311) | 8.59665 ± 0.1089 (W 0.0882402) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.2015 ± 0.021451 (W 0.0387589) | 6.05245 ± 0.130069 (W 0.0203042) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.65435 ± 0.0893439 (W 0.207272) | 16.5874 ± 0.1244 (W 0.809626) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.189194 ± 0.000886698 (W 0.00149734) | 0.303571 ± 0.000843639 (W 0.00144504) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.382558 ± 0.0420373 (W 0.00159163) | 0.701328 ± 0.00590028 (W 0.00430173) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0022 ± 0.000124231 (W 1.94936e-05) | 0.00265 ± 3.51188e-05 (W 1.94936e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00185 ± 4.50925e-05 (W 4.2228e-05) | 0.00172 ± 3e-05 (W 2.70185e-05) | - | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00951 ± 0.000158219 (W 3.29727e-05) | 0.019259 ± 0.000247857 (W 0.000690679) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00693 ± 3.78594e-05 (W 5.95668e-05) | 0.00676 ± 4.58258e-05 (W 4.3188e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017169 ± 0.000736431 (W 0.000108473) | 0.037659 ± 0.000404269 (W 0.00114932) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013589 ± 9.11062e-05 (W 7.70019e-05) | 0.025509 ± 0.000435971 (W 0.0024087) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029819 ± 0.000105987 (W 0.00011371) | 0.075878 ± 0.0033634 (W 0.00324411) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024909 ± 0.00022942 (W 0.000161367) | 0.045159 ± 0.00306258 (W 0.00492526) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.092267 ± 0.000644016 (W 0.000630373) | 0.32629 ± 0.00805253 (W 0.0525531) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.107356 ± 0.00280324 (W 0.00119452) | 0.243092 ± 0.00807552 (W 0.00844637) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.365739 ± 0.00301749 (W 0.0022821) | 1.37263 ± 0.0253356 (W 0.0358771) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.412097 ± 0.00631315 (W 0.00172282) | 1.41386 ± 0.0443377 (W 0.195661) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 1.1547e-05 (W 4e-05) | 0.00048 ± 1e-05 (W 3.03315e-05) | 0.00031 ± 0 (W 1.73205e-05) | 🔴 colmat 1.13× slower than `faer` (marginal: spread 0.67 of the difference) | 🔴 colmat 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00109 ± 1.52753e-05 (W 0.000120748) | 0.00099 ± 1.1547e-05 (W 3.89872e-05) | 0.0006 ± 5.7735e-06 (W 1.94936e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.82× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00179 ± 1e-05 (W 4.50555e-05) | 0.00165 ± 1.1547e-05 (W 1.47716e-05) | 0.00093 ± 5.7735e-06 (W 2.23607e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.92× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00245 ± 2.64575e-05 (W 0.000112027) | 0.00225 ± 9.50438e-06 (W 2.95669e-05) | 0.00132 ± 5.7735e-06 (W 2.60768e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.86× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00637 ± 7.0946e-05 (W 0.000139611) | 0.00592 ± 6.37992e-05 (W 7.10999e-05) | 0.00337 ± 1.52753e-05 (W 1.97028e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.89× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.014889 ± 9.86577e-05 (W 0.000107202) | 0.01649 ± 0.000130512 (W 0.000261825) | 0.01023 ± 0.000306159 (W 3.95259e-05) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.46× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00494 ± 7.37111e-05 (W 3.08415e-05) | 0.00562 ± 0.000190088 (W 3.20936e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00666 ± 8.7178e-05 (W 9.60172e-05) | 0.00544 ± 5.03322e-05 (W 0.000100882) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.013009 ± 8.05419e-05 (W 5.40213e-05) | 0.026679 ± 0.000624286 (W 0.000657831) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01854 ± 0.000240583 (W 0.0001323) | 0.020669 ± 0.000443359 (W 0.00242382) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029699 ± 0.000113578 (W 0.000439814) | 0.069187 ± 0.00161907 (W 0.00371477) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037898 ± 0.000224248 (W 0.000162626) | 0.055468 ± 0.00218089 (W 0.00273956) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046319 ± 7.55006e-05 (W 0.000573806) | 0.137295 ± 0.00437204 (W 0.0062776) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.062528 ± 0.000735482 (W 0.000342666) | 0.109756 ± 0.00130117 (W 0.00706517) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.189284 ± 0.00253728 (W 0.00155797) | 0.833644 ± 0.0147416 (W 0.0111062) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.230923 ± 0.00091647 (W 0.00231614) | 0.508514 ± 0.00862124 (W 0.0260646) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.602031 ± 0.00194423 (W 0.00419201) | 4.71999 ± 0.237884 (W 0.029749) | - | 🔵 colmat 7.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.925421 ± 0.03643 (W 0.00965248) | 2.73327 ± 0.0318876 (W 0.102392) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01255 ± 8.55005e-05 (W 9.17077e-05) | 0.052608 ± 0.00108685 (W 0.00198686) | - | 🔵 colmat 4.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.032739 ± 0.000433167 (W 0.00031364) | 0.288761 ± 0.00802921 (W 0.00486495) | - | 🔵 colmat 8.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.062748 ± 0.00074144 (W 0.000779955) | 0.572202 ± 0.0163412 (W 0.0476711) | - | 🔵 colmat 9.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.103127 ± 5.9808e-05 (W 0.000855619) | 0.927941 ± 0.00731479 (W 0.00962455) | - | 🔵 colmat 9.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.394108 ± 0.0450091 (W 0.00255039) | 2.96802 ± 0.0459405 (W 0.0288048) | - | 🔵 colmat 7.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 1.14654 ± 0.00272776 (W 0.00287656) | 11.5759 ± 0.0821779 (W 0.0959063) | - | 🔵 colmat 10.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.332779 ± 0.000888645 (W 0.00107915) | 2.31664 ± 0.0365189 (W 0.0728779) | - | 🔵 colmat 6.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.42386 ± 0.029392 (W 0.029098) | 40.098 ± 0.291565 (W 1.51852) | - | 🔵 colmat 11.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.79415 ± 0.0594433 (W 0.0135956) | 5.83353 ± 0.186601 (W 0.0490999) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.365498 ± 0.00249834 (W 0.00305665) | 0.65167 ± 0.00580541 (W 0.0129433) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.019379 ± 9.50807e-05 (W 0.000103355) | 0.057758 ± 0.00128527 (W 0.00128876) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013659 ± 5.97523e-05 (W 8.54418e-05) | 0.053828 ± 0.000975961 (W 0.00169195) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.055418 ± 0.000234307 (W 0.000567048) | 0.323529 ± 0.00766652 (W 0.00573174) | - | 🔵 colmat 5.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.047289 ± 0.000316128 (W 0.000152713) | 0.286221 ± 0.00312684 (W 0.00578074) | - | 🔵 colmat 6.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.105827 ± 0.000455277 (W 0.000838532) | 0.681088 ± 0.0211781 (W 0.00798136) | - | 🔵 colmat 6.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.101897 ± 0.00074505 (W 0.000336836) | 0.608771 ± 0.0303602 (W 0.00929444) | - | 🔵 colmat 5.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.181974 ± 0.000188247 (W 0.00163704) | 1.22248 ± 0.0400334 (W 0.0162449) | - | 🔵 colmat 6.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.191824 ± 0.000833807 (W 0.00147062) | 1.08246 ± 0.0301784 (W 0.013972) | - | 🔵 colmat 5.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.562483 ± 0.00249119 (W 0.00283195) | 3.49039 ± 0.0235157 (W 0.0197892) | - | 🔵 colmat 6.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.731736 ± 0.00251651 (W 0.00539565) | 2.85593 ± 5.69249 (W 0.0879) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.81609 ± 0.00383651 (W 0.0879793) | 13.5969 ± 0.0923632 (W 0.0916206) | - | 🔵 colmat 7.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.50237 ± 0.0042361 (W 0.00678828) | 8.66806 ± 0.133146 (W 0.17385) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.64226 ± 0.0157156 (W 0.0138262) | 2.45079 ± 0.0910645 (W 0.0910066) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.484795 ± 0.00208876 (W 0.00220531) | 1.23299 ± 0.0204453 (W 0.0140008) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.00905 ± 0.0852044 (W 0.134801) | 43.6149 ± 2.28794 (W 2.49225) | - | 🔵 colmat 6.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 6.99553 ± 0.0053536 (W 0.0115538) | 19.008 ± 0.161681 (W 1.34654) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.29925 ± 0.588267 (W 0.0153177) | 6.46743 ± 0.280337 (W 0.606923) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 3.48054 ± 0.0300119 (W 0.0833482) | 11.974 ± 3.69019 (W 0.155859) | - | 🔵 colmat 3.44× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.379278 ± 0.0027471 (W 0.00312076) | 0.707968 ± 0.00508357 (W 0.00833649) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.244682 ± 0.000849188 (W 0.00521991) | 0.577182 ± 0.00861996 (W 0.00724343) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032689 ± 0.000260832 (W 7.79744e-05) | 0.073628 ± 0.00038553 (W 0.00103969) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032889 ± 0.000141892 (W 9.74997e-05) | 0.073497 ± 0.000338492 (W 0.000759205) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.114607 ± 0.000589237 (W 0.000243034) | 0.263611 ± 0.00156201 (W 0.00148567) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114656 ± 0.000777839 (W 0.0006595) | 0.263521 ± 0.000871774 (W 0.0038399) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.257072 ± 0.000691689 (W 0.000747181) | 0.583131 ± 0.00137555 (W 0.00162603) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.257352 ± 0.000946379 (W 0.00130436) | 0.585082 ± 0.00140577 (W 0.00144804) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.478855 ± 0.001846 (W 0.00161049) | 0.96513 ± 0.00299246 (W 0.00487411) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.479075 ± 0.00203115 (W 0.00177418) | 0.96064 ± 0.00323504 (W 0.00197265) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.06996 ± 0.00173176 (W 0.0045615) | 4.89865 ± 0.0138668 (W 0.00637125) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.07166 ± 0.00470217 (W 0.00558304) | 4.97022 ± 0.0232664 (W 0.00863539) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 9.29755 ± 0.320326 (W 0.0848298) | 21.8143 ± 0.0913728 (W 0.573521) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 9.04346 ± 0.32302 (W 0.0204732) | 22.1289 ± 0.160769 (W 1.37692) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.465755 ± 0.00149271 (W 0.00219348) | 1.42783 ± 0.00758271 (W 0.0113831) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.468635 ± 0.00130784 (W 0.00183886) | 1.42661 ± 0.00447487 (W 0.0784861) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.24719 ± 0.0925391 (W 0.0191268) | 20.4754 ± 0.268246 (W 0.232081) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.27454 ± 0.176873 (W 0.012226) | 20.4377 ± 0.086806 (W 1.15797) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.38169 ± 0.0342231 (W 0.00811425) | 18.1404 ± 0.0192939 (W 1.04233) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.40284 ± 0.0129183 (W 0.00950512) | 18.2243 ± 0.222487 (W 0.882704) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.434297 ± 0.00196008 (W 0.00200302) | 1.44163 ± 0.0288687 (W 0.0111786) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.433796 ± 0.0019341 (W 0.00203533) | 1.40837 ± 0.0131257 (W 0.0111853) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.081378 ± 0.000732143 (W 0.000218582) | 0.090297 ± 0.000366652 (W 0.000174963) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.081347 ± 0.000638671 (W 0.000447162) | 0.091028 ± 0.000120168 (W 0.00014019) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.250632 ± 0.000580115 (W 0.00116054) | 0.397868 ± 0.0126682 (W 0.00428008) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.266302 ± 0.00127557 (W 0.00481718) | 0.402837 ± 0.0097569 (W 0.00478832) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.480144 ± 0.000193702 (W 0.00263917) | 1.17279 ± 0.0125699 (W 0.00732991) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.482234 ± 0.00123307 (W 0.00154919) | 1.18267 ± 0.00371788 (W 0.0117676) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.820264 ± 0.000533948 (W 0.00278732) | 1.70939 ± 0.0130899 (W 0.0302313) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.821235 ± 0.00385168 (W 0.00254747) | 1.74317 ± 1.24812 (W 1.08661) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1` | 2.89618 ± 0.00543198 (W 0.00476703) | 7.00755 ± 0.298091 (W 0.0270706) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 2.91588 ± 0.100225 (W 0.00998079) | 7.08796 ± 0.00542801 (W 0.0346314) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 11.4569 ± 0.0502069 (W 0.16019) | 28.3939 ± 0.24079 (W 0.255766) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.7519 ± 0.0299001 (W 0.0212524) | 29.0941 ± 0.515613 (W 0.167951) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.65413 ± 0.000776613 (W 0.00181756) | 1.68242 ± 0.0210919 (W 0.00991714) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.65991 ± 0.00206595 (W 0.00245764) | 1.69614 ± 0.0170536 (W 0.0111591) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.25957 ± 0.0167437 (W 0.0265375) | 25.9928 ± 0.158453 (W 1.2766) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.4613 ± 0.398137 (W 0.664924) | 27.0764 ± 0.634746 (W 1.31486) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.4721 ± 0.0269479 (W 0.0395577) | 23.9225 ± 0.211697 (W 2.06987) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 7.7767 ± 0.509602 (W 0.484776) | 24.3305 ± 0.174472 (W 1.43246) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.63395 ± 0.00432771 (W 0.00258547) | 1.65813 ± 0.0340139 (W 0.133547) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.63616 ± 0.00179595 (W 0.0023696) | 1.67104 ± 0.0150019 (W 0.0123986) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.039458 ± 0.000555506 (W 0.000230344) | 0.058198 ± 7.16961e-05 (W 9.55625e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.040279 ± 4.0501e-05 (W 0.000272324) | 0.058139 ± 0.00011358 (W 0.000199705) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.117737 ± 0.000498468 (W 0.000605894) | 0.235422 ± 0.000799906 (W 0.00277081) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.118946 ± 0.000189579 (W 0.000460557) | 0.235582 ± 0.000344074 (W 0.003237) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.234133 ± 0.00100809 (W 0.00135415) | 0.593332 ± 0.0045314 (W 0.0070789) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.247422 ± 0.00780683 (W 0.00214435) | 0.592151 ± 0.00471081 (W 0.00405447) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.364339 ± 0.000938208 (W 0.00186729) | 1.18812 ± 0.119883 (W 0.00971358) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 0.365319 ± 0.000940121 (W 0.00185425) | 1.1935 ± 0.00328577 (W 0.00884083) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.14942 ± 0.00274689 (W 0.00236036) | 3.29032 ± 0.00580437 (W 0.0263683) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.15429 ± 0.00492475 (W 0.00310923) | 3.33476 ± 0.0977821 (W 0.334521) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 4.0736 ± 0.039296 (W 0.0475531) | 12.5092 ± 0.116065 (W 0.101175) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.10441 ± 0.0143471 (W 0.00605867) | 12.631 ± 0.178513 (W 0.137452) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00428 ± 8.0829e-05 (W 4.01647e-05) | 0.00451 ± 0.000130512 (W 0.000153819) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0044 ± 0.000106444 (W 8.26087e-05) | 0.00433 ± 8.5773e-05 (W 0.000267357) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01067 ± 0.000290397 (W 0.000477515) | 0.038629 ± 0.00167252 (W 0.00352276) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01103 ± 0.000343123 (W 0.000490373) | 0.038179 ± 0.000756593 (W 0.00183954) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.027839 ± 0.000415853 (W 0.000670052) | 0.054038 ± 0.00300665 (W 0.00435245) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.028379 ± 0.00029 (W 0.00115016) | 0.048088 ± 0.00251907 (W 0.00366771) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.038969 ± 0.000188768 (W 0.00076825) | 0.077787 ± 0.00114069 (W 0.00445008) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.038439 ± 0.000426185 (W 0.00100467) | 0.074318 ± 0.00382605 (W 0.00467147) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.090797 ± 0.00704696 (W 0.000998596) | 0.372329 ± 0.00618921 (W 0.0215799) | - | 🔵 colmat 4.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.090617 ± 0.000767637 (W 0.00130661) | 0.388848 ± 0.0171514 (W 0.0169435) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.357039 ± 0.000295376 (W 0.00476479) | 1.28121 ± 0.0581048 (W 0.103769) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.354019 ± 0.0010532 (W 0.00393316) | 1.28814 ± 0.0144352 (W 0.0833701) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.099337 ± 0.000545924 (W 0.00433099) | 0.092707 ± 0.00204749 (W 0.00393277) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.101857 ± 0.00160316 (W 0.0055244) | 0.091518 ± 0.00357673 (W 0.00381931) | - | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.07875 ± 0.187599 (W 0.117784) | 3.22714 ± 0.428091 (W 0.425233) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.0746 ± 0.0319436 (W 0.095708) | 3.6359 ± 0.0860351 (W 0.737339) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00335 ± 8.5049e-05 (W 3.74166e-05) | 0.003669 ± 2.66521e-05 (W 3.03513e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00418 ± 2.64575e-05 (W 0.000129422) | 0.00448 ± 9.50438e-06 (W 3.78153e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011549 ± 9.58662e-05 (W 0.000114413) | 0.019619 ± 0.00155263 (W 0.00128393) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01307 ± 6.87047e-05 (W 0.000174044) | 0.019749 ± 0.0023293 (W 0.00239342) | - | 🔵 colmat 1.51× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02418 ± 0.000120168 (W 0.000152503) | 0.052328 ± 0.00312103 (W 0.0040167) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.026759 ± 4.50925e-05 (W 0.000220597) | 0.054928 ± 0.00439108 (W 0.00353185) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.040038 ± 0.000443723 (W 0.000450699) | 0.093497 ± 0.00679731 (W 0.00575636) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.044229 ± 5.32948e-05 (W 0.000418789) | 0.099447 ± 0.00326498 (W 0.0063423) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.138225 ± 0.000649916 (W 0.000949583) | 0.439476 ± 0.0169015 (W 0.0227222) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.252802 ± 0.00163576 (W 0.00198724) | 0.484515 ± 0.0181521 (W 0.0219818) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.558852 ± 0.00106039 (W 0.00273077) | 2.04717 ± 0.0255176 (W 0.0271921) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.03407 ± 0.00711294 (W 0.00423816) | 2.21415 ± 0.0128057 (W 0.0509159) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086938 ± 0.00169029 (W 0.000633479) | 0.209204 ± 0.00179551 (W 0.00756018) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095547 ± 0.000699738 (W 0.00104955) | 0.231963 ± 0.00923742 (W 0.00866543) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.39444 ± 0.00433937 (W 0.0028708) | 3.02219 ± 0.0449206 (W 0.0217749) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.92192 ± 0.00508465 (W 0.00571557) | 3.50802 ± 0.053459 (W 0.0164346) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.399747 ± 0.00142116 (W 0.0019746) | 1.28079 ± 0.0555971 (W 0.0647249) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 0.62719 ± 0.00708806 (W 0.00388408) | 1.93448 ± 0.0512804 (W 0.0788774) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.042749 ± 0.000264513 (W 0.000642887) | 0.089707 ± 0.0059667 (W 0.00506978) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.053828 ± 0.000381969 (W 0.000772116) | 0.114186 ± 0.005305 (W 0.00749817) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00642 ± 0.000140119 (W 5.22322e-05) | 0.00555 ± 6.02771e-05 (W 2.65556e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00741 ± 0.000115803 (W 0.000128504) | 0.00643 ± 8.17945e-05 (W 6.81043e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.02439 ± 0.000331598 (W 7.20222e-05) | 0.023519 ± 0.0004 (W 2.19363e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025979 ± 0.000270247 (W 9.94193e-05) | 0.025079 ± 0.000404747 (W 0.000157427) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059268 ± 0.000278747 (W 0.000495207) | 0.059089 ± 0.000115023 (W 0.00120026) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061518 ± 0.000466083 (W 0.000111221) | 0.060518 ± 0.000370405 (W 0.000409304) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.138186 ± 0.000538733 (W 0.000922451) | 0.124956 ± 0.000105987 (W 0.000851804) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.142796 ± 0.000627455 (W 0.000787593) | 0.129836 ± 0.000831619 (W 0.000806145) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.584272 ± 0.024467 (W 0.00210853) | 0.835153 ± 0.00358617 (W 0.00299738) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.63564 ± 0.0203072 (W 0.00328642) | 0.772126 ± 0.00355882 (W 0.00360673) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 1.92927 ± 0.00302097 (W 0.00336033) | 6.6646 ± 0.00491101 (W 0.164783) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.2503 ± 0.0059686 (W 0.0062839) | 6.43487 ± 0.0462159 (W 0.163166) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.220073 ± 0.000581578 (W 0.00597607) | 0.32005 ± 0.00156289 (W 0.00136489) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.227053 ± 0.000998616 (W 0.00702639) | 0.300521 ± 0.000520779 (W 0.00661377) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.63217 ± 0.0210032 (W 0.0158911) | 6.1534 ± 0.0856533 (W 0.0356742) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.18598 ± 0.0209718 (W 0.0544827) | 6.68411 ± 0.404091 (W 0.106075) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.46823 ± 0.0082835 (W 0.00867716) | 11.4034 ± 0.0894058 (W 0.0633596) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 3.66919 ± 0.0260529 (W 0.00924088) | 11.4187 ± 0.0342905 (W 0.0299731) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31145 ± 0.00154925 (W 0.00148697) | 0.557563 ± 0.00251147 (W 0.00509569) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30927 ± 0.00124743 (W 0.00155305) | 0.552273 ± 0.00592944 (W 0.0065421) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 2.64575e-05 (W 1.34164e-05) | 0.0013 ± 5.7735e-06 (W 1.78885e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00175 ± 2.51661e-05 (W 8.34865e-05) | 0.00167 ± 5.7735e-06 (W 3.64582e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00581 ± 0.000721688 (W 2.09332e-05) | 0.00564 ± 2.51661e-05 (W 1.95243e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00687 ± 6.65833e-05 (W 4.29209e-05) | 0.006609 ± 0.000163464 (W 2.70777e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01128 ± 0.00061645 (W 2.71533e-05) | 0.02151 ± 0.00103256 (W 0.00250934) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01334 ± 8.06866e-05 (W 6.38851e-05) | 0.025439 ± 0.00379746 (W 0.00175087) | - | 🔵 colmat 1.91× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02025 ± 0.00129936 (W 9.94198e-05) | 0.036738 ± 0.00155692 (W 0.00248735) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024679 ± 0.000106927 (W 0.000121249) | 0.041759 ± 0.00252073 (W 0.00311095) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.068298 ± 0.000686319 (W 0.000542157) | 0.203773 ± 0.00546529 (W 0.0181653) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.083568 ± 0.000249313 (W 0.000344647) | 0.229143 ± 0.00131936 (W 0.00595555) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.225683 ± 0.00236817 (W 0.00376006) | 0.894242 ± 0.026184 (W 0.0389977) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.31338 ± 0.00393979 (W 0.00203388) | 1.01141 ± 0.00698801 (W 0.0631024) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00058 ± 5.7735e-06 (W 3.76829e-05) | 0.0005 ± 5.7735e-06 (W 5.49545e-05) | 0.00029 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.69 of the difference) | 🔴 colmat 2.00× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00126 ± 1.52753e-05 (W 3.89872e-05) | 0.00114 ± 5.7735e-06 (W 3.96232e-05) | 0.00056 ± 0 (W 0.000136675) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 2.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.001909 ± 2.02567e-05 (W 5.21536e-05) | 0.00175 ± 1.1547e-05 (W 1.48324e-05) | 0.00087 ± 5.7735e-06 (W 2.68328e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 2.19× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00292 ± 5.7735e-06 (W 0.000126016) | 0.00271 ± 2e-05 (W 3.17994e-05) | 0.00124 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.60 of the difference) | 🔴 colmat 2.35× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00745 ± 4.63717e-05 (W 7.0804e-05) | 0.00711 ± 5.56776e-05 (W 3.63621e-05) | 0.0032 ± 1.73205e-05 (W 1.52709e-05) | · | 🔴 colmat 2.33× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.018149 ± 0.00053563 (W 0.000651403) | 0.021349 ± 0.000328684 (W 0.00054047) | 0.01009 ± 8.71799e-05 (W 5.65615e-05) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.80× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00416 ± 3.60555e-05 (W 5.41295e-05) | 0.00401 ± 4.7648e-05 (W 4.24264e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00525 ± 5.1316e-05 (W 0.000148593) | 0.00493 ± 2.3388e-05 (W 4.33959e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012349 ± 0.000128829 (W 4.3787e-05) | 0.0179 ± 0.00143535 (W 0.00173587) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01398 ± 0.000113315 (W 9.423e-05) | 0.019939 ± 0.00222177 (W 0.00212101) | - | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024839 ± 9.50807e-05 (W 0.000148809) | 0.048519 ± 0.00264101 (W 0.00369718) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.027759 ± 0.000160728 (W 0.000166025) | 0.056028 ± 0.00185825 (W 0.00509468) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041499 ± 0.000205994 (W 0.000172541) | 0.097277 ± 0.00134257 (W 0.00455324) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045079 ± 0.000302507 (W 0.000293328) | 0.105307 ± 0.00360347 (W 0.0125122) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.142845 ± 0.000847368 (W 0.000660901) | 0.432696 ± 0.00631289 (W 0.0142378) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.255012 ± 0.00240346 (W 0.00300449) | 0.472225 ± 0.00706786 (W 0.0306683) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.481045 ± 0.00293014 (W 0.00152611) | 1.8881 ± 0.0104779 (W 0.04365) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.01541 ± 0.00668083 (W 0.00272316) | 2.15937 ± 0.0113877 (W 0.040344) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005809 ± 2.85832e-05 (W 3.80552e-05) | 0.046858 ± 0.00202013 (W 0.0016975) | - | 🔵 colmat 8.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01898 ± 0.000427688 (W 0.000175617) | 0.242543 ± 0.00197346 (W 0.00510901) | - | 🔵 colmat 12.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.041309 ± 0.000397463 (W 0.000346542) | 0.484605 ± 0.00468389 (W 0.00475559) | - | 🔵 colmat 11.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.078078 ± 0.000385293 (W 0.000372281) | 0.762476 ± 0.00991731 (W 0.0107908) | - | 🔵 colmat 9.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.352458 ± 0.0017927 (W 0.00234526) | 2.07436 ± 0.116237 (W 0.0160877) | - | 🔵 colmat 5.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 1.01448 ± 0.0124005 (W 0.00477118) | 5.62342 ± 0.0283781 (W 0.0560657) | - | 🔵 colmat 5.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.245342 ± 0.000825005 (W 0.00159747) | 1.08578 ± 0.123507 (W 0.0146711) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 2.90755 ± 0.0182638 (W 0.00692102) | 12.7354 ± 0.0789414 (W 0.12892) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.01297 ± 0.00441028 (W 0.00448951) | 3.9618 ± 0.893846 (W 0.807967) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.096917 ± 0.000218251 (W 0.00137929) | 0.366229 ± 0.000993564 (W 0.0051997) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01103 ± 7.26659e-05 (W 0.00015147) | 0.053018 ± 0.000618789 (W 0.00170622) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012509 ± 3.15753e-05 (W 0.000249035) | 0.053908 ± 0.000998324 (W 0.000956421) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.040169 ± 0.000253246 (W 0.000213624) | 0.286931 ± 0.00137027 (W 0.00487846) | - | 🔵 colmat 7.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.043009 ± 0.000269629 (W 0.000250426) | 0.285951 ± 0.00273478 (W 0.00652927) | - | 🔵 colmat 6.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.086268 ± 0.000473832 (W 0.00038186) | 0.614411 ± 0.0156434 (W 0.00485411) | - | 🔵 colmat 7.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.091637 ± 0.000450814 (W 0.000279099) | 0.606121 ± 0.034054 (W 0.00932474) | - | 🔵 colmat 6.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.149336 ± 0.000539935 (W 0.000374592) | 1.05757 ± 0.00970855 (W 0.0132069) | - | 🔵 colmat 7.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.174344 ± 0.00150321 (W 0.00131059) | 1.09087 ± 0.0675528 (W 0.0125703) | - | 🔵 colmat 6.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.480765 ± 0.00119001 (W 0.00189596) | 2.54445 ± 0.0354118 (W 0.0557926) | - | 🔵 colmat 5.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.680489 ± 0.00248092 (W 0.00396478) | 2.65058 ± 0.0154193 (W 0.0251547) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.43033 ± 0.00586872 (W 0.00716915) | 7.74951 ± 0.162834 (W 0.132933) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.23905 ± 0.0139879 (W 0.00503604) | 8.14142 ± 0.0691051 (W 0.159839) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.307101 ± 0.000731656 (W 0.00119998) | 1.16703 ± 0.0264295 (W 0.00817531) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.431887 ± 0.00180761 (W 0.00137951) | 1.22269 ± 0.0216241 (W 0.0179063) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 3.92625 ± 0.0197804 (W 0.0107762) | 16.3197 ± 0.162744 (W 0.196258) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 5.86097 ± 0.0417149 (W 0.0125688) | 16.9565 ± 0.187425 (W 2.11671) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.13084 ± 0.00892778 (W 0.00676713) | 4.37029 ± 0.0592324 (W 0.0262953) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.52794 ± 0.0475128 (W 0.00413507) | 4.96183 ± 0.183798 (W 0.302967) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.109447 ± 0.00182816 (W 0.00156509) | 0.418317 ± 0.00134396 (W 0.00568888) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.178825 ± 0.0020177 (W 0.00394624) | 0.461386 ± 0.00199077 (W 0.0032066) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033239 ± 0.000245017 (W 6.10737e-05) | 0.072457 ± 0.000204378 (W 0.00109836) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033319 ± 0.00015308 (W 0.000155162) | 0.072598 ± 9.29157e-05 (W 0.000243253) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115887 ± 0.000845001 (W 0.000419653) | 0.264072 ± 0.00210088 (W 0.0022741) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115886 ± 0.000919397 (W 0.0003155) | 0.264881 ± 0.00237877 (W 0.00198356) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.259642 ± 0.000875062 (W 0.000696359) | 0.573672 ± 0.000275379 (W 0.00141125) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.259811 ± 0.00128617 (W 0.00143371) | 0.574612 ± 0.00214851 (W 0.00145332) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.474225 ± 0.00253695 (W 0.00148561) | 0.938341 ± 0.00679302 (W 0.00354378) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.474676 ± 0.00237097 (W 0.00155511) | 0.93445 ± 0.0121674 (W 0.00286793) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.99593 ± 0.00362268 (W 0.00232544) | 4.79547 ± 0.00424444 (W 0.00552136) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.99604 ± 0.00689218 (W 0.00306666) | 4.87252 ± 0.0492865 (W 0.013531) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.49405 ± 0.0335245 (W 0.018501) | 21.095 ± 0.215925 (W 0.221528) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.50511 ± 0.0196648 (W 0.0222424) | 21.3225 ± 0.260725 (W 0.297621) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.435806 ± 0.0014665 (W 0.00195134) | 1.41233 ± 0.000807428 (W 0.012033) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.435917 ± 0.00388965 (W 0.00254843) | 1.41509 ± 0.00838998 (W 0.0145431) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.31806 ± 0.0420432 (W 0.0604555) | 18.3596 ± 0.189682 (W 0.188182) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.34248 ± 0.0964224 (W 0.0149455) | 18.3143 ± 0.57335 (W 1.26034) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.18341 ± 0.0173625 (W 0.00802901) | 21.0109 ± 0.381876 (W 1.23448) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.24136 ± 0.0435499 (W 0.0611703) | 20.9886 ± 0.680454 (W 0.276783) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.465376 ± 0.00291057 (W 0.00318087) | 1.42922 ± 0.0899522 (W 0.00583693) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.465345 ± 0.00264202 (W 0.0017738) | 1.41773 ± 0.012894 (W 0.0145962) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085157 ± 0.00118337 (W 0.000321032) | 0.096457 ± 0.00134726 (W 0.000219841) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.084998 ± 0.000859518 (W 0.000180899) | 0.097557 ± 0.00114409 (W 0.000710683) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.246423 ± 0.000527501 (W 0.00225758) | 0.401978 ± 0.0107383 (W 0.00532468) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.263532 ± 0.00187079 (W 0.00156987) | 0.399048 ± 0.00352 (W 0.00224029) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.482625 ± 0.00156494 (W 0.00189796) | 1.17601 ± 0.0107345 (W 0.00574633) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.484595 ± 0.0010183 (W 0.00189814) | 1.1751 ± 0.0106356 (W 0.0110381) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.821054 ± 0.00411889 (W 0.00373967) | 1.71096 ± 0.0167623 (W 0.0280564) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.822534 ± 0.00200926 (W 0.00166109) | 1.72765 ± 0.0232448 (W 0.0155739) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.84613 ± 0.00417318 (W 0.00592437) | 6.99857 ± 0.016292 (W 0.0268514) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.85976 ± 0.00706695 (W 0.279823) | 7.05809 ± 0.0494871 (W 0.0474748) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 10.8655 ± 0.00321542 (W 0.0124376) | 27.955 ± 0.220158 (W 1.02148) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 10.9609 ± 0.0241823 (W 0.114303) | 28.6581 ± 0.248702 (W 0.749377) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.632681 ± 0.00192944 (W 0.00238816) | 1.67308 ± 0.0328355 (W 0.00802877) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.64408 ± 0.000897571 (W 0.00249588) | 1.69433 ± 0.128819 (W 0.0307419) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 7.40655 ± 0.126646 (W 0.161902) | 23.7487 ± 0.0178804 (W 1.91122) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 7.70235 ± 0.14271 (W 0.0265683) | 24.1674 ± 0.112404 (W 2.38743) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.2231 ± 0.0359383 (W 0.0049196) | 25.4266 ± 0.164445 (W 1.24332) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.42978 ± 0.0397574 (W 0.057399) | 25.6227 ± 0.040136 (W 0.404532) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.65107 ± 0.00186558 (W 0.00199552) | 1.63962 ± 0.0147497 (W 0.0179605) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.662309 ± 0.00146865 (W 0.00128232) | 1.65611 ± 0.273424 (W 0.020615) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.039449 ± 0.000118462 (W 0.00018692) | 0.057448 ± 0.000417612 (W 0.000146813) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.039989 ± 0.000132035 (W 0.000166836) | 0.058368 ± 6.95006e-05 (W 0.000794563) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.117307 ± 0.00182519 (W 0.00105588) | 0.235913 ± 0.00113699 (W 0.00179085) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.117887 ± 0.000525307 (W 0.000373667) | 0.236613 ± 0.00284962 (W 0.00314652) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.235033 ± 0.00115528 (W 0.00142744) | 0.596412 ± 0.00335648 (W 0.00524096) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.247812 ± 0.00270141 (W 0.00172315) | 0.594611 ± 0.0033965 (W 0.00761373) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.361549 ± 0.000994756 (W 0.00169363) | 1.17737 ± 0.00825305 (W 0.0114468) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.362838 ± 0.00157174 (W 0.00175892) | 1.18433 ± 0.00649645 (W 0.00670062) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.12894 ± 0.0034772 (W 0.00198503) | 3.28119 ± 0.0897465 (W 0.0937329) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.1383 ± 0.00445218 (W 0.00604086) | 3.30772 ± 0.0296156 (W 0.0267558) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.68165 ± 0.00387237 (W 0.00725551) | 12.2344 ± 0.113483 (W 0.136055) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.72865 ± 0.0124636 (W 0.00592728) | 12.4275 ± 0.202249 (W 0.209641) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00437 ± 5.50757e-05 (W 8.09148e-05) | 0.00458 ± 0.000189297 (W 0.00025225) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0042 ± 9.53939e-05 (W 0.000109407) | 0.00483 ± 0.000296142 (W 0.00021429) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.009039 ± 8.17333e-05 (W 0.000246202) | 0.038049 ± 0.000561635 (W 0.00202023) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00877 ± 0.000226053 (W 0.000103364) | 0.037739 ± 0.00047655 (W 0.00192633) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.021869 ± 0.000126242 (W 0.000460211) | 0.047878 ± 0.0015358 (W 0.00272476) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.021779 ± 0.000479618 (W 0.000340308) | 0.051028 ± 0.00169752 (W 0.0030425) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.027749 ± 0.0001249 (W 0.000611163) | 0.083218 ± 0.00667658 (W 0.00524572) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.02769 ± 0.000458836 (W 0.00046141) | 0.083047 ± 0.0013509 (W 0.00531714) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.084168 ± 0.000602097 (W 0.0226081) | 0.372958 ± 0.0187839 (W 0.0191372) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.084948 ± 0.000165973 (W 0.000693185) | 0.362298 ± 0.00346485 (W 0.0146189) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.372739 ± 0.005653 (W 0.00500343) | 1.30192 ± 0.0379899 (W 0.0914856) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.366998 ± 0.00701799 (W 0.00491134) | 1.32916 ± 0.0290682 (W 0.0983166) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.039358 ± 0.00080802 (W 0.000928619) | 0.091737 ± 0.00132952 (W 0.00345014) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.040158 ± 0.000796455 (W 0.000723452) | 0.090577 ± 0.000664493 (W 0.00259059) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.0921 ± 0.100927 (W 0.0974979) | 3.19921 ± 0.230625 (W 0.693751) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.07109 ± 0.254379 (W 0.091167) | 3.32287 ± 0.237481 (W 0.424871) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007 ± 4.16333e-05 (W 7.16464e-05) | 0.00664 ± 2.5632e-05 (W 3.55556e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00834 ± 8.08723e-05 (W 0.000120267) | 0.00625 ± 2.08167e-05 (W 9.27265e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029119 ± 0.000262298 (W 0.0003357) | 0.035479 ± 0.00252294 (W 0.00209889) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.028519 ± 0.000175024 (W 0.000117813) | 0.028339 ± 0.000904728 (W 0.00496918) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.060668 ± 0.000637207 (W 0.00109395) | 0.088447 ± 0.00728831 (W 0.00860706) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.065058 ± 0.000606987 (W 0.00155998) | 0.068708 ± 0.00864334 (W 0.0108402) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.099687 ± 0.000519711 (W 0.000723443) | 0.209904 ± 0.00315308 (W 0.00389093) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.125596 ± 0.00246168 (W 0.000866504) | 0.136886 ± 0.0115401 (W 0.0131947) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.384598 ± 0.00262692 (W 0.0022009) | 1.58524 ± 0.0391358 (W 0.024202) | - | 🔵 colmat 4.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.607851 ± 0.00223737 (W 0.00267703) | 0.734707 ± 0.0323257 (W 0.018303) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.38723 ± 0.00379338 (W 0.00626495) | 8.67348 ± 0.0382027 (W 0.370032) | - | 🔵 colmat 6.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.54887 ± 0.00629293 (W 0.00850508) | 4.78266 ± 0.0654246 (W 0.118625) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.343589 ± 0.000325115 (W 0.00176041) | 0.743887 ± 0.00682418 (W 0.00467631) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.33159 ± 0.00224335 (W 0.00168071) | 0.392897 ± 0.00911953 (W 0.00690716) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.75191 ± 0.0354239 (W 0.0335518) | 22.2992 ± 0.0740659 (W 0.446712) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.04512 ± 0.0779277 (W 0.0991419) | 9.17032 ± 0.0559894 (W 0.0538461) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.36205 ± 0.0112757 (W 0.00802838) | 12.1215 ± 2.23693 (W 1.13692) | - | 🔵 colmat 8.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.00447 ± 0.0696399 (W 0.0110814) | 7.64608 ± 0.0847735 (W 0.0921295) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.089167 ± 0.00173379 (W 0.0010417) | 0.478525 ± 0.00419097 (W 0.0067478) | - | 🔵 colmat 5.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.154725 ± 0.000675093 (W 0.000733805) | 0.281531 ± 0.015216 (W 0.0105827) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00828 ± 0.000601082 (W 4.79197e-05) | 0.00716 ± 4.62637e-05 (W 3.30938e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01069 ± 6.40859e-05 (W 0.000134834) | 0.00822 ± 0.000119304 (W 4.66498e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037769 ± 0.000320468 (W 5.34621e-05) | 0.035019 ± 8.88819e-05 (W 4.66926e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044738 ± 0.000251635 (W 0.000227805) | 0.037909 ± 0.000125033 (W 5.68331e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.117396 ± 0.000883589 (W 0.000986691) | 0.101407 ± 0.000147309 (W 0.000734168) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.142196 ± 0.000942481 (W 0.000398069) | 0.108867 ± 0.000311341 (W 0.00140729) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.232832 ± 0.0147282 (W 0.00119746) | 0.238142 ± 0.000455507 (W 0.00126412) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.262562 ± 0.000205994 (W 0.00213534) | 0.251052 ± 0.000305511 (W 0.00191599) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.862943 ± 0.00873224 (W 0.00306566) | 2.27488 ± 0.014199 (W 0.00882947) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.02683 ± 0.00165387 (W 0.00184425) | 2.16658 ± 0.00912301 (W 0.0058079) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.73334 ± 0.0185143 (W 0.00833027) | 13.2448 ± 0.0837682 (W 0.15438) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.71907 ± 0.0217509 (W 0.0116382) | 13.336 ± 0.729088 (W 0.171727) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.433636 ± 0.00265493 (W 0.00194803) | 0.895552 ± 0.00136987 (W 0.00592565) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.419977 ± 0.000474995 (W 0.00192057) | 0.665769 ± 0.00293502 (W 0.00322054) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 7.82694 ± 0.00892697 (W 0.0200619) | 28.6377 ± 0.0971031 (W 1.17096) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.10646 ± 0.0920527 (W 0.67155) | 12.4871 ± 0.190791 (W 0.462041) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.97424 ± 0.036604 (W 0.135) | 7.94266 ± 0.112381 (W 0.0711165) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.59836 ± 0.112972 (W 0.213137) | 24.9807 ± 3.47283 (W 1.0727) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.260222 ± 0.00172527 (W 0.000986068) | 0.572982 ± 0.00258752 (W 0.00178277) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.400016 ± 0.000599175 (W 0.00260899) | 0.952811 ± 0.00876391 (W 0.00272354) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0086 ± 3.05505e-05 (W 4.42527e-05) | 0.00597 ± 5.7735e-06 (W 1.66193e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00812 ± 3.15753e-05 (W 4.62299e-05) | 0.00803 ± 2.60832e-05 (W 4.25594e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047218 ± 0.000169913 (W 9.82812e-05) | 0.046238 ± 0.00031925 (W 3.41218e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044568 ± 7.5368e-05 (W 0.000133151) | 0.044439 ± 9.58662e-05 (W 0.000161735) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071157 ± 0.000121903 (W 0.000198301) | 0.079808 ± 0.00266725 (W 0.00423499) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.068698 ± 7.50555e-05 (W 0.000123317) | 0.082477 ± 0.0038577 (W 0.00316123) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122176 ± 0.00012741 (W 0.000134536) | 0.139676 ± 0.00487123 (W 0.0167777) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.121966 ± 0.000450037 (W 0.000163463) | 0.131386 ± 0.00386772 (W 0.0057772) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.396408 ± 0.00213798 (W 0.0033086) | 0.693598 ± 0.174254 (W 0.173085) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.373198 ± 0.00152861 (W 0.00197676) | 0.507794 ± 0.0109005 (W 0.0170313) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.02168 ± 0.00178035 (W 0.0025986) | 2.1463 ± 0.121458 (W 0.163083) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.0937 ± 0.00259608 (W 0.00412235) | 2.87639 ± 0.404888 (W 0.0289635) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00077 ± 1e-05 (W 2.48998e-05) | 0.00062 ± 1.1547e-05 (W 1.30384e-05) | 0.00068 ± 0 (W 3.49285e-05) | 🔴 colmat 1.24× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00174 ± 1.73205e-05 (W 0.000144465) | 0.00144 ± 5.7735e-06 (W 3.28634e-05) | 0.00151 ± 1.52753e-05 (W 1.51658e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` (marginal: spread 0.63 of the difference) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00296 ± 1e-05 (W 0.000162863) | 0.00256 ± 1.95021e-05 (W 1.39714e-05) | 0.00254 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00419 ± 1.52753e-05 (W 5.43139e-05) | 0.0037 ± 1.48436e-05 (W 1.67332e-05) | 0.00382 ± 5.7735e-06 (W 1.66193e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0109 ± 6.65833e-05 (W 6.1849e-05) | 0.00997 ± 6e-05 (W 4.34546e-05) | 0.01119 ± 8.38272e-05 (W 3.38866e-05) | 🔴 colmat 1.09× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.026219 ± 0.000312623 (W 0.000115387) | 0.027359 ± 0.000225906 (W 0.000495172) | 0.037179 ± 0.000138276 (W 9.65567e-05) | · | 🔵 colmat 1.42× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00761 ± 4.04145e-05 (W 4.1282e-05) | 0.00729 ± 6.65833e-05 (W 4.03633e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009539 ± 9.23418e-05 (W 6.78027e-05) | 0.00714 ± 2.04206e-05 (W 6.44841e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.027039 ± 0.000107612 (W 0.000328057) | 0.033218 ± 0.00304955 (W 0.00325797) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.030149 ± 6.245e-05 (W 9.91464e-05) | 0.029289 ± 0.00436924 (W 0.00444593) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.053588 ± 0.000418139 (W 0.000387914) | 0.084928 ± 0.00524057 (W 0.00596277) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.067398 ± 0.000269629 (W 0.00153848) | 0.082917 ± 0.00586819 (W 0.00466965) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.085818 ± 0.000709025 (W 0.000587846) | 0.189284 ± 0.000638357 (W 0.0114496) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.099557 ± 0.000345987 (W 0.000364758) | 0.149066 ± 0.0181946 (W 0.014997) | - | 🔵 colmat 1.50× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.365089 ± 0.010146 (W 0.00195925) | 1.16122 ± 0.0149208 (W 0.0114449) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.423337 ± 0.000415981 (W 0.00163143) | 0.62735 ± 0.0214634 (W 0.0230219) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.28223 ± 0.0100291 (W 0.00611888) | 6.92537 ± 0.267538 (W 0.708167) | - | 🔵 colmat 5.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.65277 ± 0.00149758 (W 0.0144907) | 4.52262 ± 0.024952 (W 0.0510631) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.020289 ± 0.00018577 (W 9.97206e-05) | 0.057208 ± 0.000455082 (W 0.000896727) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.057799 ± 0.000657891 (W 0.00184875) | 0.31199 ± 0.00763024 (W 0.00328573) | - | 🔵 colmat 5.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.149995 ± 0.000396611 (W 0.000611199) | 0.623381 ± 0.00600548 (W 0.00865251) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.222013 ± 0.000447921 (W 0.0012988) | 0.967709 ± 0.035367 (W 0.0859515) | - | 🔵 colmat 4.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.689449 ± 0.00243906 (W 0.00297162) | 3.39642 ± 0.424825 (W 0.0894385) | - | 🔵 colmat 4.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 2.06797 ± 0.0648062 (W 0.00511858) | 15.906 ± 0.145937 (W 1.24073) | - | 🔵 colmat 7.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.536113 ± 0.00376264 (W 0.00371404) | 2.82042 ± 0.157611 (W 0.0898214) | - | 🔵 colmat 5.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 7.04798 ± 0.0175639 (W 0.0152503) | 55.826 ± 1.82875 (W 1.94598) | - | 🔵 colmat 7.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.48805 ± 0.300927 (W 0.0213574) | 7.7316 ± 0.367685 (W 0.126574) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.357089 ± 0.00194574 (W 0.00236428) | 0.66218 ± 0.00207803 (W 0.0091408) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034609 ± 0.000190351 (W 0.000131034) | 0.074828 ± 0.00274204 (W 0.00233159) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.025689 ± 0.00058716 (W 4.73413e-05) | 0.066988 ± 0.00165228 (W 0.0012277) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.094437 ± 0.000632166 (W 0.00051704) | 0.367179 ± 0.00584864 (W 0.00580286) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.083448 ± 0.000685726 (W 0.000263783) | 0.31617 ± 0.00149534 (W 0.00552832) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.218803 ± 0.00101766 (W 0.00147334) | 0.752306 ± 0.0177997 (W 0.00579671) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.229273 ± 0.000647881 (W 0.00213196) | 0.661819 ± 0.0227351 (W 0.00884677) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.343929 ± 0.00182775 (W 0.00174364) | 1.1699 ± 0.0465181 (W 0.022062) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.379788 ± 0.000230651 (W 0.00116954) | 1.05988 ± 0.0176135 (W 0.0162718) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.917801 ± 0.00291696 (W 0.00515757) | 3.99824 ± 0.0871785 (W 0.0358879) | - | 🔵 colmat 4.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.30202 ± 0.00304251 (W 0.00704547) | 3.37789 ± 0.173447 (W 0.0581754) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 3.00922 ± 0.264729 (W 0.00626344) | 18.2976 ± 0.848237 (W 0.156203) | - | 🔵 colmat 6.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 4.49996 ± 0.00550014 (W 0.0662606) | 13.6762 ± 1.11539 (W 0.853869) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.817705 ± 0.0569987 (W 0.00886818) | 3.01758 ± 0.0448352 (W 0.0919305) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.834743 ± 0.237759 (W 0.00286841) | 1.61594 ± 0.130834 (W 0.0142058) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 11.7957 ± 0.46416 (W 0.0772785) | 61.0809 ± 0.706178 (W 2.0095) | - | 🔵 colmat 5.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 14.4264 ± 2.02739 (W 0.0339338) | 31.912 ± 2.18411 (W 1.27171) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.66316 ± 0.289605 (W 0.0169737) | 8.34482 ± 0.391544 (W 0.0684384) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.43023 ± 0.0216855 (W 0.123103) | 14.6573 ± 3.52959 (W 0.411445) | - | 🔵 colmat 2.70× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.380768 ± 0.00431478 (W 0.00231124) | 0.681858 ± 0.000889371 (W 0.00570958) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.268991 ± 0.00162499 (W 0.00127864) | 0.678159 ± 0.0085451 (W 0.0139328) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039739 ± 0.000293655 (W 6.04591e-05) | 0.078568 ± 0.000590254 (W 5.23861e-05) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040089 ± 0.000255408 (W 0.000109855) | 0.079038 ± 0.000729292 (W 7.87801e-05) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150426 ± 0.000955048 (W 0.000692728) | 0.29692 ± 0.00142969 (W 0.00131832) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.151295 ± 0.000655769 (W 0.000270428) | 0.298201 ± 0.00114155 (W 0.000820939) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.367488 ± 0.00374738 (W 0.00164598) | 0.680809 ± 0.00121938 (W 0.00976275) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.373219 ± 0.00199308 (W 0.00113117) | 0.677709 ± 0.00453865 (W 0.00114113) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.709678 ± 0.000599567 (W 0.00194639) | 1.20994 ± 0.000434283 (W 0.00548653) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.707928 ± 0.00245017 (W 0.00332795) | 1.22789 ± 0.00242051 (W 0.00414572) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.14959 ± 0.0316663 (W 0.0732005) | 7.29554 ± 0.0151686 (W 0.00872022) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.12762 ± 0.0497405 (W 0.0968886) | 7.46682 ± 0.0125848 (W 0.629618) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 16.0911 ± 0.0821295 (W 0.193767) | 32.63 ± 1.03933 (W 0.832349) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 17.5898 ± 0.0889959 (W 0.45263) | 32.0531 ± 0.130179 (W 0.833452) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.714129 ± 0.000614951 (W 0.00245783) | 1.70338 ± 0.0793953 (W 0.0114119) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.715918 ± 0.0034008 (W 0.00334449) | 1.69324 ± 0.0132992 (W 0.0093673) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.6264 ± 0.410681 (W 0.0947257) | 31.9803 ± 0.369859 (W 1.27438) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.5981 ± 0.0580155 (W 0.121785) | 31.9442 ± 0.209817 (W 1.40493) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.4541 ± 0.0858245 (W 0.712195) | 28.2777 ± 0.144724 (W 0.268864) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.4997 ± 0.108837 (W 0.139047) | 28.4121 ± 0.168792 (W 0.319128) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.690329 ± 0.00265889 (W 0.00184603) | 1.71033 ± 0.105822 (W 0.0181727) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.689918 ± 0.00350558 (W 0.00238317) | 1.70266 ± 0.101478 (W 0.00831039) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101727 ± 0.000193477 (W 8.35356e-05) | 0.112466 ± 0.00183073 (W 0.000687531) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.101817 ± 0.0010506 (W 0.000165895) | 0.113126 ± 0.000443994 (W 0.00079307) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.3173 ± 0.000909414 (W 0.00119544) | 0.448276 ± 0.0114706 (W 0.00349448) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31931 ± 0.00243644 (W 0.00199404) | 0.444556 ± 0.00425084 (W 0.00295344) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.650719 ± 0.00224312 (W 0.00256368) | 1.31216 ± 0.0072766 (W 0.00544011) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.65413 ± 0.00223774 (W 0.00277424) | 1.30861 ± 0.00297869 (W 0.00684607) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.14161 ± 0.00478882 (W 0.0039592) | 1.85536 ± 0.0082614 (W 0.0239944) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.15908 ± 0.0683679 (W 0.00488507) | 1.86072 ± 0.0192857 (W 0.0139482) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1` | 4.41442 ± 0.0144272 (W 0.0733626) | 9.80569 ± 0.0656708 (W 0.0260056) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.37427 ± 0.0607012 (W 0.0647718) | 10.078 ± 0.377065 (W 0.27651) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 19.8277 ± 0.200578 (W 0.210306) | 42.4 ± 1.30568 (W 1.42041) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 20.2977 ± 0.726346 (W 0.218364) | 42.9283 ± 0.767353 (W 1.96683) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.95426 ± 0.00303813 (W 0.00738167) | 2.07814 ± 0.00723819 (W 0.0110675) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.991378 ± 0.00215628 (W 0.00553188) | 2.11158 ± 0.0134698 (W 0.0168628) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 18.2153 ± 0.2879 (W 0.607438) | 42.7058 ± 0.323704 (W 0.976631) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 18.2207 ± 0.35749 (W 0.568241) | 43.5027 ± 0.621322 (W 3.05242) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.7326 ± 0.487388 (W 0.898083) | 40.9526 ± 0.285432 (W 1.45578) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.2975 ± 0.0756814 (W 0.121333) | 41.95 ± 0.782477 (W 3.29695) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.95104 ± 0.00122202 (W 0.00712951) | 2.10155 ± 0.0149927 (W 0.0213398) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.976989 ± 0.00732549 (W 0.0071257) | 2.11262 ± 0.0817342 (W 0.0197253) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.050558 ± 0.000234649 (W 0.000170954) | 0.068808 ± 0.000173312 (W 0.000117342) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.050878 ± 0.000116663 (W 0.000176721) | 0.069378 ± 0.000191469 (W 0.00133735) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.152165 ± 0.000915114 (W 0.00118396) | 0.265162 ± 0.000785962 (W 0.00173856) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.152475 ± 0.000721272 (W 0.000549045) | 0.266531 ± 0.000812466 (W 0.00249293) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31698 ± 0.00132851 (W 0.00208169) | 0.6337 ± 0.00279848 (W 0.00354906) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31728 ± 0.00164151 (W 0.0011119) | 0.63241 ± 0.00415974 (W 0.00482529) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.506814 ± 0.00175938 (W 0.00192066) | 1.27051 ± 0.00182543 (W 0.0105987) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.509574 ± 0.000967592 (W 0.00208254) | 1.26862 ± 0.0032188 (W 0.0136051) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.7145 ± 0.00326096 (W 0.00475281) | 4.83784 ± 0.0123466 (W 0.151142) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.71852 ± 0.0637315 (W 0.00324121) | 4.82299 ± 0.0768867 (W 0.0873988) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 6.42574 ± 0.0169759 (W 0.0215599) | 18.2945 ± 0.470344 (W 0.281424) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.50421 ± 0.0267669 (W 0.0130867) | 18.1907 ± 0.37284 (W 0.84982) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.007099 ± 1.53948e-05 (W 0.000196034) | 0.0097 ± 0.000399625 (W 0.000451793) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.007079 ± 5.74195e-05 (W 0.000167768) | 0.009719 ± 0.000204035 (W 0.000409055) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.02176 ± 0.000106522 (W 0.000422076) | 0.032019 ± 0.00140716 (W 0.00397174) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.021359 ± 0.000353794 (W 0.000565853) | 0.032719 ± 0.00481029 (W 0.00352637) | - | 🔵 colmat 1.53× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.037078 ± 0.000178858 (W 0.000638005) | 0.081958 ± 0.00628096 (W 0.00582618) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.038518 ± 4.38216e-05 (W 0.000925114) | 0.086667 ± 0.00774381 (W 0.00461776) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.054879 ± 0.000181907 (W 0.000886358) | 0.123356 ± 0.00570379 (W 0.00604793) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.054959 ± 0.00267214 (W 0.000926435) | 0.118686 ± 0.00227016 (W 0.0093641) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.201104 ± 0.00181494 (W 0.00259506) | 0.620671 ± 0.0222238 (W 0.0459007) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.202614 ± 0.00185664 (W 0.0012943) | 0.579852 ± 0.0183098 (W 0.0392439) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.38122 ± 0.0115894 (W 0.219124) | 1.81988 ± 0.0197375 (W 0.347014) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.37391 ± 0.274879 (W 0.101599) | 1.85997 ± 0.0381416 (W 0.0710521) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.126105 ± 0.00120248 (W 0.00213915) | 0.128756 ± 0.00219041 (W 0.00433569) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.127596 ± 0.00209319 (W 0.00268403) | 0.129646 ± 0.00198404 (W 0.00406764) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.51895 ± 0.0184677 (W 0.172855) | 4.35617 ± 0.0576982 (W 0.513111) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.49752 ± 0.0452166 (W 0.126319) | 4.35032 ± 0.153671 (W 0.368276) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006049 ± 6.64605e-05 (W 3.11801e-05) | 0.00523 ± 5.7735e-06 (W 3.53157e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00723 ± 0.000109697 (W 0.000114905) | 0.00634 ± 0.000146401 (W 6.49323e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02155 ± 9.58662e-05 (W 0.000185427) | 0.024069 ± 0.0356968 (W 0.00317181) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.02393 ± 0.000128103 (W 0.000189458) | 0.035229 ± 0.00501389 (W 0.0042295) | - | 🔵 colmat 1.47× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.044228 ± 0.000226187 (W 0.000297472) | 0.063008 ± 0.00484651 (W 0.00762366) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.054938 ± 0.00031607 (W 0.00137526) | 0.074488 ± 0.00665759 (W 0.00891481) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073478 ± 0.000636894 (W 0.00041757) | 0.111367 ± 0.00826171 (W 0.00998535) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.109037 ± 0.000192718 (W 0.000591633) | 0.127516 ± 0.0109136 (W 0.0152655) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.30942 ± 0.00226242 (W 0.00234612) | 0.572252 ± 0.0220744 (W 0.0364824) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.547143 ± 0.00218179 (W 0.00286615) | 0.597931 ± 0.236752 (W 0.046125) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.22113 ± 0.00267544 (W 0.0038807) | 2.71201 ± 0.168874 (W 0.144298) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.23422 ± 0.00581426 (W 0.0103968) | 2.88798 ± 0.155146 (W 0.0805384) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.248252 ± 0.000935539 (W 0.00083192) | 0.309241 ± 0.00815204 (W 0.00398583) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.276361 ± 0.000411983 (W 0.00189819) | 0.356389 ± 0.00564713 (W 0.00705594) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.00981 ± 0.0230852 (W 0.00535603) | 4.718 ± 0.0878801 (W 0.0320001) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.88825 ± 0.0139936 (W 0.00659088) | 5.6633 ± 0.0572048 (W 0.0207395) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.984567 ± 0.00252274 (W 0.00370741) | 1.88399 ± 0.197205 (W 0.0942028) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.41117 ± 0.00385409 (W 0.00858488) | 2.79463 ± 0.0562315 (W 0.0766958) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.065677 ± 0.000461974 (W 0.000692804) | 0.120686 ± 0.00348784 (W 0.00405739) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.105056 ± 0.00144978 (W 0.00117544) | 0.159025 ± 0.204776 (W 0.00785683) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00828 ± 1.18462e-05 (W 2.15221e-05) | 0.007279 ± 2.6839e-05 (W 3.26986e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00937 ± 3.60555e-05 (W 8.61522e-05) | 0.008179 ± 8.49725e-05 (W 5.39379e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.038009 ± 0.000480139 (W 5.34247e-05) | 0.035168 ± 0.000108076 (W 4.39318e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040338 ± 0.000370446 (W 3.79895e-05) | 0.037119 ± 0.0001305 (W 7.31451e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.120936 ± 0.000467501 (W 0.00029586) | 0.101057 ± 0.000348927 (W 0.0011836) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.130815 ± 0.000673348 (W 0.00179781) | 0.108207 ± 0.00047585 (W 0.00173865) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.218703 ± 0.0158938 (W 0.00154772) | 0.236422 ± 0.000896274 (W 0.00168598) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.244263 ± 0.00198404 (W 0.0019557) | 0.235523 ± 0.00114089 (W 0.00207608) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.788736 ± 0.00258743 (W 0.00211476) | 2.09594 ± 0.00444477 (W 0.00471919) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.9514 ± 0.00490359 (W 0.00141504) | 2.06412 ± 0.0111388 (W 0.00278664) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.61663 ± 0.0321011 (W 0.00177634) | 11.7998 ± 0.106429 (W 0.144353) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.43437 ± 0.0285325 (W 0.00801459) | 11.2489 ± 0.147952 (W 0.150319) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32396 ± 0.000412957 (W 0.00171372) | 0.607481 ± 0.0029746 (W 0.00133934) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.34741 ± 0.00274862 (W 0.00146582) | 0.611681 ± 0.00155568 (W 0.00179887) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 7.01956 ± 0.0242498 (W 0.575802) | 8.15748 ± 0.0246219 (W 0.594364) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.92091 ± 0.371618 (W 0.0865411) | 8.84362 ± 0.301267 (W 0.0468597) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.88945 ± 0.0106876 (W 0.0128881) | 19.7731 ± 0.170466 (W 0.902985) | - | 🔵 colmat 4.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.36818 ± 0.106662 (W 0.0913584) | 19.1404 ± 0.185555 (W 0.943869) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.331549 ± 0.000355092 (W 0.00196836) | 0.824123 ± 0.00196953 (W 0.00195828) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.336409 ± 0.00091707 (W 0.0019968) | 0.803435 ± 0.00157456 (W 0.00231428) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00767 ± 2.51661e-05 (W 2.24989e-05) | 0.00766 ± 4.16333e-05 (W 2.93121e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00809 ± 4.87545e-05 (W 7.59289e-05) | 0.00798 ± 1.12694e-05 (W 5.41221e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043599 ± 0.000205264 (W 0.000120034) | 0.043739 ± 2.6839e-05 (W 0.000113931) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044659 ± 0.000158745 (W 0.000139529) | 0.044639 ± 0.000115902 (W 0.000152287) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.065668 ± 8.5049e-05 (W 0.000166823) | 0.073698 ± 0.000397363 (W 0.00281197) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068667 ± 5.25389e-05 (W 0.000202117) | 0.075458 ± 0.0020499 (W 0.00327081) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111967 ± 0.000225012 (W 0.000306074) | 0.130105 ± 0.00392297 (W 0.00570445) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.118726 ± 0.000184481 (W 0.000250879) | 0.138296 ± 0.00395986 (W 0.004912) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.3202 ± 0.00134001 (W 0.000943011) | 0.396797 ± 0.000554734 (W 0.0120562) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.347799 ± 0.0014817 (W 0.00123553) | 0.438596 ± 0.00461943 (W 0.0173855) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.820725 ± 0.00262045 (W 0.00400765) | 1.31522 ± 0.00490288 (W 0.0259774) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.96702 ± 0.00164807 (W 0.00363678) | 1.5058 ± 0.0126648 (W 0.0174367) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00081 ± 1.76163e-05 (W 0.000119457) | 0.00076 ± 0 (W 1.10544e-05) | 0.00064 ± 0 (W 1.94936e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.27× slower than `lapack-mkl` (marginal: spread 0.70 of the difference) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00183 ± 1e-05 (W 4.3359e-05) | 0.00174 ± 1.1547e-05 (W 2.86356e-05) | 0.00141 ± 5.7735e-06 (W 1.24579e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00282 ± 3e-05 (W 0.000194749) | 0.00269 ± 2.47049e-05 (W 3.6307e-05) | 0.00242 ± 5.7735e-06 (W 1.51658e-05) | · | 🔴 colmat 1.17× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00442 ± 4.50925e-05 (W 3.54993e-05) | 0.004289 ± 3.5171e-05 (W 4.36486e-05) | 0.00366 ± 5.7735e-06 (W 1.14978e-05) | · | 🔴 colmat 1.21× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01063 ± 0.0011491 (W 0.000126977) | 0.01035 ± 9.84395e-05 (W 0.000112296) | 0.0109 ± 1.1547e-05 (W 1.41492e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.029939 ± 0.000446356 (W 0.000918521) | 0.033509 ± 0.000333816 (W 0.000353652) | 0.037639 ± 0.000140358 (W 0.000110114) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00689 ± 5.50757e-05 (W 4.50688e-05) | 0.00585 ± 3.49333e-05 (W 2.87958e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.008119 ± 5.31068e-05 (W 7.00307e-05) | 0.00685 ± 1.52753e-05 (W 3.80552e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022899 ± 0.000142945 (W 9.09516e-05) | 0.024929 ± 0.0030271 (W 0.00248636) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.0252 ± 7.0406e-05 (W 7.05422e-05) | 0.028139 ± 0.00373275 (W 0.00405604) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.044829 ± 0.000320172 (W 0.000191584) | 0.064148 ± 0.0054923 (W 0.00614322) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.057048 ± 0.00033553 (W 0.00173338) | 0.069598 ± 0.00777313 (W 0.00984723) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.075267 ± 0.00111294 (W 0.00043153) | 0.111556 ± 0.0171822 (W 0.0108768) | - | 🔵 colmat 1.48× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.082278 ± 0.000437531 (W 0.000334654) | 0.138336 ± 0.00291205 (W 0.014249) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.288901 ± 0.00130128 (W 0.00161181) | 0.482745 ± 0.0138092 (W 0.0176912) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.538773 ± 0.00101371 (W 0.00245899) | 0.561782 ± 0.0236904 (W 0.0357229) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.05422 ± 0.00169677 (W 0.00579233) | 2.49675 ± 0.196557 (W 0.511622) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.09779 ± 0.0184229 (W 0.00338915) | 2.6615 ± 0.0696671 (W 0.058815) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009129 ± 2.00083e-05 (W 3.13241e-05) | 0.050468 ± 0.000930514 (W 0.00179329) | - | 🔵 colmat 5.53× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040848 ± 0.0022008 (W 4.88395e-05) | 0.260412 ± 0.001765 (W 0.00419142) | - | 🔵 colmat 6.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.126046 ± 0.000415812 (W 0.000223987) | 0.523254 ± 0.00927021 (W 0.00602298) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.191404 ± 0.000854712 (W 0.00123452) | 0.756086 ± 0.00920005 (W 0.0137609) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.61345 ± 0.00152014 (W 0.00304376) | 2.29112 ± 0.0106594 (W 0.0602246) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.84726 ± 0.00186284 (W 0.0079645) | 6.57094 ± 0.555951 (W 0.101239) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.419937 ± 0.00225019 (W 0.00301425) | 1.33543 ± 0.024017 (W 0.0180993) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.27054 ± 0.015833 (W 0.0195925) | 19.9845 ± 0.212302 (W 1.24001) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.19215 ± 0.0268287 (W 0.0790803) | 5.45381 ± 0.497154 (W 0.748312) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.153135 ± 0.00235922 (W 0.00181089) | 0.461045 ± 0.00870741 (W 0.0128575) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021369 ± 0.000111132 (W 3.40485e-05) | 0.066488 ± 0.00103549 (W 0.00139136) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.023259 ± 7.97517e-05 (W 6.33103e-05) | 0.069088 ± 0.167793 (W 0.00251928) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.073958 ± 0.000877572 (W 0.000135452) | 0.31528 ± 0.000578389 (W 0.0061228) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.078157 ± 0.00080699 (W 0.000152644) | 0.32115 ± 0.00782564 (W 0.00535721) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.186175 ± 0.00136759 (W 0.000863701) | 0.6345 ± 0.0109896 (W 0.00982738) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.218953 ± 0.000585605 (W 0.00209087) | 0.657699 ± 0.00414276 (W 0.10941) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.287271 ± 0.000199817 (W 0.000913329) | 0.931211 ± 0.0220542 (W 0.0149032) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.360869 ± 0.00265537 (W 0.00308634) | 1.03527 ± 0.0148226 (W 0.0195018) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.830505 ± 0.00290962 (W 0.00254395) | 2.92871 ± 0.0651384 (W 0.0334284) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.2431 ± 0.0135702 (W 0.00556916) | 3.34663 ± 0.243906 (W 0.0406701) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.7019 ± 0.00101996 (W 0.0114743) | 9.66791 ± 0.0766091 (W 0.141595) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.20551 ± 0.00341386 (W 0.0123774) | 10.5384 ± 0.331938 (W 0.877197) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.506914 ± 0.00114687 (W 0.00332489) | 1.49072 ± 0.0154179 (W 0.0148917) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.769126 ± 0.000629135 (W 0.00270068) | 1.5876 ± 0.136704 (W 0.0215624) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 8.82116 ± 0.349598 (W 0.0115803) | 26.6523 ± 0.229913 (W 2.06406) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 13.0129 ± 0.0870638 (W 0.0709831) | 28.8912 ± 1.39746 (W 1.4549) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.39463 ± 0.0466973 (W 0.305907) | 6.16145 ± 0.263143 (W 0.23568) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 3.04116 ± 0.00462418 (W 0.00722912) | 7.04698 ± 0.0481002 (W 0.0998455) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.171905 ± 0.000821164 (W 0.00189569) | 0.510933 ± 0.0128156 (W 0.0143443) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.223903 ± 0.00256401 (W 0.00250638) | 0.566182 ± 0.0100329 (W 0.00605772) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040309 ± 0.000207983 (W 4.53122e-05) | 0.078147 ± 0.000150489 (W 0.000829499) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040679 ± 0.000405512 (W 8.79784e-05) | 0.078277 ± 0.000325065 (W 9.13252e-05) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.149685 ± 0.00058731 (W 0.000197341) | 0.2939 ± 0.000743566 (W 0.00116255) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.150495 ± 0.00013476 (W 0.000541638) | 0.292691 ± 0.00217193 (W 0.000780173) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.372969 ± 0.00197273 (W 0.00153633) | 0.679648 ± 0.00250864 (W 0.001323) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.376798 ± 0.000180093 (W 0.00111938) | 0.680989 ± 0.00346566 (W 0.00125798) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.696708 ± 0.0039538 (W 0.00289466) | 1.19889 ± 0.00423252 (W 0.00438062) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.701758 ± 0.00319891 (W 0.00190754) | 1.20585 ± 0.0118307 (W 0.00467036) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.06651 ± 0.0421795 (W 0.0724768) | 7.2531 ± 0.0297903 (W 0.0101316) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.0899 ± 0.0742645 (W 0.0772173) | 7.40017 ± 0.113885 (W 0.0408655) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.4664 ± 0.191275 (W 0.228457) | 30.5745 ± 0.427939 (W 1.43294) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 14.3922 ± 0.147136 (W 0.459369) | 30.3118 ± 0.0403069 (W 1.43923) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.691229 ± 0.00177022 (W 0.00270202) | 1.70844 ± 0.0826165 (W 0.291823) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.691469 ± 0.00191584 (W 0.00272304) | 1.70579 ± 0.0298791 (W 0.0082495) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 11.5087 ± 0.169101 (W 0.651572) | 28.6437 ± 0.321573 (W 0.297216) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.4139 ± 0.115144 (W 0.115316) | 28.5364 ± 0.244351 (W 0.343045) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.565 ± 0.0946276 (W 0.15907) | 31.9519 ± 1.30994 (W 2.1619) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.5537 ± 0.0667475 (W 0.115955) | 31.9876 ± 0.213767 (W 1.09373) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.717007 ± 0.00195501 (W 0.00199777) | 1.71508 ± 0.0152674 (W 0.0550135) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.721698 ± 0.0030552 (W 0.00284796) | 1.71502 ± 0.0283153 (W 0.015454) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101487 ± 0.000999825 (W 0.000110346) | 0.113987 ± 0.000363814 (W 0.000677647) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.101407 ± 0.00168364 (W 0.000105357) | 0.114626 ± 0.000357911 (W 0.000179606) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31579 ± 0.00367529 (W 0.0017899) | 0.449525 ± 0.00113096 (W 0.00229571) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31859 ± 0.000534509 (W 0.00108205) | 0.448986 ± 0.00315796 (W 0.0040524) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.64806 ± 0.000665307 (W 0.00223172) | 1.31109 ± 0.00457227 (W 0.00834472) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.653439 ± 0.000869925 (W 0.00219649) | 1.31179 ± 0.00679652 (W 0.00884676) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.12344 ± 0.00190167 (W 0.0029078) | 1.91089 ± 0.0863296 (W 0.101013) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.12781 ± 0.00187414 (W 0.00301482) | 1.86704 ± 0.00110493 (W 0.0217855) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.35795 ± 0.246316 (W 0.189533) | 9.73469 ± 0.016425 (W 0.0402647) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 4.30329 ± 0.0230597 (W 0.0618164) | 9.83298 ± 0.107238 (W 0.0634986) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.2011 ± 0.115528 (W 0.209397) | 40.1313 ± 0.315398 (W 1.48357) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 18.5353 ± 0.170816 (W 0.860159) | 40.8725 ± 0.115045 (W 1.22162) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.938919 ± 0.00216512 (W 0.00500009) | 2.0583 ± 0.0224895 (W 0.014372) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.963649 ± 0.00616704 (W 0.00312973) | 2.0937 ± 0.0163462 (W 0.0074478) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 14.6649 ± 0.131429 (W 0.128897) | 39.6725 ± 0.295925 (W 2.00902) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.218 ± 0.205134 (W 0.941729) | 41.107 ± 0.249559 (W 1.67766) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 18.4405 ± 0.0907159 (W 0.11299) | 42.8954 ± 0.144966 (W 1.09753) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 18.6172 ± 1.24631 (W 0.0700124) | 45.0284 ± 0.712443 (W 2.03937) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.97825 ± 0.00131125 (W 0.00687601) | 2.1177 ± 0.11503 (W 0.019186) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.00335 ± 0.00593665 (W 0.00419058) | 2.13445 ± 0.012238 (W 0.0130996) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.050289 ± 0.000580896 (W 0.000148957) | 0.068998 ± 0.000172143 (W 9.87127e-05) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.050699 ± 0.000536489 (W 0.000174758) | 0.069078 ± 0.000251595 (W 0.000209256) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.151815 ± 0.000611736 (W 0.00124823) | 0.266501 ± 0.00120875 (W 0.00228497) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.151675 ± 0.00110496 (W 0.000635877) | 0.266472 ± 0.000883299 (W 0.00150756) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.3159 ± 0.000729475 (W 0.00166795) | 0.62897 ± 0.00398037 (W 0.00321257) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31722 ± 0.000932491 (W 0.00183757) | 0.6358 ± 0.00637565 (W 0.00505643) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.504354 ± 0.00215816 (W 0.00207789) | 1.26358 ± 0.00251203 (W 0.00683604) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.505895 ± 0.00178454 (W 0.0020166) | 1.26631 ± 0.00564373 (W 0.0059172) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.62983 ± 0.00613959 (W 0.00520095) | 4.85721 ± 0.0671509 (W 0.0576689) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.63014 ± 0.00423229 (W 0.00304206) | 4.79721 ± 0.104975 (W 0.105223) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.06729 ± 0.0113512 (W 0.0197171) | 16.8664 ± 0.118967 (W 0.314057) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.17912 ± 0.00942358 (W 0.00836993) | 17.3051 ± 0.421401 (W 0.305407) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0072 ± 5.7735e-06 (W 0.000191784) | 0.009989 ± 0.000375886 (W 0.000427782) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.007 ± 5.45924e-05 (W 0.000147717) | 0.009939 ± 0.000425708 (W 0.000484468) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.020009 ± 0.000161339 (W 0.000401566) | 0.026379 ± 0.00404823 (W 0.00360059) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01958 ± 0.0004362 (W 0.000234779) | 0.030589 ± 0.00250121 (W 0.00423298) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.033799 ± 0.000408534 (W 0.00115999) | 0.077857 ± 0.00347849 (W 0.00318832) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.034319 ± 0.000215484 (W 0.000325315) | 0.080007 ± 0.00377459 (W 0.00418434) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.048929 ± 0.000946837 (W 0.000480773) | 0.125256 ± 0.00393973 (W 0.0067279) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.049659 ± 0.000167482 (W 0.000501836) | 0.126336 ± 0.00214654 (W 0.00754364) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.189484 ± 0.00129526 (W 0.00124642) | 0.566553 ± 0.0257722 (W 0.0461178) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.189304 ± 0.00277249 (W 0.00109943) | 0.561732 ± 0.012625 (W 0.0382458) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.97615 ± 0.240722 (W 0.119501) | 1.71681 ± 0.0337395 (W 0.0354858) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.968889 ± 0.00642143 (W 0.135468) | 1.72731 ± 0.0127118 (W 0.0775291) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.079428 ± 0.00327658 (W 0.00105009) | 0.145026 ± 0.0022441 (W 0.00383759) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.078418 ± 0.00101201 (W 0.00154977) | 0.145636 ± 0.00331856 (W 0.00367558) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.42312 ± 0.0349265 (W 0.130861) | 4.29232 ± 0.260011 (W 0.486341) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.37236 ± 0.121866 (W 0.15719) | 4.29485 ± 0.066575 (W 0.299931) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- harness commit: `8b60775fa138e4ce063958647f83c8643933a761`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `510d679d4bcbce038a99a694839a5a9150264766098e0b2dbcd97fb728aacf7d`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms mkl --threads 16 --label p177.6-small-mkl-t16`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261229T212501Z-p177.6-small-mkl-t16/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2946354.119 kHz, median 2971316.0 kHz; max 54.375 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (24 cell(s), 13348 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (727 sample(s) across 18 cell(s); recorded; run kept).**
</details>

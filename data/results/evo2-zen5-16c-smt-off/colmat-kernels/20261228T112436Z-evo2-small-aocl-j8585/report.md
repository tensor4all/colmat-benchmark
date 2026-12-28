# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T12:18:15.148549Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.95%, worst 124.63% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 223 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.52%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00128 ± 1e-05 (W 1.58114e-05) | 0.00241 ± 6.7159e-05 (W 0.000210678) | 0.00089 ± 5.7735e-06 (W 3.16575e-05) | 🔵 colmat 1.88× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00266 ± 3.51188e-05 (W 9.28978e-05) | 0.00476 ± 3.60555e-05 (W 9.04434e-05) | 0.00346 ± 8.96289e-05 (W 0.000110995) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0039 ± 8.5049e-05 (W 7.83084e-05) | 0.0095 ± 9.01684e-05 (W 0.000120313) | 0.00501 ± 5.56776e-05 (W 0.000171071) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00758 ± 8.05005e-05 (W 4.51586e-05) | 0.041369 ± 0.00115093 (W 0.0157554) | 0.00887 ± 0.000149534 (W 9.96358e-05) | 🔵 colmat 5.46× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021379 ± 8.96289e-05 (W 7.93171e-05) | 0.121716 ± 0.001803 (W 0.00415996) | 0.021789 ± 0.000100167 (W 7.65395e-05) | 🔵 colmat 5.69× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.052279 ± 6.5041e-05 (W 0.000119161) | 0.100427 ± 0.0171266 (W 0.0364887) | 0.059249 ± 0.00114532 (W 0.000416929) | 🔵 colmat 1.92× faster than `faer` (marginal: spread 0.76 of the difference) | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.161175 ± 0.000470035 (W 0.00099851) | 0.244272 ± 0.00225531 (W 0.00346636) | 0.170145 ± 0.00126919 (W 0.00100609) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.417167 ± 0.00455323 (W 0.00243536) | 0.466296 ± 0.00582525 (W 0.0163057) | 0.820384 ± 0.00264443 (W 0.00323195) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.34264 ± 0.00251291 (W 0.00820516) | 1.33682 ± 0.0020122 (W 0.00890737) | 1.62969 ± 0.0645456 (W 0.00537906) | · | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068708 ± 0.000425245 (W 0.000494146) | 0.188054 ± 0.000546382 (W 0.00124451) | 0.072138 ± 0.00541037 (W 0.000946339) | 🔵 colmat 2.74× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.138395 ± 0.0158242 (W 0.00198441) | 0.140496 ± 0.000395462 (W 0.00160057) | 0.136526 ± 0.00210719 (W 0.00169028) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.050458 ± 0.000727622 (W 0.000268513) | 0.096427 ± 0.00133238 (W 0.00558192) | 0.051588 ± 0.000314611 (W 0.000194629) | 🔵 colmat 1.91× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053278 ± 0.000559533 (W 0.000290374) | 0.075368 ± 0.000364596 (W 0.000561788) | 0.064508 ± 0.000602038 (W 0.00048554) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00128 ± 1e-05 (W 1.26965e-05) | 0.0024 ± 5.2915e-05 (W 0.000112606) | 0.00087 ± 5.7735e-06 (W 3.4641e-05) | 🔵 colmat 1.87× faster than `faer` | 🔴 colmat 1.47× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00287 ± 2e-05 (W 5.93902e-05) | 0.0047 ± 4.93288e-05 (W 0.000152942) | 0.00335 ± 6.45781e-05 (W 9.47797e-05) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00375 ± 6.1101e-05 (W 4.40591e-05) | 0.009499 ± 9.41293e-05 (W 0.000141217) | 0.00498 ± 1e-05 (W 0.000109746) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00826 ± 3.72872e-05 (W 3.94233e-05) | 0.068767 ± 0.00657293 (W 0.0141259) | 0.00892 ± 1.53948e-05 (W 0.00016002) | 🔵 colmat 8.33× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022979 ± 7.44782e-05 (W 5.12377e-05) | 0.119296 ± 0.00397406 (W 0.026212) | 0.021499 ± 0.000106927 (W 8.69385e-05) | 🔵 colmat 5.19× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.051758 ± 0.000872514 (W 0.000159951) | 0.153955 ± 0.000600458 (W 0.0258489) | 0.052828 ± 0.00134722 (W 0.000872309) | 🔵 colmat 2.97× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.167454 ± 0.00689677 (W 0.000354981) | 0.243522 ± 0.00196628 (W 0.00388184) | 0.169705 ± 0.00137259 (W 0.000748005) | 🔵 colmat 1.45× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.415757 ± 0.000576223 (W 0.00388962) | 0.474015 ± 0.00473238 (W 0.008515) | 0.546103 ± 0.0106359 (W 0.00538031) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.33526 ± 0.00226896 (W 0.00726817) | 1.34251 ± 0.0170901 (W 0.00571999) | 1.4986 ± 0.0152569 (W 0.00508546) | · | 🔵 colmat 1.12× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052878 ± 0.000105832 (W 0.000104299) | 0.756216 ± 0.00361775 (W 0.0143822) | 0.053458 ± 0.000656836 (W 0.000200256) | 🔵 colmat 14.30× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.130575 ± 0.00538921 (W 0.00903882) | 0.146476 ± 0.0120778 (W 0.000628729) | 0.167595 ± 0.000467515 (W 0.00945167) | · | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052988 ± 0.000380487 (W 0.000378673) | 0.075477 ± 0.000153298 (W 0.000792641) | 0.058849 ± 0.00126479 (W 0.000885544) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050409 ± 0.000530139 (W 0.0011164) | 0.093947 ± 0.00234615 (W 0.00378286) | 0.051028 ± 0.000543606 (W 0.00057993) | 🔵 colmat 1.86× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00185 ± 3.78594e-05 (W 5.11859e-05) | 0.00324 ± 5.7735e-06 (W 2.54951e-05) | 0.0029 ± 8.66025e-05 (W 6.20484e-05) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00419 ± 6.65833e-05 (W 3.90922e-05) | 0.01041 ± 8.88819e-05 (W 0.000153786) | 0.00587 ± 4.53909e-05 (W 0.000161593) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01137 ± 3.21455e-05 (W 5.67036e-05) | 0.01506 ± 4.00042e-05 (W 0.000152998) | 0.012679 ± 9.29534e-05 (W 0.000476639) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025619 ± 8.62168e-05 (W 4.25124e-05) | 0.063108 ± 0.00467938 (W 0.00741742) | 0.028899 ± 0.000123452 (W 0.000180472) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.079228 ± 2.85832e-05 (W 0.000140051) | 0.115446 ± 0.000880318 (W 0.00261682) | 0.084388 ± 0.000684242 (W 0.00134436) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.187774 ± 0.00045299 (W 0.000807696) | 0.214613 ± 0.00264256 (W 0.00307429) | 0.253802 ± 0.000681469 (W 0.00131306) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.63227 ± 0.000730502 (W 0.00296178) | 0.63214 ± 0.00200208 (W 0.0031369) | 0.684369 ± 0.00689226 (W 0.00264154) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49638 ± 0.00356047 (W 0.00377387) | 1.49594 ± 0.0023365 (W 0.00469583) | 2.00745 ± 0.0266566 (W 0.00231093) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.02545 ± 0.00673292 (W 0.00612692) | 5.02781 ± 0.00572733 (W 0.0068369) | 6.5488 ± 0.0555217 (W 0.00935153) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.217873 ± 0.000670622 (W 0.0012645) | 0.288921 ± 0.0011218 (W 0.000788579) | 0.241633 ± 0.0063802 (W 0.00143292) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.31488 ± 0.000733689 (W 0.0191307) | 0.287441 ± 0.0011185 (W 0.00103762) | 0.283771 ± 0.0216201 (W 0.0206794) | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.70 of the difference) | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.188894 ± 0.0004531 (W 0.00120603) | 0.243663 ± 0.00088275 (W 0.00383993) | 0.199534 ± 0.000527039 (W 0.000413153) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194884 ± 0.00240464 (W 0.00116622) | 0.201524 ± 0.000685055 (W 0.00120947) | 0.237072 ± 0.00178283 (W 0.00108516) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00182 ± 3.4641e-05 (W 3.2836e-05) | 0.00326 ± 5.7735e-06 (W 3.10677e-05) | 0.00288 ± 6.18897e-05 (W 5.74387e-05) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00445 ± 4.72582e-05 (W 3.08901e-05) | 0.010449 ± 9.0185e-05 (W 0.000122038) | 0.00572 ± 6.245e-05 (W 0.000145661) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011459 ± 8.00021e-05 (W 3.31391e-05) | 0.014979 ± 0.000121698 (W 0.000144994) | 0.012559 ± 0.00015695 (W 9.1369e-05) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02479 ± 9.02238e-05 (W 8.09321e-05) | 0.071478 ± 0.0032127 (W 0.0086662) | 0.027669 ± 0.0001249 (W 8.37854e-05) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080747 ± 0.000166374 (W 0.000854054) | 0.114806 ± 0.00250438 (W 0.00363424) | 0.080618 ± 0.000246307 (W 0.000172053) | 🔵 colmat 1.42× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.191564 ± 0.00376937 (W 0.00114239) | 0.220673 ± 0.00103016 (W 0.00403561) | 0.228173 ± 0.00384079 (W 0.00130307) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.632919 ± 0.00296598 (W 0.00251234) | 0.63359 ± 0.00261037 (W 0.0026515) | 0.64334 ± 0.00213261 (W 0.00230358) | · | · |  |
| `gemm/512x512x512/b1` | 1.49845 ± 0.00280222 (W 0.00337131) | 1.49853 ± 0.0018754 (W 0.00380898) | 1.75845 ± 0.00773357 (W 0.00385399) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.01726 ± 0.00261653 (W 0.00911726) | 5.02088 ± 0.00563535 (W 0.00852663) | 6.61034 ± 0.0377876 (W 0.00466516) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188624 ± 0.000463279 (W 0.00141722) | 1.602 ± 0.0170006 (W 0.0117893) | 0.206753 ± 0.000439659 (W 0.00126276) | 🔵 colmat 8.49× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.31751 ± 0.00157931 (W 0.00580342) | 0.32514 ± 0.000339554 (W 0.00196072) | 0.33193 ± 0.00108509 (W 0.00243687) | · | · |  |
| `gemm/4096x64x64/b1` | 0.194874 ± 0.00120329 (W 0.000965449) | 0.201414 ± 0.000649025 (W 0.00122403) | 0.209383 ± 0.00171722 (W 0.00104913) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.189604 ± 0.000356978 (W 0.000771641) | 0.236533 ± 0.00566799 (W 0.0150328) | 0.190104 ± 0.00130496 (W 0.000239228) | 🔵 colmat 1.25× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1.1547e-05 (W 3.1305e-05) | 0.002239 ± 5.74485e-05 (W 0.00013572) | 0.00257 ± 1e-05 (W 0.000149097) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 3.95× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00191 ± 2.88675e-05 (W 4.30256e-05) | 0.00313 ± 0.000100732 (W 0.000160194) | 0.00302 ± 0.000111355 (W 9.44987e-05) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00417 ± 1.1547e-05 (W 3.12122e-05) | 0.00489 ± 9.26661e-05 (W 0.000147977) | 0.00402 ± 5.7735e-06 (W 0.000217094) | 🔵 colmat 1.17× faster than `faer` | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00475 ± 2e-05 (W 3.27109e-05) | 0.044249 ± 0.0034039 (W 0.00498143) | 0.00562 ± 8.544e-05 (W 7.40959e-05) | 🔵 colmat 9.32× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011669 ± 6.06658e-05 (W 4.59924e-05) | 0.158485 ± 0.00065041 (W 0.0324302) | 0.015469 ± 7.38941e-05 (W 9.11444e-05) | 🔵 colmat 13.58× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025459 ± 5.7735e-05 (W 7.56968e-05) | 0.115096 ± 0.0222664 (W 0.0574297) | 0.025909 ± 2.08167e-05 (W 0.000144804) | 🔵 colmat 4.52× faster than `faer` (marginal: spread 0.64 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080117 ± 0.000320208 (W 0.000111554) | 0.271491 ± 0.00628029 (W 0.0501188) | 0.079137 ± 0.000607223 (W 0.000256092) | 🔵 colmat 3.39× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.196963 ± 0.000448438 (W 0.00125357) | 0.379398 ± 0.0711241 (W 0.0653786) | 0.261041 ± 0.0065916 (W 0.00145926) | 🔵 colmat 1.93× faster than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 1.33× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.687738 ± 0.00209778 (W 0.00303192) | 0.804265 ± 0.00160552 (W 0.00635483) | 0.64263 ± 0.00315712 (W 0.00151264) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036849 ± 0.000352789 (W 0.000206415) | 0.179565 ± 0.000488669 (W 0.00138788) | 0.055148 ± 0.00651353 (W 0.000813234) | 🔵 colmat 4.87× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` (marginal: spread 0.64 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.02674 ± 0.000327735 (W 0.000112384) | 0.061518 ± 0.00242523 (W 0.00330773) | 0.029649 ± 0.000176163 (W 0.000215291) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.024749 ± 0.000261024 (W 5.36302e-05) | 0.048528 ± 0.000440886 (W 0.00189328) | 0.025499 ± 8.32666e-05 (W 9.75254e-05) | 🔵 colmat 1.96× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027549 ± 9.13072e-05 (W 7.90961e-05) | 0.039799 ± 0.00122389 (W 0.000230819) | 0.031829 ± 0.0003005 (W 0.000604003) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 5.7735e-06 (W 3.39116e-05) | 0.00219 ± 0.00020108 (W 0.000150067) | 0.00255 ± 4e-05 (W 9.13783e-05) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 3.98× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00192 ± 1.73205e-05 (W 2.38747e-05) | 0.00319 ± 5.56776e-05 (W 0.000266214) | 0.00315 ± 3.78594e-05 (W 7.09225e-05) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00292 ± 1.18462e-05 (W 3.02026e-05) | 0.00495 ± 1.48436e-05 (W 0.000130058) | 0.003999 ± 1.00167e-05 (W 0.000117615) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00446 ± 0.000100351 (W 3.50314e-05) | 0.045708 ± 0.00610628 (W 0.00470202) | 0.00552 ± 1.95021e-05 (W 0.000137602) | 🔵 colmat 10.25× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011749 ± 9.57096e-05 (W 2.98211e-05) | 0.086847 ± 0.0426318 (W 0.0095853) | 0.015169 ± 0.000100732 (W 0.000205651) | 🔵 colmat 7.39× faster than `faer` (marginal: spread 0.99 of the difference) | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027069 ± 0.000141539 (W 4.76445e-05) | 0.094557 ± 0.0669739 (W 0.0684659) | 0.025629 ± 4.98698e-05 (W 0.000132552) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082508 ± 0.000315685 (W 0.00011704) | 0.270121 ± 0.0554943 (W 0.0630493) | 0.078128 ± 0.000255148 (W 0.00138617) | 🔵 colmat 3.27× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.193464 ± 0.00125411 (W 0.00111658) | 0.288961 ± 0.0613294 (W 0.0665256) | 0.245763 ± 0.00706547 (W 0.00140827) | · | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.686607 ± 0.00903034 (W 0.00360187) | 0.806254 ± 0.0017305 (W 0.00471611) | 0.648099 ± 0.00333116 (W 0.0019451) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045889 ± 0.000171144 (W 4.53795e-05) | 0.387728 ± 0.00359943 (W 0.00811647) | 0.064468 ± 0.000632376 (W 0.000348411) | 🔵 colmat 8.45× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.030029 ± 0.000817251 (W 0.000277633) | 0.047469 ± 0.000516808 (W 0.000933382) | 0.033819 ± 0.000128582 (W 0.000843256) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.027729 ± 0.000964693 (W 5.91608e-05) | 0.038429 ± 0.00121791 (W 0.000969929) | 0.031819 ± 0.00212013 (W 0.000198444) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` (marginal: spread 1.00 of the difference) | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024489 ± 0.000156558 (W 9.56828e-05) | 0.049089 ± 0.000901669 (W 0.00120511) | 0.025479 ± 5.45619e-05 (W 0.000111383) | 🔵 colmat 2.00× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0019 ± 3.78594e-05 (W 3.79763e-05) | 0.00303 ± 6.1101e-05 (W 0.000145774) | 0.00269 ± 4.50925e-05 (W 3.84708e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0045 ± 7.63763e-05 (W 4.71169e-05) | 0.00768 ± 6.62596e-05 (W 0.000133878) | 0.00394 ± 4.58258e-05 (W 7.22496e-05) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006039 ± 5.47449e-05 (W 3.6677e-05) | 0.014839 ± 8.05419e-05 (W 0.000151398) | 0.00732 ± 5.82266e-05 (W 8.76356e-05) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01295 ± 3.99625e-05 (W 3.78061e-05) | 0.075968 ± 1.52753e-05 (W 0.0132449) | 0.01423 ± 7.63763e-05 (W 8.24821e-05) | 🔵 colmat 5.87× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039989 ± 0.000127017 (W 4.68316e-05) | 0.125497 ± 0.00101328 (W 0.0155806) | 0.040599 ± 0.000205264 (W 0.00087274) | 🔵 colmat 3.14× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.096627 ± 0.000128582 (W 0.00081934) | 0.167745 ± 0.0100065 (W 0.0238468) | 0.094147 ± 0.000602578 (W 0.00036122) | 🔵 colmat 1.74× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.30846 ± 0.000913723 (W 0.0012489) | 0.379457 ± 0.000719389 (W 0.00147181) | 0.31387 ± 0.000380395 (W 0.00150877) | 🔵 colmat 1.23× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.763466 ± 0.0031735 (W 0.0022289) | 0.784625 ± 0.00604469 (W 0.00812414) | 1.63404 ± 0.0073738 (W 0.0330303) | · | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50848 ± 0.00432031 (W 0.00453999) | 2.50373 ± 0.00662356 (W 0.0070661) | 2.72204 ± 0.0911503 (W 0.00879185) | · | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.85 of the difference) | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102907 ± 0.000465009 (W 0.00101955) | 0.285011 ± 0.000941134 (W 0.00136493) | 0.109006 ± 0.000407962 (W 0.000787174) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.162094 ± 0.000391165 (W 0.0014272) | 0.172605 ± 0.000465754 (W 0.00184272) | 0.175265 ± 0.000982395 (W 0.00554705) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.098437 ± 0.000423202 (W 0.000960036) | 0.139375 ± 0.000794668 (W 0.00549083) | 0.093437 ± 0.000886585 (W 9.86408e-05) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096827 ± 0.000148436 (W 9.5551e-05) | 0.109616 ± 0.000363965 (W 0.000184085) | 0.122996 ± 0.000595007 (W 0.00115034) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00156 ± 2.51661e-05 (W 2.88998e-05) | 0.00299 ± 2.3094e-05 (W 9.313e-05) | 0.00271 ± 3.51188e-05 (W 0.000105972) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00342 ± 7.63763e-05 (W 3.78153e-05) | 0.007579 ± 0.0001006 (W 0.000122638) | 0.004 ± 1e-05 (W 7.38241e-05) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00636 ± 4.10731e-05 (W 1.65288e-05) | 0.01469 ± 4.93288e-05 (W 9.74592e-05) | 0.00729 ± 4.04145e-05 (W 3.36482e-05) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013499 ± 7.45676e-05 (W 4.2158e-05) | 0.075328 ± 0.0149689 (W 0.0154151) | 0.01397 ± 6.02246e-05 (W 8.12115e-05) | 🔵 colmat 5.58× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040438 ± 0.000196648 (W 5.87469e-05) | 0.126895 ± 0.00371822 (W 0.0170334) | 0.040268 ± 0.000325945 (W 0.00016733) | 🔵 colmat 3.14× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093277 ± 0.00042395 (W 6.87023e-05) | 0.177045 ± 0.0115485 (W 0.0187122) | 0.092517 ± 0.000210713 (W 0.00081052) | 🔵 colmat 1.90× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.312669 ± 0.0021415 (W 0.00107969) | 0.379278 ± 0.00222068 (W 0.00601046) | 0.31167 ± 8.62168e-05 (W 0.00176492) | 🔵 colmat 1.21× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.762806 ± 0.000521929 (W 0.00190587) | 0.786165 ± 0.00421628 (W 0.00703154) | 1.3276 ± 0.0209493 (W 0.0237598) | · | 🔵 colmat 1.74× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50131 ± 0.00946772 (W 0.00817125) | 2.50183 ± 0.00561774 (W 0.00650564) | 2.61962 ± 0.0029975 (W 0.00580195) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109606 ± 0.00036969 (W 0.000968355) | 0.800904 ± 0.00553453 (W 0.0114232) | 0.093997 ± 0.000230072 (W 0.000213705) | 🔵 colmat 7.31× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.140255 ± 0.000717119 (W 0.00249586) | 0.166895 ± 0.00198913 (W 0.00260758) | 0.167685 ± 0.00119468 (W 0.00175135) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.096767 ± 0.000176163 (W 0.00066748) | 0.110046 ± 0.000360403 (W 0.00120552) | 0.110227 ± 0.000977565 (W 0.000662409) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098787 ± 0.00104835 (W 0.000181659) | 0.139496 ± 0.00663145 (W 0.00739947) | 0.093327 ± 0.000791854 (W 0.000206591) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00465 ± 0 (W 5.69842e-05) | 0.00536 ± 0.000108583 (W 4.07087e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005839 ± 6.03352e-05 (W 0.000100111) | 0.00502 ± 3.05505e-05 (W 3.67042e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01675 ± 0.000233524 (W 0.00016847) | 0.024189 ± 0.000470779 (W 0.000122614) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.02014 ± 7.54343e-05 (W 6.6553e-05) | 0.01991 ± 0.000260973 (W 0.000227131) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.038309 ± 0.00012 (W 0.000446928) | 0.057728 ± 0.000728583 (W 0.000527092) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040379 ± 0.000575529 (W 0.000304265) | 0.049648 ± 0.000318957 (W 0.00175081) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077937 ± 0.000751698 (W 0.00159603) | 0.176275 ± 0.000474655 (W 0.00224017) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097507 ± 0.000714516 (W 0.000472578) | 0.094227 ± 0.00128665 (W 0.00144609) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.201724 ± 0.00159331 (W 0.000717783) | 1.5078 ± 0.0137958 (W 0.0166528) | - | 🔵 colmat 7.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.429096 ± 0.00159192 (W 0.00219567) | 0.502326 ± 0.0207708 (W 0.014743) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.745859 ± 0.00142127 (W 0.00259764) | 8.57412 ± 0.104709 (W 0.128855) | - | 🔵 colmat 11.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.71802 ± 0.00266615 (W 0.00573412) | 3.89579 ± 0.0158756 (W 0.0393408) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.157336 ± 0.000344079 (W 0.000817649) | 0.617221 ± 0.0084634 (W 0.00569538) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.183854 ± 0.000696712 (W 0.00171831) | 0.276851 ± 0.00540358 (W 0.00340866) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.88591 ± 0.0173611 (W 0.00656913) | 22.1138 ± 0.139981 (W 0.044963) | - | 🔵 colmat 11.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.99878 ± 0.078839 (W 0.0288468) | 7.69802 ± 0.0307201 (W 0.0297638) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.01646 ± 0.0221399 (W 0.00458913) | 20.2207 ± 0.313431 (W 3.17118) | - | 🔵 colmat 19.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.1663 ± 0.01445 (W 0.207442) | 7.66814 ± 0.201547 (W 0.0800161) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.062759 ± 0.000823066 (W 0.000937834) | 0.63413 ± 0.00683452 (W 0.00458108) | - | 🔵 colmat 10.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.118466 ± 0.00153495 (W 0.000335889) | 0.236053 ± 0.00587626 (W 0.00513271) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00678 ± 6.46555e-05 (W 4.07701e-05) | 0.0061 ± 0.00014801 (W 2.33495e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008629 ± 6.05558e-05 (W 5.52196e-05) | 0.00714 ± 0.000104083 (W 4.58061e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029979 ± 0.000130767 (W 6.53452e-05) | 0.027849 ± 0.000178401 (W 7.98749e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035469 ± 9.80833e-05 (W 0.000103011) | 0.031319 ± 0.000200749 (W 0.000107564) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100017 ± 0.000173877 (W 0.000345905) | 0.079788 ± 0.000431868 (W 8.6373e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.119106 ± 0.000418749 (W 0.00118335) | 0.089817 ± 0.000207196 (W 0.00108425) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.206744 ± 0.00121485 (W 0.000925889) | 0.207434 ± 0.00106613 (W 0.000925018) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.225693 ± 0.000923573 (W 0.00156916) | 0.206424 ± 0.000525484 (W 0.00117655) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.750576 ± 0.00744445 (W 0.00194681) | 2.07766 ± 0.00363719 (W 0.00576076) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.96568 ± 0.00408555 (W 0.00277093) | 1.82899 ± 0.0200026 (W 0.00384829) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.62268 ± 0.0117366 (W 0.00543258) | 11.6642 ± 0.0465347 (W 0.00820668) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.45098 ± 0.00468355 (W 0.00512398) | 11.3445 ± 0.0391247 (W 0.0205081) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32241 ± 0.00102256 (W 0.00193168) | 0.817834 ± 0.00955582 (W 0.0013587) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.344979 ± 0.00241709 (W 0.00183267) | 0.544253 ± 0.00102751 (W 0.00373659) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.23029 ± 0.0186161 (W 0.0102654) | 27.4737 ± 0.0439424 (W 0.0264538) | - | 🔵 colmat 5.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.54333 ± 0.0389738 (W 0.0718742) | 10.7604 ± 0.0772883 (W 0.0147731) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.83938 ± 0.00807971 (W 0.00799349) | 7.09625 ± 0.0247008 (W 0.00813897) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.98499 ± 0.0323286 (W 0.0182955) | 24.1353 ± 0.128099 (W 0.0856942) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.240473 ± 0.00263129 (W 0.00163062) | 0.514294 ± 0.00216704 (W 0.0018022) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.515644 ± 0.00240477 (W 0.00198881) | 0.829844 ± 0.019371 (W 0.00349397) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00253 ± 0.000114282 (W 1.67332e-05) | 0.00274 ± 3.4641e-05 (W 2.70185e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00215 ± 1e-05 (W 3.03315e-05) | 0.00213 ± 0.000118462 (W 3.67423e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008509 ± 5.27289e-05 (W 3.11978e-05) | 0.019469 ± 0.000231035 (W 2.80054e-05) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00761 ± 2e-05 (W 5.98515e-05) | 0.01124 ± 0.000748086 (W 4.72261e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01901 ± 0.000110726 (W 6.9766e-05) | 0.032729 ± 0.000225389 (W 0.00121929) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017909 ± 0.000276653 (W 8.34823e-05) | 0.023499 ± 0.000938208 (W 0.000281452) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.030049 ± 0.000705502 (W 0.000133229) | 0.063728 ± 0.00051449 (W 0.000785385) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034549 ± 0.000376342 (W 0.000202278) | 0.043818 ± 0.00197066 (W 0.000435173) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.097586 ± 0.00128166 (W 0.000663134) | 0.354749 ± 0.00309574 (W 0.00532639) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.125416 ± 0.000900722 (W 0.000451631) | 0.220473 ± 0.00234216 (W 0.0138564) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.32682 ± 0.00100903 (W 0.00324008) | 1.23814 ± 0.0275644 (W 0.01728) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.456166 ± 0.000949698 (W 0.00231282) | 1.44315 ± 0.0524689 (W 0.0307602) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00051 ± 1.1547e-05 (W 2.16795e-05) | 0.00044 ± 1.73205e-05 (W 1.78885e-05) | 0.00063 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00109 ± 5.7735e-06 (W 1.94936e-05) | 0.00099 ± 5.7735e-06 (W 1.30384e-05) | 0.0012 ± 5.7735e-06 (W 1.63463e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00184 ± 2.51661e-05 (W 2.50998e-05) | 0.00174 ± 2.08167e-05 (W 1.73205e-05) | 0.00181 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.06× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0029 ± 3.60555e-05 (W 4.25817e-05) | 0.002739 ± 4.90951e-05 (W 2.94958e-05) | 0.00242 ± 0 (W 2.07364e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.008389 ± 0.0001095 (W 8.30735e-05) | 0.00821 ± 0.000140119 (W 9.18711e-05) | 0.005379 ± 3.23574e-05 (W 3.16575e-05) | · | 🔴 colmat 1.56× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02016 ± 0.000219523 (W 0.000207864) | 0.01945 ± 0.000503465 (W 0.000208769) | 0.019619 ± 0.000451774 (W 0.000180375) | · | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00487 ± 5.7735e-06 (W 2.66683e-05) | 0.00566 ± 7.57188e-05 (W 1.88733e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00668 ± 0 (W 5.33779e-05) | 0.00554 ± 5.03322e-05 (W 5.86617e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01691 ± 8.02517e-05 (W 0.000321879) | 0.024739 ± 0.000203716 (W 0.000136705) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021409 ± 4.96689e-05 (W 6.19128e-05) | 0.02015 ± 3.76431e-05 (W 0.000140738) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.032979 ± 0.000355715 (W 0.000392301) | 0.054928 ± 7.16961e-05 (W 0.000756476) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.041858 ± 0.000121025 (W 0.00018443) | 0.047448 ± 0.000212557 (W 0.000288037) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.059279 ± 4.55741e-05 (W 0.00063244) | 0.139136 ± 0.0015046 (W 0.00152171) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.073088 ± 0.00100684 (W 0.000179928) | 0.090398 ± 0.000451287 (W 0.00117135) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.200193 ± 0.000463279 (W 0.00105043) | 1.12518 ± 0.0176957 (W 0.0114098) | - | 🔵 colmat 5.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.260222 ± 0.00495449 (W 0.00130077) | 0.445646 ± 0.0174611 (W 0.0186754) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.702918 ± 0.00172809 (W 0.00450442) | 6.67122 ± 0.0486802 (W 0.068808) | - | 🔵 colmat 9.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.943261 ± 0.00286349 (W 0.00121118) | 3.65086 ± 0.0357152 (W 0.0364392) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01343 ± 0.000168226 (W 0.000109747) | 0.034169 ± 0.000602246 (W 0.000318544) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026569 ± 0.000160104 (W 0.000142331) | 0.164095 ± 0.000248261 (W 0.00232432) | - | 🔵 colmat 6.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.059548 ± 0.000315013 (W 0.000133154) | 0.340149 ± 0.00778933 (W 0.00401992) | - | 🔵 colmat 5.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.116607 ± 0.000395892 (W 0.000222581) | 0.559343 ± 0.0063611 (W 0.00500995) | - | 🔵 colmat 4.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.420987 ± 0.00146029 (W 0.00159509) | 2.21637 ± 0.00645341 (W 0.0145522) | - | 🔵 colmat 5.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.24937 ± 0.00111496 (W 0.00177957) | 12.6728 ± 0.109461 (W 0.0365382) | - | 🔵 colmat 10.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.353759 ± 0.000264456 (W 0.00173071) | 2.069 ± 0.0235898 (W 0.0582649) | - | 🔵 colmat 5.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.09486 ± 0.00645191 (W 0.013228) | 47.8402 ± 0.183415 (W 0.178886) | - | 🔵 colmat 11.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.48761 ± 0.221311 (W 0.0232491) | 5.22846 ± 0.0567572 (W 0.0683445) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.362228 ± 0.00151108 (W 0.00307567) | 0.479425 ± 0.00702026 (W 0.00569167) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021529 ± 0.000238607 (W 9.50589e-05) | 0.041619 ± 0.000132213 (W 0.000565347) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.0141 ± 0.000260225 (W 4.89622e-05) | 0.036149 ± 0.00028746 (W 0.000585045) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.055239 ± 0.000490048 (W 0.000469682) | 0.188974 ± 0.0023655 (W 0.00300942) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.051238 ± 0.000100664 (W 0.000134318) | 0.153635 ± 0.00209978 (W 0.00185662) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.115127 ± 0.000693268 (W 0.000836449) | 0.385418 ± 0.00621302 (W 0.00285701) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.133096 ± 0.000741436 (W 0.00118576) | 0.32864 ± 0.00743129 (W 0.0024756) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.212704 ± 0.00103939 (W 0.00241007) | 0.6464 ± 0.00561459 (W 0.00382) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.263002 ± 0.000993999 (W 0.00180959) | 0.518704 ± 0.00596933 (W 0.00330217) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.558452 ± 0.00074272 (W 0.00265964) | 2.48469 ± 0.0084586 (W 0.012933) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.907072 ± 0.00464366 (W 0.00397836) | 1.43237 ± 0.0647108 (W 0.0108577) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.21277 ± 0.0122233 (W 0.00522387) | 14.0894 ± 0.0838001 (W 0.0253858) | - | 🔵 colmat 6.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.33982 ± 0.0131 (W 0.00931236) | 6.39614 ± 0.0368601 (W 0.0160268) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.463815 ± 0.00531607 (W 0.00562188) | 2.10069 ± 0.0502098 (W 0.0762759) | - | 🔵 colmat 4.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.62241 ± 0.00579116 (W 0.00318599) | 0.760656 ± 0.00507791 (W 0.0173554) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.18245 ± 0.0150134 (W 0.0168637) | 51.4225 ± 0.177926 (W 0.0916984) | - | 🔵 colmat 6.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 11.1223 ± 0.0637379 (W 0.024374) | 18.6109 ± 0.0388807 (W 1.77624) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.42584 ± 0.72948 (W 0.0189867) | 5.54446 ± 0.178154 (W 0.0994425) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.40508 ± 0.0529808 (W 0.219817) | 9.07461 ± 0.974873 (W 0.0748053) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.376188 ± 0.00239107 (W 0.00244728) | 0.500255 ± 0.00310135 (W 0.00399029) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.195634 ± 0.000737496 (W 0.00158555) | 0.393128 ± 0.0113053 (W 0.00622248) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039529 ± 0.000326241 (W 8.78988e-05) | 0.093607 ± 0.00020664 (W 4.3589e-05) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.041149 ± 0.0003139 (W 9.73971e-05) | 0.093867 ± 0.000240278 (W 8.11123e-05) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148916 ± 0.000209046 (W 0.000753984) | 0.346659 ± 0.000626831 (W 0.00117557) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144625 ± 0.000289736 (W 0.000753747) | 0.342249 ± 0.00139312 (W 0.00147488) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.355629 ± 0.00093503 (W 0.00138871) | 0.784455 ± 0.00274462 (W 0.00127029) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.356649 ± 0.00127052 (W 0.00168197) | 0.788305 ± 0.003504 (W 0.00180844) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.684688 ± 0.00154103 (W 0.0016641) | 1.44042 ± 0.00243911 (W 0.004514) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.685639 ± 0.000273191 (W 0.00176008) | 1.44881 ± 0.000906179 (W 0.00303958) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.95157 ± 0.0102665 (W 0.00878448) | 6.94037 ± 0.0114049 (W 0.00272434) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.97351 ± 0.00749483 (W 0.00823931) | 6.94672 ± 0.0422017 (W 0.00865989) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.3082 ± 0.0442166 (W 0.0262432) | 30.6086 ± 0.483225 (W 0.368532) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.2953 ± 0.0555717 (W 0.0271649) | 29.3201 ± 0.049754 (W 0.024166) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.568321 ± 0.00115294 (W 0.00209491) | 1.04868 ± 0.00914044 (W 0.00386603) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.565362 ± 0.000156622 (W 0.00454112) | 1.05395 ± 0.00614749 (W 0.00902075) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.0391 ± 0.016472 (W 0.0341496) | 20.8339 ± 0.0304879 (W 0.0629334) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.0615 ± 0.0377711 (W 0.0353842) | 20.8823 ± 0.0590234 (W 0.0348903) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.0198 ± 0.0270421 (W 0.0114181) | 16.6485 ± 0.106581 (W 0.0561076) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.01864 ± 0.0127976 (W 0.0138086) | 16.669 ± 0.0771373 (W 0.0295472) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.516743 ± 0.000807408 (W 0.00237061) | 1.01248 ± 0.00279676 (W 0.00290383) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.515604 ± 0.000836583 (W 0.00165982) | 1.01593 ± 0.00477965 (W 0.00731129) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095557 ± 0.000531131 (W 0.000129151) | 0.121546 ± 0.00962417 (W 0.000268997) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096907 ± 0.000180093 (W 0.00102997) | 0.121546 ± 0.000287664 (W 0.000223578) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31447 ± 0.00138218 (W 0.00151825) | 0.60419 ± 0.00150235 (W 0.00293398) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31609 ± 0.00170071 (W 0.000939644) | 0.605221 ± 0.00123649 (W 0.00208334) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.64177 ± 0.0014665 (W 0.00193686) | 1.39389 ± 0.00181053 (W 0.00333283) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.643599 ± 0.00179004 (W 0.00192613) | 1.40416 ± 0.00153987 (W 0.00171324) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.14223 ± 0.002334 (W 0.0043889) | 1.83265 ± 0.000994309 (W 0.00475865) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.1547 ± 0.00433701 (W 0.00309421) | 1.84168 ± 0.00427835 (W 0.00441535) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.20672 ± 0.0213113 (W 0.00902277) | 8.54045 ± 0.0202577 (W 0.019646) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.21991 ± 0.0115795 (W 0.0122725) | 8.58395 ± 0.0328851 (W 0.0169114) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.0453 ± 0.738224 (W 0.0223405) | 35.8215 ± 0.874257 (W 0.059576) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 19.3273 ± 0.743982 (W 0.0332592) | 36.2012 ± 1.02295 (W 0.51346) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.757446 ± 0.00375579 (W 0.00356123) | 1.42792 ± 0.00371426 (W 0.00454874) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.768256 ± 0.00809413 (W 0.00366508) | 1.44239 ± 0.00535234 (W 0.00371173) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.1663 ± 0.0253102 (W 0.0287805) | 27.0399 ± 0.0174256 (W 0.0555571) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.3322 ± 0.0452083 (W 0.0342154) | 27.1178 ± 0.207636 (W 0.714236) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.152 ± 0.0153117 (W 0.0103895) | 23.2295 ± 0.0851802 (W 0.0957832) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.4117 ± 0.0187005 (W 0.0308011) | 23.2801 ± 0.0157985 (W 0.630145) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.710598 ± 0.0022617 (W 0.00431838) | 1.3896 ± 0.000756809 (W 0.00429977) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.718628 ± 0.00837462 (W 0.00168059) | 1.40148 ± 0.00119585 (W 0.0026763) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041588 ± 0.000134389 (W 0.000136946) | 0.075367 ± 0.000548316 (W 0.000101559) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.041879 ± 0.000205508 (W 0.000197176) | 0.075528 ± 0.000325592 (W 0.000827227) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112606 ± 0.000294738 (W 0.000498836) | 0.32049 ± 0.00136605 (W 0.00111004) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.121006 ± 0.00027074 (W 0.00161064) | 0.32163 ± 0.000764221 (W 0.00205011) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.216414 ± 0.000580351 (W 0.00125087) | 0.756985 ± 0.00143114 (W 0.00173676) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.218703 ± 0.00159587 (W 0.00139861) | 0.761316 ± 0.00145738 (W 0.00199629) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.375289 ± 0.00150485 (W 0.00191795) | 1.44457 ± 0.00131112 (W 0.00334346) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.377088 ± 0.00147075 (W 0.0019133) | 1.45029 ± 0.00285501 (W 0.00304238) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.2457 ± 0.00554513 (W 0.00140014) | 4.4137 ± 0.0155123 (W 0.0146711) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.24247 ± 0.00920136 (W 0.00258567) | 4.42462 ± 0.0224301 (W 0.00772863) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.64742 ± 0.0128487 (W 0.00724456) | 15.2928 ± 0.302876 (W 0.0338077) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.56717 ± 0.028721 (W 0.00734799) | 15.3045 ± 0.0507248 (W 0.0115717) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.188124 ± 0.000617981 (W 0.000974278) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.92896 ± 0.00312001 (W 0.00196383) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.2543 ± 0.00635001 (W 0.00450777) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.43983 ± 0.0148423 (W 0.00442628) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.8452 ± 0.0594839 (W 0.0317675) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 149.193 ± 0.941925 (W 0.679777) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.005189 ± 0.000121149 (W 0.000141281) | 0.004619 ± 4.09512e-05 (W 5.71069e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00545 ± 2.51661e-05 (W 0.000149048) | 0.00456 ± 3.00056e-05 (W 7.44869e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.010709 ± 0.000374607 (W 0.00039231) | 0.01291 ± 2.91605e-05 (W 0.00033101) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00967 ± 0.000141774 (W 0.000181841) | 0.01298 ± 0.000182392 (W 0.000327129) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.021069 ± 0.000365559 (W 0.000578731) | 0.033969 ± 0.000450333 (W 0.000815843) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.020299 ± 7.93725e-05 (W 0.000192821) | 0.033859 ± 0.000427992 (W 0.000724093) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.035409 ± 9.16515e-05 (W 0.00112326) | 0.056238 ± 0.00102644 (W 0.000971151) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.035409 ± 0.000670994 (W 0.000579413) | 0.055778 ± 0.000356511 (W 0.00112032) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.145185 ± 0.000857555 (W 0.00159001) | 0.219403 ± 0.00187129 (W 0.00704165) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.145866 ± 0.00100199 (W 0.00161787) | 0.224683 ± 0.00229522 (W 0.00718213) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.918141 ± 0.0105122 (W 0.0063536) | 1.14209 ± 0.0947405 (W 0.137772) | - | 🔵 colmat 1.24× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.921841 ± 0.00914884 (W 0.00407624) | 1.33876 ± 0.0321267 (W 0.0637151) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066178 ± 0.00202436 (W 0.00349714) | 0.073488 ± 0.00192242 (W 0.0020032) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.067208 ± 0.000835045 (W 0.00215576) | 0.071408 ± 0.000348755 (W 0.00296867) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.17409 ± 0.012147 (W 0.0172047) | 2.68832 ± 0.273839 (W 0.275395) | - | 🔵 colmat 1.24× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.15503 ± 0.0103509 (W 0.0264074) | 2.72252 ± 0.00481097 (W 0.0387418) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00378 ± 6.69104e-05 (W 4.52791e-05) | 0.00394 ± 6.37992e-05 (W 3.09063e-05) | 0.00288 ± 6.55744e-05 (W 4e-05) | · | 🔴 colmat 1.31× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004769 ± 8.50314e-05 (W 3.3544e-05) | 0.004899 ± 5.55908e-05 (W 3.62933e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01415 ± 6.61589e-05 (W 8.55289e-05) | 0.01672 ± 0.000171892 (W 0.000162457) | 0.017839 ± 6.02771e-05 (W 4.34546e-05) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01648 ± 0.000132791 (W 0.000141479) | 0.019349 ± 0.000180306 (W 0.000164658) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026829 ± 8.88819e-05 (W 0.00030979) | 0.036599 ± 0.000209841 (W 0.000944076) | 0.046129 ± 0.000237978 (W 0.000154189) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032169 ± 0.000136504 (W 0.000225655) | 0.048208 ± 0.00024364 (W 0.00162105) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050078 ± 1.53948e-05 (W 0.000439035) | 0.070598 ± 0.000770195 (W 0.000462588) | 0.081398 ± 0.000117189 (W 0.000319477) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.084258 ± 0.00056525 (W 0.00083113) | 0.080008 ± 0.000535369 (W 0.00116942) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.174164 ± 2.46374e-05 (W 0.000775382) | 0.382939 ± 0.0164144 (W 0.015251) | 0.210813 ± 0.00157287 (W 0.00205319) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.367978 ± 0.00155935 (W 0.00246228) | 0.407678 ± 0.0122268 (W 0.0133801) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.646629 ± 0.0014761 (W 0.00278837) | 1.75308 ± 0.058949 (W 0.0324529) | 1.62956 ± 0.00637345 (W 0.00640221) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.44146 ± 0.00455213 (W 0.00388173) | 1.86281 ± 0.0108765 (W 0.0383559) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.110497 ± 0.000607972 (W 0.00225248) | 0.212903 ± 0.000110151 (W 0.0016057) | 0.164915 ± 0.00327029 (W 0.00249213) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128946 ± 0.00126477 (W 0.000705445) | 0.230473 ± 0.00043257 (W 0.00166928) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.51264 ± 0.0111632 (W 0.00333953) | 3.36646 ± 0.0102184 (W 0.00975708) | 4.13872 ± 0.056681 (W 0.00673417) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.79683 ± 0.00358498 (W 0.00458814) | 3.65446 ± 0.00683171 (W 0.00678768) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.884512 ± 0.00116184 (W 0.00230389) | 1.78978 ± 0.0126269 (W 0.0753782) | 4.65533 ± 0.00355644 (W 0.00880711) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 5.26× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.15958 ± 0.00622611 (W 0.00455885) | 1.87957 ± 0.044554 (W 0.0899035) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.039109 ± 0.000130512 (W 0.000260519) | 0.069828 ± 0.00268268 (W 0.00216245) | 0.063378 ± 0.000391067 (W 0.00056189) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.056038 ± 0.000340906 (W 0.000246356) | 0.088377 ± 2.85832e-05 (W 0.00282998) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006609 ± 4.52806e-05 (W 4.02144e-05) | 0.00592 ± 0.000112398 (W 2.97019e-05) | 0.023019 ± 0.000165227 (W 0.000192466) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 3.48× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00749 ± 3.60555e-05 (W 4.37756e-05) | 0.00701 ± 0.00012822 (W 7.70532e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029679 ± 0.000135769 (W 5.4037e-05) | 0.027679 ± 0.000162143 (W 6.68072e-05) | 0.154535 ± 0.000334215 (W 0.000821797) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 5.21× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031989 ± 0.000119304 (W 8.56154e-05) | 0.030479 ± 0.000380395 (W 7.36885e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100167 ± 0.000530126 (W 0.000318072) | 0.080108 ± 0.000424661 (W 8.07979e-05) | 0.501944 ± 0.000697302 (W 0.00117526) | 🔴 colmat 1.25× slower than `faer` | 🔵 colmat 5.01× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.110006 ± 0.0011852 (W 0.000449769) | 0.088307 ± 0.000276104 (W 0.00151498) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.211493 ± 0.000395774 (W 0.00158512) | 0.203984 ± 0.00110081 (W 0.00185953) | 1.1783 ± 0.0011837 (W 0.00116987) | · | 🔵 colmat 5.57× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.209164 ± 0.001715 (W 0.000935591) | 0.191584 ± 0.000847191 (W 0.00115984) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.755666 ± 0.00280726 (W 0.00188312) | 1.89696 ± 0.0208074 (W 0.00780888) | 10.2204 ± 0.0274039 (W 0.00801515) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 13.53× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.910922 ± 0.00436516 (W 0.00203249) | 1.73733 ± 0.00433569 (W 0.00567832) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.62444 ± 0.0116279 (W 0.00752747) | 9.90122 ± 0.0457377 (W 0.0100226) | 290.043 ± 24.3387 (W 1.71027) | 🔵 colmat 3.77× faster than `faer` | 🔵 colmat 110.52× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.18584 ± 0.0432632 (W 0.00741516) | 9.38313 ± 0.0629326 (W 0.00840697) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.272372 ± 0.000508731 (W 0.00189546) | 0.528494 ± 0.000450592 (W 0.00216344) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.288441 ± 0.00168693 (W 0.00221492) | 0.486005 ± 0.00131584 (W 0.00162223) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.29474 ± 0.0114783 (W 0.0184079) | 6.93555 ± 0.0236641 (W 0.0198534) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.17837 ± 0.0244012 (W 0.0172881) | 6.77031 ± 0.00780202 (W 0.0326583) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 6.41745 ± 0.0493785 (W 0.0053528) | 18.2097 ± 0.129439 (W 0.111093) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.71859 ± 0.010649 (W 0.00560507) | 17.2619 ± 0.0175213 (W 0.0199855) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.470535 ± 0.00162336 (W 0.00129043) | 0.736986 ± 0.00189503 (W 0.001568) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.459055 ± 0.00132917 (W 0.00169705) | 0.681638 ± 0.0030015 (W 0.00627638) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0017 ± 1e-05 (W 1.51658e-05) | 0.00187 ± 5.7735e-06 (W 1.39714e-05) | 0.00175 ± 0.000355949 (W 7.69415e-05) | 🔵 colmat 1.10× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00215 ± 1e-05 (W 4.28859e-05) | 0.00231 ± 1.1547e-05 (W 3.28634e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00619 ± 5.68624e-05 (W 2.88323e-05) | 0.00885 ± 0.00173394 (W 2.60615e-05) | 0.00891 ± 0.00113808 (W 0.000151695) | · | 🔵 colmat 1.44× faster than `lapack-aocl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00767 ± 3e-05 (W 5.02713e-05) | 0.01136 ± 0.000799481 (W 4.22291e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01498 ± 5.03322e-05 (W 0.000102124) | 0.01994 ± 0.000940947 (W 0.000163268) | 0.01688 ± 0.000115182 (W 5.03815e-05) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01802 ± 0.000186968 (W 0.000124271) | 0.023919 ± 0.000830681 (W 0.000310819) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025149 ± 0.000507149 (W 7.63695e-05) | 0.037119 ± 0.0013927 (W 0.000845618) | 0.030039 ± 0.00153366 (W 0.000304844) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.031309 ± 0.00031 (W 0.000158812) | 0.043019 ± 0.00185396 (W 0.000317758) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.081887 ± 0.000242693 (W 0.000393832) | 0.165064 ± 0.0178019 (W 0.0144881) | 0.097827 ± 0.00122307 (W 0.00154331) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.104287 ± 0.000965971 (W 0.000484934) | 0.183774 ± 0.00428492 (W 0.0161153) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.30231 ± 0.00308105 (W 0.00354074) | 0.563142 ± 0.0203646 (W 0.0167646) | 0.368059 ± 0.00033205 (W 0.00262822) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.375038 ± 0.00386104 (W 0.00166992) | 0.631391 ± 0.0151289 (W 0.0240959) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00059 ± 2.08167e-05 (W 2.34521e-05) | 0.00051 ± 1.1547e-05 (W 1.34164e-05) | 0.00052 ± 1e-05 (W 1.30384e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00123 ± 1.52753e-05 (W 2.48998e-05) | 0.00113 ± 5.7735e-06 (W 1.51658e-05) | 0.00097 ± 1.52753e-05 (W 2.30217e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00204 ± 1e-05 (W 3.11448e-05) | 0.00191 ± 6.80686e-05 (W 3.53553e-05) | 0.00144 ± 5.7735e-06 (W 1.81659e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 1.00 of the difference) | 🔴 colmat 1.42× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00317 ± 5.1316e-05 (W 2.81638e-05) | 0.003 ± 2.08167e-05 (W 1.26174e-05) | 0.00197 ± 1e-05 (W 1.60062e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.61× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00936 ± 6.35085e-05 (W 0.00015334) | 0.00929 ± 0.000118462 (W 3.44413e-05) | 0.00445 ± 5.7735e-06 (W 1.48728e-05) | · | 🔴 colmat 2.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02293 ± 0.000411279 (W 0.0010585) | 0.022679 ± 0.000242487 (W 0.000227168) | 0.01749 ± 0.000987193 (W 0.00021629) | · | 🔴 colmat 1.31× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00436 ± 2e-05 (W 2.38747e-05) | 0.00425 ± 4.6188e-05 (W 4.87852e-05) | 0.00312 ± 9.2376e-05 (W 5.98431e-05) | · | 🔴 colmat 1.40× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00544 ± 3.60555e-05 (W 5.15771e-05) | 0.00525 ± 6.08276e-06 (W 3.4716e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.015059 ± 9.12159e-05 (W 0.000105865) | 0.01627 ± 8.83195e-05 (W 0.000471709) | 0.01705 ± 0.000166233 (W 3.80697e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017319 ± 6.10765e-05 (W 5.38173e-05) | 0.01904 ± 0.000275512 (W 0.000216352) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028539 ± 0.000161967 (W 0.000112472) | 0.035239 ± 0.000130512 (W 0.000235372) | 0.042409 ± 0.000686972 (W 0.000736762) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033369 ± 0.000147986 (W 0.000149231) | 0.045769 ± 0.000103923 (W 0.00160356) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.050349 ± 0.000203495 (W 0.000266969) | 0.066708 ± 0.000260832 (W 0.000680647) | 0.069837 ± 0.000584303 (W 0.000899263) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057038 ± 0.000238607 (W 0.000651498) | 0.074868 ± 0.0003751 (W 0.000588209) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.164574 ± 0.00045417 (W 0.000786576) | 0.32355 ± 0.0117476 (W 0.0150393) | 0.166505 ± 0.00286621 (W 0.00456959) | 🔵 colmat 1.97× faster than `faer` | · | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.366079 ± 0.00272023 (W 0.00289009) | 0.353049 ± 0.00165969 (W 0.0173575) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.606261 ± 0.0033902 (W 0.00331772) | 1.5344 ± 0.0100243 (W 0.0313775) | 0.723787 ± 0.00453769 (W 0.00686706) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.4106 ± 0.00646094 (W 0.00561257) | 1.65062 ± 0.0146084 (W 0.0380191) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00568 ± 1.52753e-05 (W 4.46004e-05) | 0.027289 ± 0.000538467 (W 0.000380946) | 0.00474 ± 8.0829e-05 (W 2.58844e-05) | 🔵 colmat 4.80× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020519 ± 0.000285832 (W 7.01449e-05) | 0.126506 ± 0.00212298 (W 0.00173538) | 0.025609 ± 0.000219393 (W 0.000684568) | 🔵 colmat 6.17× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.051658 ± 0.00012546 (W 8.1045e-05) | 0.247182 ± 0.00573034 (W 0.00191597) | 0.076368 ± 0.000667203 (W 0.000977202) | 🔵 colmat 4.78× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107937 ± 0.000230261 (W 0.000104987) | 0.367879 ± 0.00317297 (W 0.00403193) | 0.164855 ± 0.00100321 (W 0.0037741) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.388588 ± 0.0014404 (W 0.00133031) | 1.05077 ± 0.0191394 (W 0.00696301) | 0.507164 ± 0.00314605 (W 0.00880858) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 1.14146 ± 0.00117751 (W 0.00160888) | 2.91764 ± 0.00112278 (W 0.0066862) | 1.91457 ± 0.00862861 (W 0.0126979) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.305251 ± 0.002 (W 0.00157894) | 0.582281 ± 0.00741159 (W 0.00349017) | 0.405447 ± 0.00220658 (W 0.00286745) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 3.98931 ± 0.0076507 (W 0.00645931) | 9.30506 ± 0.126846 (W 0.0467207) | 3.65969 ± 0.00810005 (W 0.00846947) | 🔵 colmat 2.33× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.8082 ± 0.00863721 (W 0.00338934) | 2.6913 ± 0.0411675 (W 0.0513858) | 10.7698 ± 0.0186058 (W 0.0544873) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 5.96× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.106906 ± 0.000476494 (W 0.000530211) | 0.203713 ± 0.00178197 (W 0.00699883) | 0.670199 ± 0.00716203 (W 0.0034065) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 6.27× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01128 ± 0.000140001 (W 1.94216e-05) | 0.034509 ± 8.7178e-05 (W 0.000503756) | 0.01151 ± 4.72582e-05 (W 4.33855e-05) | 🔵 colmat 3.06× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012879 ± 4.00042e-05 (W 7.18352e-05) | 0.036019 ± 0.000354284 (W 0.000428506) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.043369 ± 0.000455741 (W 0.0001949) | 0.145595 ± 0.000208806 (W 0.00129163) | 0.131246 ± 0.00187061 (W 0.0037469) | 🔵 colmat 3.36× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.047379 ± 9.50438e-06 (W 0.000101056) | 0.150606 ± 0.000786357 (W 0.00146928) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.094797 ± 7.81025e-05 (W 0.000218014) | 0.30123 ± 0.00759589 (W 0.00337433) | 0.260462 ± 0.00313028 (W 0.00575735) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.123546 ± 0.000473533 (W 0.00102218) | 0.32974 ± 0.00392035 (W 0.0017613) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.179034 ± 0.00133045 (W 0.00119534) | 0.430237 ± 0.00337944 (W 0.0019415) | 0.518114 ± 0.003005 (W 0.00761213) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.249222 ± 0.00154597 (W 0.00146419) | 0.496034 ± 0.00146793 (W 0.00275427) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.511134 ± 0.00069217 (W 0.0014185) | 1.2618 ± 0.00777361 (W 0.00900681) | 1.8501 ± 0.00587725 (W 0.0177037) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 3.62× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.843663 ± 0.00175424 (W 0.00457742) | 1.33746 ± 0.00388163 (W 0.00646056) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.8153 ± 0.00470051 (W 0.00366177) | 4.16403 ± 0.00257312 (W 0.0297304) | 10.2885 ± 0.0238152 (W 0.0355771) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 5.67× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.03263 ± 0.0142742 (W 0.00406633) | 4.31966 ± 0.0312101 (W 0.120827) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.369168 ± 0.00235113 (W 0.00172281) | 0.691418 ± 0.00718289 (W 0.00295212) | 0.746067 ± 0.00615138 (W 0.00967734) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.564882 ± 0.00177755 (W 0.00149876) | 0.720577 ± 0.00421996 (W 0.0178715) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.45999 ± 0.119117 (W 0.0148426) | 13.344 ± 0.0073752 (W 0.0467417) | 10.156 ± 0.201245 (W 0.0185011) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 9.65159 ± 0.0344178 (W 0.011409) | 14.3044 ± 0.334936 (W 0.675322) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.94374 ± 0.00789145 (W 0.00590959) | 2.99555 ± 0.0368792 (W 0.0739702) | 12.1072 ± 0.111402 (W 0.035483) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 6.23× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.23061 ± 0.00695576 (W 0.00430486) | 3.18625 ± 0.0209454 (W 0.0391056) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.120437 ± 0.000594775 (W 0.000722966) | 0.217224 ± 0.00149402 (W 0.00354433) | 0.763196 ± 0.00429923 (W 0.00486897) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 6.34× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.137866 ± 0.00118461 (W 0.00104341) | 0.241062 ± 0.000763486 (W 0.00307372) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039719 ± 0.000217371 (W 5.90525e-05) | 0.094757 ± 0.000274287 (W 0.000115888) | 0.079488 ± 0.000576397 (W 9.36018e-05) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.041189 ± 0.000312623 (W 0.000173385) | 0.094897 ± 0.000551936 (W 0.00113542) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.151575 ± 4.72582e-05 (W 0.000170623) | 0.359498 ± 0.00133578 (W 0.00193761) | 0.143046 ± 0.000526736 (W 0.000859221) | 🔵 colmat 2.37× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.147695 ± 0.000918149 (W 0.00032301) | 0.355849 ± 0.000797615 (W 0.000995042) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.361718 ± 0.00129023 (W 0.00129566) | 0.788225 ± 0.00149941 (W 0.00189567) | 0.343029 ± 0.00310655 (W 0.000773729) | 🔵 colmat 2.18× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.366278 ± 0.00734264 (W 0.00136018) | 0.792495 ± 0.000529371 (W 0.00214299) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.67145 ± 0.00199726 (W 0.00124812) | 1.39753 ± 0.00201097 (W 0.00368004) | 0.719868 ± 0.00111384 (W 0.00278849) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.672458 ± 0.00148787 (W 0.00183263) | 1.4 ± 0.00013123 (W 0.00294456) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.87094 ± 0.00522828 (W 0.00902131) | 6.83027 ± 0.00356064 (W 0.00698886) | 4.0147 ± 0.0322455 (W 0.00594691) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.87282 ± 0.00414453 (W 0.00666319) | 6.82691 ± 0.0159748 (W 0.0216989) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.2649 ± 0.0265019 (W 0.0187409) | 28.0491 ± 0.457958 (W 0.031081) | 31.9294 ± 0.264751 (W 0.0239014) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 11.2938 ± 0.0215393 (W 0.0283629) | 27.2861 ± 0.544195 (W 0.0332995) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.514884 ± 0.00103522 (W 0.00248064) | 1.0038 ± 0.000640597 (W 0.00497287) | 0.60946 ± 0.000689362 (W 0.00242745) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.517684 ± 0.00174237 (W 0.00239057) | 1.00673 ± 0.0018159 (W 0.00422934) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 7.94125 ± 0.00433943 (W 0.00952333) | 16.7524 ± 0.0535461 (W 0.0643381) | 9.79354 ± 0.00614682 (W 0.0220844) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 7.93288 ± 0.00335988 (W 0.0111342) | 16.717 ± 0.0644408 (W 0.0384296) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.9643 ± 0.0771465 (W 0.0236086) | 20.8641 ± 0.0745884 (W 0.0414548) | 39.0642 ± 0.463018 (W 0.097258) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.995 ± 0.00276991 (W 0.0171878) | 20.9291 ± 0.0379544 (W 0.0336531) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.559532 ± 0.00136121 (W 0.00392425) | 1.03658 ± 0.00102578 (W 0.00768571) | 1.3645 ± 0.00480204 (W 0.00489902) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.560693 ± 0.00056955 (W 0.00445033) | 1.04128 ± 0.0054948 (W 0.00824513) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096947 ± 0.000357957 (W 0.000119341) | 0.122546 ± 0.000142945 (W 0.0010627) | 0.112177 ± 0.000195986 (W 0.000308997) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097357 ± 0.0004517 (W 0.00123726) | 0.123566 ± 0.00143075 (W 0.000251257) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31551 ± 0.000125831 (W 0.000947692) | 0.63403 ± 0.000637887 (W 0.00163683) | 0.440666 ± 0.0103762 (W 0.00557771) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31486 ± 0.00101746 (W 0.00121615) | 0.63358 ± 0.00104749 (W 0.00180849) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.646139 ± 0.00256448 (W 0.00133795) | 1.39219 ± 0.000805214 (W 0.00211449) | 0.895831 ± 0.00764223 (W 0.00529912) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.649669 ± 0.00255515 (W 0.00219505) | 1.40303 ± 0.00155553 (W 0.00289493) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.13175 ± 0.00371823 (W 0.00321408) | 1.81759 ± 0.00321495 (W 0.00411162) | 1.60117 ± 0.000868178 (W 0.010214) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13661 ± 0.00220928 (W 0.00308032) | 1.82758 ± 0.00825705 (W 0.00548806) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.11566 ± 0.0028612 (W 0.0072809) | 8.45629 ± 0.0124693 (W 0.0207503) | 7.27683 ± 0.0278367 (W 0.016646) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.12984 ± 0.0119085 (W 0.00532466) | 8.5054 ± 0.0169716 (W 0.0198755) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 16.0626 ± 0.0123409 (W 0.0245794) | 34.1391 ± 0.29557 (W 0.0582849) | 54.4246 ± 0.310957 (W 0.168416) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 16.1231 ± 0.0396703 (W 0.0243095) | 34.0503 ± 0.498451 (W 0.11483) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.712056 ± 0.00175162 (W 0.00282156) | 1.39843 ± 0.00192054 (W 0.0030326) | 1.30554 ± 0.00590664 (W 0.00539518) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.720427 ± 0.000808814 (W 0.00276849) | 1.40896 ± 0.0107611 (W 0.00414837) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.2037 ± 0.0158171 (W 0.0257881) | 23.134 ± 0.0533958 (W 0.101484) | 20.7009 ± 0.250396 (W 0.0330999) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.3968 ± 0.0333639 (W 0.0163226) | 23.4319 ± 0.819927 (W 2.50425) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.1598 ± 0.0435965 (W 0.0595016) | 27.0903 ± 0.0227768 (W 0.0593831) | 81.4279 ± 0.987756 (W 0.22668) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 5.37× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.3508 ± 0.0282672 (W 0.0251921) | 27.2748 ± 0.0693335 (W 0.0950137) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.759115 ± 0.00169698 (W 0.00483413) | 1.43455 ± 0.00426854 (W 0.00438111) | 2.97318 ± 0.211907 (W 0.019608) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 3.92× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.766176 ± 0.00148669 (W 0.00295034) | 1.443 ± 0.00263216 (W 0.00910172) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041669 ± 0.000285015 (W 0.000131203) | 0.074728 ± 0.000189033 (W 0.000108836) | 0.072098 ± 0.000438904 (W 0.000128819) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.041958 ± 0.000333816 (W 0.00018969) | 0.075318 ± 0.000252943 (W 0.000749962) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.111657 ± 0.00025865 (W 0.000264772) | 0.32124 ± 0.000753665 (W 0.00105735) | 0.794295 ± 0.00452042 (W 0.0105353) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 7.11× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.120416 ± 0.000207445 (W 0.00116382) | 0.32197 ± 0.000875066 (W 0.00173636) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.216632 ± 0.000262763 (W 0.00156287) | 0.756675 ± 0.00133457 (W 0.00248472) | 0.669068 ± 0.00381199 (W 0.0109304) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 3.09× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.218743 ± 0.000736139 (W 0.00129165) | 0.764756 ± 0.00404757 (W 0.00211998) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.372968 ± 0.00348446 (W 0.00152681) | 1.44632 ± 0.00414947 (W 0.00343258) | 1.16596 ± 0.00267062 (W 0.0105983) | 🔵 colmat 3.88× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.374709 ± 0.00331252 (W 0.00211272) | 1.44691 ± 0.00242925 (W 0.00407175) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.21974 ± 0.00406294 (W 0.00323054) | 4.37454 ± 0.00984239 (W 0.0150342) | 4.56253 ± 0.00906438 (W 0.0159058) | 🔵 colmat 3.59× faster than `faer` | 🔵 colmat 3.74× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.21107 ± 0.00783299 (W 0.00284513) | 4.40683 ± 0.0178653 (W 0.0167194) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.5081 ± 0.0139693 (W 0.00991197) | 14.4831 ± 0.0320975 (W 0.0156523) | 22.3186 ± 0.15486 (W 0.0508231) | 🔵 colmat 3.21× faster than `faer` | 🔵 colmat 4.95× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 4.44047 ± 0.0105783 (W 0.00555086) | 14.5851 ± 0.0449183 (W 0.104241) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.203133 ± 0.00024966 (W 0.00102267) | - | 0.203004 ± 0.000215174 (W 0.0008004) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.918792 ± 0.00205173 (W 0.00118312) | - | 0.92303 ± 0.00155566 (W 0.00210601) | - | · | `*` one row has no measurement here |
| `eig/n96/b1` | 3.09956 ± 0.0112451 (W 0.00549324) | - | 4.08428 ± 0.0219921 (W 0.00593081) | - | 🔵 colmat 1.32× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.28739 ± 0.00744453 (W 0.00792008) | - | 7.73081 ± 0.0211145 (W 0.00744122) | - | 🔵 colmat 1.46× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 22.2363 ± 0.0197882 (W 0.0352032) | - | 27.2105 ± 0.0623932 (W 0.0479311) | - | 🔵 colmat 1.22× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 149.034 ± 0.329108 (W 0.0697834) | - | 315.213 ± 2.33775 (W 0.313036) | - | 🔵 colmat 2.12× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00492 ± 3.05505e-05 (W 7.5082e-05) | 0.00456 ± 3.05505e-05 (W 6.74537e-05) | 0.01422 ± 7.50555e-05 (W 5.71953e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 2.89× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0049 ± 4.04145e-05 (W 6.70388e-05) | 0.0046 ± 3.05505e-05 (W 4.15933e-05) | 0.006769 ± 2.0664e-05 (W 1.77257e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00962 ± 8.14453e-05 (W 0.000264726) | 0.01226 ± 0.000273008 (W 9.49805e-05) | 0.047288 ± 0.00167873 (W 0.0022547) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 4.92× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.009699 ± 8.48548e-05 (W 0.000129074) | 0.01221 ± 8e-05 (W 0.000188134) | 0.104347 ± 0.000348755 (W 0.00325416) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 10.76× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018629 ± 0.00023029 (W 0.000183082) | 0.032039 ± 0.000673968 (W 0.000823001) | 0.060858 ± 0.000671044 (W 0.000751212) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.018579 ± 0.000110002 (W 0.000196036) | 0.032429 ± 0.000516366 (W 0.00101027) | 0.184424 ± 0.00279394 (W 0.00493158) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 9.93× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.033279 ± 0.000160728 (W 0.00049008) | 0.055438 ± 0.000420119 (W 0.0011017) | 0.186174 ± 0.00305849 (W 0.00414185) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 5.59× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.033649 ± 0.000187172 (W 0.000473318) | 0.055758 ± 0.000658179 (W 0.00164413) | 0.356498 ± 0.00460452 (W 0.00531749) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 10.59× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.143785 ± 0.00160234 (W 0.00174459) | 0.214494 ± 0.00215406 (W 0.0071075) | 0.894831 ± 0.00428567 (W 0.00342508) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 6.22× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.145485 ± 0.000844506 (W 0.00139169) | 0.216753 ± 0.00106533 (W 0.00326019) | 1.37729 ± 0.00385478 (W 0.0113632) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 9.47× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.909161 ± 0.010192 (W 0.00522271) | 1.3668 ± 0.143646 (W 0.147278) | 7.35481 ± 0.0316128 (W 0.0146453) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 8.09× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.910432 ± 0.00231542 (W 0.00477892) | 1.33617 ± 0.135303 (W 0.135114) | 8.3094 ± 0.00990772 (W 0.0412369) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 9.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.074577 ± 0.000250294 (W 0.000950414) | 0.098457 ± 0.00498769 (W 0.00317533) | 0.183644 ± 0.000994049 (W 0.00329316) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.072927 ± 0.00144512 (W 0.000868454) | 0.099497 ± 0.00316858 (W 0.00338744) | 0.344509 ± 0.00284702 (W 0.00446156) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 4.72× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.86576 ± 0.599667 (W 0.00781992) | 2.7122 ± 0.278536 (W 0.299573) | 4.98958 ± 0.161827 (W 0.0179862) | · | 🔵 colmat 2.67× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.8563 ± 0.0115485 (W 0.00421105) | 3.18629 ± 0.00617848 (W 0.28124) | 6.30397 ± 0.603909 (W 0.0278049) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.009519 ± 4.20357e-05 (W 5.12562e-05) | 0.00686 ± 0.000174356 (W 2.89517e-05) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.011139 ± 5.64535e-05 (W 6.73669e-05) | 0.007459 ± 1.51767e-05 (W 7.045e-05) | - | 🔴 colmat 1.49× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.034559 ± 9.29157e-05 (W 0.000211429) | 0.031199 ± 0.00043 (W 0.000110905) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039489 ± 3.60555e-05 (W 0.000685774) | 0.030519 ± 3.84318e-05 (W 0.00120016) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.081237 ± 0.000163127 (W 0.000732968) | 0.079507 ± 0.000253792 (W 0.000438654) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.120616 ± 0.00123135 (W 0.00109801) | 0.078827 ± 0.000385919 (W 0.000751075) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.131475 ± 0.0023186 (W 0.00105821) | 0.361189 ± 0.00103636 (W 0.00216316) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.216143 ± 0.000159615 (W 0.0012202) | 0.169225 ± 0.000270734 (W 0.000828629) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.405857 ± 0.000556801 (W 0.00164198) | 2.74789 ± 0.0365141 (W 0.0316698) | - | 🔵 colmat 6.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.858723 ± 0.00203817 (W 0.00274646) | 1.02082 ± 0.0102282 (W 0.00997337) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.54856 ± 0.0336995 (W 0.00294939) | 9.22131 ± 0.0147632 (W 0.0527631) | - | 🔵 colmat 5.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.30826 ± 0.0162241 (W 0.00500566) | 4.48302 ± 0.0188177 (W 0.0128008) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32504 ± 0.00126661 (W 0.00181042) | 0.873261 ± 0.0170245 (W 0.0102097) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.375958 ± 0.00169045 (W 0.00132544) | 0.445406 ± 0.000424539 (W 0.000960272) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.85207 ± 0.00752943 (W 0.0138757) | 40.292 ± 0.0105149 (W 0.095246) | - | 🔵 colmat 6.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.91331 ± 0.0372896 (W 0.0440023) | 15.8892 ± 0.024452 (W 0.0238975) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.60246 ± 0.0205744 (W 0.00942212) | 22.0205 ± 0.070006 (W 3.32698) | - | 🔵 colmat 8.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.82284 ± 0.0368762 (W 0.0399732) | 9.25343 ± 0.0379787 (W 0.111031) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.115167 ± 0.0016514 (W 0.0009465) | 0.690309 ± 0.00953357 (W 0.10254) | - | 🔵 colmat 5.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.194304 ± 0.000608797 (W 0.00152742) | 0.275782 ± 0.0378784 (W 0.00967015) | - | 🔵 colmat 1.42× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00995 ± 5.08626e-05 (W 2.64802e-05) | 0.00905 ± 5.50757e-05 (W 2.25655e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01312 ± 0.00012897 (W 5.59133e-05) | 0.01046 ± 0.000104213 (W 7.70214e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.066818 ± 0.000557315 (W 0.000452581) | 0.055768 ± 2.64575e-05 (W 0.000213792) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077508 ± 0.000449745 (W 0.000356386) | 0.060328 ± 0.000133167 (W 6.78233e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.168985 ± 0.00247824 (W 0.00105436) | 0.173534 ± 0.000560206 (W 0.000837385) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.224733 ± 0.00146152 (W 0.0011777) | 0.175524 ± 7.95005e-05 (W 0.00110779) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.280941 ± 0.00198001 (W 0.00160652) | 0.524073 ± 0.00443565 (W 0.00363048) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.392217 ± 0.00185057 (W 0.00315616) | 0.515814 ± 0.00376883 (W 0.00372764) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.98133 ± 0.00704257 (W 0.00190167) | 4.26856 ± 0.0283389 (W 0.00752202) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.43442 ± 0.00325978 (W 0.0083688) | 4.38584 ± 0.154841 (W 0.00505125) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 4.35597 ± 0.00834556 (W 0.00720827) | 17.2017 ± 0.0667835 (W 0.0346152) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.96895 ± 0.0122168 (W 0.0141655) | 17.8938 ± 0.421169 (W 0.0320832) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.483295 ± 0.00139937 (W 0.00201999) | 1.80121 ± 0.0478659 (W 0.0186644) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.533003 ± 0.00139856 (W 0.00169554) | 1.19899 ± 0.00276978 (W 0.00145109) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.6618 ± 0.0255878 (W 0.023114) | 46.6942 ± 0.274382 (W 0.133203) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.055 ± 0.0403176 (W 0.0411457) | 26.8134 ± 0.021061 (W 0.0654413) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 10.082 ± 0.0157134 (W 0.014021) | 13.1184 ± 0.0325492 (W 0.0185445) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 14.55 ± 0.325065 (W 0.0438485) | 36.6729 ± 3.94716 (W 2.20494) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.353109 ± 0.000570117 (W 0.00288513) | 1.08352 ± 0.00410953 (W 0.00236982) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.523244 ± 0.0010366 (W 0.00293904) | 1.68309 ± 0.0881366 (W 0.00499111) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00401 ± 8.73689e-05 (W 2.29608e-05) | 0.00689 ± 3.21455e-05 (W 1.29692e-05) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003499 ± 5.27289e-05 (W 4.12092e-05) | 0.00345 ± 5.7735e-06 (W 3.07278e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018439 ± 0.000227685 (W 9.52959e-05) | 0.050279 ± 0.000160936 (W 0.000125652) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01814 ± 0.000145775 (W 0.000130722) | 0.02035 ± 0.000128103 (W 8.14758e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044509 ± 0.000328233 (W 0.000150194) | 0.084317 ± 0.0112274 (W 0.00199309) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.045128 ± 0.000374607 (W 0.000233828) | 0.050908 ± 0.000144684 (W 0.000536705) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078068 ± 0.000204842 (W 0.000309774) | 0.170305 ± 0.0920342 (W 0.0715465) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.084988 ± 0.000426552 (W 0.000224436) | 0.098737 ± 4.3589e-05 (W 0.00060469) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.240673 ± 0.000866643 (W 0.001524) | 0.732708 ± 0.0925157 (W 0.138018) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.286471 ± 0.00204846 (W 0.00106113) | 0.489565 ± 0.00470925 (W 0.0130572) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.760376 ± 0.00394006 (W 0.00172421) | 2.1189 ± 0.119602 (W 0.147001) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.17565 ± 0.00632184 (W 0.00843931) | 1.878 ± 0.00441607 (W 0.0309525) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00084 ± 1.09697e-05 (W 1.78885e-05) | 0.00068 ± 1.1547e-05 (W 2.60768e-05) | 0.00086 ± 0 (W 1.87083e-05) | 🔴 colmat 1.24× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00201 ± 1.52753e-05 (W 1.60062e-05) | 0.00174 ± 1.18462e-05 (W 2.0693e-05) | 0.0018 ± 5.7735e-06 (W 1.88468e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00359 ± 3.05505e-05 (W 2.56164e-05) | 0.00319 ± 3e-05 (W 2.54951e-05) | 0.002909 ± 1.70392e-05 (W 1.92666e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00536 ± 2.51661e-05 (W 4.94692e-05) | 0.00485 ± 3.00056e-05 (W 4.36715e-05) | 0.00419 ± 1.52753e-05 (W 2.56359e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.28× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.013789 ± 5.70117e-05 (W 8.44411e-05) | 0.01518 ± 0.000130512 (W 8.74831e-05) | 0.01162 ± 0.00010055 (W 7.93807e-05) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035179 ± 0.000180831 (W 0.000251555) | 0.038528 ± 0.000134797 (W 0.000260254) | 0.043619 ± 0.00185065 (W 0.000191719) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00967 ± 1e-05 (W 3.45297e-05) | 0.00754 ± 4.7648e-05 (W 5.76299e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01209 ± 6.94286e-05 (W 3.945e-05) | 0.008329 ± 3.50761e-05 (W 5.82598e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033969 ± 0.000251834 (W 0.000213528) | 0.032609 ± 0.0001253 (W 0.000125778) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040819 ± 0.000438444 (W 0.000146517) | 0.032109 ± 6.1101e-05 (W 0.00026378) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068198 ± 0.000613297 (W 0.000394414) | 0.081667 ± 0.000455741 (W 0.0012197) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080827 ± 0.000135709 (W 0.000246155) | 0.079897 ± 0.000135316 (W 0.000982878) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108377 ± 0.000486556 (W 0.000742539) | 0.243323 ± 0.00134636 (W 0.00186431) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.136616 ± 0.000859089 (W 0.000513725) | 0.164584 ± 0.00170962 (W 0.00171829) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.414107 ± 0.000713045 (W 0.00161614) | 2.09107 ± 0.0205944 (W 0.0140906) | - | 🔵 colmat 5.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.511224 ± 0.0033951 (W 0.00250718) | 0.935241 ± 0.0286049 (W 0.00362512) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.4846 ± 0.00303542 (W 0.00420875) | 7.39223 ± 0.166469 (W 0.100316) | - | 🔵 colmat 4.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.27821 ± 0.00991886 (W 0.0362071) | 4.3129 ± 0.0130367 (W 0.0102641) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024969 ± 0.000436157 (W 0.000198356) | 0.045158 ± 0.000334286 (W 0.000766047) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.059169 ± 0.000188725 (W 9.8387e-05) | 0.212033 ± 0.00475876 (W 0.00368353) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.174335 ± 0.000999605 (W 0.00133623) | 0.405077 ± 0.0036626 (W 0.00472938) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.269552 ± 0.00113289 (W 0.00132013) | 0.697128 ± 0.00593971 (W 0.00518844) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.866853 ± 0.00530797 (W 0.0026111) | 3.31969 ± 0.0379573 (W 0.0149143) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.58648 ± 0.0158911 (W 0.00482259) | 13.58 ± 0.260379 (W 0.031127) | - | 🔵 colmat 5.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.587072 ± 0.00282356 (W 0.0035094) | 2.52547 ± 0.0632277 (W 0.0325602) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 10.3484 ± 0.0446394 (W 0.0155457) | 81.4062 ± 1.11186 (W 0.886999) | - | 🔵 colmat 7.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.35919 ± 0.297532 (W 0.0122464) | 9.60174 ± 0.118952 (W 0.255918) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.427636 ± 0.000632714 (W 0.00326878) | 0.599881 ± 0.00268407 (W 0.00740486) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.046649 ± 0.000223383 (W 0.000210079) | 0.065638 ± 0.000918205 (W 0.00070999) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024449 ± 6e-05 (W 4.8736e-05) | 0.059299 ± 0.00115626 (W 0.000627531) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.106396 ± 0.000305533 (W 0.000708742) | 0.274241 ± 0.00432516 (W 0.00395357) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.123006 ± 0.00139285 (W 0.00171679) | 0.246322 ± 0.00383747 (W 0.00181146) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.253112 ± 0.00392357 (W 0.00133778) | 0.513744 ± 0.0078165 (W 0.0038283) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.3253 ± 0.00179388 (W 0.00208391) | 0.488394 ± 0.00511953 (W 0.00314325) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.394068 ± 0.00108399 (W 0.00200212) | 0.891352 ± 0.000937561 (W 0.00347376) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.536343 ± 0.00232109 (W 0.00159988) | 0.797586 ± 0.0030145 (W 0.00237427) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.23338 ± 0.00153912 (W 0.00424366) | 3.8407 ± 0.0119607 (W 0.017391) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.89698 ± 0.00264811 (W 0.00608047) | 2.71366 ± 0.270582 (W 0.250634) | - | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.07994 ± 0.00977494 (W 0.00751329) | 16.5582 ± 0.164952 (W 0.0744771) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.27387 ± 0.0326016 (W 0.00444812) | 12.6892 ± 1.24635 (W 0.209035) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.780696 ± 0.00317204 (W 0.00210201) | 2.60743 ± 0.0768553 (W 0.0453413) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.18597 ± 0.00321569 (W 0.00205666) | 1.31936 ± 0.0244189 (W 0.0335875) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 21.3237 ± 0.383054 (W 0.0518041) | 91.3408 ± 0.282334 (W 0.5357) | - | 🔵 colmat 4.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 28.9031 ± 0.0719767 (W 0.100409) | 41.9441 ± 0.576803 (W 1.95365) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 8.24817 ± 0.276907 (W 0.0239506) | 9.71021 ± 0.0974528 (W 0.310203) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.58555 ± 0.0656697 (W 0.0303659) | 13.3992 ± 0.534979 (W 0.683009) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.449935 ± 0.00253837 (W 0.0014935) | 0.641896 ± 0.00721043 (W 0.00615887) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.358546 ± 0.000841805 (W 0.00141418) | 0.578671 ± 0.00265095 (W 0.00965678) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050728 ± 0.000210358 (W 7.89576e-05) | 0.107217 ± 7.2111e-05 (W 9.60588e-05) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049929 ± 3.40637e-05 (W 3.94373e-05) | 0.106556 ± 0.000562646 (W 0.000699692) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.220344 ± 0.00116273 (W 0.00147756) | 0.427647 ± 0.000414741 (W 0.000878172) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.219693 ± 0.00112117 (W 0.00116532) | 0.427347 ± 0.000211803 (W 0.00170724) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.543543 ± 0.00189768 (W 0.00151663) | 0.988178 ± 0.000549801 (W 0.0016724) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.543233 ± 0.00111906 (W 0.00229966) | 0.994229 ± 0.00148288 (W 0.00159533) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.04376 ± 0.0059726 (W 0.00545708) | 1.96234 ± 0.00285782 (W 0.00481075) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.05712 ± 0.00560727 (W 0.00779264) | 1.96302 ± 0.00669006 (W 0.00508995) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.07916 ± 0.209535 (W 0.0114209) | 10.8467 ± 0.0640209 (W 0.0166467) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 5.04363 ± 0.151438 (W 0.023149) | 10.7554 ± 0.101864 (W 0.010228) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 23.1772 ± 0.0543651 (W 0.048592) | 35.4903 ± 1.12484 (W 0.274738) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 24.4238 ± 0.444222 (W 0.0288015) | 35.23 ± 0.0234764 (W 0.0763135) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.916601 ± 0.000880928 (W 0.00234759) | 1.49741 ± 0.0119993 (W 0.00315121) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.923571 ± 0.00264895 (W 0.0020646) | 1.49453 ± 0.00219132 (W 0.00471037) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 24.6622 ± 0.166495 (W 0.0597159) | 39.7072 ± 0.0922722 (W 0.100632) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 24.6163 ± 0.105586 (W 0.067589) | 39.6854 ± 0.0470578 (W 0.171485) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 15.9406 ± 0.0354343 (W 0.0202358) | 30.7798 ± 0.115783 (W 0.142317) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 16.0014 ± 0.0119413 (W 0.0137491) | 30.8113 ± 0.0598635 (W 0.0911428) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.858103 ± 0.002147 (W 0.00200377) | 1.43721 ± 0.002398 (W 0.00288226) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.867322 ± 0.00186978 (W 0.0031888) | 1.4371 ± 0.00298461 (W 0.006056) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.128286 ± 0.00258214 (W 0.000259673) | 0.155905 ± 0.000529371 (W 0.0010053) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126986 ± 0.000166433 (W 0.00125298) | 0.155335 ± 0.000181475 (W 0.00112346) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.443596 ± 0.00163121 (W 0.00245958) | 0.739117 ± 0.00064533 (W 0.00334964) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.443166 ± 0.000826579 (W 0.00175768) | 0.741826 ± 0.000631578 (W 0.00181385) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.914901 ± 0.00269148 (W 0.00309808) | 1.80142 ± 0.00159823 (W 0.00445895) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.9212 ± 0.00223388 (W 0.00221562) | 1.8036 ± 0.00168632 (W 0.00218964) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.64234 ± 0.0137972 (W 0.00579096) | 2.56152 ± 0.00372023 (W 0.00459965) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.6563 ± 0.00679918 (W 0.0043073) | 2.56824 ± 0.00110728 (W 0.00352973) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.89606 ± 0.102434 (W 0.0141367) | 13.3508 ± 0.0280536 (W 0.0174445) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.93355 ± 0.155254 (W 0.0305384) | 13.426 ± 0.044312 (W 0.04562) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 32.8065 ± 0.329481 (W 0.0558897) | 46.1633 ± 0.0909168 (W 0.0860666) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 31.765 ± 0.734348 (W 0.0361677) | 47.908 ± 0.768622 (W 0.765716) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.26562 ± 0.00402947 (W 0.00461216) | 2.10919 ± 0.00525859 (W 0.00974789) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.28423 ± 0.00466953 (W 0.00284032) | 2.13225 ± 0.039267 (W 0.224004) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 34.3072 ± 0.00499354 (W 0.0574369) | 55.0675 ± 0.0584484 (W 0.311036) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 34.6517 ± 0.13853 (W 0.046937) | 55.2726 ± 0.149198 (W 0.392265) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 26.0292 ± 0.0190091 (W 0.0309592) | 46.3914 ± 0.130325 (W 0.385196) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 26.2312 ± 0.0385339 (W 0.0519721) | 47.0916 ± 1.63666 (W 2.3192) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.22862 ± 0.00578096 (W 0.00179439) | 2.07836 ± 0.00886944 (W 0.00696129) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.24425 ± 0.00258449 (W 0.00313495) | 2.11142 ± 0.0105622 (W 0.00944283) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051948 ± 0.000157162 (W 0.00012697) | 0.093457 ± 0.000265769 (W 0.000870442) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052568 ± 0.000300222 (W 0.000142275) | 0.093567 ± 0.000265141 (W 0.00103856) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.167545 ± 0.000988551 (W 0.00123305) | 0.397257 ± 0.00180075 (W 0.000980813) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.168854 ± 0.000834073 (W 0.000515167) | 0.397568 ± 0.000971612 (W 0.00140749) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.33206 ± 0.000863186 (W 0.00087385) | 0.929841 ± 0.00253594 (W 0.00255667) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.333139 ± 0.000562616 (W 0.00144167) | 0.93197 ± 0.00183181 (W 0.0031702) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.553643 ± 0.00230463 (W 0.00141809) | 1.82144 ± 0.00332398 (W 0.00471018) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.558353 ± 0.00215261 (W 0.00285264) | 1.81944 ± 0.00155724 (W 0.00417649) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.94048 ± 0.00453384 (W 0.00282543) | 7.06139 ± 0.0447881 (W 0.00898922) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.94631 ± 0.00169022 (W 0.00313542) | 7.00586 ± 0.0152593 (W 0.0169943) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.57762 ± 0.0177566 (W 0.0165585) | 23.9985 ± 0.330103 (W 0.046687) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.6126 ± 0.0117385 (W 0.0120437) | 23.6695 ± 0.346635 (W 0.0944407) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.408427 ± 0.000447054 (W 0.00122185) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.20699 ± 0.00249111 (W 0.00384519) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.77161 ± 0.0109915 (W 0.00560536) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3865 ± 0.023269 (W 0.0113816) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 45.7082 ± 0.0348869 (W 0.105376) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 182.583 ± 0.556393 (W 0.547221) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00947 ± 8.5049e-05 (W 9.795e-05) | 0.013859 ± 6.56531e-05 (W 6.97302e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00938 ± 0.000130193 (W 0.000107309) | 0.01388 ± 7.3146e-05 (W 6.80904e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.023519 ± 0.000252389 (W 0.000170403) | 0.036459 ± 0.000261024 (W 0.000294347) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022749 ± 0.000231157 (W 0.000137314) | 0.036718 ± 0.000104165 (W 0.000153161) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.048298 ± 0.000393993 (W 0.000189756) | 0.078608 ± 0.000274858 (W 0.000392597) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.048429 ± 0.000179834 (W 0.000358518) | 0.079067 ± 0.000566428 (W 0.000464332) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.097847 ± 0.000321466 (W 0.00137571) | 0.126676 ± 0.00117194 (W 0.00155379) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.097457 ± 0.000161742 (W 0.000751114) | 0.127346 ± 0.00128415 (W 0.00172043) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.435967 ± 0.00471061 (W 0.000921385) | 0.529844 ± 0.0143622 (W 0.0246394) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.439536 ± 0.00112903 (W 0.00152294) | 0.566062 ± 0.0119455 (W 0.0219428) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.7786 ± 0.00285363 (W 0.00403038) | 3.48502 ± 0.395276 (W 0.373186) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.78594 ± 0.00318227 (W 0.00659893) | 3.50666 ± 0.411514 (W 0.359201) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.122947 ± 0.000280238 (W 0.000704686) | 0.190654 ± 0.0127785 (W 0.011476) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.122626 ± 0.000801582 (W 0.000826002) | 0.190204 ± 0.00829575 (W 0.012725) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 9.02751 ± 0.196082 (W 0.107039) | 7.1431 ± 1.19059 (W 1.19738) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 9.15242 ± 0.147211 (W 0.198444) | 9.21221 ± 0.037263 (W 0.943251) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00842 ± 4.2194e-05 (W 5.73515e-05) | 0.006429 ± 4.59021e-05 (W 3.64445e-05) | 0.004719 ± 0.000160459 (W 3.80421e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.78× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00984 ± 6.05007e-05 (W 3.85006e-05) | 0.007609 ± 8.63153e-05 (W 6.04583e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030339 ± 7.50555e-05 (W 0.000113137) | 0.026139 ± 0.000132578 (W 5.88065e-05) | 0.023629 ± 0.000240639 (W 0.000307645) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.28× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.035049 ± 0.000165025 (W 0.000196163) | 0.029409 ± 5.9808e-05 (W 6.26099e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061078 ± 0.000375278 (W 0.000388791) | 0.069158 ± 0.000300888 (W 0.00130397) | 0.088607 ± 0.00147555 (W 0.00129983) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108316 ± 0.000949228 (W 0.00105162) | 0.076678 ± 0.000417413 (W 0.00163995) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104297 ± 0.000354726 (W 0.000541544) | 0.137456 ± 0.000327414 (W 0.000554944) | 0.071907 ± 0.000455752 (W 0.000549798) | 🔵 colmat 1.32× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.198294 ± 0.00174818 (W 0.00211862) | 0.149695 ± 0.000292604 (W 0.00210308) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.380968 ± 0.00130858 (W 0.00178117) | 0.694119 ± 0.00481857 (W 0.00754519) | 0.422556 ± 0.00192611 (W 0.00287214) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.787276 ± 0.00192937 (W 0.0025255) | 0.743317 ± 0.00432399 (W 0.00720765) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.41998 ± 0.00446091 (W 0.00489246) | 2.43778 ± 0.0055071 (W 0.0218657) | 1.65393 ± 0.00358461 (W 0.00587889) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.97394 ± 0.00980024 (W 0.0026154) | 2.61369 ± 0.0166715 (W 0.0207053) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.271361 ± 0.000935985 (W 0.00224815) | 0.346099 ± 0.00180359 (W 0.00224573) | 0.352078 ± 0.00176188 (W 0.00155225) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.311469 ± 0.000963011 (W 0.00154829) | 0.381439 ± 0.00102122 (W 0.00162976) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.59194 ± 0.01545 (W 0.0123451) | 6.37768 ± 0.0122791 (W 0.0078397) | 5.35224 ± 0.0369077 (W 0.0301782) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 5.20122 ± 0.0155732 (W 0.0184061) | 6.99491 ± 0.013112 (W 0.0165588) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.43676 ± 0.00412154 (W 0.00381913) | 4.29312 ± 0.0370716 (W 0.0900539) | 5.30067 ± 0.009182 (W 0.0110118) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 2.99625 ± 0.00191831 (W 0.0188344) | 4.70518 ± 0.0760295 (W 0.248089) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.090987 ± 0.00225421 (W 0.000815296) | 0.124486 ± 0.000952838 (W 0.00553072) | 0.127196 ± 0.000450037 (W 0.00157171) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.120226 ± 0.000173494 (W 0.000537851) | 0.159245 ± 0.00318186 (W 0.00857927) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01024 ± 8.99463e-05 (W 3.1372e-05) | 0.00907 ± 7.55006e-05 (W 2.55773e-05) | 0.110056 ± 0.00155283 (W 0.000820685) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 10.75× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011669 ± 7.01926e-05 (W 6.89297e-05) | 0.01045 ± 3.05505e-05 (W 6.46699e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.067918 ± 0.000388931 (W 0.000304415) | 0.055318 ± 0.00050362 (W 0.000188481) | 1.81984 ± 0.00928254 (W 0.0024963) | 🔴 colmat 1.23× slower than `faer` | 🔵 colmat 26.79× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.072318 ± 0.000240583 (W 0.000236392) | 0.059138 ± 0.000234379 (W 0.000209657) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.174184 ± 0.00144489 (W 0.000880541) | 0.173704 ± 0.000274075 (W 0.000925682) | 6.2664 ± 0.0164566 (W 0.0111243) | · | 🔵 colmat 35.98× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.214793 ± 0.00127052 (W 0.00181876) | 0.173815 ± 0.000616758 (W 0.000931995) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.288991 ± 0.00059911 (W 0.00101832) | 0.494935 ± 0.00481645 (W 0.00406126) | 14.9266 ± 0.0309733 (W 0.016569) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 51.65× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.370928 ± 0.00010116 (W 0.00265633) | 0.495235 ± 0.00356026 (W 0.0024852) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.9915 ± 0.0067521 (W 0.00216676) | 3.91928 ± 0.0149521 (W 0.00551538) | 118.275 ± 0.702696 (W 0.177522) | 🔵 colmat 3.95× faster than `faer` | 🔵 colmat 119.29× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.35449 ± 0.00659549 (W 0.00187866) | 3.85733 ± 0.0236097 (W 0.00533582) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.30368 ± 0.00983445 (W 0.00630855) | 15.5798 ± 0.0194619 (W 0.0173118) | 980.185 ± 5.31637 (W 0.473511) | 🔵 colmat 3.62× faster than `faer` | 🔵 colmat 227.76× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.67226 ± 0.0209988 (W 0.00369044) | 14.6829 ± 0.0181926 (W 0.00904157) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.425016 ± 0.00386558 (W 0.00191448) | 1.14131 ± 0.0044026 (W 0.0010247) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.467936 ± 0.00553814 (W 0.0016795) | 1.12495 ± 0.00330775 (W 0.00282475) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0977 ± 0.0107221 (W 0.0231121) | 13.4749 ± 0.0527569 (W 0.012636) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3709 ± 0.0297801 (W 0.0227965) | 13.5613 ± 0.0882361 (W 0.0268148) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 12.2415 ± 0.245785 (W 0.0214294) | 31.9354 ± 0.138213 (W 0.0536059) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 11.0609 ± 0.0678464 (W 0.0198924) | 30.6655 ± 0.0200673 (W 0.265003) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.459666 ± 0.00470415 (W 0.00128248) | 1.53199 ± 0.0280284 (W 0.0064579) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.455165 ± 0.00311359 (W 0.00207524) | 1.47424 ± 0.0398543 (W 0.00822787) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002789 ± 0.000104069 (W 2.17302e-05) | 0.003 ± 1e-05 (W 1.81659e-05) | 0.029069 ± 0.000156205 (W 8.92143e-05) | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.90 of the difference) | 🔵 colmat 10.42× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00337 ± 9.2376e-05 (W 2.16795e-05) | 0.00348 ± 4.64794e-05 (W 3.36779e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01524 ± 0.000156174 (W 9.77563e-05) | 0.018289 ± 0.000155027 (W 3.53171e-05) | 0.068368 ± 0.000544849 (W 0.00136613) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 4.49× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017799 ± 9.12159e-05 (W 5.16072e-05) | 0.019959 ± 0.000129693 (W 6.35547e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038369 ± 0.000343279 (W 0.000177623) | 0.045749 ± 7.62911e-05 (W 0.000927755) | 0.110857 ± 0.000221149 (W 0.00821194) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044409 ± 0.000309246 (W 0.000103795) | 0.050178 ± 0.000221811 (W 0.000412945) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067568 ± 0.000355293 (W 0.000218678) | 0.082877 ± 0.000482998 (W 0.000574123) | 0.155085 ± 0.00183919 (W 0.00260869) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.076638 ± 4.16333e-05 (W 0.00033194) | 0.090147 ± 0.000712905 (W 0.000389268) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.220523 ± 0.000984733 (W 0.00114204) | 0.364249 ± 0.000275741 (W 0.0128944) | 0.390728 ± 0.00579724 (W 0.0061501) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.256372 ± 0.000726108 (W 0.00123338) | 0.404938 ± 0.00381832 (W 0.0124635) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.738566 ± 0.00698988 (W 0.00265862) | 1.05521 ± 0.00410586 (W 0.0355833) | 1.08001 ± 0.00347698 (W 0.0111275) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.999568 ± 0.00438297 (W 0.00756051) | 1.14828 ± 0.00402238 (W 0.0262596) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00088 ± 1.1547e-05 (W 1.67332e-05) | 0.0008 ± 1.52753e-05 (W 1.78885e-05) | 0.00079 ± 5.7735e-06 (W 1.87083e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00211 ± 1.73205e-05 (W 3.11448e-05) | 0.0019 ± 5.7735e-06 (W 1.92354e-05) | 0.00168 ± 2.3094e-05 (W 1.84445e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00372 ± 9.50438e-06 (W 2.48998e-05) | 0.00335 ± 5.7735e-06 (W 1.76409e-05) | 0.00276 ± 1.73205e-05 (W 1.49064e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.005889 ± 1.12694e-05 (W 3.86937e-05) | 0.005639 ± 4.59384e-05 (W 6.21868e-05) | 0.00421 ± 2.3094e-05 (W 8.40845e-05) | · | 🔴 colmat 1.40× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.016929 ± 0.000408163 (W 0.00107892) | 0.015429 ± 0.000160894 (W 9.41292e-05) | 0.01267 ± 0.000108076 (W 6.10107e-05) | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.72 of the difference) | 🔴 colmat 1.34× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.055228 ± 0.00144212 (W 0.000686207) | 0.043039 ± 0.000163707 (W 0.000144953) | 0.047769 ± 0.000785869 (W 0.000204632) | 🔴 colmat 1.28× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009199 ± 2.88675e-05 (W 3.12138e-05) | 0.0069 ± 4.45758e-05 (W 5.68876e-05) | 0.00506 ± 3.51188e-05 (W 2.47022e-05) | 🔴 colmat 1.33× slower than `faer` | 🔴 colmat 1.82× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01063 ± 2.52389e-05 (W 4.40136e-05) | 0.008219 ± 3.00056e-05 (W 5.7369e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032219 ± 0.000225019 (W 0.000175414) | 0.028239 ± 5.1316e-05 (W 6.49615e-05) | 0.022369 ± 0.000255343 (W 0.000218094) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035879 ± 0.000111505 (W 0.000198538) | 0.030849 ± 2.08167e-05 (W 8.17313e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061628 ± 0.000167033 (W 0.000383249) | 0.072437 ± 0.000412553 (W 0.000949774) | 0.082268 ± 0.00168976 (W 0.00221295) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.108837 ± 0.000859203 (W 0.00186048) | 0.078167 ± 0.000389462 (W 0.000787193) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.102857 ± 0.000121244 (W 0.000487919) | 0.129496 ± 0.000519711 (W 0.000884284) | 0.070017 ± 0.000767072 (W 0.00108688) | 🔵 colmat 1.26× faster than `faer` | 🔴 colmat 1.47× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.197284 ± 0.0007247 (W 0.00228101) | 0.143726 ± 0.000565624 (W 0.00137333) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.370478 ± 0.000469582 (W 0.002347) | 0.602082 ± 0.0111597 (W 0.0109319) | 0.33093 ± 0.00136601 (W 0.00253659) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.780826 ± 0.00351664 (W 0.00551961) | 0.653 ± 0.00381373 (W 0.00824467) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.34221 ± 0.00421059 (W 0.00302784) | 2.14156 ± 0.0271539 (W 0.0322102) | 1.29972 ± 0.00503271 (W 0.00532587) | 🔵 colmat 1.60× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.87959 ± 0.0236842 (W 0.00608734) | 2.48262 ± 0.00937487 (W 0.0133899) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01009 ± 2.64575e-05 (W 3.76338e-05) | 0.036249 ± 0.000122882 (W 0.000628205) | 0.012739 ± 9.58662e-05 (W 4.57635e-05) | 🔵 colmat 3.59× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052409 ± 0.000473716 (W 4.20024e-05) | 0.160775 ± 0.00112281 (W 0.00156438) | 0.060048 ± 0.000734189 (W 0.000110318) | 🔵 colmat 3.07× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.163705 ± 0.000200749 (W 0.00199479) | 0.32448 ± 0.00707193 (W 0.00362455) | 0.171804 ± 0.000105532 (W 0.000960693) | 🔵 colmat 1.98× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.254172 ± 0.0039013 (W 0.000870026) | 0.474595 ± 0.000698665 (W 0.00269459) | 0.380698 ± 0.00305842 (W 0.00122042) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.822184 ± 0.00122226 (W 0.00111827) | 1.58064 ± 0.0145873 (W 0.00726359) | 1.92849 ± 0.0297305 (W 0.00855894) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 2.47512 ± 0.00955766 (W 0.00615618) | 5.14097 ± 0.0145713 (W 0.0377046) | 7.89073 ± 0.0297959 (W 0.0394518) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.539553 ± 0.00461482 (W 0.00153663) | 0.942141 ± 0.00480971 (W 0.00403401) | 0.846953 ± 0.0061396 (W 0.00473978) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 9.11177 ± 0.0140575 (W 0.0154127) | 19.0643 ± 0.0137743 (W 0.0902912) | 32.1476 ± 0.215191 (W 0.140017) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 3.53× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.39116 ± 0.0687759 (W 0.00853233) | 7.31839 ± 0.19757 (W 0.29403) | 44.378 ± 0.403349 (W 0.151187) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 8.23× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.223683 ± 0.00110286 (W 0.00115417) | 0.372268 ± 0.00617716 (W 0.00577098) | 1.21739 ± 0.00737379 (W 0.00455655) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 5.44× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021079 ± 3.4641e-05 (W 3.7554e-05) | 0.057749 ± 0.000730486 (W 0.000742447) | 0.024139 ± 0.000128012 (W 7.2043e-05) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.0233 ± 0.000102144 (W 8.22569e-05) | 0.060339 ± 0.000889005 (W 0.000722714) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.094817 ± 0.000407717 (W 0.000238747) | 0.217953 ± 0.00296885 (W 0.000943614) | 0.161485 ± 0.00245495 (W 0.00532109) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.118096 ± 0.000395137 (W 0.00134359) | 0.243073 ± 0.00326202 (W 0.00177835) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.233502 ± 0.00366784 (W 0.00127548) | 0.416007 ± 0.00557753 (W 0.001729) | 0.33521 ± 0.000972831 (W 0.00351286) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.31353 ± 0.00355881 (W 0.00226666) | 0.491644 ± 0.00686342 (W 0.00261636) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.363988 ± 0.000748597 (W 0.00154074) | 0.64067 ± 0.0065089 (W 0.00149128) | 0.628481 ± 0.00183918 (W 0.00543667) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.514274 ± 0.000966713 (W 0.00196659) | 0.782505 ± 0.00317225 (W 0.00315253) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.15975 ± 0.00500081 (W 0.00308522) | 2.17749 ± 0.0210184 (W 0.00970071) | 2.83462 ± 0.0157979 (W 0.0196997) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.81255 ± 0.0161822 (W 0.00526602) | 2.30909 ± 0.224828 (W 0.120415) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.53218 ± 0.00981383 (W 0.0127692) | 8.23767 ± 0.0501946 (W 0.0585517) | 12.027 ± 0.0203768 (W 0.0229039) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 6.9805 ± 0.0234428 (W 0.0115265) | 8.52359 ± 0.846178 (W 0.271563) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.691918 ± 0.00370037 (W 0.0021735) | 1.19218 ± 0.00370672 (W 0.0075144) | 1.34289 ± 0.00701053 (W 0.00701937) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.10732 ± 0.00661065 (W 0.00284054) | 1.24863 ± 0.0389165 (W 0.0412088) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 17.3104 ± 0.0887952 (W 0.0215313) | 30.867 ± 0.233825 (W 0.193284) | 48.1672 ± 1.91487 (W 0.372149) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 25.4899 ± 0.110111 (W 0.16683) | 35.9849 ± 0.848028 (W 3.39831) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.76851 ± 0.0386955 (W 0.00950278) | 7.70359 ± 0.194547 (W 0.232613) | 43.7721 ± 0.512496 (W 0.179259) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 7.59× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 6.25009 ± 0.0161789 (W 0.00861251) | 8.59742 ± 0.145797 (W 0.394071) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.248202 ± 0.00113828 (W 0.00126239) | 0.408027 ± 0.00848272 (W 0.0144711) | 1.33702 ± 0.0138667 (W 0.00567191) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 5.39× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.286661 ± 0.00106205 (W 0.00114443) | 0.472015 ± 0.0034821 (W 0.00913947) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.051199 ± 0.000131074 (W 5.78636e-05) | 0.106207 ± 0.00054099 (W 6.14671e-05) | 0.063248 ± 0.000208806 (W 0.000135904) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050829 ± 0.000228014 (W 7.29472e-05) | 0.105206 ± 0.000295382 (W 0.000884879) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.218233 ± 0.000427707 (W 0.000854792) | 0.412327 ± 0.00143809 (W 0.00124722) | 0.228723 ± 0.00164214 (W 0.00137198) | 🔵 colmat 1.89× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.218283 ± 0.000834296 (W 0.000700847) | 0.411417 ± 0.00086512 (W 0.00131983) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.538934 ± 0.000722357 (W 0.00177125) | 0.97195 ± 0.00121916 (W 0.00115272) | 0.553513 ± 0.00101506 (W 0.00172563) | 🔵 colmat 1.80× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.543012 ± 0.00326965 (W 0.00228089) | 0.97539 ± 0.00149973 (W 0.00124814) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.03239 ± 0.000583918 (W 0.00558456) | 1.93815 ± 0.00304315 (W 0.00394093) | 1.17445 ± 0.0121852 (W 0.00253261) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.03607 ± 0.00493603 (W 0.00526667) | 1.94133 ± 0.00401628 (W 0.00426129) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.80232 ± 0.00460694 (W 0.010426) | 10.3725 ± 0.0679231 (W 0.0129591) | 6.78189 ± 0.179763 (W 0.00841368) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 4.79798 ± 0.0045536 (W 0.0144417) | 10.453 ± 0.0346305 (W 0.0176234) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 21.3145 ± 0.0496988 (W 0.0233585) | 33.4117 ± 0.399795 (W 0.436613) | 32.9675 ± 0.237503 (W 0.0383933) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 21.3109 ± 0.0346756 (W 0.0488648) | 33.4429 ± 0.0960216 (W 0.0200316) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.868262 ± 0.00322917 (W 0.00155583) | 1.45162 ± 0.00828172 (W 0.0035251) | 1.16347 ± 0.00618587 (W 0.00443947) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.873913 ± 0.00346922 (W 0.00385294) | 1.45227 ± 0.00120061 (W 0.00561103) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.9474 ± 0.0357173 (W 0.030008) | 30.6192 ± 0.0671899 (W 0.12601) | 41.3677 ± 3.89198 (W 0.0839043) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.9339 ± 0.0151095 (W 0.0166545) | 30.5309 ± 0.295866 (W 0.197243) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 24.6931 ± 0.0318669 (W 0.0304986) | 39.5576 ± 0.0884198 (W 0.140424) | 111.745 ± 0.210585 (W 0.345089) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 4.53× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 24.6714 ± 0.0781605 (W 0.0449427) | 39.764 ± 0.120888 (W 0.0670239) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.919572 ± 0.00449705 (W 0.00355607) | 1.5035 ± 0.00571953 (W 0.00888464) | 2.35758 ± 0.0576822 (W 0.00673149) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.921835 ± 0.00427721 (W 0.00221989) | 1.50009 ± 0.00432029 (W 0.00364774) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.125446 ± 0.000938891 (W 0.000240998) | 0.154435 ± 6.55744e-05 (W 0.000747706) | 0.139156 ± 0.000880074 (W 0.000855529) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126136 ± 0.00529394 (W 0.000646746) | 0.153765 ± 0.00015308 (W 0.00117245) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.438557 ± 0.000827007 (W 0.00187367) | 0.759337 ± 0.00021185 (W 0.00197594) | 0.559653 ± 0.00532862 (W 0.0015523) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.439616 ± 0.00169193 (W 0.00156747) | 0.760386 ± 0.00102236 (W 0.0015043) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.914921 ± 0.00146682 (W 0.00236583) | 1.76987 ± 0.00268223 (W 0.00481282) | 1.33053 ± 0.000695744 (W 0.0126135) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.92044 ± 0.00419587 (W 0.00214499) | 1.7724 ± 0.00408819 (W 0.00219625) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.62898 ± 0.00645947 (W 0.00555547) | 2.55276 ± 0.00209061 (W 0.00332779) | 2.33361 ± 0.0201183 (W 0.0119534) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.63139 ± 0.00352371 (W 0.00564447) | 2.55978 ± 0.00290855 (W 0.00437579) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.63343 ± 0.0107122 (W 0.0166863) | 13.0552 ± 0.0740467 (W 0.0243908) | 11.3604 ± 0.0212998 (W 0.0295699) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 6.64582 ± 0.00770968 (W 0.00541404) | 13.1134 ± 0.0317422 (W 0.0388328) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 29.857 ± 0.0365161 (W 0.0597533) | 44.4403 ± 0.388327 (W 0.179374) | 58.3008 ± 2.30463 (W 0.36112) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 29.9499 ± 0.0674284 (W 0.0254109) | 44.8055 ± 0.178628 (W 0.137361) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.19689 ± 0.00364405 (W 0.00185039) | 2.05201 ± 0.00375159 (W 0.0108962) | 2.33216 ± 0.0256369 (W 0.00764844) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.22472 ± 0.00455978 (W 0.00365448) | 2.07544 ± 0.00223751 (W 0.00938879) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 25.6688 ± 0.0257182 (W 0.0209394) | 46.228 ± 0.446368 (W 0.320161) | 78.265 ± 0.820686 (W 0.264999) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 3.05× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 26.0552 ± 0.0564708 (W 0.0526389) | 46.3682 ± 0.262437 (W 2.15775) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 34.7097 ± 0.374038 (W 0.066372) | 55.6987 ± 0.329237 (W 0.363989) | 229.418 ± 1.12309 (W 3.6458) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 6.61× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 34.9415 ± 0.153994 (W 0.0756819) | 56.2073 ± 1.6607 (W 1.22543) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.28605 ± 0.0031046 (W 0.002956) | 2.15726 ± 0.0103489 (W 0.00710227) | 4.69752 ± 0.151244 (W 0.00827707) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.29576 ± 0.00437622 (W 0.00106464) | 2.16983 ± 0.00815364 (W 0.0122817) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051968 ± 0.000218953 (W 0.000216772) | 0.093567 ± 0.000271017 (W 0.000697876) | 0.098297 ± 0.000387341 (W 0.00113911) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.052338 ± 8.83195e-05 (W 0.000103693) | 0.093967 ± 0.000355949 (W 0.000772561) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166405 ± 0.000872151 (W 0.000287858) | 0.396347 ± 0.00106972 (W 0.00151927) | 0.428846 ± 0.0011545 (W 0.00166941) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.168815 ± 0.000673169 (W 0.000377566) | 0.396868 ± 0.000896664 (W 0.0022109) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.33119 ± 0.000621386 (W 0.00121753) | 0.929511 ± 0.00106209 (W 0.00204242) | 1.02859 ± 0.00631869 (W 0.00735832) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.332779 ± 0.000365459 (W 0.00124147) | 0.932341 ± 0.00147941 (W 0.00216447) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.544333 ± 0.00366533 (W 0.0019418) | 1.81104 ± 0.00100206 (W 0.0033417) | 1.97343 ± 0.00309961 (W 0.00313426) | 🔵 colmat 3.33× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.547952 ± 0.00310575 (W 0.00205281) | 1.81163 ± 0.00138343 (W 0.00285123) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.88782 ± 0.0040749 (W 0.00353547) | 6.90031 ± 0.00717488 (W 0.018595) | 10.7073 ± 0.0531836 (W 0.0146315) | 🔵 colmat 3.66× faster than `faer` | 🔵 colmat 5.67× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.89821 ± 0.00473718 (W 0.00291475) | 6.91801 ± 0.0377018 (W 0.0118882) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.41183 ± 0.00767527 (W 0.0144679) | 22.7727 ± 0.155638 (W 0.0487091) | 70.2386 ± 1.0949 (W 0.177113) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 8.35× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 8.4726 ± 0.0256801 (W 0.00964047) | 22.9771 ± 0.111299 (W 0.0996172) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.409337 ± 0.00168964 (W 0.00130585) | - | 1.10557 ± 0.00376666 (W 0.00243055) | - | 🔵 colmat 2.70× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.18764 ± 0.00156333 (W 0.00431622) | - | 5.85464 ± 0.0285593 (W 0.0098819) | - | 🔵 colmat 2.68× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.9242 ± 0.00792161 (W 0.00638016) | - | 11.4905 ± 0.149735 (W 0.0459176) | - | 🔵 colmat 1.94× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3539 ± 0.0190516 (W 0.0203589) | - | 21.2978 ± 0.0494967 (W 0.0290513) | - | 🔵 colmat 2.06× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 44.7376 ± 0.147471 (W 0.058587) | - | 70.9707 ± 0.0448305 (W 0.116472) | - | 🔵 colmat 1.59× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 175.517 ± 0.658298 (W 0.128951) | - | 419.121 ± 0.787871 (W 0.706451) | - | 🔵 colmat 2.39× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.009349 ± 5.57704e-05 (W 0.000107589) | 0.01374 ± 1.52753e-05 (W 4.90224e-05) | 0.068167 ± 0.000230413 (W 0.00112527) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 7.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00942 ± 8.544e-05 (W 9.63343e-05) | 0.013839 ± 5.83981e-05 (W 6.10434e-05) | 0.010929 ± 6.07481e-05 (W 3.64993e-05) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.023349 ± 7.81025e-05 (W 0.000147309) | 0.036679 ± 1.52753e-05 (W 0.00022309) | 0.101077 ± 0.000195533 (W 0.000919157) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 4.33× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.023209 ± 0.000196571 (W 0.000198341) | 0.036869 ± 0.000115803 (W 0.000702318) | 0.097727 ± 0.000538609 (W 0.00252485) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 4.21× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.046879 ± 0.000368742 (W 0.000429335) | 0.077918 ± 0.00034075 (W 0.00065229) | 0.130696 ± 0.00265955 (W 0.000811769) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.046909 ± 0.000339628 (W 0.000277628) | 0.077678 ± 6.4291e-05 (W 0.000905431) | 0.157925 ± 0.0019143 (W 0.003324) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.096987 ± 0.000545802 (W 0.00112507) | 0.123897 ± 0.00111379 (W 0.00113338) | 0.349889 ± 0.00176438 (W 0.00219447) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 3.61× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.097597 ± 0.000763348 (W 0.000357211) | 0.123916 ± 0.000376431 (W 0.00159729) | 0.250972 ± 0.000228583 (W 0.00436587) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.440476 ± 0.00665571 (W 0.00197717) | 0.559423 ± 0.0148911 (W 0.023855) | 2.10674 ± 0.00922026 (W 0.00816327) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 4.78× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.432826 ± 0.00510141 (W 0.00218785) | 0.561333 ± 0.0191614 (W 0.0249149) | 0.913981 ± 0.00176136 (W 0.00814167) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.78015 ± 0.00222752 (W 0.00636281) | 2.78883 ± 0.540825 (W 0.430689) | 10.1766 ± 0.294364 (W 0.0279449) | · | 🔵 colmat 3.66× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.78309 ± 0.00423151 (W 0.0047852) | 3.70737 ± 0.120737 (W 0.488893) | 4.16101 ± 0.0197972 (W 0.0162666) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.129326 ± 0.00114988 (W 0.000659068) | 0.222703 ± 0.0120639 (W 0.0149374) | 0.371159 ± 0.00178008 (W 0.00505769) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.126876 ± 0.00146493 (W 0.000898119) | 0.198344 ± 0.0149819 (W 0.0152591) | 0.472104 ± 0.00319229 (W 0.00981605) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 3.72× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 7.6025 ± 0.0780173 (W 0.0275533) | 8.75009 ± 0.114466 (W 1.13914) | 9.43717 ± 0.18929 (W 0.0237054) | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.99 of the difference) | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 7.57678 ± 0.00529767 (W 0.0345839) | 10.6886 ± 0.0802364 (W 1.13448) | 14.3888 ± 0.0134804 (W 0.0376886) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00432 ± 4.72582e-05 (W 4.0015e-05) | 0.0051 ± 3.21455e-05 (W 3.18936e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00552 ± 9.29157e-05 (W 5.76472e-05) | 0.00476 ± 8.32666e-05 (W 9.31085e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01291 ± 0.000121244 (W 7.71252e-05) | 0.02332 ± 0.000167144 (W 0.000280268) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01743 ± 0.000153526 (W 9.19092e-05) | 0.01735 ± 0.000177934 (W 0.000124701) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.029839 ± 0.000397366 (W 0.000241909) | 0.059468 ± 0.000399291 (W 0.000302153) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036708 ± 0.000329121 (W 0.000288822) | 0.041318 ± 0.000149623 (W 0.000367917) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.047489 ± 0.000975765 (W 0.000293926) | 0.114446 ± 3.49333e-05 (W 0.00120756) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.060418 ± 0.000243023 (W 0.000290607) | 0.074898 ± 0.00062554 (W 0.000873535) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.154255 ± 0.00123549 (W 0.001654) | 0.9729 ± 0.000260711 (W 0.0131135) | - | 🔵 colmat 6.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289801 ± 0.00112482 (W 0.00180323) | 0.379188 ± 0.00352884 (W 0.0102014) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.552553 ± 0.000992421 (W 0.00280825) | 4.90419 ± 0.0382364 (W 0.0688045) | - | 🔵 colmat 8.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13578 ± 0.00555954 (W 0.00499942) | 2.06931 ± 0.0558646 (W 0.0787032) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.128836 ± 0.00137588 (W 0.000587537) | 0.549263 ± 0.00640356 (W 0.00455168) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161405 ± 0.000690242 (W 0.001021) | 0.198193 ± 0.00202536 (W 0.00625824) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.53063 ± 0.0099145 (W 0.0100901) | 15.9353 ± 0.23661 (W 0.0419604) | - | 🔵 colmat 10.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.54689 ± 0.0135416 (W 0.0278143) | 4.73126 ± 0.0214397 (W 0.0153444) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.65058 ± 0.00435445 (W 0.0042733) | 12.7713 ± 0.0765778 (W 0.0988536) | - | 🔵 colmat 19.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.00287 ± 0.0328481 (W 0.0485365) | 6.61855 ± 1.96099 (W 0.0630123) | - | 🔵 colmat 2.20× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.043988 ± 0.00015885 (W 0.000631951) | 0.62408 ± 0.00308805 (W 0.105317) | - | 🔵 colmat 14.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110067 ± 0.000291834 (W 0.00116147) | 0.208233 ± 0.000979233 (W 0.00289235) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00687 ± 4.58258e-05 (W 2.3816e-05) | 0.00555 ± 0.000126623 (W 1.52381e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00838 ± 2.66521e-05 (W 3.22692e-05) | 0.006639 ± 0.000126532 (W 9.31998e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025529 ± 0.000216472 (W 5.20701e-05) | 0.022879 ± 0.000367506 (W 3.52888e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.0305 ± 0.000139644 (W 6.88927e-05) | 0.025349 ± 0.000385072 (W 3.77915e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061228 ± 5.68624e-05 (W 0.000102811) | 0.055929 ± 0.000685952 (W 5.96096e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071438 ± 0.000251661 (W 6.64703e-05) | 0.060628 ± 0.00059911 (W 8.37269e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134955 ± 0.0016462 (W 0.000492932) | 0.122846 ± 0.00108519 (W 0.000960354) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.159565 ± 0.0213616 (W 0.00169641) | 0.133995 ± 0.00108136 (W 0.00101839) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.554982 ± 0.00263108 (W 0.00226985) | 0.867732 ± 0.00505331 (W 0.012473) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.689758 ± 0.001657 (W 0.00226968) | 0.848004 ± 0.00202467 (W 0.0053059) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.95873 ± 0.01511 (W 0.00499008) | 6.47267 ± 0.00942263 (W 0.0108471) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.43751 ± 0.00563626 (W 0.00498071) | 6.07884 ± 0.0486722 (W 0.01201) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.256062 ± 0.00103254 (W 0.00231702) | 0.59592 ± 0.00784395 (W 0.00205693) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.287571 ± 0.00139608 (W 0.00147027) | 0.341289 ± 0.00397374 (W 0.00376934) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.58117 ± 0.0105653 (W 0.0106557) | 16.5823 ± 0.0375966 (W 0.0428442) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.63882 ± 0.013732 (W 0.0357107) | 6.88197 ± 0.0194251 (W 0.0121278) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 2.9487 ± 0.0081661 (W 0.00667856) | 4.68495 ± 0.0335888 (W 0.00683288) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.18064 ± 0.0264322 (W 0.228424) | 15.4536 ± 1.15071 (W 0.0235432) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.184944 ± 0.000882345 (W 0.00130421) | 0.303021 ± 0.000600444 (W 0.00180168) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.376539 ± 0.059308 (W 0.00173248) | 0.692058 ± 0.0108932 (W 0.00225624) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00235 ± 0.000104403 (W 2.28035e-05) | 0.00268 ± 1.52753e-05 (W 1.94936e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00193 ± 0.000111132 (W 2.88097e-05) | 0.00172 ± 2e-05 (W 3.49285e-05) | - | 🔴 colmat 1.12× slower than `faer` (marginal: spread 1.00 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00999 ± 0.000527501 (W 2.35223e-05) | 0.019349 ± 0.00641419 (W 3.2746e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0076 ± 0.00053001 (W 2.88479e-05) | 0.0068 ± 0.000730203 (W 4.53894e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.016829 ± 0.000140144 (W 5.11204e-05) | 0.030709 ± 0.000231805 (W 0.000188812) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01329 ± 9.26661e-05 (W 7.51552e-05) | 0.01766 ± 0.000176834 (W 0.000255165) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031249 ± 0.000238607 (W 0.000219659) | 0.058058 ± 0.000337713 (W 0.000493569) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.026369 ± 0.000309246 (W 0.000206935) | 0.031199 ± 0.00037899 (W 0.000441701) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.092867 ± 0.00183358 (W 0.000726409) | 0.217603 ± 0.0284959 (W 0.0372881) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.109317 ± 0.00164777 (W 0.00207475) | 0.183304 ± 0.00355551 (W 0.0049039) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.33315 ± 0.00569504 (W 0.00252552) | 0.883432 ± 0.018104 (W 0.0498799) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.363439 ± 0.00503485 (W 0.00157364) | 0.793335 ± 0.0393421 (W 0.0385154) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 5.7735e-06 (W 2.30217e-05) | 0.00048 ± 1.1547e-05 (W 1.34164e-05) | 0.00058 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00108 ± 5.7735e-06 (W 1.64317e-05) | 0.00098 ± 1.1547e-05 (W 1.87083e-05) | 0.00108 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.10× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00178 ± 1.1547e-05 (W 2.36685e-05) | 0.00167 ± 5.7735e-06 (W 1.92354e-05) | 0.00161 ± 5.7735e-06 (W 2.30217e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00242 ± 7.0946e-05 (W 3.49886e-05) | 0.00219 ± 5.7735e-06 (W 2.30217e-05) | 0.00218 ± 1e-05 (W 1.73205e-05) | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.61 of the difference) | 🔴 colmat 1.11× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00607 ± 6.08276e-06 (W 2.17761e-05) | 0.0056 ± 5e-05 (W 3.36184e-05) | 0.00467 ± 6.08276e-06 (W 1.64682e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01575 ± 7.93725e-05 (W 8.21541e-05) | 0.01451 ± 0.00016773 (W 0.000209562) | 0.011699 ± 2.52389e-05 (W 2.81656e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004879 ± 2.51661e-05 (W 2.59075e-05) | 0.00553 ± 3.21455e-05 (W 2.57915e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00654 ± 4.3589e-05 (W 5.8019e-05) | 0.005429 ± 0.000126083 (W 5.98331e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012809 ± 6.7159e-05 (W 3.31255e-05) | 0.023989 ± 0.000251064 (W 0.000192277) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01842 ± 5.87963e-05 (W 0.00010997) | 0.01776 ± 7.26659e-05 (W 0.000214645) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029209 ± 0.000145717 (W 0.000635442) | 0.056769 ± 0.000226407 (W 0.000369071) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037899 ± 0.000267644 (W 9.38946e-05) | 0.039799 ± 0.000261598 (W 0.000495966) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046169 ± 0.000537166 (W 0.0007308) | 0.107327 ± 0.000596322 (W 0.00100285) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062318 ± 0.000495681 (W 0.000567036) | 0.073337 ± 0.000153353 (W 0.00124351) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.154515 ± 0.000742316 (W 0.000905357) | 0.706508 ± 0.00815295 (W 0.0130309) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.209774 ± 0.000736637 (W 0.00132914) | 0.368158 ± 0.00532637 (W 0.00489829) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.517874 ± 0.0008045 (W 0.00197278) | 3.89418 ± 0.109812 (W 0.0958536) | - | 🔵 colmat 7.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.775966 ± 0.00166584 (W 0.00221537) | 1.98374 ± 0.251719 (W 0.0806297) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0128 ± 0.000245832 (W 9.02569e-05) | 0.030789 ± 0.000513939 (W 0.00033237) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02389 ± 0.000467814 (W 0.000254337) | 0.155555 ± 0.00147564 (W 0.00282582) | - | 🔵 colmat 6.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.050018 ± 0.00018155 (W 0.000216941) | 0.3181 ± 0.00627224 (W 0.00337051) | - | 🔵 colmat 6.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.090318 ± 0.000456216 (W 0.000418176) | 0.509994 ± 0.00649061 (W 0.00412411) | - | 🔵 colmat 5.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.360009 ± 0.00212571 (W 0.00141458) | 1.73224 ± 0.0126246 (W 0.0108542) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.03795 ± 0.00142775 (W 0.00250964) | 7.93501 ± 0.108141 (W 0.0276321) | - | 🔵 colmat 7.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.279841 ± 0.000344287 (W 0.00106384) | 1.45695 ± 0.0136631 (W 0.0280048) | - | 🔵 colmat 5.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.14693 ± 0.0052864 (W 0.00793914) | 33.3524 ± 0.208945 (W 0.168503) | - | 🔵 colmat 10.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.25281 ± 0.0151818 (W 0.0131482) | 4.23121 ± 0.0492806 (W 0.0271194) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.356679 ± 0.00111312 (W 0.00412072) | 0.469305 ± 0.000340701 (W 0.00353347) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.019739 ± 0.000178326 (W 0.000103123) | 0.037329 ± 0.000228108 (W 0.000243525) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013979 ± 0.000246976 (W 0.000155107) | 0.033388 ± 0.000557217 (W 0.000404086) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.049089 ± 0.000675263 (W 0.000725765) | 0.181874 ± 0.00417259 (W 0.0030228) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046998 ± 0.000487309 (W 0.000311095) | 0.148495 ± 0.00118933 (W 0.00206993) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.102577 ± 0.000727736 (W 0.00152574) | 0.386917 ± 0.00971927 (W 0.0050676) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.101597 ± 0.000384318 (W 0.000417416) | 0.310301 ± 0.00886629 (W 0.00297573) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.184484 ± 0.00189331 (W 0.00195996) | 0.63956 ± 0.0105363 (W 0.00695337) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.190244 ± 0.000455082 (W 0.00224873) | 0.515484 ± 0.00653019 (W 0.00261307) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.466555 ± 0.000706959 (W 0.00217616) | 1.97042 ± 0.0180764 (W 0.0205269) | - | 🔵 colmat 4.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.64734 ± 0.00145624 (W 0.00237096) | 1.30651 ± 0.0147838 (W 0.00801497) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.47952 ± 0.00371115 (W 0.00509444) | 8.72891 ± 0.0937016 (W 0.0490351) | - | 🔵 colmat 5.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.28372 ± 0.00241087 (W 0.00458998) | 4.46267 ± 0.204035 (W 0.0130022) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.422497 ± 0.0021333 (W 0.0110828) | 1.54592 ± 0.0271198 (W 0.0257243) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.446726 ± 0.00100468 (W 0.00225067) | 0.688008 ± 0.0179061 (W 0.0151697) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.78352 ± 0.0146079 (W 0.0198019) | 35.6904 ± 0.0376808 (W 0.153835) | - | 🔵 colmat 6.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.05087 ± 0.0123764 (W 0.0116969) | 12.8968 ± 0.758945 (W 0.581028) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.36149 ± 0.0263072 (W 0.00607184) | 4.44306 ± 0.0222929 (W 0.0305494) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.68123 ± 0.018762 (W 0.412465) | 8.07931 ± 0.545698 (W 0.0590304) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.374828 ± 0.00211283 (W 0.00417263) | 0.493424 ± 0.00048024 (W 0.0024204) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.214624 ± 0.00288043 (W 0.00521961) | 0.362198 ± 0.0017901 (W 0.00342451) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.031739 ± 0.000108167 (W 7.46324e-05) | 0.073278 ± 0.000162482 (W 9.45373e-05) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032149 ± 8.0829e-05 (W 0.000134833) | 0.073427 ± 0.000267109 (W 0.000107733) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.114047 ± 0.000594576 (W 0.000451968) | 0.265192 ± 0.000478853 (W 0.000800751) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114026 ± 0.00112055 (W 0.000270581) | 0.265191 ± 0.00110879 (W 0.000970817) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.254462 ± 1.1547e-05 (W 0.000995883) | 0.587371 ± 0.00282253 (W 0.00115277) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.254402 ± 0.000750355 (W 0.00135287) | 0.588011 ± 0.00148086 (W 0.00127019) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.474445 ± 0.00110322 (W 0.00121019) | 0.955741 ± 0.00627493 (W 0.00335915) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.473855 ± 0.00134318 (W 0.00115784) | 0.95561 ± 0.00833505 (W 0.00411402) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.04631 ± 0.0161813 (W 0.015829) | 4.40878 ± 0.000972792 (W 0.00675157) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.04148 ± 0.00224621 (W 0.0056031) | 4.42052 ± 0.00956925 (W 0.00571145) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.16353 ± 0.238622 (W 0.0141762) | 18.3636 ± 0.0491487 (W 0.0256087) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 8.09663 ± 0.031562 (W 0.0128235) | 18.3386 ± 0.0365074 (W 0.0125943) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.454826 ± 0.00054827 (W 0.00175667) | 0.885021 ± 0.00665387 (W 0.0074197) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.455615 ± 0.00268864 (W 0.00264004) | 0.877852 ± 0.00846001 (W 0.00692071) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.16005 ± 0.00846587 (W 0.0120768) | 14.3236 ± 0.0209417 (W 0.0566015) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.15844 ± 0.00292882 (W 0.00728675) | 14.3806 ± 0.0616558 (W 0.0402268) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.08715 ± 0.0134055 (W 0.00777175) | 12.1496 ± 0.048007 (W 0.0461795) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.07885 ± 0.00351688 (W 0.00564995) | 12.1639 ± 0.0939518 (W 0.0505224) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.418887 ± 0.00173512 (W 0.00166924) | 0.869052 ± 0.00958596 (W 0.00616108) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.419207 ± 0.00150808 (W 0.00187335) | 0.866823 ± 0.00453064 (W 0.00691396) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.081847 ± 0.00131074 (W 0.000406857) | 0.091187 ± 0.000430155 (W 0.000843522) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082578 ± 0.00138783 (W 0.000759225) | 0.091217 ± 0.000267644 (W 0.000127945) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.244143 ± 0.000261075 (W 0.000927324) | 0.359689 ± 0.00239163 (W 0.00202154) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.256592 ± 0.00186495 (W 0.00207248) | 0.361179 ± 0.00114653 (W 0.00180421) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.464465 ± 0.00114186 (W 0.00139124) | 1.03754 ± 0.00275142 (W 0.00299177) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.465855 ± 0.000135463 (W 0.00150761) | 1.03968 ± 0.00121825 (W 0.00461472) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.799775 ± 0.0029541 (W 0.00179474) | 1.29956 ± 0.00619095 (W 0.00314183) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.802755 ± 0.00121305 (W 0.00227063) | 1.29726 ± 0.0102619 (W 0.00595748) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.71985 ± 0.0136618 (W 0.00751414) | 5.62828 ± 0.0132273 (W 0.0269577) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.73594 ± 0.00586244 (W 0.00429393) | 5.63328 ± 0.274813 (W 0.0107693) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 10.5995 ± 0.0117773 (W 0.0157281) | 22.535 ± 0.107425 (W 0.0363764) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 10.6391 ± 0.05359 (W 0.01595) | 22.6671 ± 0.343711 (W 0.0375822) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.593592 ± 0.00248701 (W 0.00231989) | 1.05201 ± 0.00297738 (W 0.00461641) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.599411 ± 0.00160838 (W 0.00277197) | 1.05729 ± 0.00628537 (W 0.00388717) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.39863 ± 0.00924119 (W 0.0111999) | 17.731 ± 0.0606408 (W 0.0754806) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.57394 ± 0.0359307 (W 0.0448395) | 18.1967 ± 0.40785 (W 0.0609412) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.34637 ± 0.0113549 (W 0.00883341) | 15.9984 ± 0.0457755 (W 0.0721608) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 7.52736 ± 0.0056627 (W 0.0326165) | 16.0082 ± 0.00982806 (W 0.0371197) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.563082 ± 0.00136831 (W 0.00164671) | 1.05358 ± 0.0090417 (W 0.00999457) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.566992 ± 0.00111912 (W 0.00165125) | 1.0559 ± 0.0134249 (W 0.016131) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.038179 ± 5.85947e-05 (W 0.000133068) | 0.058058 ± 0.000118462 (W 0.0001497) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038629 ± 0.000217387 (W 0.000260839) | 0.058669 ± 8.19776e-05 (W 0.000133646) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103027 ± 0.000316839 (W 0.000294636) | 0.219513 ± 0.000767746 (W 0.000950552) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.104217 ± 0.00025 (W 0.00113058) | 0.219603 ± 0.00059079 (W 0.00106552) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.213713 ± 0.00112701 (W 0.00101414) | 0.511844 ± 0.00109234 (W 0.00289196) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.214893 ± 0.00177025 (W 0.00158969) | 0.512614 ± 0.000220303 (W 0.00131558) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.33339 ± 0.000425676 (W 0.000814382) | 1.01145 ± 0.00162103 (W 0.00389454) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.334629 ± 0.000987846 (W 0.00104904) | 1.01422 ± 0.00324067 (W 0.0070688) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.07517 ± 0.00515259 (W 0.00272977) | 2.79324 ± 0.0072033 (W 0.00563778) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.08497 ± 0.00455713 (W 0.00150784) | 2.78194 ± 0.0143802 (W 0.0182393) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.68927 ± 0.0102574 (W 0.00369908) | 9.21633 ± 0.0186596 (W 0.0271424) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.66248 ± 0.0191371 (W 0.00641988) | 9.2278 ± 0.00841442 (W 0.0306827) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00427 ± 5.68624e-05 (W 7.59605e-05) | 0.00402 ± 4.72582e-05 (W 3.78153e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.004319 ± 0.000456772 (W 0.00010849) | 0.004029 ± 3.27159e-05 (W 4.03138e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.010259 ± 4.0501e-05 (W 0.0005122) | 0.01766 ± 0.000190351 (W 0.000504245) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01066 ± 0.00010843 (W 0.000476593) | 0.01745 ± 0.000341223 (W 0.000792545) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01633 ± 0.000215005 (W 0.000522415) | 0.027899 ± 0.000653376 (W 0.000471572) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01657 ± 0.000140119 (W 0.000478167) | 0.027459 ± 0.000101474 (W 0.000774225) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.025639 ± 0.000342101 (W 0.00102585) | 0.042908 ± 0.000135967 (W 0.00753926) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.02367 ± 0.000270457 (W 0.000648986) | 0.043149 ± 0.000510569 (W 0.00126862) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.088737 ± 0.000561133 (W 0.00113692) | 0.178514 ± 0.00376177 (W 0.00759275) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.090547 ± 0.00194653 (W 0.00133133) | 0.178994 ± 0.00135094 (W 0.00471754) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.476595 ± 0.00243886 (W 0.0033347) | 0.674659 ± 0.0389837 (W 0.0718934) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.478065 ± 0.00228968 (W 0.00269775) | 0.662219 ± 0.0342916 (W 0.0439033) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.048469 ± 0.00049545 (W 0.00123482) | 0.052018 ± 0.000222336 (W 0.00144468) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048608 ± 0.00122923 (W 0.00159515) | 0.051969 ± 0.00115476 (W 0.000889871) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 0.943399 ± 0.00152416 (W 0.00271179) | 1.31655 ± 0.00740916 (W 0.102851) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.94346 ± 0.00205598 (W 0.00193721) | 1.32699 ± 0.00666693 (W 0.10409) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0033 ± 3.21455e-05 (W 3.1305e-05) | 0.00365 ± 5.1316e-05 (W 2.28736e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00425 ± 6e-05 (W 5.46095e-05) | 0.004439 ± 1.12694e-05 (W 5.72713e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011449 ± 8.50706e-05 (W 0.000149657) | 0.014299 ± 5.74485e-05 (W 0.000192334) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01323 ± 0.000138601 (W 0.000139486) | 0.01633 ± 0.000229129 (W 0.000202458) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023599 ± 0.000108167 (W 0.000227621) | 0.035039 ± 0.000225389 (W 0.000428492) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.02663 ± 9.50631e-05 (W 0.000191372) | 0.039049 ± 0.0003245 (W 0.000350389) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039068 ± 0.000586166 (W 0.000467744) | 0.063898 ± 0.000970429 (W 0.000924159) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044429 ± 0.000323002 (W 0.00034387) | 0.070548 ± 0.00087306 (W 0.00154598) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.125206 ± 0.000667308 (W 0.000903869) | 0.285111 ± 0.00405081 (W 0.00618908) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.221443 ± 0.00108296 (W 0.00155371) | 0.31459 ± 0.00456204 (W 0.00414877) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.455106 ± 0.000950547 (W 0.003068) | 1.22403 ± 0.0161106 (W 0.0588401) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.849923 ± 0.00982673 (W 0.00240382) | 1.28634 ± 0.0187712 (W 0.0772518) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086247 ± 0.000514898 (W 0.000725651) | 0.156595 ± 0.000306181 (W 0.00152207) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095207 ± 0.000243797 (W 0.000571953) | 0.166835 ± 0.000671968 (W 0.00111732) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.1275 ± 0.0070406 (W 0.0037799) | 2.36584 ± 0.0153051 (W 0.0141717) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.29077 ± 0.00921573 (W 0.00390217) | 2.52077 ± 0.00698481 (W 0.00751216) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.583992 ± 0.00278055 (W 0.00180591) | 1.09725 ± 0.0191726 (W 0.0453429) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.703008 ± 0.000843718 (W 0.0048972) | 1.26074 ± 0.0223499 (W 0.0490234) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034989 ± 0.000194251 (W 0.00017201) | 0.063648 ± 0.00109929 (W 0.00130764) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043318 ± 0.000272012 (W 0.000248888) | 0.071458 ± 0.000590028 (W 0.00249421) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00631 ± 2.08167e-05 (W 3.11641e-05) | 0.00557 ± 2e-05 (W 2.58496e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00715 ± 5.50757e-06 (W 4.34534e-05) | 0.00643 ± 3.78594e-05 (W 4.93883e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.024539 ± 0.000145775 (W 4.93072e-05) | 0.022879 ± 0.000404269 (W 2.95669e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025889 ± 0.000257935 (W 7.66368e-05) | 0.024689 ± 0.000280416 (W 0.000182648) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059868 ± 0.00100683 (W 0.00086066) | 0.056408 ± 0.000369369 (W 7.39743e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061828 ± 0.000470188 (W 0.000103923) | 0.059278 ± 0.00035171 (W 0.000924763) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136516 ± 0.000339201 (W 0.000897081) | 0.122256 ± 0.000510523 (W 0.000271664) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.141725 ± 0.000204647 (W 0.000460145) | 0.127976 ± 0.000417652 (W 0.00119891) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.558132 ± 0.0090825 (W 0.00197403) | 0.824325 ± 0.00411996 (W 0.00334442) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.618481 ± 0.00433505 (W 0.00263573) | 0.777006 ± 0.00373181 (W 0.00422301) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.8726 ± 0.00652678 (W 0.00439147) | 5.51822 ± 0.0262751 (W 0.00938654) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.13863 ± 0.0121654 (W 0.0055006) | 5.39981 ± 0.0272984 (W 0.00793742) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.213343 ± 0.00142727 (W 0.00148224) | 0.32007 ± 0.000759013 (W 0.00373097) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.218443 ± 0.000515008 (W 0.000832953) | 0.302331 ± 0.00050687 (W 0.00119309) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.40353 ± 0.0251388 (W 0.00873141) | 4.67529 ± 0.0108528 (W 0.0138858) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.36179 ± 0.00659149 (W 0.0125273) | 4.62753 ± 0.0150201 (W 0.00606074) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.20406 ± 0.0180305 (W 0.00980573) | 9.91296 ± 0.0362042 (W 0.0250926) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.94457 ± 0.00275731 (W 0.00441374) | 9.76263 ± 0.02922 (W 0.0183118) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.313431 ± 0.00150683 (W 0.00062845) | 0.547123 ± 0.00899236 (W 0.00621265) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.307 ± 0.0021821 (W 0.00120367) | 0.541963 ± 0.0108886 (W 0.00596626) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00149 ± 0.000106927 (W 1.48324e-05) | 0.00131 ± 1.1547e-05 (W 2.50998e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00192 ± 9.29157e-05 (W 2.91548e-05) | 0.00166 ± 5.7735e-06 (W 2.29608e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.004989 ± 0.00114306 (W 2.90551e-05) | 0.005729 ± 3.00056e-05 (W 1.64682e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007719 ± 0.000533789 (W 3.0138e-05) | 0.00664 ± 0 (W 5.50563e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01094 ± 0.00128853 (W 3.88368e-05) | 0.01491 ± 0.000104165 (W 0.000174357) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01359 ± 0.000603352 (W 6.49099e-05) | 0.017299 ± 4.39356e-05 (W 0.000230955) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.01973 ± 0.00125273 (W 9.92386e-05) | 0.025769 ± 0.000175024 (W 0.000446245) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.02484 ± 0.00125834 (W 9.93338e-05) | 0.030239 ± 6.55744e-05 (W 0.000496779) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.067638 ± 0.00187585 (W 0.000840111) | 0.141565 ± 0.00470754 (W 0.00625671) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.085248 ± 0.00242082 (W 0.000255539) | 0.155555 ± 0.00417177 (W 0.00509843) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.206664 ± 0.00282475 (W 0.00242473) | 0.471245 ± 0.0337247 (W 0.046234) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.273132 ± 0.00483197 (W 0.00121105) | 0.527794 ± 0.0131984 (W 0.030945) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 1.52753e-05 (W 2.07364e-05) | 0.00051 ± 5.7735e-06 (W 2.58844e-05) | 0.00051 ± 0 (W 2.82843e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00122 ± 5.7735e-06 (W 2.60768e-05) | 0.00109 ± 1.1547e-05 (W 1.37913e-05) | 0.00092 ± 1e-05 (W 2.23607e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00198 ± 2e-05 (W 2.40832e-05) | 0.00181 ± 1.73205e-05 (W 1.34164e-05) | 0.00133 ± 5.7735e-06 (W 2.28035e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.49× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00276 ± 1.1547e-05 (W 2.07364e-05) | 0.00257 ± 1.73205e-05 (W 1.51658e-05) | 0.00183 ± 2.51661e-05 (W 2.38747e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.51× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.006919 ± 3.19427e-05 (W 3.58218e-05) | 0.0066 ± 2.08167e-05 (W 2.92951e-05) | 0.00386 ± 5.7735e-06 (W 2e-05) | · | 🔴 colmat 1.79× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01899 ± 0.000120652 (W 6.81418e-05) | 0.018739 ± 5.50757e-06 (W 0.000216183) | 0.01017 ± 0.000331281 (W 4.65005e-05) | · | 🔴 colmat 1.87× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00414 ± 6.4291e-05 (W 2.05475e-05) | 0.00396 ± 2.3094e-05 (W 2.88097e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00523 ± 1.52753e-05 (W 4.88999e-05) | 0.004879 ± 4.55741e-05 (W 1.91364e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01214 ± 9.29157e-05 (W 6.43141e-05) | 0.014539 ± 9.84886e-05 (W 0.000164491) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01377 ± 0.000140119 (W 4.96921e-05) | 0.01666 ± 0.000165036 (W 0.000133792) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024749 ± 9.61787e-05 (W 0.000121129) | 0.033599 ± 0.00035303 (W 0.00066822) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.02766 ± 7.10422e-05 (W 0.000137949) | 0.037329 ± 0.000410731 (W 0.000215291) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041009 ± 0.00062554 (W 0.000365626) | 0.061218 ± 0.000582866 (W 0.000551057) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045199 ± 9.53939e-05 (W 0.000271344) | 0.067168 ± 0.000475917 (W 0.000894332) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.127146 ± 0.000395517 (W 0.000641771) | 0.277232 ± 0.00296618 (W 0.0115816) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.222783 ± 0.0015972 (W 0.00198075) | 0.293441 ± 0.00246908 (W 0.00861326) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.425267 ± 0.000346747 (W 0.00184444) | 1.13586 ± 0.0101649 (W 0.0671035) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.852543 ± 0.00783353 (W 0.00369597) | 1.26939 ± 0.044211 (W 0.0653413) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00579 ± 2e-05 (W 5.39833e-05) | 0.02507 ± 0.000497169 (W 0.000355383) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.018919 ± 0.000246644 (W 0.000112687) | 0.123877 ± 0.000986893 (W 0.00165393) | - | 🔵 colmat 6.55× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042759 ± 0.000251064 (W 0.00055044) | 0.234412 ± 0.00143832 (W 0.00130468) | - | 🔵 colmat 5.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.080578 ± 0.000491525 (W 0.000626854) | 0.361428 ± 0.00152896 (W 0.00249093) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.329059 ± 0.00204638 (W 0.00145402) | 0.95424 ± 0.0123966 (W 0.00538348) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 0.93371 ± 0.00568692 (W 0.0014729) | 2.63554 ± 0.0335505 (W 0.0127538) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.235242 ± 0.000782539 (W 0.000837354) | 0.541782 ± 0.00494709 (W 0.00421637) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 2.81863 ± 0.00748157 (W 0.00620407) | 7.58054 ± 0.0839805 (W 0.0227039) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.20127 ± 0.00645696 (W 0.00317357) | 2.18081 ± 0.00895465 (W 0.031146) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.083767 ± 0.000386829 (W 0.000432753) | 0.179635 ± 0.00149356 (W 0.00178643) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01116 ± 0.000181191 (W 0.000105206) | 0.031889 ± 0.000830983 (W 0.000501368) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012689 ± 4.09512e-05 (W 0.000134764) | 0.033279 ± 0.000498029 (W 0.000347606) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.040079 ± 0.000369469 (W 0.000198419) | 0.141455 ± 0.000234564 (W 0.00135299) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.043029 ± 0.000135769 (W 0.000236083) | 0.147276 ± 0.00123327 (W 0.00164761) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.086287 ± 0.000451354 (W 0.000607786) | 0.287171 ± 0.00504249 (W 0.00219121) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.091377 ± 0.000306627 (W 0.000484552) | 0.293891 ± 0.000470886 (W 0.00307109) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.149595 ± 0.000675766 (W 0.000649722) | 0.485025 ± 0.00273507 (W 0.00381985) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.172375 ± 0.00113377 (W 0.00158144) | 0.500645 ± 0.00708484 (W 0.00327957) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.424667 ± 0.00150014 (W 0.00179995) | 1.18726 ± 0.00347195 (W 0.00739084) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.577882 ± 0.00156347 (W 0.00238603) | 1.22688 ± 0.0117383 (W 0.00942011) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.3454 ± 0.00102504 (W 0.00181501) | 3.46647 ± 0.0164188 (W 0.0171715) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 1.98735 ± 0.00370305 (W 0.00366936) | 3.58939 ± 0.1042 (W 0.0191277) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.281191 ± 0.000860174 (W 0.0012277) | 0.61827 ± 0.00359194 (W 0.00402789) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.377437 ± 0.00100664 (W 0.00161836) | 0.63205 ± 0.015758 (W 0.0115733) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.27225 ± 0.0230119 (W 0.00487493) | 9.62554 ± 0.0655853 (W 0.024192) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 5.9329 ± 0.023388 (W 0.0122483) | 10.1693 ± 0.118043 (W 0.196041) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.29529 ± 0.00063498 (W 0.00258735) | 2.39271 ± 0.0231136 (W 0.0350588) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.44683 ± 0.00353193 (W 0.00245477) | 2.59588 ± 0.0402408 (W 0.0270838) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.095227 ± 0.000155349 (W 0.000320905) | 0.205904 ± 0.00123237 (W 0.00351215) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.146756 ± 0.000384275 (W 0.00307463) | 0.221533 ± 0.00250011 (W 0.0040889) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032998 ± 0.000319479 (W 5.68612e-05) | 0.072758 ± 0.000361432 (W 0.000572067) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032979 ± 0.000200276 (W 0.000117898) | 0.072887 ± 0.0004007 (W 7.83339e-05) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115846 ± 0.0016862 (W 0.000368446) | 0.266111 ± 0.000497021 (W 0.00117097) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116076 ± 0.0018326 (W 0.000288826) | 0.267001 ± 0.000648784 (W 0.000702889) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.258782 ± 0.00185627 (W 0.00119761) | 0.575692 ± 0.000746686 (W 0.00107969) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.259402 ± 0.00181299 (W 0.00104525) | 0.575272 ± 0.000570731 (W 0.00114231) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.470635 ± 0.000901184 (W 0.001576) | 0.93791 ± 0.0176874 (W 0.00883777) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.469755 ± 0.00248514 (W 0.00128934) | 0.9344 ± 0.000699562 (W 0.00108918) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.97642 ± 0.00235085 (W 0.00640575) | 4.30182 ± 0.0018244 (W 0.00807272) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.97218 ± 0.00887567 (W 0.00422815) | 4.31255 ± 0.0275121 (W 0.00653901) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.54429 ± 0.00876487 (W 0.0108152) | 17.697 ± 0.00928271 (W 0.0128476) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.56226 ± 0.0214101 (W 0.00925643) | 17.7544 ± 0.0929844 (W 0.0120352) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.421346 ± 0.000541073 (W 0.00152876) | 0.861283 ± 0.00602217 (W 0.00301738) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.423866 ± 0.0018871 (W 0.00155533) | 0.855273 ± 0.00587521 (W 0.00577822) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.01012 ± 0.0116298 (W 0.00651067) | 12.2522 ± 0.0372277 (W 0.0942844) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.02424 ± 0.00767402 (W 0.0115157) | 12.2391 ± 0.049475 (W 0.0429988) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.08746 ± 0.0146432 (W 0.00919737) | 14.351 ± 0.107342 (W 0.050462) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.07494 ± 0.0129826 (W 0.0190332) | 14.5325 ± 0.190351 (W 0.0693946) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.448796 ± 0.00179801 (W 0.00398289) | 0.893551 ± 0.00598578 (W 0.00570714) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.452716 ± 0.00354954 (W 0.00392735) | 0.891031 ± 0.00750576 (W 0.00342116) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085367 ± 0.000388793 (W 0.000171605) | 0.097227 ± 0.0018967 (W 0.000126906) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.086008 ± 0.00039743 (W 0.000413477) | 0.099377 ± 0.00631751 (W 0.000976323) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.242092 ± 0.00066109 (W 0.000870782) | 0.363568 ± 0.000693345 (W 0.00185539) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.253622 ± 0.00420885 (W 0.00317422) | 0.365739 ± 0.00157635 (W 0.00286932) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.471065 ± 0.00075671 (W 0.00194396) | 1.03061 ± 0.00202238 (W 0.0025974) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.470405 ± 0.000854537 (W 0.00144926) | 1.0337 ± 0.0025251 (W 0.0055411) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.796525 ± 0.00151952 (W 0.00224583) | 1.30247 ± 0.0072713 (W 0.00559303) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.798975 ± 0.00479596 (W 0.00222831) | 1.3077 ± 0.00626013 (W 0.00434239) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.66947 ± 0.00659164 (W 0.00451507) | 5.60604 ± 0.00369316 (W 0.0116214) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.67293 ± 0.00859158 (W 0.00282107) | 5.64648 ± 0.259344 (W 0.0135113) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 9.9368 ± 0.0305042 (W 0.0107512) | 22.0083 ± 0.0574708 (W 0.0423391) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 9.92079 ± 0.0205875 (W 0.0133925) | 21.9867 ± 0.0436231 (W 0.0382515) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.572992 ± 0.00267656 (W 0.00185773) | 1.05912 ± 0.00543097 (W 0.0040138) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.574451 ± 0.001307 (W 0.00165801) | 1.05896 ± 0.00534969 (W 0.0144427) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 7.40185 ± 0.022324 (W 0.00734663) | 16.0282 ± 0.0976664 (W 0.0346091) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 7.56303 ± 0.0621945 (W 0.00742185) | 15.9891 ± 0.313504 (W 0.0575132) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.3987 ± 0.0320139 (W 0.020585) | 17.8431 ± 0.107215 (W 0.0952107) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.59088 ± 0.014646 (W 0.0289822) | 18.1857 ± 0.385737 (W 0.414136) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.595902 ± 0.00444549 (W 0.00522157) | 1.04437 ± 0.00512407 (W 0.00394314) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.603741 ± 0.00263462 (W 0.00176261) | 1.04832 ± 0.00136539 (W 0.00202933) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037939 ± 0.00019 (W 0.000233028) | 0.058138 ± 0.00020108 (W 0.000100995) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038459 ± 0.000212784 (W 0.000276731) | 0.058828 ± 0.000295466 (W 8.54471e-05) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103146 ± 0.00012268 (W 0.000210607) | 0.218273 ± 0.000210079 (W 0.00120773) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103947 ± 0.000530031 (W 0.000780165) | 0.220313 ± 0.000857885 (W 0.00108791) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.213594 ± 0.00128207 (W 0.000927087) | 0.510524 ± 0.00107364 (W 0.00182052) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.213113 ± 0.00240787 (W 0.000725733) | 0.513414 ± 0.001575 (W 0.0020022) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.33445 ± 0.00194597 (W 0.00165369) | 1.01169 ± 0.00205276 (W 0.00387877) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.33797 ± 0.00166817 (W 0.00149741) | 1.01005 ± 0.00204332 (W 0.00578893) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.05482 ± 0.00380387 (W 0.00205669) | 2.76748 ± 0.0105272 (W 0.0127224) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.05796 ± 0.0113304 (W 0.00242704) | 2.77826 ± 0.0017211 (W 0.0103371) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.5963 ± 0.0167108 (W 0.00445314) | 9.02758 ± 0.0220028 (W 0.0196932) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.55405 ± 0.0185846 (W 0.00886581) | 9.06661 ± 0.00273879 (W 0.0353667) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00428 ± 8.0829e-05 (W 8.36552e-05) | 0.00446 ± 9.11976e-05 (W 5.01996e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0043 ± 4.3589e-05 (W 4.54973e-05) | 0.004489 ± 5.18684e-05 (W 5.13829e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00892 ± 0.000207926 (W 0.000269144) | 0.01659 ± 0.000910619 (W 0.00064897) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00891 ± 0.000180093 (W 0.000187476) | 0.01704 ± 0.000843825 (W 0.00115452) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.014199 ± 0.000233967 (W 0.00013155) | 0.025479 ± 0.00010504 (W 0.00138562) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01405 ± 0.0001205 (W 0.000428894) | 0.025369 ± 0.000253837 (W 0.000617967) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.02294 ± 0.000149623 (W 0.000450179) | 0.043859 ± 0.000615922 (W 0.00213315) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.02197 ± 0.000101425 (W 0.000512583) | 0.043919 ± 0.000288653 (W 0.00105999) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.091927 ± 0.000899463 (W 0.0011032) | 0.184265 ± 0.0082468 (W 0.0077985) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.093367 ± 0.000707206 (W 0.000847057) | 0.188104 ± 0.00355576 (W 0.00800753) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.500474 ± 0.000522788 (W 0.00288657) | 0.668879 ± 0.0491222 (W 0.0568094) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.501024 ± 0.00246193 (W 0.00211984) | 0.707358 ± 0.0323964 (W 0.0698192) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.040069 ± 0.000425715 (W 0.000424769) | 0.060528 ± 0.000713045 (W 0.00120773) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.040679 ± 0.000200666 (W 0.000236272) | 0.060048 ± 0.00139688 (W 0.00179906) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 0.9357 ± 0.00683823 (W 0.00350973) | 1.35599 ± 0.146638 (W 0.143344) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.930139 ± 0.00186435 (W 0.00420377) | 1.34917 ± 0.144197 (W 0.11465) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00726 ± 0.000104403 (W 0.000180644) | 0.00671 ± 2.64575e-05 (W 3.27597e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008489 ± 7.25971e-05 (W 7.45272e-05) | 0.00646 ± 2.51661e-05 (W 6.03009e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029519 ± 0.000819024 (W 0.000880897) | 0.030129 ± 0.000137477 (W 0.000251535) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.029169 ± 8e-05 (W 0.000177849) | 0.026069 ± 0.000137961 (W 0.000637362) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062228 ± 0.000280238 (W 0.000807261) | 0.072708 ± 0.000243379 (W 0.000483859) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.066858 ± 0.000461988 (W 0.00067772) | 0.063098 ± 0.000470567 (W 0.00151256) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.102737 ± 0.00104002 (W 0.0010419) | 0.194034 ± 0.00104959 (W 0.00178775) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.128446 ± 0.000474658 (W 0.000558901) | 0.116877 ± 0.00061807 (W 0.00101897) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.3143 ± 0.00146889 (W 0.00170958) | 1.55575 ± 0.0132509 (W 0.0140349) | - | 🔵 colmat 4.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.541353 ± 0.00205278 (W 0.0022359) | 0.570752 ± 0.0124852 (W 0.0135802) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.15795 ± 0.0184178 (W 0.00276308) | 8.46916 ± 0.183099 (W 0.128861) | - | 🔵 colmat 7.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.17623 ± 0.00389638 (W 0.00568724) | 3.88108 ± 0.0137816 (W 0.0308559) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.28087 ± 0.00174708 (W 0.0015219) | 0.63662 ± 0.0111042 (W 0.00528897) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.317449 ± 0.000748539 (W 0.000743914) | 0.31822 ± 0.00632966 (W 0.00153846) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.08785 ± 0.00650689 (W 0.0058498) | 21.1703 ± 0.0975723 (W 0.0435542) | - | 🔵 colmat 5.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.73357 ± 0.031864 (W 0.0703979) | 8.39304 ± 0.0115297 (W 0.0265111) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.57705 ± 0.00273413 (W 0.00433526) | 21.4756 ± 2.74209 (W 0.16153) | - | 🔵 colmat 13.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.39715 ± 0.0494826 (W 0.00756972) | 7.56484 ± 0.0739078 (W 0.0672209) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.088037 ± 0.000515846 (W 0.00158193) | 0.692929 ± 0.00769999 (W 0.0114216) | - | 🔵 colmat 7.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.148795 ± 0.000258941 (W 0.00102882) | 0.257882 ± 0.0045335 (W 0.00343085) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008119 ± 7.29178e-05 (W 3.35291e-05) | 0.00706 ± 0.000104403 (W 3.06953e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01052 ± 8.5049e-05 (W 8.15426e-05) | 0.008219 ± 8.45399e-05 (W 5.73263e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037249 ± 0.000811193 (W 0.000841088) | 0.034589 ± 9.45163e-05 (W 3.7272e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044859 ± 0.000187705 (W 0.00014082) | 0.037659 ± 7.59408e-05 (W 5.06182e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.114716 ± 0.000835404 (W 0.000513665) | 0.099707 ± 0.000136137 (W 0.000106317) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.139536 ± 0.000652099 (W 0.00195494) | 0.108816 ± 7.75263e-05 (W 0.00137569) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.211393 ± 0.00172866 (W 0.00155967) | 0.235632 ± 0.000172917 (W 0.00132549) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.238902 ± 0.00346125 (W 0.00117846) | 0.252982 ± 0.00165041 (W 0.00216401) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.799805 ± 0.00285533 (W 0.00277422) | 2.26328 ± 0.00446961 (W 0.00874624) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.02912 ± 0.00321239 (W 0.00261193) | 2.17546 ± 0.0110758 (W 0.00473353) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.90022 ± 0.0185819 (W 0.0085025) | 12.0903 ± 0.0366264 (W 0.0142604) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.81347 ± 0.0101289 (W 0.00497753) | 12.2725 ± 0.0381326 (W 0.0149434) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.389237 ± 0.00179628 (W 0.00201083) | 0.881813 ± 0.00340588 (W 0.00696535) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.429616 ± 0.00184772 (W 0.00155859) | 0.665959 ± 0.00282289 (W 0.00353724) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.98112 ± 0.00503114 (W 0.00522541) | 27.8929 ± 0.108779 (W 0.0425222) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.53991 ± 0.0212008 (W 0.0674793) | 11.9462 ± 0.0796852 (W 0.0553756) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.31921 ± 0.0102506 (W 0.00593025) | 7.6193 ± 0.0240854 (W 0.00907534) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.49339 ± 0.10732 (W 0.0402068) | 26.851 ± 1.55758 (W 2.37466) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.252832 ± 0.00155262 (W 0.00197702) | 0.574212 ± 0.00196047 (W 0.00105531) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.462605 ± 0.000545142 (W 0.00101689) | 0.95045 ± 0.00359212 (W 0.00239222) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00853 ± 6.08276e-06 (W 3.9309e-05) | 0.00598 ± 5.7735e-06 (W 2.35627e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00806 ± 3.05014e-05 (W 6.23955e-05) | 0.00806 ± 1.73205e-05 (W 3.15468e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047058 ± 0.000100201 (W 9.93594e-05) | 0.046149 ± 4.59021e-05 (W 3.74473e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044488 ± 5.31068e-05 (W 0.000177179) | 0.044559 ± 3.21455e-05 (W 0.000791985) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071068 ± 0.00019708 (W 0.000253078) | 0.072068 ± 0.000163127 (W 0.00023094) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068047 ± 0.000167472 (W 0.000228922) | 0.072478 ± 0.000179156 (W 0.000244119) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122376 ± 0.000470142 (W 0.000277002) | 0.131436 ± 0.00113441 (W 0.000802327) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121597 ± 0.000283038 (W 0.000395244) | 0.128166 ± 0.000221886 (W 0.000526944) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.357849 ± 0.000381182 (W 0.00182124) | 0.63469 ± 0.00211925 (W 0.0940468) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.339409 ± 0.000353883 (W 0.00112989) | 0.425747 ± 0.00314174 (W 0.0130054) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.96025 ± 0.00146216 (W 0.00171896) | 1.80066 ± 0.006329 (W 0.0738854) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.988299 ± 0.00361133 (W 0.00293852) | 1.85734 ± 0.0145147 (W 0.0240012) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00076 ± 5.7735e-06 (W 2.48998e-05) | 0.00063 ± 1.52753e-05 (W 2.07364e-05) | 0.00095 ± 6.35085e-06 (W 2.68328e-05) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0017 ± 5.7735e-06 (W 1.81659e-05) | 0.00145 ± 5.7735e-06 (W 1.58114e-05) | 0.00187 ± 5.7735e-06 (W 2.70185e-05) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00294 ± 1.52753e-05 (W 3.16228e-05) | 0.00253 ± 1.18462e-05 (W 1.87136e-05) | 0.00287 ± 5.7735e-06 (W 1.22474e-05) | 🔴 colmat 1.16× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00422 ± 1e-05 (W 3.21279e-05) | 0.0037 ± 2.88675e-05 (W 3.31662e-05) | 0.00404 ± 5.7735e-06 (W 3.40617e-05) | 🔴 colmat 1.14× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010739 ± 5.08953e-05 (W 4.80344e-05) | 0.01006 ± 0.000100947 (W 9.68669e-05) | 0.009649 ± 4.74377e-05 (W 7.70857e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.026299 ± 0.000380395 (W 0.000156455) | 0.024699 ± 0.000320052 (W 0.000233558) | 0.029379 ± 0.000325013 (W 0.000265612) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007839 ± 4.55741e-05 (W 2.43557e-05) | 0.00728 ± 3.21455e-05 (W 5.76906e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0096 ± 6.96443e-05 (W 4.30151e-05) | 0.00737 ± 4.41626e-05 (W 7.01014e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.027649 ± 0.000185203 (W 0.000332982) | 0.031529 ± 0.000263122 (W 0.000427645) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030499 ± 0.000133167 (W 0.000141527) | 0.026549 ± 0.00010504 (W 0.000666431) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.056099 ± 0.000147852 (W 0.000506623) | 0.072007 ± 0.000563019 (W 0.000270864) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068617 ± 0.000428731 (W 0.00183598) | 0.062908 ± 0.000338674 (W 0.000447269) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.087687 ± 0.000525389 (W 0.000341995) | 0.158725 ± 0.00194755 (W 0.00079421) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.101537 ± 0.000208407 (W 0.00101237) | 0.116386 ± 0.00116018 (W 0.000839116) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.30355 ± 0.000477214 (W 0.00114902) | 1.15253 ± 0.00461125 (W 0.0167563) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.370858 ± 0.00205979 (W 0.00186534) | 0.538703 ± 0.00496282 (W 0.01704) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.08857 ± 0.00461226 (W 0.00159816) | 6.51356 ± 0.0344893 (W 0.0346321) | - | 🔵 colmat 5.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.4243 ± 0.012163 (W 0.00301193) | 3.71303 ± 0.00773852 (W 0.0275931) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019859 ± 0.000196876 (W 0.000109153) | 0.039449 ± 0.000846408 (W 0.000540872) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.046569 ± 0.000446106 (W 0.000108491) | 0.181684 ± 0.000587546 (W 0.00252354) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.133405 ± 0.00047536 (W 0.000402279) | 0.370728 ± 0.00759866 (W 0.00559908) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.201484 ± 0.000840079 (W 0.000772475) | 0.566462 ± 0.00275695 (W 0.00924152) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.596631 ± 0.000977748 (W 0.00166689) | 2.21807 ± 0.0106801 (W 0.0130828) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.7932 ± 0.00886233 (W 0.00338346) | 11.773 ± 0.329062 (W 0.0797458) | - | 🔵 colmat 6.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.448416 ± 0.000706442 (W 0.0019354) | 1.99925 ± 0.0353986 (W 0.0569297) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.60758 ± 0.0119113 (W 0.0119152) | 46.9 ± 0.772147 (W 0.250826) | - | 🔵 colmat 7.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.15834 ± 0.0670618 (W 0.0156774) | 6.64397 ± 0.128103 (W 0.125) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.370529 ± 0.00196593 (W 0.00295837) | 0.488904 ± 0.0051516 (W 0.0379888) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034059 ± 0.000353883 (W 0.000123774) | 0.052178 ± 0.000485799 (W 0.00083591) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024089 ± 0.00224315 (W 4.13304e-05) | 0.047379 ± 0.000107751 (W 0.000400801) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.083967 ± 0.000427239 (W 0.000408474) | 0.226122 ± 0.00294501 (W 0.00319727) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.082377 ± 0.000525053 (W 0.00018032) | 0.183314 ± 0.00198248 (W 0.000949322) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.201273 ± 0.000965358 (W 0.00130678) | 0.435746 ± 0.00407155 (W 0.0059549) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.225472 ± 0.000309107 (W 0.00209175) | 0.378228 ± 0.0034208 (W 0.00161248) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.31192 ± 9.02053e-05 (W 0.00187941) | 0.697588 ± 0.00380907 (W 0.00666227) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.373248 ± 0.00178461 (W 0.00188536) | 0.592091 ± 0.00118429 (W 0.00301389) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.796725 ± 0.00281741 (W 0.00241224) | 2.60816 ± 0.0106143 (W 0.0144028) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.16696 ± 0.00410776 (W 0.00261516) | 1.81243 ± 0.0242119 (W 0.073549) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.11274 ± 0.00927093 (W 0.00758823) | 14.446 ± 0.586543 (W 0.065676) | - | 🔵 colmat 4.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 4.36049 ± 0.00321436 (W 0.00471784) | 7.68072 ± 0.0941116 (W 0.0289) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.579972 ± 0.00196008 (W 0.0042277) | 2.04007 ± 0.0659897 (W 0.084491) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.779386 ± 0.00586376 (W 0.00316397) | 1.03399 ± 0.011626 (W 0.0230612) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 11.8394 ± 0.122702 (W 0.0123178) | 52.0662 ± 0.309821 (W 0.234493) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 15.5923 ± 0.123839 (W 0.0425266) | 25.3961 ± 0.348492 (W 0.452088) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.46255 ± 0.0587384 (W 0.0152653) | 6.9314 ± 0.0851445 (W 0.165672) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 6.2986 ± 0.0188562 (W 0.094508) | 10.5601 ± 0.609644 (W 0.128757) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.388228 ± 0.00192534 (W 0.00281643) | 0.505553 ± 0.00842147 (W 0.00752123) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.26795 ± 0.000790785 (W 0.00137013) | 0.477435 ± 0.00709162 (W 0.00455505) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040058 ± 0.000190815 (W 0.000132303) | 0.078648 ± 0.000134288 (W 0.000796753) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040179 ± 0.000247588 (W 6.82949e-05) | 0.078608 ± 5.50757e-05 (W 5.38637e-05) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.153786 ± 0.000886397 (W 0.000769165) | 0.305321 ± 0.000535195 (W 0.00109486) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148805 ± 0.000215446 (W 0.000599045) | 0.301871 ± 0.00153949 (W 0.00108106) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.36029 ± 0.000595184 (W 0.00109347) | 0.688321 ± 0.00119323 (W 0.00235693) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.365109 ± 0.00113717 (W 0.00201379) | 0.691259 ± 0.00229994 (W 0.00180997) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.698778 ± 0.0017967 (W 0.00139117) | 1.22335 ± 0.0148258 (W 0.0117736) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.699498 ± 0.00166584 (W 0.00128108) | 1.22077 ± 0.00468799 (W 0.00761504) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.84753 ± 0.0125718 (W 0.0078247) | 6.45736 ± 0.0144322 (W 0.0224235) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.85781 ± 0.0212994 (W 0.00675145) | 6.44888 ± 0.00583526 (W 0.0380309) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.7515 ± 0.0435175 (W 0.0378398) | 28.01 ± 0.655154 (W 0.0390929) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.7174 ± 0.0676192 (W 0.0511487) | 29.1597 ± 0.839093 (W 0.311502) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.667719 ± 0.00503504 (W 0.00363146) | 1.22473 ± 0.0102664 (W 0.00736419) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.670959 ± 0.0023256 (W 0.00596547) | 1.21827 ± 0.0055549 (W 0.0055014) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.2203 ± 0.0175736 (W 0.0238742) | 24.7724 ± 0.0398092 (W 0.0645563) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.2117 ± 0.00670677 (W 0.0321313) | 24.8327 ± 0.0183674 (W 0.0392903) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.2926 ± 0.00890868 (W 0.0227368) | 20.7166 ± 0.0602731 (W 0.0642606) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.2963 ± 0.0081358 (W 0.0158172) | 20.8197 ± 0.254438 (W 0.062157) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.62892 ± 0.00129872 (W 0.00197869) | 1.15163 ± 0.00218904 (W 0.00310037) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.62828 ± 0.00202025 (W 0.00165598) | 1.14903 ± 0.00177864 (W 0.00349864) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.102077 ± 0.000671143 (W 0.000195243) | 0.113497 ± 0.00126042 (W 0.000146442) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102377 ± 0.00079925 (W 0.000195243) | 0.113616 ± 0.000286112 (W 0.000880021) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.309041 ± 0.00102665 (W 0.0013417) | 0.423537 ± 0.000392726 (W 0.00555535) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.310151 ± 0.00102667 (W 0.00154322) | 0.431017 ± 0.00548898 (W 0.00132457) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.632482 ± 0.000922187 (W 0.00197662) | 1.2043 ± 0.0045356 (W 0.00178024) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.638102 ± 0.00280627 (W 0.00186899) | 1.20787 ± 0.000596927 (W 0.00269826) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.11768 ± 0.00262487 (W 0.00292082) | 1.61079 ± 0.00569934 (W 0.00418522) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.1228 ± 0.00365322 (W 0.00271848) | 1.61993 ± 0.00553318 (W 0.00632575) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.90419 ± 0.0160484 (W 0.0168424) | 8.12148 ± 0.0290153 (W 0.036901) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.96115 ± 0.0379699 (W 0.00974713) | 8.1455 ± 0.0381656 (W 0.0404031) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.0045 ± 0.0288425 (W 0.0420759) | 34.4859 ± 1.23149 (W 0.0579038) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 18.0632 ± 0.117724 (W 0.0523449) | 34.9538 ± 0.728344 (W 0.758799) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.896162 ± 0.000495143 (W 0.00451124) | 1.47677 ± 0.00465428 (W 0.00535615) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.904672 ± 0.00555288 (W 0.0046252) | 1.48494 ± 0.00323594 (W 0.0047216) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 18.8699 ± 0.0228286 (W 0.0223415) | 32.9268 ± 0.071804 (W 0.113863) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.0129 ± 0.0569502 (W 0.0402675) | 33.0266 ± 0.164753 (W 0.810057) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.0906 ± 0.0374843 (W 0.0387061) | 28.9457 ± 0.156765 (W 0.127104) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.2805 ± 0.0206045 (W 0.0226387) | 29.2325 ± 0.0948539 (W 0.123849) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.866673 ± 0.000769577 (W 0.00138904) | 1.4754 ± 0.00712872 (W 0.00624833) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.87233 ± 0.00111222 (W 0.00198075) | 1.48465 ± 0.0215131 (W 0.00495599) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047599 ± 3.21455e-05 (W 0.000117989) | 0.069108 ± 0.00022053 (W 0.000134276) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047769 ± 0.000148314 (W 0.000148072) | 0.069328 ± 4.3589e-05 (W 0.000682327) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.136406 ± 0.000790759 (W 0.000342739) | 0.256342 ± 0.000121327 (W 0.000863732) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.137185 ± 0.0005857 (W 0.000285836) | 0.257733 ± 0.000446651 (W 0.00106798) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.291302 ± 0.000746834 (W 0.00155662) | 0.580882 ± 0.000407002 (W 0.00133046) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.291901 ± 0.000754845 (W 0.00183643) | 0.581043 ± 0.00154574 (W 0.00153676) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.477585 ± 0.000595735 (W 0.00114757) | 1.16882 ± 0.00168882 (W 0.00457143) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.481975 ± 0.00049 (W 0.00195552) | 1.17035 ± 0.000895003 (W 0.00191369) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.57655 ± 0.00405402 (W 0.00413851) | 4.12963 ± 0.0139443 (W 0.0677166) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.5757 ± 0.0058927 (W 0.00399846) | 4.1305 ± 0.0082537 (W 0.00947363) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.05071 ± 0.0318206 (W 0.00410454) | 14.5849 ± 0.340489 (W 0.0186551) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.03443 ± 0.016148 (W 0.0116612) | 14.6345 ± 0.0357673 (W 0.0240835) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.006869 ± 0.000101933 (W 0.000154221) | 0.009339 ± 7.508e-05 (W 3.78153e-05) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00688 ± 0.000130512 (W 0.000188778) | 0.00931 ± 1.73205e-05 (W 9.59229e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01553 ± 4.6188e-05 (W 0.000259539) | 0.02256 ± 0.00027324 (W 0.000407165) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01526 ± 2.51661e-05 (W 0.00032355) | 0.022559 ± 0.000240563 (W 0.000347095) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.032639 ± 0.000234307 (W 0.000357883) | 0.054328 ± 0.000424755 (W 0.00069239) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.031789 ± 0.000193132 (W 0.000596976) | 0.054729 ± 0.000428451 (W 0.000814103) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.058278 ± 8.68351e-05 (W 0.00079012) | 0.085247 ± 0.000934719 (W 0.00184188) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.058348 ± 0.000109697 (W 0.000786209) | 0.086987 ± 0.00147873 (W 0.00146147) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.228992 ± 0.000472448 (W 0.00202159) | 0.334249 ± 0.00573999 (W 0.0137958) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.228053 ± 0.000372412 (W 0.00178641) | 0.33158 ± 0.00964318 (W 0.0137099) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.50152 ± 0.00355658 (W 0.00447993) | 1.93289 ± 0.00384693 (W 0.240718) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.50227 ± 0.00210209 (W 0.00533003) | 1.99847 ± 0.0010655 (W 0.245952) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.097916 ± 0.000243558 (W 0.00149504) | 0.118066 ± 0.00164591 (W 0.00504958) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.097947 ± 0.00128819 (W 0.001355) | 0.117947 ± 0.000922052 (W 0.00571451) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.4419 ± 0.0106011 (W 0.0125309) | 4.43529 ± 0.55188 (W 0.550233) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.44469 ± 0.00826797 (W 0.0154428) | 4.43728 ± 0.00905409 (W 0.434686) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00622 ± 7.57188e-05 (W 6.71878e-05) | 0.005349 ± 3.23574e-05 (W 1.93442e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00726 ± 6.15386e-05 (W 5.38535e-05) | 0.00641 ± 4.46132e-05 (W 6.71357e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021809 ± 0.000106397 (W 0.00011683) | 0.022229 ± 4.72582e-05 (W 0.000197796) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.024259 ± 0.000110151 (W 0.000140774) | 0.02496 ± 0.000375509 (W 0.000332429) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044859 ± 0.000156941 (W 0.000229731) | 0.050358 ± 0.00063487 (W 0.000666479) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056278 ± 0.00068352 (W 0.000371437) | 0.061908 ± 0.000271355 (W 0.00160157) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075778 ± 0.000488501 (W 0.000274629) | 0.093437 ± 0.0012079 (W 0.00123583) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.112146 ± 0.000214687 (W 0.000509941) | 0.104076 ± 6.70099e-05 (W 0.00131563) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.276921 ± 0.000475016 (W 0.00087253) | 0.428017 ± 0.00444298 (W 0.0205345) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.468335 ± 0.00327396 (W 0.00172534) | 0.480765 ± 0.0117689 (W 0.0137359) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.04693 ± 0.00253085 (W 0.00159393) | 1.79497 ± 0.0173504 (W 0.0295815) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.84907 ± 0.00618402 (W 0.00254443) | 1.86036 ± 0.0155633 (W 0.0343035) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.232433 ± 0.000381497 (W 0.00203476) | 0.245172 ± 0.00119509 (W 0.00406465) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.250702 ± 0.000626445 (W 0.00110493) | 0.261052 ± 0.00135123 (W 0.00140435) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.61769 ± 0.00593604 (W 0.00673302) | 4.06018 ± 0.00912622 (W 0.0173733) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.90195 ± 0.00674683 (W 0.00754741) | 4.321 ± 0.00991855 (W 0.0123029) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.46758 ± 0.00260546 (W 0.00513669) | 2.0438 ± 0.0292282 (W 0.0555335) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.73483 ± 0.00540709 (W 0.00437142) | 2.29344 ± 0.0161474 (W 0.0644615) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.061358 ± 0.000659571 (W 0.000182016) | 0.097267 ± 0.000898666 (W 0.00231438) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.079028 ± 0.000210079 (W 0.000334632) | 0.114637 ± 0.000226562 (W 0.00666698) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008279 ± 3.17857e-05 (W 1.85257e-05) | 0.007079 ± 3.06649e-05 (W 3.73256e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00931 ± 5.19615e-05 (W 7.86276e-05) | 0.007989 ± 1.53948e-05 (W 4.7299e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037839 ± 0.000139608 (W 5.04599e-05) | 0.034489 ± 4.04145e-05 (W 2.19089e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040248 ± 4.0129e-05 (W 4.8736e-05) | 0.036959 ± 6.1101e-05 (W 0.000877887) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.119426 ± 0.000663159 (W 0.000489752) | 0.099597 ± 0.000137078 (W 0.0013011) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.129526 ± 0.000161658 (W 0.000378722) | 0.107807 ± 0.000196554 (W 0.00139712) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.219783 ± 0.00159328 (W 0.00134159) | 0.232513 ± 0.000698883 (W 0.00102325) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.225963 ± 0.00160653 (W 0.000677547) | 0.237113 ± 0.000136956 (W 0.000632033) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.794934 ± 0.000888483 (W 0.00197666) | 2.08001 ± 0.0173969 (W 0.00850298) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.95269 ± 0.00290087 (W 0.00188322) | 2.07281 ± 0.00200466 (W 0.00381537) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.87079 ± 0.0551714 (W 0.00498031) | 10.5382 ± 0.0185754 (W 0.00665912) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.49326 ± 0.00629872 (W 0.00783727) | 10.3599 ± 0.0494638 (W 0.0426603) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.34041 ± 0.000217026 (W 0.00197104) | 0.608621 ± 0.00120193 (W 0.0021307) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.360688 ± 0.000852819 (W 0.00112728) | 0.612301 ± 0.00105973 (W 0.00190995) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.71275 ± 0.0134879 (W 0.00668127) | 7.80558 ± 0.0401854 (W 0.0137268) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.88185 ± 0.0231762 (W 0.0302974) | 7.92271 ± 0.0161445 (W 0.0139344) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 6.47509 ± 0.222644 (W 0.00919294) | 18.8111 ± 0.167135 (W 0.0214786) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.93614 ± 0.0641212 (W 0.00652399) | 18.3096 ± 0.00782171 (W 0.0264769) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.412677 ± 0.000820081 (W 0.00184876) | 0.812125 ± 0.0010961 (W 0.00246839) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.400258 ± 0.0103175 (W 0.00199704) | 0.801155 ± 0.00169767 (W 0.00508549) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00764 ± 1.47309e-05 (W 1.55628e-05) | 0.00763 ± 1e-05 (W 3.54584e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00806 ± 4.3589e-05 (W 2.8376e-05) | 0.008069 ± 4.62637e-05 (W 3.50742e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043329 ± 6.5041e-05 (W 0.00011579) | 0.043289 ± 9.55528e-05 (W 0.000124825) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044469 ± 6.55744e-05 (W 6.79213e-05) | 0.044489 ± 7.93725e-05 (W 9.21048e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064768 ± 5.03322e-05 (W 0.000160686) | 0.068758 ± 0.000190788 (W 0.000306422) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067858 ± 5.03322e-05 (W 0.000157702) | 0.072098 ± 0.000125381 (W 0.00025181) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112897 ± 4.6694e-05 (W 0.000180328) | 0.119227 ± 0.000190841 (W 0.000740323) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117636 ± 0.00056473 (W 0.000254433) | 0.124636 ± 0.000273008 (W 0.00101473) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.289851 ± 0.000608632 (W 0.00148636) | 0.356579 ± 0.00231641 (W 0.00275663) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31048 ± 0.000554106 (W 0.00129718) | 0.403048 ± 0.0135815 (W 0.013994) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.777495 ± 0.00114903 (W 0.00198217) | 0.95639 ± 0.0163062 (W 0.0246665) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.861683 ± 0.00876935 (W 0.00167784) | 1.06382 ± 0.022202 (W 0.00805789) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00081 ± 1.52753e-05 (W 2.71698e-05) | 0.00075 ± 1.1547e-05 (W 1.34164e-05) | 0.00072 ± 5.7735e-06 (W 2.04939e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00175 ± 1e-05 (W 1.91364e-05) | 0.00165 ± 5.7735e-06 (W 2.09332e-05) | 0.00148 ± 1.1547e-05 (W 2.54008e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00279 ± 1e-05 (W 2.50998e-05) | 0.00266 ± 1.52753e-05 (W 1.30384e-05) | 0.00237 ± 5.7735e-06 (W 2.16795e-05) | · | 🔴 colmat 1.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0042 ± 1.58219e-05 (W 3.98397e-05) | 0.00407 ± 7.37111e-05 (W 2.18678e-05) | 0.00349 ± 1e-05 (W 1.92354e-05) | · | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.011849 ± 4.57202e-05 (W 0.000123216) | 0.01174 ± 6.65833e-05 (W 5.51842e-05) | 0.009689 ± 8.20183e-05 (W 2.2963e-05) | · | 🔴 colmat 1.22× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030019 ± 0.000667857 (W 0.00146956) | 0.027859 ± 0.000474271 (W 0.000163955) | 0.031799 ± 0.000442757 (W 0.000229891) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 1.06× faster than `lapack-aocl` (marginal: spread 0.83 of the difference) |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007 ± 8.03762e-05 (W 2.86059e-05) | 0.00598 ± 3.60555e-05 (W 9.9107e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00819 ± 6.60328e-05 (W 6.43529e-05) | 0.00702 ± 6.245e-05 (W 5.54545e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02305 ± 9.33292e-05 (W 0.000123273) | 0.022629 ± 0.000109697 (W 0.000146428) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025479 ± 0.000172143 (W 7.54069e-05) | 0.025489 ± 0.000298385 (W 0.000126906) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.046179 ± 0.0002195 (W 0.000260118) | 0.050588 ± 7.05006e-05 (W 0.000405978) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057968 ± 0.000277519 (W 0.00188087) | 0.061158 ± 0.000523673 (W 0.00190489) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.077448 ± 0.000325115 (W 0.000362257) | 0.092867 ± 0.000955842 (W 0.000855541) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.083698 ± 0.000788689 (W 0.000256313) | 0.101957 ± 0.00105339 (W 0.000669413) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.263402 ± 0.00108871 (W 0.00105714) | 0.383248 ± 0.00515683 (W 0.0120399) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.467145 ± 0.0972741 (W 0.00146147) | 0.442026 ± 0.0130148 (W 0.0157389) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.978069 ± 0.00141189 (W 0.00289859) | 1.53251 ± 0.0232843 (W 0.0380157) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.80236 ± 0.00652498 (W 0.00356462) | 1.66817 ± 0.0213817 (W 0.0343658) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009049 ± 1.00167e-05 (W 2.89707e-05) | 0.031469 ± 0.000263502 (W 0.000439067) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040638 ± 0.00114607 (W 4.15849e-05) | 0.138876 ± 0.0023392 (W 0.00101736) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.125796 ± 0.000440946 (W 0.00106291) | 0.280002 ± 0.00554393 (W 0.00202116) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.189885 ± 0.00135697 (W 0.0013859) | 0.400747 ± 0.00534842 (W 0.00291365) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.560052 ± 0.00107101 (W 0.00153354) | 1.22268 ± 0.0127927 (W 0.00359615) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.66505 ± 0.000699707 (W 0.00375567) | 3.73806 ± 0.00848628 (W 0.0199553) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.403228 ± 0.000877301 (W 0.00116819) | 0.807795 ± 0.0015106 (W 0.0063852) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.15703 ± 0.0138698 (W 0.0106141) | 14.0147 ± 0.121892 (W 0.0719742) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.15008 ± 0.0036328 (W 0.00312287) | 4.38819 ± 0.099059 (W 0.112441) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.159995 ± 0.00156577 (W 0.00108603) | 0.283331 ± 0.00034222 (W 0.00523946) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021309 ± 0.000706612 (W 2.25011e-05) | 0.045309 ± 0.000593549 (W 0.000561207) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.02298 ± 9.30609e-05 (W 4.52692e-05) | 0.048019 ± 0.000871263 (W 0.000631643) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.072478 ± 0.000911636 (W 0.000251242) | 0.175095 ± 0.00100446 (W 0.000994019) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.077098 ± 0.00161876 (W 0.000169851) | 0.181204 ± 0.000295127 (W 0.00177822) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.183505 ± 0.000657934 (W 0.000710041) | 0.34597 ± 0.00186914 (W 0.00336316) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.214993 ± 0.000690024 (W 0.00153596) | 0.376878 ± 0.00130458 (W 0.00176219) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.281891 ± 0.000367029 (W 0.00114984) | 0.520494 ± 0.00881301 (W 0.00284714) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.355008 ± 0.00055529 (W 0.00154418) | 0.581541 ± 0.00840075 (W 0.00314243) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.761146 ± 0.00174727 (W 0.00163471) | 1.5786 ± 0.00602117 (W 0.00802883) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.09997 ± 0.00331103 (W 0.0028089) | 1.64497 ± 0.00767756 (W 0.0043601) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.81434 ± 0.00385326 (W 0.00266169) | 5.61542 ± 0.00301236 (W 0.0182899) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.0428 ± 0.00241483 (W 0.00718983) | 5.74208 ± 0.0210715 (W 0.044788) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.493035 ± 0.00129075 (W 0.00170335) | 0.9686 ± 0.00584353 (W 0.00492232) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.708307 ± 0.00155141 (W 0.00209877) | 0.994398 ± 0.0331657 (W 0.034523) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 10.1647 ± 0.0246772 (W 0.0219036) | 19.9832 ± 0.152057 (W 0.137031) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 13.8286 ± 0.0299612 (W 0.0346035) | 20.8613 ± 0.34731 (W 0.376157) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.36827 ± 0.013482 (W 0.00639101) | 4.84619 ± 0.0433023 (W 0.125854) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.6295 ± 0.00490818 (W 0.0175165) | 5.1466 ± 0.0630249 (W 0.118757) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.177844 ± 0.000903028 (W 0.00121586) | 0.31362 ± 0.00697242 (W 0.00304675) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.195364 ± 0.00630781 (W 0.00112902) | 0.336958 ± 0.00259975 (W 0.00786737) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040218 ± 0.000398171 (W 0.000145173) | 0.078498 ± 0.000302997 (W 7.3622e-05) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040369 ± 0.00017088 (W 9.62819e-05) | 0.078778 ± 0.000190316 (W 8.15984e-05) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.152966 ± 0.000460149 (W 0.000229807) | 0.300612 ± 0.000323318 (W 0.00109334) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148356 ± 0.000452891 (W 0.000676821) | 0.298181 ± 0.000772161 (W 0.00308343) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.364469 ± 0.001298 (W 0.000885839) | 0.68717 ± 0.000802806 (W 0.00127269) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.368129 ± 0.00393604 (W 0.00181431) | 0.690659 ± 0.000621868 (W 0.00180736) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.684938 ± 0.00263924 (W 0.00153149) | 1.20693 ± 0.00326404 (W 0.00839967) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.688788 ± 0.00255265 (W 0.00258901) | 1.20498 ± 0.00751786 (W 0.00350332) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.77475 ± 0.00980588 (W 0.00766302) | 6.36211 ± 0.0174767 (W 0.0228872) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.76675 ± 0.0106015 (W 0.00639737) | 6.38334 ± 0.0130723 (W 0.02147) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.8306 ± 0.0726498 (W 0.0503994) | 26.5149 ± 0.154918 (W 0.0293624) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 11.7938 ± 0.0815085 (W 0.0316939) | 25.8517 ± 0.376111 (W 0.0221752) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.6315 ± 0.00173123 (W 0.00137921) | 1.15803 ± 0.00577336 (W 0.00359931) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.63139 ± 0.00202371 (W 0.00203945) | 1.15449 ± 0.00299911 (W 0.00531736) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.2479 ± 0.0134593 (W 0.0143422) | 20.7864 ± 0.0599549 (W 0.0547191) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.2501 ± 0.0153753 (W 0.00759948) | 20.8467 ± 0.0201272 (W 0.0839995) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.218 ± 0.0332969 (W 0.0204069) | 24.8753 ± 0.0239729 (W 0.0767171) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.206 ± 0.0178542 (W 0.0403281) | 24.9055 ± 0.0401473 (W 0.0674497) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.671667 ± 0.00192969 (W 0.00163321) | 1.20418 ± 0.011065 (W 0.00876235) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.671199 ± 0.00997739 (W 0.00295878) | 1.20467 ± 0.0111426 (W 0.003097) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100607 ± 0.00189381 (W 0.000188229) | 0.115096 ± 0.000809401 (W 0.000178489) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.101467 ± 0.00214893 (W 0.000267188) | 0.115296 ± 0.000295127 (W 0.000166377) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.30694 ± 0.00106452 (W 0.00142998) | 0.429857 ± 0.0026603 (W 0.00142552) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.308531 ± 0.000115326 (W 0.00222938) | 0.429708 ± 0.0163631 (W 0.00151495) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.632662 ± 0.000748893 (W 0.00143317) | 1.21707 ± 0.00156846 (W 0.00260605) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.63371 ± 0.00173762 (W 0.00222953) | 1.21686 ± 0.00250738 (W 0.00315153) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.10454 ± 0.00174502 (W 0.00265194) | 1.60772 ± 0.00325118 (W 0.00765526) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.10864 ± 0.00248604 (W 0.00188156) | 1.6131 ± 0.00731958 (W 0.00507469) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.83118 ± 0.00321978 (W 0.00630399) | 8.03253 ± 0.0184142 (W 0.0477779) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.84822 ± 0.00764765 (W 0.0123145) | 8.09573 ± 0.0550827 (W 0.0144461) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 16.0695 ± 0.0392256 (W 0.0400838) | 33.3105 ± 0.0349458 (W 0.0438541) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 16.0298 ± 0.0404541 (W 0.0405814) | 32.7259 ± 0.231054 (W 0.0894245) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.850373 ± 0.0010323 (W 0.0015735) | 1.46827 ± 0.0166959 (W 0.00881572) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.859693 ± 0.00217191 (W 0.00232826) | 1.47186 ± 0.00459916 (W 0.00632174) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 14.8755 ± 0.0508443 (W 0.0310904) | 28.7895 ± 0.0415624 (W 0.0992631) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.0522 ± 0.0493012 (W 0.0250839) | 30.4405 ± 0.86467 (W 0.908789) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.1988 ± 0.0659943 (W 0.0542572) | 33.0267 ± 0.0981639 (W 0.1121) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.2863 ± 0.0645449 (W 0.0190184) | 33.3263 ± 0.710919 (W 0.843208) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.913331 ± 0.00308982 (W 0.00353947) | 1.50199 ± 0.018679 (W 0.00496117) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.921928 ± 0.00084705 (W 0.00468131) | 1.50341 ± 0.00242592 (W 0.00434065) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.048889 ± 0.0014006 (W 0.000102109) | 0.069068 ± 0.00010116 (W 0.000778078) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n32/b1 [api-inclusive]` | 0.048189 ± 0.00224444 (W 7.85258e-05) | 0.069398 ± 6.50641e-05 (W 0.000139557) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1` | 0.136006 ± 0.000857123 (W 0.000188069) | 0.256972 ± 0.000619823 (W 0.00123663) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.136866 ± 0.000376431 (W 0.000454401) | 0.258662 ± 0.000401585 (W 0.00102093) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.290651 ± 0.000265393 (W 0.00120736) | 0.580452 ± 0.00104372 (W 0.00144185) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.291581 ± 0.00150582 (W 0.001163) | 0.581632 ± 0.00145117 (W 0.00090403) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.472746 ± 0.00163038 (W 0.00197617) | 1.16947 ± 0.00118158 (W 0.00327713) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.475915 ± 0.00218669 (W 0.00189674) | 1.17304 ± 0.0015044 (W 0.00234247) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.54324 ± 0.00650909 (W 0.003196) | 4.08947 ± 0.00556529 (W 0.0196333) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.53891 ± 0.00218056 (W 0.00400922) | 4.0883 ± 0.0184158 (W 0.0133448) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.87434 ± 0.0164664 (W 0.010047) | 13.7876 ± 0.00482902 (W 0.0339787) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.86429 ± 0.00621691 (W 0.00967831) | 13.8912 ± 0.0191436 (W 0.0399127) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00684 ± 0.000228983 (W 0.000187348) | 0.00946 ± 6.245e-05 (W 8.04363e-05) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.006739 ± 4.50592e-05 (W 7.95688e-05) | 0.009449 ± 3.10966e-05 (W 8.40833e-05) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.015879 ± 0.00030749 (W 0.000225418) | 0.021809 ± 0.000162318 (W 0.00025585) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.015419 ± 0.000115902 (W 0.000251534) | 0.02182 ± 0.000161205 (W 0.00022732) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.029859 ± 0.0002195 (W 0.000509392) | 0.053198 ± 0.000603098 (W 0.00119921) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.029999 ± 0.000281603 (W 0.000288877) | 0.053128 ± 0.00034961 (W 0.00067229) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.055608 ± 0.000355949 (W 0.000418693) | 0.086917 ± 0.000515202 (W 0.00820198) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.056038 ± 0.000466083 (W 0.000278665) | 0.086757 ± 0.000939805 (W 0.00163306) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.236783 ± 0.000212838 (W 0.00123179) | 0.318969 ± 0.0121879 (W 0.0103618) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.238233 ± 0.0011599 (W 0.00135381) | 0.335059 ± 0.00323019 (W 0.0126209) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.53111 ± 0.0128584 (W 0.00542398) | 1.97433 ± 0.25398 (W 0.24736) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.52566 ± 0.00262534 (W 0.00540723) | 1.56391 ± 0.256264 (W 0.261405) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.097367 ± 0.000546839 (W 0.00133111) | 0.144276 ± 0.00284098 (W 0.00490192) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.095767 ± 0.000724523 (W 0.000838284) | 0.132956 ± 0.00567732 (W 0.005835) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.34278 ± 0.0456299 (W 0.00472513) | 4.98909 ± 0.0303971 (W 0.0413748) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.32614 ± 0.0168286 (W 0.00217047) | 4.02114 ± 0.572358 (W 0.47183) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/extern/upstream-faer --label evo2-small-aocl-j8585 --reps 5 --aa 3 --prime-ms 250 --threads 8 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T112436Z-evo2-small-aocl-j8585/`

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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2949067.444 kHz, median 2970003.0 kHz; max 56.125 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 13234 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (535 sample(s) across 21 cell(s); recorded; run kept).**
</details>

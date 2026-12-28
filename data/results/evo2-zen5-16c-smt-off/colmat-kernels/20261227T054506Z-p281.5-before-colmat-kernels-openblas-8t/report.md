# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T05:51:30.732317Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.10%, worst 78.72% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 34 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.82%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00094 ± 4.50925e-05 (W 7.70065e-05) | 0.00238 ± 7e-05 (W 0.000163003) | 0.00079 ± 5.7735e-06 (W 2.88097e-05) | 🔵 colmat 2.53× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0018 ± 2.08167e-05 (W 6.76018e-05) | 0.00488 ± 5.19615e-05 (W 0.000124636) | 0.00572 ± 4.16333e-05 (W 4.27785e-05) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00357 ± 1.78979e-05 (W 5.31977e-05) | 0.00955 ± 4.7648e-05 (W 0.000142973) | 0.0191 ± 1.51767e-05 (W 3.33512e-05) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 5.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00728 ± 5.03322e-05 (W 2.85517e-05) | 0.040409 ± 0.0179909 (W 0.0139222) | 0.01374 ± 0.00012822 (W 0.000795106) | 🔵 colmat 5.55× faster than `faer` (marginal: spread 0.96 of the difference) | 🔵 colmat 1.89× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021059 ± 9.11062e-05 (W 7.07623e-05) | 0.119626 ± 0.00228889 (W 0.0184938) | 0.035279 ± 0.000135769 (W 0.000559839) | 🔵 colmat 5.68× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051948 ± 0.000176438 (W 0.000135094) | 0.098437 ± 0.00961673 (W 0.0337839) | 0.073877 ± 0.00037582 (W 0.00106688) | 🔵 colmat 1.89× faster than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.160375 ± 0.00121228 (W 0.00019977) | 0.243682 ± 0.00186129 (W 0.00315944) | 0.210934 ± 0.000327949 (W 0.001311) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.415656 ± 0.000419858 (W 0.00449069) | 0.469995 ± 0.0076147 (W 0.0106016) | 0.494334 ± 0.00145051 (W 0.00123667) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.33818 ± 0.0044683 (W 0.00361273) | 1.34114 ± 0.00331548 (W 0.00760162) | 1.58531 ± 0.00299203 (W 0.0163656) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.069007 ± 0.000747824 (W 0.000304277) | 0.188634 ± 0.00028746 (W 0.00086977) | 0.122746 ± 0.00216181 (W 0.00113641) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.137196 ± 0.00585103 (W 0.00177164) | 0.140515 ± 0.000205994 (W 0.00169488) | 0.148246 ± 0.000303744 (W 0.000718029) | · | 🔵 colmat 1.08× faster than `lapack-openblas` (marginal: spread 0.93 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.049999 ± 0.000586277 (W 0.000137997) | 0.095927 ± 0.000637887 (W 0.00378117) | 0.080678 ± 0.000447046 (W 0.000159638) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052708 ± 0.000258908 (W 8.83187e-05) | 0.075078 ± 0.00062325 (W 0.000377393) | 0.086007 ± 0.000377664 (W 0.000794682) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00089 ± 9.86577e-05 (W 2.46617e-05) | 0.00239 ± 2e-05 (W 0.000121326) | 0.00077 ± 1.52753e-05 (W 3.1305e-05) | 🔵 colmat 2.69× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00183 ± 4.72582e-05 (W 6.72309e-05) | 0.00466 ± 0.000140119 (W 0.00017936) | 0.00573 ± 2.02567e-05 (W 3.07441e-05) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00347 ± 1.48436e-05 (W 3.3663e-05) | 0.00969 ± 0.000106927 (W 0.000233885) | 0.019279 ± 0.00017088 (W 3.64459e-05) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 5.56× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007969 ± 6.1101e-05 (W 7.72418e-05) | 0.040909 ± 0.0170875 (W 0.0147631) | 0.013599 ± 0.000136346 (W 0.000254176) | 🔵 colmat 5.13× faster than `faer` (marginal: spread 0.91 of the difference) | 🔵 colmat 1.71× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022539 ± 9.83209e-05 (W 6.44764e-05) | 0.117116 ± 0.00251245 (W 0.0240391) | 0.035459 ± 0.000143643 (W 0.000338324) | 🔵 colmat 5.20× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051529 ± 0.000245425 (W 0.000136976) | 0.155885 ± 0.0338139 (W 0.0237996) | 0.073718 ± 0.000316596 (W 0.000683883) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.168375 ± 0.00214133 (W 0.000469848) | 0.240432 ± 0.00140507 (W 0.00570586) | 0.210513 ± 0.000777839 (W 0.00108133) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.415177 ± 0.00401911 (W 0.00340586) | 0.462996 ± 0.00380296 (W 0.0100841) | 0.496204 ± 0.00135237 (W 0.00217612) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.33897 ± 0.00407745 (W 0.00386445) | 1.34231 ± 0.0020959 (W 0.00679273) | 1.58977 ± 0.00511411 (W 0.0124504) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052438 ± 8.18535e-05 (W 0.000289049) | 0.739276 ± 0.00760338 (W 0.0112952) | 0.101727 ± 0.000417253 (W 0.000285377) | 🔵 colmat 14.10× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.130456 ± 0.00567077 (W 0.00152894) | 0.167715 ± 0.00255681 (W 0.00102775) | 0.193293 ± 0.000500856 (W 0.00225702) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052408 ± 0.000184717 (W 0.000214005) | 0.075608 ± 0.000419901 (W 0.000385933) | 0.086867 ± 0.000530189 (W 0.00104323) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050548 ± 0.00017088 (W 0.00013199) | 0.095506 ± 0.00132402 (W 0.00606962) | 0.079947 ± 0.000649213 (W 0.000477027) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00135 ± 1.52753e-05 (W 3.96232e-05) | 0.003249 ± 5.50757e-06 (W 3.20936e-05) | 0.00458 ± 1.52753e-05 (W 2.87785e-05) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004009 ± 5.50757e-06 (W 0.00054766) | 0.01048 ± 7.22519e-05 (W 0.000125284) | 0.010959 ± 3.55012e-05 (W 0.000274351) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011029 ± 6.07481e-05 (W 6.23963e-05) | 0.015079 ± 3.15753e-05 (W 9.52854e-05) | 0.02284 ± 0.000126361 (W 0.000181519) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025149 ± 5.56776e-05 (W 4.27224e-05) | 0.064268 ± 0.0024296 (W 0.00721722) | 0.037159 ± 0.000147309 (W 0.000147262) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078427 ± 0.000196648 (W 9.28773e-05) | 0.115877 ± 0.00180786 (W 0.0017154) | 0.115017 ± 0.000366156 (W 0.000876061) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.186934 ± 0.00079877 (W 0.000729472) | 0.219963 ± 0.00190181 (W 0.00382326) | 0.260062 ± 0.000937443 (W 0.000881816) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.630379 ± 0.00300107 (W 0.00213005) | 0.630319 ± 0.00119682 (W 0.00201882) | 0.808524 ± 0.00176664 (W 0.00183899) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49769 ± 0.00307815 (W 0.00237849) | 1.49375 ± 0.00200652 (W 0.0034812) | 1.89731 ± 0.00232543 (W 0.0042112) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.02783 ± 0.0164664 (W 0.00517792) | 5.03141 ± 0.00786982 (W 0.00824294) | 6.42441 ± 0.0137493 (W 0.0158065) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.217854 ± 0.00163594 (W 0.00128568) | 0.288391 ± 0.000962341 (W 0.00175915) | 0.372408 ± 0.00322271 (W 0.00175571) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.31347 ± 0.0239826 (W 0.00942495) | 0.287611 ± 0.0193862 (W 0.00119027) | 0.551202 ± 0.00128784 (W 0.0195499) | · | 🔵 colmat 1.76× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.188683 ± 0.000247771 (W 0.000950595) | 0.236652 ± 0.00772167 (W 0.0132411) | 0.259452 ± 0.00014801 (W 0.00126883) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193513 ± 0.00186934 (W 0.000857445) | 0.201083 ± 0.000589667 (W 0.00092443) | 0.298061 ± 0.000425077 (W 0.00118536) | · | 🔵 colmat 1.54× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00132 ± 3.78594e-05 (W 0.000526735) | 0.00325 ± 3e-05 (W 2.58844e-05) | 0.00458 ± 1e-05 (W 2.65556e-05) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0042 ± 3.51188e-05 (W 7.47944e-05) | 0.01058 ± 0.000106397 (W 8.00581e-05) | 0.01078 ± 0.00018393 (W 0.000228312) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0111 ± 4.93288e-05 (W 3.77929e-05) | 0.015029 ± 0.00014801 (W 0.000119847) | 0.02303 ± 0.000129114 (W 0.000171555) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02448 ± 0.000118154 (W 7.48619e-05) | 0.064818 ± 0.00950705 (W 0.00431835) | 0.037359 ± 0.000118462 (W 0.000319598) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.080258 ± 0.000608112 (W 0.000341065) | 0.115226 ± 0.00124589 (W 0.00252691) | 0.114226 ± 0.000233731 (W 0.000593658) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.197403 ± 0.000569869 (W 0.00113613) | 0.219713 ± 0.00142697 (W 0.00416129) | 0.261912 ± 0.000122882 (W 0.000886481) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.62812 ± 0.00108895 (W 0.00341509) | 0.63035 ± 0.00323527 (W 0.00292166) | 0.809705 ± 0.00143163 (W 0.0017771) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49739 ± 0.00287027 (W 0.00330315) | 1.49623 ± 0.00115245 (W 0.00403841) | 1.89636 ± 0.00257391 (W 0.00633935) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.03074 ± 0.0044921 (W 0.0061342) | 5.02594 ± 0.00971099 (W 0.0063136) | 6.43185 ± 0.0255424 (W 0.0084719) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188214 ± 0.000502129 (W 0.00137061) | 1.59811 ± 0.0148581 (W 0.017414) | 0.32428 ± 0.000395011 (W 0.0016049) | 🔵 colmat 8.49× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.27934 ± 0.0101724 (W 0.0146739) | 0.32319 ± 0.00118614 (W 0.00838144) | 0.563401 ± 0.001096 (W 0.0151332) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.195274 ± 0.00225611 (W 0.000863949) | 0.200244 ± 0.000238607 (W 0.00123886) | 0.29887 ± 6.65833e-05 (W 0.00124253) | · | 🔵 colmat 1.53× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.189254 ± 0.000893887 (W 0.00101438) | 0.222653 ± 0.00513489 (W 0.0128745) | 0.261342 ± 0.00129325 (W 0.00108202) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.52753e-05 (W 3.53553e-05) | 0.00222 ± 8.0829e-05 (W 0.000207075) | 0.00045 ± 0 (W 1.34164e-05) | 🔵 colmat 3.58× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00158 ± 2.58908e-05 (W 6.10737e-05) | 0.003029 ± 0.000105057 (W 0.000167069) | 0.002879 ± 5.50757e-06 (W 3.20936e-05) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003 ± 4.16333e-05 (W 0.000921775) | 0.00499 ± 0.000140119 (W 0.000475258) | 0.00951 ± 1.18462e-05 (W 2.58515e-05) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0045 ± 8.6122e-05 (W 5.89067e-05) | 0.045418 ± 0.000943416 (W 0.00515771) | 0.00795 ± 0.000189447 (W 0.000100937) | 🔵 colmat 10.09× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01135 ± 1.73205e-05 (W 5.83978e-05) | 0.158615 ± 0.00206756 (W 0.0393208) | 0.017389 ± 0.00020094 (W 0.000436141) | 🔵 colmat 13.97× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025169 ± 6.7159e-05 (W 6.35319e-05) | 0.184494 ± 0.0280334 (W 0.064304) | 0.033789 ± 0.000169214 (W 0.000401348) | 🔵 colmat 7.33× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079518 ± 0.000194054 (W 0.00016185) | 0.273321 ± 0.00446839 (W 0.0540038) | 0.095856 ± 0.00165332 (W 0.000307661) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.197133 ± 0.000669034 (W 0.00100161) | 0.368618 ± 0.0534239 (W 0.0720589) | 0.230652 ± 0.00166256 (W 0.00172118) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.684758 ± 0.00128526 (W 0.00397283) | 0.802484 ± 0.0046915 (W 0.00680129) | 0.673828 ± 0.00705951 (W 0.00350252) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036278 ± 1.18462e-05 (W 0.000262393) | 0.179714 ± 0.00121253 (W 0.00120895) | 0.059078 ± 0.00293762 (W 0.000609196) | 🔵 colmat 4.95× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.025959 ± 0.000517001 (W 0.000217773) | 0.059998 ± 0.00201852 (W 0.00296313) | 0.048558 ± 0.000485198 (W 0.000761586) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.025219 ± 0.000549303 (W 9.76074e-05) | 0.048788 ± 0.00104096 (W 0.00145849) | 0.036659 ± 0.000251462 (W 0.00025316) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027109 ± 7.37111e-05 (W 6.89435e-05) | 0.039309 ± 0.000627721 (W 0.00065821) | 0.056868 ± 0.00227939 (W 0.000676602) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 2.77489e-05) | 0.00225 ± 8.02081e-05 (W 0.000271262) | 0.00044 ± 5.7735e-06 (W 2.38747e-05) | 🔵 colmat 3.69× faster than `faer` | 🔴 colmat 1.39× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00143 ± 3.78594e-05 (W 3.57771e-05) | 0.00291 ± 0.000216564 (W 0.000207654) | 0.00287 ± 6.08276e-06 (W 2.70592e-05) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00228 ± 1.52753e-05 (W 0.000510709) | 0.00502 ± 9.07377e-05 (W 0.000192016) | 0.00958 ± 1.0504e-05 (W 3.23311e-05) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 4.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00405 ± 7.50355e-05 (W 6.88055e-05) | 0.039189 ± 0.00152004 (W 0.00663419) | 0.008699 ± 0.000196291 (W 0.000307537) | 🔵 colmat 9.68× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.0114 ± 7e-05 (W 6.98448e-05) | 0.158165 ± 0.00155669 (W 0.0324323) | 0.01792 ± 8.36082e-05 (W 0.000277313) | 🔵 colmat 13.87× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026909 ± 7.02377e-05 (W 0.000127554) | 0.098356 ± 0.00161547 (W 0.0627415) | 0.034119 ± 0.00028688 (W 0.000401833) | 🔵 colmat 3.66× faster than `faer` (marginal: spread 0.88 of the difference) | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.081417 ± 0.00019624 (W 8.80523e-05) | 0.272462 ± 0.000861185 (W 0.0484106) | 0.097387 ± 0.000475486 (W 0.000469628) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.194613 ± 0.00198609 (W 0.000986828) | 0.285521 ± 0.0404578 (W 0.0653672) | 0.232733 ± 0.00149541 (W 0.00129242) | 🔵 colmat 1.47× faster than `faer` (marginal: spread 0.79 of the difference) | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.685538 ± 0.0019903 (W 0.00304612) | 0.803884 ± 0.00476026 (W 0.00382456) | 0.679118 ± 0.00500865 (W 0.00201747) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045339 ± 0.000300117 (W 7.93492e-05) | 0.385127 ± 0.00596089 (W 0.00511966) | 0.056168 ± 0.000218998 (W 0.000147805) | 🔵 colmat 8.49× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.028409 ± 0.000254231 (W 0.000261859) | 0.047999 ± 0.000499787 (W 0.000634146) | 0.084088 ± 0.000577659 (W 0.00238673) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.02714 ± 0.000548577 (W 0.000117155) | 0.039778 ± 0.000174012 (W 0.00031159) | 0.057178 ± 0.00268504 (W 0.000955798) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024579 ± 0.000476494 (W 0.000101785) | 0.048048 ± 0.000324726 (W 0.00117343) | 0.037728 ± 0.00059043 (W 0.000689856) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00124 ± 2e-05 (W 3.43511e-05) | 0.00296 ± 4.50925e-05 (W 0.000127465) | 0.00223 ± 1e-05 (W 3.89872e-05) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00268 ± 5.7735e-06 (W 4.72229e-05) | 0.00776 ± 8.96289e-05 (W 0.000190053) | 0.00526 ± 6.65833e-05 (W 0.000144351) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005759 ± 2.52389e-05 (W 3.70702e-05) | 0.01472 ± 2.12211e-05 (W 0.000131097) | 0.011059 ± 0.000111355 (W 0.000172329) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.012629 ± 7.84241e-05 (W 0.000396946) | 0.076428 ± 0.000342842 (W 0.0146665) | 0.017419 ± 0.000155907 (W 0.000291258) | 🔵 colmat 6.05× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039748 ± 0.000215484 (W 3.97894e-05) | 0.129736 ± 0.0143984 (W 0.0219168) | 0.050768 ± 0.000378242 (W 0.000846657) | 🔵 colmat 3.26× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.096647 ± 0.000680025 (W 0.000158019) | 0.162455 ± 0.00245864 (W 0.0176043) | 0.113566 ± 0.000351141 (W 0.00104723) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.3086 ± 0.00010116 (W 0.00224042) | 0.378468 ± 0.00299817 (W 0.0040562) | 0.33479 ± 0.000790393 (W 0.0015456) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.762146 ± 0.00391603 (W 0.00390633) | 0.786155 ± 0.00696824 (W 0.0105284) | 0.806155 ± 0.00195102 (W 0.00202347) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.50802 ± 0.00372234 (W 0.0052547) | 2.50429 ± 0.00103639 (W 0.00787549) | 2.61058 ± 0.000751953 (W 0.0136504) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102406 ± 0.000363346 (W 0.000249574) | 0.284641 ± 0.0010366 (W 0.00148789) | 0.155535 ± 0.000982157 (W 0.00160788) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.161255 ± 0.000756042 (W 0.00177073) | 0.172715 ± 0.0010075 (W 0.00108303) | 0.255181 ± 0.000508446 (W 0.00126867) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.098237 ± 0.000757254 (W 0.000189156) | 0.139865 ± 0.00186212 (W 0.00509593) | 0.120026 ± 0.000625247 (W 0.00134514) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096247 ± 0.000168028 (W 0.000126756) | 0.109747 ± 0.000404562 (W 0.000408967) | 0.128766 ± 0.00103239 (W 0.000722918) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 1.1547e-05 (W 3.96232e-05) | 0.00307 ± 4.93288e-05 (W 0.000239377) | 0.00225 ± 2.08167e-05 (W 3.49285e-05) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00251 ± 3e-05 (W 2.58844e-05) | 0.00764 ± 0.000124781 (W 0.000112304) | 0.00525 ± 2.64575e-05 (W 0.000172181) | 🔵 colmat 3.04× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00599 ± 2.51661e-05 (W 2.74991e-05) | 0.014569 ± 4.56107e-05 (W 0.000101392) | 0.01112 ± 5e-05 (W 0.000148133) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01321 ± 6.08276e-05 (W 4.28054e-05) | 0.075687 ± 0.000329029 (W 0.0127893) | 0.01779 ± 5.70117e-05 (W 0.000152818) | 🔵 colmat 5.73× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039858 ± 0.00016885 (W 7.55725e-05) | 0.130096 ± 0.00617185 (W 0.00968118) | 0.052008 ± 0.000262444 (W 0.000650375) | 🔵 colmat 3.26× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093277 ± 0.000347898 (W 0.000179282) | 0.156125 ± 0.0230686 (W 0.0222195) | 0.115796 ± 0.000447102 (W 0.000487986) | 🔵 colmat 1.67× faster than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.312 ± 0.00221868 (W 0.00122429) | 0.376928 ± 0.00158412 (W 0.00379445) | 0.336739 ± 0.000900296 (W 0.00115575) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.763325 ± 0.000745822 (W 0.00261307) | 0.786985 ± 0.00313817 (W 0.00521691) | 0.865782 ± 0.00487379 (W 0.00346785) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.50117 ± 0.004578 (W 0.00806328) | 2.50634 ± 0.00182576 (W 0.00618362) | 2.61638 ± 0.00808656 (W 0.00568055) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109437 ± 0.000485644 (W 0.000294887) | 0.789645 ± 0.00885103 (W 0.0104834) | 0.152615 ± 0.000337095 (W 0.000816835) | 🔵 colmat 7.22× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.139195 ± 0.0033828 (W 0.00293465) | 0.166924 ± 0.000708075 (W 0.00146945) | 0.266881 ± 0.00117384 (W 0.0016922) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.096407 ± 0.00031185 (W 9.89606e-05) | 0.109576 ± 0.000341175 (W 0.000158903) | 0.140026 ± 0.000885991 (W 0.000792913) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098187 ± 0.000176721 (W 0.000105972) | 0.142776 ± 0.00258586 (W 0.00426988) | 0.120256 ± 0.00374285 (W 0.000993796) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |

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
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-openblas-8t --job-id 4619 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T054506Z-p281.5-before-colmat-kernels-openblas-8t/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2936428.483 kHz, median 2969188.5 kHz; max 48.875 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1228 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (60 sample(s) across 7 cell(s); recorded; run kept).**
</details>

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T11:24:23.542536Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.81%, worst 203.28% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 199 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.44%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00124 ± 3.51188e-05 (W 1.58114e-05) | 0.00201 ± 4.93288e-05 (W 7.21055e-05) | 0.00088 ± 5.7735e-06 (W 2.60768e-05) | 🔵 colmat 1.62× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00268 ± 4.04145e-05 (W 7.76994e-05) | 0.010999 ± 0.000752352 (W 0.000583007) | 0.003359 ± 0.000115182 (W 6.06152e-05) | 🔵 colmat 4.10× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00613 ± 5e-05 (W 3.87066e-05) | 0.037979 ± 0.000412957 (W 0.000995314) | 0.00666 ± 6.9282e-05 (W 6.91245e-05) | 🔵 colmat 6.20× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01395 ± 2.85832e-05 (W 0.000140083) | 0.035649 ± 0.00522531 (W 0.0111053) | 0.01358 ± 9.29157e-05 (W 5.40491e-05) | 🔵 colmat 2.56× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042029 ± 0.000190264 (W 8.20865e-05) | 0.077507 ± 0.00105063 (W 0.00314644) | 0.039979 ± 0.000523737 (W 8.70701e-05) | 🔵 colmat 1.84× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097607 ± 0.000328684 (W 0.000204334) | 0.131136 ± 0.00533446 (W 0.0114799) | 0.096577 ± 0.000149332 (W 0.000340147) | 🔵 colmat 1.34× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31917 ± 0.0010243 (W 0.00182589) | 0.32947 ± 0.000921276 (W 0.00407066) | 0.343249 ± 0.00547979 (W 0.00204929) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.785645 ± 0.00159621 (W 0.00295544) | 0.783904 ± 0.00168392 (W 0.00373214) | 1.14488 ± 0.0250033 (W 0.0136704) | · | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.61116 ± 0.00487991 (W 0.00990716) | 2.60979 ± 0.00220038 (W 0.00546578) | 3.04655 ± 0.248828 (W 0.00397491) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133926 ± 0.000401497 (W 0.000937049) | 0.186414 ± 0.00957942 (W 0.00136656) | 0.113247 ± 0.0011547 (W 0.00095196) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.145965 ± 0.00943392 (W 0.0121489) | 0.208383 ± 0.00128243 (W 0.0141421) | 0.176145 ± 0.000354284 (W 0.00164904) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097807 ± 0.000890178 (W 0.000207748) | 0.120957 ± 0.000393493 (W 0.000987253) | 0.099006 ± 0.00117939 (W 0.000839391) | 🔵 colmat 1.24× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106026 ± 8.55589e-05 (W 0.000464113) | 0.118805 ± 0.000249039 (W 0.00110018) | 0.128205 ± 0.0032012 (W 0.000654285) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0012 ± 3e-05 (W 1.09545e-05) | 0.00209 ± 0.000135277 (W 0.000149399) | 0.00086 ± 1e-05 (W 2.82843e-05) | 🔵 colmat 1.74× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00248 ± 8.66045e-05 (W 4.01273e-05) | 0.01106 ± 0.000407308 (W 0.00103328) | 0.00335 ± 4e-05 (W 5.78792e-05) | 🔵 colmat 4.46× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00604 ± 2.25167e-05 (W 4.26521e-05) | 0.038749 ± 0.000716263 (W 0.00133453) | 0.006659 ± 6.20511e-05 (W 8.05121e-05) | 🔵 colmat 6.42× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01389 ± 2.09841e-05 (W 7.83409e-05) | 0.050228 ± 0.0028654 (W 0.00692998) | 0.01346 ± 7.55667e-05 (W 7.83026e-05) | 🔵 colmat 3.62× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042039 ± 0.000130128 (W 9.78381e-05) | 0.078967 ± 0.00132767 (W 0.00205765) | 0.039949 ± 0.000132478 (W 6.85514e-05) | 🔵 colmat 1.88× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097806 ± 0.000582847 (W 0.000762764) | 0.137056 ± 0.00877317 (W 0.0132277) | 0.094847 ± 0.0016481 (W 0.000658295) | 🔵 colmat 1.40× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32129 ± 0.00125529 (W 0.00151299) | 0.329599 ± 0.000520913 (W 0.00252841) | 0.342788 ± 0.0191036 (W 0.00152444) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.785734 ± 0.000824537 (W 0.00342613) | 0.785604 ± 0.000781729 (W 0.00267317) | 1.12375 ± 0.0157818 (W 0.0098533) | · | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60413 ± 0.00612601 (W 0.00782852) | 2.60441 ± 0.000804594 (W 0.00639459) | 2.91703 ± 0.279617 (W 0.0041468) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095817 ± 0.000301993 (W 0.000384226) | 0.404907 ± 0.00153597 (W 0.00281515) | 0.100287 ± 0.00056 (W 0.00110547) | 🔵 colmat 4.23× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.146576 ± 0.0120142 (W 0.00140025) | 0.182994 ± 0.001609 (W 0.00241955) | 0.181844 ± 0.000112694 (W 0.00127132) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.107426 ± 0.00071177 (W 0.000342313) | 0.118826 ± 0.000601193 (W 0.00184453) | 0.129716 ± 0.0025491 (W 0.000744399) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097077 ± 0.00017897 (W 0.000492068) | 0.121536 ± 0.000920453 (W 0.00123882) | 0.097237 ± 0.000212298 (W 0.00026175) | 🔵 colmat 1.25× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00167 ± 4.3589e-05 (W 2.07364e-05) | 0.00327 ± 5.7735e-06 (W 3.05483e-05) | 0.00253 ± 1.52753e-05 (W 5.38814e-05) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00718 ± 4.04145e-05 (W 3.93599e-05) | 0.019399 ± 0.000770571 (W 0.00113964) | 0.00784 ± 5.50757e-05 (W 0.000110784) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020719 ± 3.4641e-05 (W 2.7898e-05) | 0.039199 ± 0.00169876 (W 0.00269124) | 0.02147 ± 0.000120652 (W 8.41148e-05) | 🔵 colmat 1.89× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047189 ± 0.000322909 (W 0.000110042) | 0.064688 ± 0.000444672 (W 0.00191713) | 0.049239 ± 7.97308e-05 (W 0.000211429) | 🔵 colmat 1.37× faster than `faer` | · |  |
| `gemm/192x192x192/b1` | 0.156795 ± 0.000444672 (W 0.000745963) | 0.159995 ± 0.000315013 (W 0.000950777) | 0.164135 ± 0.0016266 (W 0.00101636) | · | · |  |
| `gemm/256x256x256/b1` | 0.371679 ± 0.00114916 (W 0.00128904) | 0.382628 ± 0.000563235 (W 0.00149043) | 0.482025 ± 0.00297531 (W 0.00176425) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23717 ± 0.00171035 (W 0.00269969) | 1.23507 ± 0.00346918 (W 0.002805) | 1.32453 ± 0.00142285 (W 0.00368893) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.92075 ± 0.00258507 (W 0.00384886) | 2.91928 ± 0.0101059 (W 0.00417029) | 3.84755 ± 0.00184854 (W 0.00490152) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.9661 ± 0.0177268 (W 0.00643838) | 9.96251 ± 0.0130426 (W 0.0101749) | 13.0429 ± 0.0168681 (W 0.0135406) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.387367 ± 0.00590526 (W 0.00191687) | 0.557051 ± 0.0013612 (W 0.00169721) | 0.397898 ± 0.00898131 (W 0.00240804) | 🔵 colmat 1.44× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.411087 ± 0.000912513 (W 0.00316509) | 0.491094 ± 0.000981058 (W 0.0030428) | 0.365978 ± 0.00564824 (W 0.00431832) | 🔵 colmat 1.19× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.377158 ± 0.0013041 (W 0.00174404) | 0.404497 ± 0.00454638 (W 0.0050309) | 0.392036 ± 0.000840024 (W 0.00128125) | 🔵 colmat 1.07× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.384406 ± 0.000628873 (W 0.00156411) | 0.398217 ± 0.000764988 (W 0.000919181) | 0.465467 ± 0.000653136 (W 0.00140482) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00169 ± 2.08167e-05 (W 3.31662e-05) | 0.003259 ± 1.00167e-05 (W 3.1372e-05) | 0.0025 ± 6.65833e-05 (W 9.1538e-05) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00712 ± 3.52184e-05 (W 2.14079e-05) | 0.019559 ± 0.00105399 (W 0.00117833) | 0.00789 ± 1.70392e-05 (W 5.16933e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020769 ± 0.000120112 (W 4.27808e-05) | 0.042529 ± 0.00521029 (W 0.00313471) | 0.02143 ± 8.69502e-05 (W 5.18295e-05) | 🔵 colmat 2.05× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047069 ± 0.000233603 (W 0.00180338) | 0.066208 ± 0.00191909 (W 0.00219996) | 0.049209 ± 0.000280886 (W 0.000183612) | 🔵 colmat 1.41× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.156405 ± 0.000541233 (W 0.000903919) | 0.159335 ± 4.93288e-05 (W 0.00106758) | 0.165575 ± 0.00161929 (W 0.0012852) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.372648 ± 0.00369373 (W 0.00117085) | 0.382448 ± 0.000280416 (W 0.00146525) | 0.487774 ± 0.00243982 (W 0.00151832) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23417 ± 0.00134394 (W 0.00254514) | 1.23516 ± 0.0022314 (W 0.00186636) | 1.32256 ± 0.00659259 (W 0.0032964) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.92866 ± 0.00946597 (W 0.00297561) | 2.93811 ± 0.0169069 (W 0.00529353) | 3.85756 ± 0.0170432 (W 0.00551786) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0227 ± 0.0154201 (W 0.0145217) | 9.95786 ± 0.0182405 (W 0.00882308) | 13.0774 ± 0.033871 (W 0.0107453) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345529 ± 0.00121662 (W 0.001785) | 0.986349 ± 0.00371384 (W 0.00787402) | 0.391648 ± 0.000857952 (W 0.00172949) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.411815 ± 0.00273146 (W 0.00274575) | 0.462625 ± 0.00135776 (W 0.0021721) | 0.416427 ± 0.000992138 (W 0.00224787) | 🔵 colmat 1.12× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.384157 ± 0.00310692 (W 0.00124249) | 0.397587 ± 0.0025068 (W 0.0015455) | 0.466246 ± 0.00469933 (W 0.00226796) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.377827 ± 0.0010637 (W 0.000865061) | 0.408856 ± 0.000787992 (W 0.00248274) | 0.391306 ± 0.000652369 (W 0.00223707) | 🔵 colmat 1.08× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.09697e-05 (W 4.50555e-05) | 0.00172 ± 1.52753e-05 (W 8.60233e-05) | 0.00184 ± 7.2111e-05 (W 6.94262e-05) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00194 ± 6.55744e-05 (W 5.93818e-05) | 0.00534 ± 0.000350728 (W 0.000839604) | 0.00307 ± 7.63763e-05 (W 5.35724e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00344 ± 4.3589e-05 (W 2.86356e-05) | 0.0191 ± 0.000224678 (W 0.000515223) | 0.00481 ± 6.02771e-05 (W 0.000112383) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006819 ± 1.51767e-05 (W 4.31995e-05) | 0.044958 ± 0.00042194 (W 0.00123082) | 0.00771 ± 6.80686e-05 (W 0.000112264) | 🔵 colmat 6.59× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02117 ± 2.0664e-05 (W 3.28207e-05) | 0.116666 ± 0.00286254 (W 0.0198669) | 0.027469 ± 7.37111e-05 (W 7.63544e-05) | 🔵 colmat 5.51× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050728 ± 0.000154727 (W 0.000141645) | 0.131965 ± 0.00373204 (W 0.0131778) | 0.048299 ± 9.25761e-05 (W 0.000118395) | 🔵 colmat 2.60× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158355 ± 0.000393904 (W 0.000319088) | 0.229563 ± 0.00134402 (W 0.00346981) | 0.154285 ± 0.000132578 (W 0.00106632) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.373268 ± 0.00248017 (W 0.0014739) | 0.447836 ± 0.00269505 (W 0.0189974) | 0.496415 ± 0.0250147 (W 0.00193113) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29307 ± 0.00215325 (W 0.00593008) | 1.29198 ± 0.00451114 (W 0.00513332) | 1.32187 ± 0.00428814 (W 0.00370945) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063868 ± 0.000210215 (W 0.000218472) | 0.177995 ± 0.000520577 (W 0.000857811) | 0.053448 ± 0.000214663 (W 0.00033712) | 🔵 colmat 2.79× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.049939 ± 0.000734425 (W 0.00016105) | 0.084747 ± 0.0025154 (W 0.00126044) | 0.049439 ± 0.000379526 (W 0.00111847) | 🔵 colmat 1.70× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.046759 ± 7.75263e-05 (W 0.000131849) | 0.060428 ± 0.000642617 (W 0.000644647) | 0.047503 ± 0.000231535 (W 0.000139353) | 🔵 colmat 1.29× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052517 ± 0.000141952 (W 0.000143353) | 0.066078 ± 0.000329001 (W 0.0011192) | 0.057258 ± 0.00218547 (W 0.000366156) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.82 of the difference) | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.52753e-05 (W 3.04959e-05) | 0.00166 ± 4.16333e-05 (W 9.66706e-05) | 0.00184 ± 6.08276e-06 (W 7.4197e-05) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00191 ± 5.85947e-05 (W 0.000146867) | 0.00584 ± 0.000255408 (W 0.000965417) | 0.00304 ± 4.04145e-05 (W 7.56968e-05) | 🔵 colmat 3.06× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00335 ± 2.3094e-05 (W 6.07223e-05) | 0.019099 ± 0.000665543 (W 0.00069663) | 0.00485 ± 1.1547e-05 (W 0.000138958) | 🔵 colmat 5.70× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00679 ± 4.04145e-05 (W 5.19346e-05) | 0.043689 ± 0.000441804 (W 0.0044341) | 0.00771 ± 1.52753e-05 (W 8.57391e-05) | 🔵 colmat 6.43× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02111 ± 1.53948e-05 (W 3.04352e-05) | 0.114536 ± 0.0245341 (W 0.0196731) | 0.027459 ± 0.000127163 (W 7.51079e-05) | 🔵 colmat 5.43× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050719 ± 0.000219204 (W 0.00023621) | 0.116216 ± 0.0143806 (W 0.0150219) | 0.048249 ± 0.000110817 (W 0.000131188) | 🔵 colmat 2.29× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158264 ± 0.000396947 (W 0.000988044) | 0.230723 ± 0.0007495 (W 0.00641787) | 0.153815 ± 0.000517333 (W 0.000290637) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.374828 ± 0.0021976 (W 0.00103973) | 0.447916 ± 0.010162 (W 0.0101921) | 0.507124 ± 0.0247868 (W 0.00174519) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.28912 ± 0.00631937 (W 0.00710639) | 1.2949 ± 0.000752512 (W 0.00622383) | 1.33667 ± 0.00959103 (W 0.00378405) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084757 ± 0.00011756 (W 0.00013704) | 0.240272 ± 0.00126806 (W 0.0032413) | 0.127276 ± 0.000766844 (W 0.0013072) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.056688 ± 0.000448367 (W 0.000214639) | 0.066678 ± 0.000645299 (W 0.000797407) | 0.057328 ± 0.00107296 (W 0.00126393) | 🔵 colmat 1.18× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.053868 ± 0.00141257 (W 0.000165765) | 0.066458 ± 0.000606845 (W 0.00103946) | 0.056748 ± 0.000588586 (W 0.0011004) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` (marginal: spread 0.98 of the difference) | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.047049 ± 0.000991422 (W 0.000146526) | 0.060787 ± 0.000389462 (W 0.000664921) | 0.047508 ± 0.000150688 (W 9.46044e-05) | 🔵 colmat 1.29× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001749 ± 2.0664e-05 (W 2.16795e-05) | 0.00278 ± 7.25971e-05 (W 0.000101882) | 0.00212 ± 9.70069e-05 (W 8.21779e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00396 ± 1.21244e-05 (W 5.91794e-05) | 0.013499 ± 0.000191103 (W 0.000530264) | 0.00467 ± 4.0501e-05 (W 6.80676e-05) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0108 ± 6.08276e-06 (W 2.99883e-05) | 0.043139 ± 0.000666658 (W 0.00788281) | 0.01128 ± 0.000116363 (W 0.000118905) | 🔵 colmat 3.99× faster than `faer` | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02502 ± 7.78267e-05 (W 4.35339e-05) | 0.050728 ± 0.00364803 (W 0.00684608) | 0.025209 ± 0.000128103 (W 5.55806e-05) | 🔵 colmat 2.03× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078008 ± 0.000463573 (W 0.00105176) | 0.109397 ± 0.00130541 (W 0.00257632) | 0.077478 ± 4.6694e-05 (W 0.000178326) | 🔵 colmat 1.40× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183464 ± 0.00108099 (W 0.00106725) | 0.211753 ± 0.000420762 (W 0.00613626) | 0.186174 ± 0.00224849 (W 0.00102023) | 🔵 colmat 1.15× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.61541 ± 0.0012711 (W 0.0016677) | 0.618631 ± 0.0045102 (W 0.00291467) | 0.612251 ± 0.000796662 (W 0.00116563) | · | · |  |
| `gemm/512x512x512/b1` | 1.47836 ± 0.00257304 (W 0.00550848) | 1.47843 ± 0.000852404 (W 0.0039299) | 2.20429 ± 0.00443629 (W 0.0083582) | · | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.94975 ± 0.0064588 (W 0.0059778) | 4.94088 ± 0.00563548 (W 0.00865031) | 5.06513 ± 0.0570863 (W 0.00464115) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209772 ± 0.000544583 (W 0.00117455) | 0.28305 ± 0.00117197 (W 0.00159239) | 0.209493 ± 0.00113212 (W 0.00136815) | 🔵 colmat 1.35× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.206494 ± 0.000191679 (W 0.00160014) | 0.260441 ± 0.000226032 (W 0.00743518) | 0.191324 ± 0.00049339 (W 0.000917007) | 🔵 colmat 1.26× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.193543 ± 0.000462267 (W 0.00102199) | 0.215363 ± 0.00149591 (W 0.00206861) | 0.183683 ± 0.00366988 (W 0.000654603) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` (marginal: spread 0.67 of the difference) |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.192623 ± 0.00164797 (W 0.0011543) | 0.20396 ± 0.000205442 (W 0.000805945) | 0.238588 ± 0.00103309 (W 0.0010257) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00139 ± 2.08167e-05 (W 2.28035e-05) | 0.00273 ± 5.82266e-05 (W 0.000109874) | 0.00213 ± 2.51661e-05 (W 0.000100648) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00396 ± 3.51188e-05 (W 2.50998e-05) | 0.013529 ± 0.000404459 (W 0.000649318) | 0.00467 ± 5.19615e-06 (W 8.04935e-05) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01085 ± 4.46132e-05 (W 3.68822e-05) | 0.043218 ± 0.00947106 (W 0.0013407) | 0.011319 ± 2.28108e-05 (W 9.60588e-05) | 🔵 colmat 3.98× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024879 ± 7.16961e-05 (W 2.59654e-05) | 0.052619 ± 0.00407323 (W 0.00716009) | 0.02515 ± 3.80832e-05 (W 8.13585e-05) | 🔵 colmat 2.11× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077897 ± 0.00026142 (W 0.000138316) | 0.110566 ± 0.000806716 (W 0.00195379) | 0.077577 ± 0.00016552 (W 0.000816382) | 🔵 colmat 1.42× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183165 ± 0.000768285 (W 0.000823798) | 0.211933 ± 0.0014366 (W 0.00682828) | 0.184104 ± 0.00238529 (W 0.0007842) | 🔵 colmat 1.16× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.61433 ± 0.0022455 (W 0.00210014) | 0.617111 ± 0.000671901 (W 0.00260279) | 0.611411 ± 0.00102219 (W 0.00125134) | · | · |  |
| `gemm/512x512x512/b1` | 1.47672 ± 0.00246882 (W 0.0037765) | 1.47863 ± 0.00210944 (W 0.0031287) | 2.21886 ± 0.0155081 (W 0.0140474) | · | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.95111 ± 0.00441649 (W 0.009161) | 4.93723 ± 0.00489129 (W 0.0073966) | 5.07622 ± 0.0610631 (W 0.00912559) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202063 ± 0.000246847 (W 0.000857514) | 0.517622 ± 0.00115313 (W 0.00396794) | 0.174135 ± 0.00178586 (W 0.00155711) | 🔵 colmat 2.56× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.205924 ± 0.00147099 (W 0.00112186) | 0.234112 ± 0.000484892 (W 0.00382434) | 0.228182 ± 0.000849671 (W 0.00234211) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.192544 ± 0.00171479 (W 0.000908036) | 0.204383 ± 0.00106613 (W 0.00162389) | 0.239812 ± 0.000745676 (W 0.00223006) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.19377 ± 0.000410077 (W 0.000810499) | 0.215993 ± 0.000652935 (W 0.00135265) | 0.182811 ± 0.00118478 (W 0.00105031) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00471 ± 6.245e-05 (W 4.9691e-05) | 0.00516 ± 1.73205e-05 (W 2.16795e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00577 ± 0.000132288 (W 0.000104528) | 0.00495 ± 2.64575e-05 (W 5.26802e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.017549 ± 0.000108167 (W 0.000219623) | 0.023739 ± 0.000268217 (W 0.000135212) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.02004 ± 0.000201785 (W 0.000152382) | 0.019619 ± 0.000980468 (W 0.000713741) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.043248 ± 0.000428113 (W 0.000877344) | 0.056578 ± 0.00112623 (W 0.000891499) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040169 ± 9.56399e-05 (W 0.000154668) | 0.047718 ± 0.000183576 (W 0.0017228) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073617 ± 0.000813523 (W 0.00104152) | 0.178545 ± 0.0014049 (W 0.00131292) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070268 ± 0.0016864 (W 0.000587316) | 0.094787 ± 0.00150766 (W 0.0023813) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.232792 ± 0.00189804 (W 0.00156188) | 1.54037 ± 0.0232609 (W 0.0391459) | - | 🔵 colmat 6.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.435548 ± 0.00237514 (W 0.00233592) | 0.495863 ± 0.00204468 (W 0.00856616) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.969912 ± 0.00245349 (W 0.00324583) | 9.84206 ± 0.364302 (W 0.285559) | - | 🔵 colmat 10.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.81116 ± 0.028999 (W 0.00635552) | 3.93506 ± 0.0505343 (W 0.0382323) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.174774 ± 0.000600111 (W 0.000705252) | 0.58589 ± 0.00466326 (W 0.00719562) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.185333 ± 0.000844382 (W 0.00301276) | 0.280021 ± 0.00379843 (W 0.00250488) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.75334 ± 0.0126295 (W 0.0258204) | 22.4358 ± 0.129083 (W 0.0597982) | - | 🔵 colmat 8.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.44748 ± 0.0529163 (W 0.0507764) | 7.96164 ± 0.0074669 (W 0.0360038) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.65659 ± 0.0299055 (W 0.00368909) | 20.9569 ± 2.72842 (W 7.6442) | - | 🔵 colmat 12.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.05993 ± 0.0109353 (W 0.0764799) | 8.57132 ± 0.38608 (W 0.543039) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.074868 ± 0.00164288 (W 0.00147701) | 1.08264 ± 0.243022 (W 0.200539) | - | 🔵 colmat 14.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.135405 ± 0.00517913 (W 0.00080632) | 0.266764 ± 0.011323 (W 0.0104374) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00666 ± 2.64575e-05 (W 3.84994e-05) | 0.00585 ± 1.1547e-05 (W 3.41204e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00867 ± 0.000200866 (W 0.000106612) | 0.007089 ± 2.52389e-05 (W 3.56539e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030729 ± 0.000355012 (W 7.06059e-05) | 0.028819 ± 0.000212211 (W 6.26897e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035449 ± 8.96289e-05 (W 0.000384206) | 0.030938 ± 9.83379e-05 (W 6.78248e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.104267 ± 0.000439928 (W 0.00039756) | 0.086337 ± 0.000382143 (W 0.000721284) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.116876 ± 0.000890524 (W 0.00145143) | 0.089477 ± 0.000143643 (W 0.00160657) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.202234 ± 0.00108127 (W 0.000915243) | 0.208433 ± 0.000804241 (W 0.0012608) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.217515 ± 0.0036181 (W 0.00128239) | 0.207543 ± 0.000686052 (W 0.00133449) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.773345 ± 0.00548349 (W 0.00177831) | 2.07129 ± 0.00257212 (W 0.00512644) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.970557 ± 0.00461788 (W 0.00327492) | 1.84154 ± 0.0128619 (W 0.00756049) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.38188 ± 0.00788925 (W 0.00575787) | 12.3687 ± 0.0173332 (W 0.0340015) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.25398 ± 0.0158173 (W 0.00981753) | 12.009 ± 0.649526 (W 0.0238513) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.331888 ± 0.00344389 (W 0.0041317) | 0.809804 ± 0.00245986 (W 0.00311046) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.346738 ± 0.00102109 (W 0.00120555) | 0.541422 ± 0.00411343 (W 0.0024315) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.67883 ± 0.024256 (W 0.017986) | 31.9398 ± 0.126306 (W 0.0406291) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.58413 ± 0.0223949 (W 0.0550675) | 15.9174 ± 1.13377 (W 0.0472798) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.3258 ± 0.00574413 (W 0.0127953) | 10.4759 ± 0.00351309 (W 0.0150849) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.7266 ± 0.0330628 (W 0.144724) | 26.9557 ± 4.88166 (W 0.869465) | - | 🔵 colmat 2.12× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.242284 ± 0.00078034 (W 0.00117488) | 0.510952 ± 0.000377151 (W 0.0022816) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.543297 ± 0.0129859 (W 0.00141724) | 0.828391 ± 0.000947539 (W 0.00251504) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00258 ± 2.51661e-05 (W 2.07364e-05) | 0.00272 ± 5.7735e-06 (W 1.05451e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0022 ± 1.1547e-05 (W 4.03733e-05) | 0.00233 ± 0.000129693 (W 3.91152e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008559 ± 6.50922e-05 (W 5.36768e-05) | 0.019589 ± 7.23418e-05 (W 2.42755e-05) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00761 ± 3.21455e-05 (W 4.84789e-05) | 0.01008 ± 0.000736376 (W 6.62963e-05) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018739 ± 8.38272e-05 (W 7.53744e-05) | 0.032619 ± 0.00461102 (W 0.027106) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01784 ± 5.03322e-05 (W 0.000183669) | 0.024359 ± 0.00117996 (W 0.000381411) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029539 ± 0.00022016 (W 0.000178045) | 0.124766 ± 0.0368136 (W 0.0351194) | - | 🔵 colmat 4.22× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034079 ± 0.000220076 (W 0.000628205) | 0.050788 ± 0.00149395 (W 0.00118071) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.098537 ± 0.000967071 (W 0.000464893) | 0.373808 ± 0.0394058 (W 0.0450673) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.127167 ± 0.00140031 (W 0.000791084) | 0.240314 ± 0.00634762 (W 0.00646693) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.414738 ± 0.0045167 (W 0.00202952) | 1.28676 ± 0.0364677 (W 0.0459627) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.516108 ± 0.000858902 (W 0.00203748) | 1.49519 ± 0.285962 (W 0.0205632) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00051 ± 1e-05 (W 3.31662e-05) | 0.00046 ± 1e-05 (W 1.64317e-05) | 0.000639 ± 5.50757e-06 (W 1.73205e-05) | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.66 of the difference) | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00114 ± 5.7735e-06 (W 1.48324e-05) | 0.00103 ± 5.7735e-06 (W 1.94936e-05) | 0.00122 ± 5.7735e-06 (W 1.51658e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00199 ± 2.08167e-05 (W 4.43847e-05) | 0.00185 ± 1.1547e-05 (W 2.33067e-05) | 0.00181 ± 5.7735e-06 (W 1.64317e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00305 ± 4e-05 (W 4.77493e-05) | 0.00279 ± 2.3094e-05 (W 3.08221e-05) | 0.0024 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00783 ± 9.71253e-05 (W 0.000146946) | 0.00765 ± 3.05505e-05 (W 3.91306e-05) | 0.00535 ± 5.7735e-06 (W 2.07364e-05) | · | 🔴 colmat 1.46× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02089 ± 0.000259577 (W 0.000205728) | 0.02155 ± 0.000246374 (W 0.000244672) | 0.019619 ± 0.000292262 (W 0.000267169) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004909 ± 2.28108e-05 (W 4.81165e-05) | 0.005599 ± 2.09841e-05 (W 3.27109e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0067 ± 1.52753e-05 (W 6.25156e-05) | 0.00555 ± 9.16515e-05 (W 4.08069e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.016859 ± 4.63717e-05 (W 0.000326385) | 0.024669 ± 0.000304714 (W 0.00012159) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0216 ± 7.59627e-05 (W 7.99512e-05) | 0.019979 ± 7.50555e-05 (W 0.000564774) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034379 ± 0.000345109 (W 0.000453067) | 0.054858 ± 0.00101786 (W 0.00038102) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042549 ± 0.000126057 (W 0.000131929) | 0.046329 ± 0.000320776 (W 0.000449125) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.056549 ± 0.000326478 (W 0.000507067) | 0.143286 ± 0.00122149 (W 0.0015152) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.072897 ± 0.0010968 (W 0.000175429) | 0.094756 ± 0.000542041 (W 0.00219048) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.231604 ± 7.89451e-05 (W 0.00121209) | 1.12582 ± 0.0065637 (W 0.017641) | - | 🔵 colmat 4.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.261562 ± 0.00230485 (W 0.000765787) | 0.459313 ± 0.00145165 (W 0.00452812) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.902609 ± 0.0145103 (W 0.00300741) | 7.21723 ± 0.164603 (W 0.162201) | - | 🔵 colmat 8.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.08787 ± 0.0130396 (W 0.00185096) | 3.64134 ± 0.0720032 (W 0.0532558) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01332 ± 5.03322e-05 (W 9.50542e-05) | 0.028729 ± 0.00052 (W 0.000459184) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026769 ± 0.000289194 (W 0.000211967) | 0.136725 ± 0.0010992 (W 0.000975305) | - | 🔵 colmat 5.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.062548 ± 0.000198948 (W 0.00072387) | 0.283521 ± 0.00231053 (W 0.00142173) | - | 🔵 colmat 4.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.121467 ± 0.000209046 (W 0.00084825) | 0.481899 ± 0.00302414 (W 0.0027718) | - | 🔵 colmat 3.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.43475 ± 0.000958335 (W 0.00143403) | 2.05622 ± 0.00537303 (W 0.0142671) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.7971 ± 0.00569552 (W 0.00575306) | 12.3631 ± 0.00943661 (W 0.0395393) | - | 🔵 colmat 6.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.347678 ± 0.0024382 (W 0.00173363) | 2.05297 ± 0.0997276 (W 0.0523262) | - | 🔵 colmat 5.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 5.17221 ± 0.0193773 (W 0.0113957) | 48.4844 ± 0.267733 (W 0.204537) | - | 🔵 colmat 9.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.36146 ± 0.0774203 (W 0.00789156) | 5.66249 ± 0.283826 (W 0.0171757) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.39222 ± 0.000385959 (W 0.00282941) | 0.442006 ± 0.00120401 (W 0.00365578) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021479 ± 0.000164621 (W 0.000150712) | 0.036479 ± 0.000208407 (W 0.000208622) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01402 ± 7.02377e-05 (W 4.16449e-05) | 0.030719 ± 0.00018 (W 0.000266402) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.053838 ± 0.000200866 (W 0.000503529) | 0.160995 ± 0.00143884 (W 0.000650261) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.050698 ± 0.000324516 (W 0.000161472) | 0.122906 ± 0.00146522 (W 0.000594395) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.108207 ± 0.000379039 (W 0.000518624) | 0.328119 ± 0.00115248 (W 0.000996619) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.128605 ± 0.000190001 (W 0.00125268) | 0.261792 ± 0.00101266 (W 0.00182187) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.210975 ± 0.00120331 (W 0.00129167) | 0.561109 ± 0.00450832 (W 0.00322133) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.256063 ± 0.000228461 (W 0.00153443) | 0.4229 ± 0.00242901 (W 0.00166869) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.627922 ± 0.00434765 (W 0.00232781) | 2.23117 ± 0.025457 (W 0.0106937) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.941703 ± 0.00527312 (W 0.00746388) | 1.42354 ± 0.0133091 (W 0.00743704) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.4039 ± 0.00966902 (W 0.00527617) | 14.1959 ± 0.171483 (W 0.0233332) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.20858 ± 0.0126036 (W 0.00792513) | 6.58208 ± 0.00610151 (W 0.0120466) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.466083 ± 0.00561804 (W 0.00164851) | 2.01546 ± 0.0367851 (W 0.102941) | - | 🔵 colmat 4.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.647349 ± 0.00268676 (W 0.00256123) | 0.893649 ± 0.007144 (W 0.0177552) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.7976 ± 0.102162 (W 0.0150996) | 52.7467 ± 0.0731075 (W 0.199718) | - | 🔵 colmat 4.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 13.3873 ± 0.0592447 (W 0.0411273) | 16.9391 ± 1.94039 (W 0.2431) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.58503 ± 0.0929695 (W 0.0235487) | 5.91093 ± 0.00366571 (W 0.0223413) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 5.61752 ± 0.034789 (W 0.0480018) | 9.01565 ± 0.0544322 (W 0.0170184) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.406677 ± 0.0026688 (W 0.0021148) | 0.456027 ± 0.00196713 (W 0.00222195) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.213815 ± 0.0027959 (W 0.00158083) | 0.333811 ± 0.00141364 (W 0.00310215) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039628 ± 0.000115284 (W 0.00010611) | 0.093387 ± 0.000317857 (W 0.000606078) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039869 ± 0.000258496 (W 0.000101328) | 0.093987 ± 0.00013 (W 0.00012853) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.143845 ± 0.00038648 (W 0.000174205) | 0.343268 ± 0.000346829 (W 0.000838896) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143805 ± 0.000423202 (W 0.0010917) | 0.341708 ± 0.000694327 (W 0.00122466) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.353068 ± 0.00355213 (W 0.0014363) | 0.784043 ± 0.000560946 (W 0.00192215) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.352538 ± 0.000142432 (W 0.00107005) | 0.790813 ± 0.00151597 (W 0.00156073) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.675397 ± 0.00380232 (W 0.00183751) | 1.43619 ± 0.00333195 (W 0.00325192) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.672405 ± 0.0028001 (W 0.00164188) | 1.44092 ± 0.000404249 (W 0.0016614) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.9285 ± 0.0168865 (W 0.00948166) | 6.87562 ± 0.00637974 (W 0.00987577) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.93984 ± 0.0455859 (W 0.00604262) | 6.88737 ± 0.0047193 (W 0.00798644) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 17.3483 ± 0.0207625 (W 0.0271138) | 30.4457 ± 0.0346574 (W 0.019318) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 17.3736 ± 0.783401 (W 0.0179329) | 30.3939 ± 0.191406 (W 0.0603217) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.558851 ± 0.00131277 (W 0.00220334) | 0.992826 ± 0.00159458 (W 0.00344045) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.56387 ± 0.00621669 (W 0.00211036) | 0.995678 ± 0.00404666 (W 0.00430772) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.8351 ± 0.0396244 (W 0.0129316) | 19.5426 ± 0.0444134 (W 0.0379922) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.8377 ± 0.0313853 (W 0.0124912) | 19.5381 ± 0.0241303 (W 0.0331557) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.77428 ± 0.00412033 (W 0.00887418) | 15.4986 ± 0.074662 (W 0.0251352) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.78836 ± 0.0105067 (W 0.0132302) | 15.5006 ± 0.0186425 (W 0.0197523) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.510297 ± 0.000460144 (W 0.00205513) | 0.941201 ± 0.00559435 (W 0.00153107) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.511188 ± 0.000990423 (W 0.00163402) | 0.944386 ± 0.0054681 (W 0.00348548) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095917 ± 0.000798582 (W 0.000124949) | 0.121866 ± 0.000649333 (W 0.000289121) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096627 ± 0.00188959 (W 0.000153493) | 0.121526 ± 0.00148942 (W 0.000193257) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.312249 ± 0.00043568 (W 0.00100458) | 0.598859 ± 0.00125273 (W 0.00140763) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.314539 ± 0.000981903 (W 0.000739468) | 0.60113 ± 0.000595063 (W 0.00098291) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.633299 ± 0.00182982 (W 0.00134918) | 1.38093 ± 0.00232627 (W 0.00111713) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.637059 ± 0.008855 (W 0.00164722) | 1.39089 ± 0.00264542 (W 0.00233098) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.13265 ± 0.00228123 (W 0.00211217) | 1.81704 ± 0.00660767 (W 0.00572398) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13612 ± 0.000202596 (W 0.00936495) | 1.82426 ± 0.00193306 (W 0.00674251) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.4197 ± 0.0150589 (W 0.0074556) | 8.38287 ± 0.0425544 (W 0.0141552) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.46726 ± 0.00352351 (W 0.00917103) | 8.4101 ± 0.0475099 (W 0.0209931) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.7361 ± 0.727434 (W 0.0336596) | 37.0775 ± 0.793938 (W 0.0422666) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 23.8268 ± 0.0731407 (W 0.0462202) | 37.1172 ± 0.00971727 (W 0.131299) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.774274 ± 0.00315591 (W 0.0040598) | 1.36118 ± 0.0060058 (W 0.00420309) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.785903 ± 0.00718194 (W 0.00339801) | 1.36903 ± 0.00465351 (W 0.00243179) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 17.7203 ± 0.014936 (W 0.0266362) | 25.2439 ± 0.0876721 (W 0.0489676) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 17.8911 ± 0.0161118 (W 0.021519) | 25.4121 ± 0.0316546 (W 0.0410347) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 13.6901 ± 0.0942942 (W 0.0237994) | 21.3933 ± 0.0375761 (W 0.0293613) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 13.8596 ± 0.00827868 (W 0.0367671) | 21.4929 ± 0.0525861 (W 0.0374624) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.728182 ± 0.0057806 (W 0.00247209) | 1.32799 ± 0.00187429 (W 0.00266937) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.731832 ± 0.000990003 (W 0.00216641) | 1.33872 ± 0.00306194 (W 0.00884534) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041719 ± 0.000170098 (W 0.000180691) | 0.074587 ± 0.000344964 (W 0.00094229) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.042079 ± 0.000171144 (W 0.000153943) | 0.075137 ± 0.00011537 (W 9.98514e-05) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.116466 ± 0.00108611 (W 0.00034434) | 0.31843 ± 0.000919168 (W 0.0016238) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.122286 ± 0.000981015 (W 0.00144038) | 0.319919 ± 0.000546266 (W 0.000747817) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.228623 ± 0.000796541 (W 0.00100661) | 0.750315 ± 0.00136603 (W 0.000907979) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.228143 ± 0.00127043 (W 0.00122155) | 0.751325 ± 0.00135208 (W 0.00111394) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.399306 ± 0.00269301 (W 0.00136864) | 1.43377 ± 0.00180222 (W 0.00148176) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.401207 ± 0.00125379 (W 0.000953329) | 1.43854 ± 0.00139995 (W 0.00169654) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.4167 ± 0.0064919 (W 0.00269793) | 4.37949 ± 0.0130904 (W 0.00707732) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.41608 ± 0.00482957 (W 0.00371112) | 4.37641 ± 0.0248281 (W 0.00251121) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.3086 ± 0.00531479 (W 0.0169906) | 16.4372 ± 0.345145 (W 0.0165225) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.26878 ± 0.0207911 (W 0.0114825) | 16.5231 ± 0.326781 (W 0.0251584) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.187864 ± 0.000272776 (W 0.000970709) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.926318 ± 0.00211556 (W 0.00147804) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.23633 ± 0.0098883 (W 0.00413729) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.4109 ± 0.00764688 (W 0.00737196) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.826 ± 0.0279991 (W 0.0308432) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 150.57 ± 0.551358 (W 0.461703) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00507 ± 7.63763e-05 (W 0.000152971) | 0.00453 ± 6.35085e-06 (W 4.74889e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00532 ± 0.000104403 (W 0.000137292) | 0.00459 ± 2.00083e-05 (W 4.92159e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01301 ± 0.000125048 (W 0.000193534) | 0.0122 ± 0.000180666 (W 0.000378594) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.012829 ± 4.45758e-05 (W 0.000163561) | 0.01252 ± 0.000202411 (W 0.000301595) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.025899 ± 0.000245425 (W 0.000357673) | 0.025429 ± 0.000173494 (W 0.000516449) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.026199 ± 0.000282902 (W 0.000366261) | 0.025669 ± 7.37111e-05 (W 0.000272727) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.044068 ± 0.000236432 (W 0.000972565) | 0.041449 ± 0.000168622 (W 0.000276731) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.044329 ± 0.000162225 (W 0.000579992) | 0.041549 ± 0.0001945 (W 0.00093002) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.240563 ± 0.000470306 (W 0.00102969) | 0.242782 ± 0.00241894 (W 0.00125798) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.238162 ± 0.000905226 (W 0.00127666) | 0.242193 ± 0.00208998 (W 0.00271361) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.70572 ± 0.0080506 (W 0.00310846) | 1.8679 ± 0.0483454 (W 0.00613647) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.69467 ± 0.00571686 (W 0.00294137) | 1.93575 ± 0.0499328 (W 0.00674065) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.082557 ± 0.00137448 (W 0.00167171) | 0.075408 ± 0.00156615 (W 0.000453059) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.079528 ± 0.00195637 (W 0.00164935) | 0.075488 ± 0.00184813 (W 0.00118589) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.72376 ± 0.01331 (W 0.00741246) | 3.62404 ± 0.0100283 (W 0.00565079) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.72138 ± 0.00483553 (W 0.0162326) | 3.61609 ± 0.0101105 (W 0.0071182) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00368 ± 4.50925e-05 (W 5.79845e-05) | 0.003939 ± 2.66521e-05 (W 2.38789e-05) | 0.00282 ± 0.000101573 (W 4.39318e-05) | 🔵 colmat 1.07× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0047 ± 1.52753e-05 (W 6.08621e-05) | 0.0049 ± 6.70099e-05 (W 3.21279e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014179 ± 0.000222824 (W 0.000101618) | 0.016309 ± 0.0006608 (W 0.000547477) | 0.018119 ± 0.000308594 (W 3.71524e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01629 ± 0.000144639 (W 0.000186116) | 0.019339 ± 0.000357646 (W 0.00062947) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027149 ± 5.7735e-05 (W 0.000177961) | 0.036099 ± 0.000359212 (W 0.000726304) | 0.045439 ± 0.00226341 (W 8.03822e-05) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.031799 ± 0.000264443 (W 0.00020142) | 0.046449 ± 0.000443697 (W 0.00157805) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050478 ± 0.000348138 (W 0.0005387) | 0.071797 ± 0.00194274 (W 0.00213051) | 0.079938 ± 0.000315167 (W 0.000894882) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057208 ± 0.000226495 (W 0.000370905) | 0.080637 ± 0.00111386 (W 0.00191796) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.188064 ± 0.000806648 (W 0.000970603) | 0.377607 ± 0.00563393 (W 0.0105388) | 0.27154 ± 0.000197107 (W 0.00118306) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.375807 ± 0.00302496 (W 0.00238398) | 0.407527 ± 0.00267027 (W 0.009233) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.792193 ± 0.001717 (W 0.00264576) | 1.82166 ± 0.0383371 (W 0.0745625) | 1.99116 ± 0.0018093 (W 0.00948343) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.57896 ± 0.00324722 (W 0.00565722) | 1.90288 ± 0.0148175 (W 0.0522388) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111486 ± 0.000601443 (W 0.00091202) | 0.212183 ± 0.000495631 (W 0.00161771) | 0.132976 ± 2.02567e-05 (W 0.00130397) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128376 ± 0.000189948 (W 0.000579961) | 0.226682 ± 0.002439 (W 0.00154419) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.00105 ± 0.000491657 (W 0.00278649) | 3.65365 ± 0.00924429 (W 0.0112372) | 4.53879 ± 0.0679902 (W 0.00652175) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.2349 ± 0.012255 (W 0.0105574) | 3.90509 ± 0.00852484 (W 0.0133016) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.58485 ± 0.00433147 (W 0.00463394) | 2.87001 ± 0.0922198 (W 0.262088) | 4.70841 ± 0.0104869 (W 0.0140585) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.80948 ± 0.00190471 (W 0.0038107) | 2.7406 ± 0.0970974 (W 0.133112) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.059218 ± 0.00037421 (W 0.0003247) | 0.084668 ± 0.00747034 (W 0.00906139) | 0.066208 ± 8.62168e-05 (W 0.000506113) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071758 ± 0.000211266 (W 0.000314296) | 0.102197 ± 0.00572823 (W 0.00989338) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00647 ± 6.95725e-05 (W 5.56615e-05) | 0.00587 ± 0.000179258 (W 2.2742e-05) | 0.022989 ± 0.000156312 (W 3.8887e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 3.55× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00747 ± 2.91605e-05 (W 4.02144e-05) | 0.00699 ± 0.000174356 (W 3.88484e-05) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030129 ± 0.000263881 (W 8.24621e-05) | 0.029089 ± 0.000147422 (W 2.98865e-05) | 0.154605 ± 0.000141892 (W 0.000895226) | · | 🔵 colmat 5.13× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031789 ± 6.55744e-05 (W 5.26308e-05) | 0.030489 ± 0.00015885 (W 0.000172033) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.104666 ± 0.000351962 (W 0.000351112) | 0.085397 ± 0.00062945 (W 0.000636137) | 0.500343 ± 0.00256193 (W 0.000842895) | 🔴 colmat 1.23× slower than `faer` | 🔵 colmat 4.78× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.107986 ± 0.000249466 (W 0.00160973) | 0.088037 ± 0.000326956 (W 0.000949621) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.206704 ± 0.00100665 (W 0.00174985) | 0.203854 ± 0.000944865 (W 0.00113723) | 1.17806 ± 0.00228771 (W 0.00152514) | · | 🔵 colmat 5.70× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.206113 ± 0.013758 (W 0.00113628) | 0.190744 ± 0.000270689 (W 0.00111299) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.761853 ± 0.00359171 (W 0.0013292) | 1.88467 ± 0.00400229 (W 0.00435807) | 10.1603 ± 0.00355871 (W 0.0127495) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 13.34× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.901779 ± 0.00858708 (W 0.0032462) | 1.74035 ± 0.00677706 (W 0.00545388) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.67612 ± 0.0185851 (W 0.00531306) | 10.5333 ± 0.0129173 (W 0.0166533) | 267.358 ± 0.39921 (W 0.211176) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 72.73× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.02043 ± 0.0134235 (W 0.00521931) | 9.87555 ± 0.0485433 (W 0.0170225) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.275231 ± 0.00054231 (W 0.0016072) | 0.527791 ± 0.000651814 (W 0.00206209) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.2886 ± 0.00189859 (W 0.00120683) | 0.484593 ± 0.000577665 (W 0.00310698) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.79198 ± 0.0140171 (W 0.0114363) | 10.2864 ± 0.0257046 (W 0.0240378) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.30476 ± 0.0148258 (W 0.0175373) | 9.68498 ± 0.011457 (W 0.0144204) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.8909 ± 0.0197387 (W 0.0135662) | 22.7943 ± 0.0468803 (W 0.0259927) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.4086 ± 0.0335371 (W 0.00597957) | 20.5709 ± 0.0538012 (W 0.058779) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.501376 ± 0.000720855 (W 0.00204896) | 0.735219 ± 0.00252066 (W 0.00132508) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.482357 ± 0.00105975 (W 0.00124383) | 0.680599 ± 0.000384579 (W 0.00238908) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00172 ± 2.95014e-05 (W 1.07796e-05) | 0.0019 ± 0.000126623 (W 1.7782e-05) | 0.00182 ± 1e-05 (W 3.91152e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00218 ± 5.7735e-06 (W 3.36155e-05) | 0.00231 ± 0.000102144 (W 3.84708e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006209 ± 3.5171e-05 (W 2.28976e-05) | 0.01019 ± 0.000759941 (W 2.7646e-05) | 0.00893 ± 4.53909e-05 (W 6.78911e-05) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007679 ± 2.12211e-05 (W 4.54126e-05) | 0.01141 ± 0.00075894 (W 3.97152e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01462 ± 0.000464335 (W 0.000106875) | 0.019539 ± 0.000761781 (W 0.000381008) | 0.017409 ± 0.00023767 (W 9.13849e-05) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017909 ± 1.47309e-05 (W 0.000111262) | 0.023189 ± 0.000502693 (W 0.000246751) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02445 ± 0.000112518 (W 0.000126219) | 0.038409 ± 0.000781729 (W 0.00210897) | 0.033359 ± 0.00026 (W 0.000344558) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.03092 ± 4.0501e-05 (W 0.000178969) | 0.045949 ± 0.00109358 (W 0.00171157) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.082348 ± 0.00024924 (W 0.000349219) | 0.169136 ± 0.00107046 (W 0.00477759) | 0.091137 ± 0.000947882 (W 0.00162331) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.107127 ± 0.000256146 (W 0.00104812) | 0.192175 ± 0.00272058 (W 0.0105454) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.356832 ± 0.00285207 (W 0.000894611) | 0.566937 ± 0.0246711 (W 0.0185804) | 0.382247 ± 0.00493254 (W 0.0051997) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.43359 ± 0.00271011 (W 0.0022756) | 0.658148 ± 0.0228396 (W 0.0201344) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 1e-05 (W 2.79285e-05) | 0.00049 ± 5.7735e-06 (W 1.51658e-05) | 0.00051 ± 1.1547e-05 (W 1.78885e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00134 ± 5.7735e-06 (W 1.87083e-05) | 0.00124 ± 1.73205e-05 (W 3.1305e-05) | 0.00097 ± 5.7735e-06 (W 1.95243e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002349 ± 1.00167e-05 (W 2.95161e-05) | 0.00224 ± 1.1547e-05 (W 3.00533e-05) | 0.00145 ± 1.09697e-05 (W 2.07364e-05) | · | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00346 ± 3.51188e-05 (W 3.20936e-05) | 0.00326 ± 3.4641e-05 (W 3.12282e-05) | 0.00201 ± 2.08167e-05 (W 2.30217e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.72× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.008559 ± 3.61985e-05 (W 7.88048e-05) | 0.00833 ± 9.45163e-05 (W 5.55626e-05) | 0.00446 ± 1.47309e-05 (W 1.17132e-05) | · | 🔴 colmat 1.92× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.025509 ± 0.00131924 (W 0.00023457) | 0.025639 ± 0.000234884 (W 0.000282887) | 0.019159 ± 0.000727056 (W 0.000278536) | · | 🔴 colmat 1.33× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004419 ± 1.70392e-05 (W 5.23469e-05) | 0.00428 ± 1.12694e-05 (W 5.09431e-05) | 0.003139 ± 5.00033e-05 (W 3.97014e-05) | · | 🔴 colmat 1.41× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00552 ± 5.03322e-05 (W 3.4716e-05) | 0.00537 ± 7.97308e-05 (W 8.48776e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01519 ± 0.000192632 (W 0.000128535) | 0.016429 ± 5.08626e-05 (W 0.000448566) | 0.01622 ± 0.00025632 (W 4.21343e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017459 ± 4.51331e-05 (W 0.000110609) | 0.018959 ± 0.00012356 (W 0.000637364) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029498 ± 0.000108029 (W 0.000124186) | 0.035619 ± 0.000323471 (W 0.000416569) | 0.040879 ± 6.69104e-05 (W 0.000116805) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033909 ± 0.000134797 (W 0.000218792) | 0.044969 ± 2.88675e-05 (W 0.00043362) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.049869 ± 0.000322336 (W 0.000398058) | 0.069668 ± 0.000695859 (W 0.00186862) | 0.068058 ± 0.000321373 (W 0.000297997) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057318 ± 0.000396334 (W 0.000320564) | 0.079078 ± 0.00177558 (W 0.00253527) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.182704 ± 7.9576e-05 (W 0.00150488) | 0.346107 ± 0.00875414 (W 0.0108346) | 0.189695 ± 0.00164101 (W 0.00227622) | 🔵 colmat 1.89× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.376181 ± 0.00062048 (W 0.00264533) | 0.362362 ± 0.00445638 (W 0.00346863) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.72058 ± 0.00125059 (W 0.00293043) | 1.48136 ± 0.0219686 (W 0.0517531) | 0.758952 ± 0.00397132 (W 0.00244285) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.55631 ± 0.000960284 (W 0.00557565) | 1.65039 ± 0.0096582 (W 0.0183408) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00565 ± 2.3094e-05 (W 3.4047e-05) | 0.021519 ± 0.000120625 (W 0.000228913) | 0.0048 ± 1.52753e-05 (W 3.3544e-05) | 🔵 colmat 3.81× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02072 ± 0.000133742 (W 5.83978e-05) | 0.094817 ± 0.00047571 (W 0.00119093) | 0.026139 ± 0.000340882 (W 8.41202e-05) | 🔵 colmat 4.58× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.051979 ± 0.000436357 (W 7.43727e-05) | 0.189994 ± 0.00222282 (W 0.0014959) | 0.076957 ± 0.000580552 (W 0.000917272) | 🔵 colmat 3.66× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107057 ± 0.000494247 (W 0.000118787) | 0.276613 ± 0.00196009 (W 0.00122197) | 0.181593 ± 0.000649425 (W 0.00225508) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.383481 ± 0.00125661 (W 0.00202514) | 0.823177 ± 0.00626667 (W 0.00148324) | 0.652011 ± 0.00224291 (W 0.00533779) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 1.61863 ± 0.00707282 (W 0.00411313) | 2.55072 ± 0.00985848 (W 0.0126301) | 2.91973 ± 0.00128987 (W 0.0117618) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30329 ± 0.000631295 (W 0.00102949) | 0.529072 ± 0.00216496 (W 0.00282773) | 0.401667 ± 0.00156925 (W 0.00228578) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 4.7973 ± 0.0376116 (W 0.0077665) | 8.21251 ± 0.0514482 (W 0.013649) | 4.39034 ± 0.00676719 (W 0.0123526) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.93478 ± 0.000761328 (W 0.00274347) | 3.04258 ± 0.00859125 (W 0.00807607) | 16.0578 ± 0.058929 (W 0.0276846) | · | 🔵 colmat 5.47× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.128306 ± 0.00150923 (W 0.000225677) | 0.156126 ± 0.00105192 (W 0.00105973) | 0.655951 ± 0.0122696 (W 0.00619627) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 5.11× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01123 ± 2.08167e-05 (W 3.77399e-05) | 0.029129 ± 0.000153948 (W 0.000278334) | 0.01144 ± 8.2282e-05 (W 3.23929e-05) | 🔵 colmat 2.59× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01272 ± 3.61985e-05 (W 3.56413e-05) | 0.031069 ± 0.000127671 (W 0.000294737) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.042578 ± 0.000102211 (W 0.000134504) | 0.116606 ± 0.000498448 (W 0.00121382) | 0.095107 ± 0.00108124 (W 0.00183094) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.046618 ± 8.66025e-05 (W 0.000115318) | 0.120386 ± 0.000419869 (W 0.00129301) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.091377 ± 0.00106226 (W 0.000307929) | 0.230592 ± 0.00222919 (W 0.00096166) | 0.200643 ± 0.00261712 (W 0.00176718) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.121246 ± 0.000494099 (W 0.00100977) | 0.255791 ± 0.00188643 (W 0.00176419) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.177195 ± 0.000603135 (W 0.000678432) | 0.35151 ± 0.000843607 (W 0.00253461) | 0.470477 ± 0.00463737 (W 0.0033073) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.242724 ± 0.000461814 (W 0.000900944) | 0.407775 ± 0.00111641 (W 0.00254957) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.575303 ± 0.00144843 (W 0.00180309) | 1.01537 ± 0.00387377 (W 0.00239987) | 1.85904 ± 0.0106573 (W 0.0138076) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.885616 ± 0.00105482 (W 0.00354869) | 1.31738 ± 0.00530525 (W 0.00455643) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.77636 ± 0.008572 (W 0.00353047) | 3.68964 ± 0.0291136 (W 0.0167779) | 11.5556 ± 0.0447064 (W 0.0179027) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 4.16× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.94662 ± 0.0176382 (W 0.00734955) | 4.91536 ± 0.198257 (W 0.0101677) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.392626 ± 0.00190406 (W 0.00207065) | 0.615309 ± 0.00151004 (W 0.00839079) | 0.747304 ± 0.00345117 (W 0.00488297) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.580591 ± 0.00232665 (W 0.000967507) | 0.843011 ± 0.0236342 (W 0.0195951) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 8.83759 ± 0.0124531 (W 0.0162967) | 11.9262 ± 0.0207065 (W 0.0234116) | 12.4226 ± 0.234475 (W 0.0266209) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 11.9012 ± 0.0401395 (W 0.0198997) | 15.906 ± 0.0338414 (W 0.0335015) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.14048 ± 0.00613837 (W 0.00404976) | 3.26205 ± 0.0111984 (W 0.00333152) | 17.0787 ± 0.10064 (W 0.0272032) | · | 🔵 colmat 5.44× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 3.46068 ± 0.00698315 (W 0.00624067) | 3.50515 ± 0.065941 (W 0.0117452) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.141906 ± 0.00186466 (W 0.0004055) | 0.169965 ± 0.00137644 (W 0.00114495) | 0.735318 ± 0.00872861 (W 0.00638015) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 5.18× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.155145 ± 0.000836837 (W 0.000365802) | 0.188014 ± 0.00065972 (W 0.00135963) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039679 ± 0.000115326 (W 9.66349e-05) | 0.094627 ± 6.65833e-05 (W 4.44545e-05) | 0.079507 ± 0.000107037 (W 3.39882e-05) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039788 ± 0.000226495 (W 9.06824e-05) | 0.094977 ± 0.000220076 (W 0.000729098) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.147225 ± 0.000686367 (W 0.000205475) | 0.356068 ± 0.000306159 (W 0.000893068) | 0.144226 ± 0.000473255 (W 0.000799663) | 🔵 colmat 2.42× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.147465 ± 0.000535008 (W 0.00178578) | 0.355348 ± 0.000127017 (W 0.00103734) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.359618 ± 0.00101457 (W 0.00160777) | 0.787033 ± 0.00258167 (W 0.00123592) | 0.351628 ± 0.00362114 (W 0.00167143) | 🔵 colmat 2.19× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.360549 ± 0.00310964 (W 0.00128874) | 0.793943 ± 0.00322394 (W 0.0020871) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.658768 ± 0.0045414 (W 0.00200935) | 1.39328 ± 0.00072662 (W 0.00395842) | 0.711056 ± 0.00129155 (W 0.00236737) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.659257 ± 0.00153844 (W 0.00185696) | 1.39788 ± 0.002721 (W 0.00250551) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.84038 ± 0.0117627 (W 0.0183625) | 6.75172 ± 0.0146441 (W 0.00662214) | 3.94878 ± 0.0368872 (W 0.00705985) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.84219 ± 0.00197921 (W 0.00877607) | 6.7689 ± 0.0153297 (W 0.00631034) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.0672 ± 0.028577 (W 0.0220425) | 29.2108 ± 0.0855859 (W 0.0437302) | 29.6842 ± 1.30007 (W 0.276095) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 14.0784 ± 0.0252349 (W 0.0240021) | 28.4232 ± 0.0422238 (W 0.0305768) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.509262 ± 0.00087466 (W 0.00188475) | 0.936317 ± 0.00227166 (W 0.00368996) | 0.642778 ± 0.00344278 (W 0.00228427) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.509723 ± 0.0018054 (W 0.00126423) | 0.938707 ± 0.00306355 (W 0.0022712) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.69914 ± 0.0204037 (W 0.00916925) | 15.4965 ± 0.0384362 (W 0.0199965) | 10.5927 ± 0.235173 (W 0.016182) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.74183 ± 0.00693712 (W 0.0165005) | 15.6022 ± 0.0853879 (W 0.0195955) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.7509 ± 0.00538454 (W 0.0121315) | 19.6199 ± 0.033665 (W 0.021289) | 40.3504 ± 0.519683 (W 0.115282) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.7246 ± 0.0207652 (W 0.0334561) | 19.5754 ± 0.044843 (W 0.0266082) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.558766 ± 0.00207943 (W 0.00348078) | 0.976911 ± 0.00613716 (W 0.00464997) | 1.35777 ± 0.00574611 (W 0.00546748) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.556933 ± 0.000286168 (W 0.00277522) | 0.978989 ± 0.00154138 (W 0.00298836) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.097387 ± 0.000548088 (W 0.000125667) | 0.122346 ± 0.000355697 (W 0.000291033) | 0.112426 ± 0.000326798 (W 0.000803635) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097397 ± 0.000309559 (W 0.000939332) | 0.123366 ± 0.000263122 (W 0.000890067) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31416 ± 0.000790778 (W 0.000731162) | 0.62841 ± 0.00122206 (W 0.00111541) | 0.419516 ± 0.000524436 (W 0.00320667) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31482 ± 0.000751379 (W 0.00082176) | 0.631259 ± 0.0026206 (W 0.00113298) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.635728 ± 0.00196717 (W 0.00467421) | 1.38061 ± 0.000939234 (W 0.000778372) | 0.858572 ± 0.00100379 (W 0.00398695) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.636758 ± 0.000845782 (W 0.00182213) | 1.38864 ± 0.0026327 (W 0.00125662) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.11748 ± 0.00282779 (W 0.00265994) | 1.79116 ± 0.0027737 (W 0.00801707) | 1.56602 ± 0.00392187 (W 0.0106463) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.11906 ± 0.00248187 (W 0.0033249) | 1.80481 ± 0.00121311 (W 0.00566784) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.35421 ± 0.011378 (W 0.00655873) | 8.33294 ± 0.0075643 (W 0.0126082) | 7.60609 ± 0.0279124 (W 0.0116191) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.36882 ± 0.00661874 (W 0.00499192) | 8.3447 ± 0.0220943 (W 0.015538) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 20.4909 ± 0.0670269 (W 0.0323174) | 35.9095 ± 0.515143 (W 0.0245509) | 51.8468 ± 1.56185 (W 0.970504) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 20.5602 ± 0.0211917 (W 0.0435656) | 35.2349 ± 0.444802 (W 0.157635) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.729366 ± 0.000562077 (W 0.00138419) | 1.32252 ± 0.00773625 (W 0.00326388) | 1.29302 ± 0.00613102 (W 0.00807889) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.737096 ± 0.00208832 (W 0.00197173) | 1.33086 ± 0.00409248 (W 0.00477634) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 13.711 ± 0.0113152 (W 0.0210919) | 21.4121 ± 0.0617464 (W 0.0240388) | 25.2796 ± 0.411402 (W 0.0443363) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 13.9292 ± 0.0153121 (W 0.0186101) | 21.4724 ± 0.0785083 (W 0.0291759) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 17.6986 ± 0.0202077 (W 0.0192423) | 25.3558 ± 0.013353 (W 0.0311688) | 78.0525 ± 0.101588 (W 0.194529) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 4.41× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 17.856 ± 0.0362788 (W 0.0330812) | 25.4833 ± 0.0435665 (W 0.0336223) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.787895 ± 0.00861471 (W 0.00308746) | 1.36542 ± 0.00659349 (W 0.00397296) | 2.88936 ± 0.0388574 (W 0.0288662) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.786617 ± 0.00302045 (W 0.00247087) | 1.37762 ± 0.00606901 (W 0.00967739) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041758 ± 0.000238517 (W 0.000162531) | 0.074728 ± 0.000165227 (W 0.00082951) | 0.072327 ± 0.000313879 (W 0.000150317) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.042018 ± 0.000194114 (W 0.000198122) | 0.075228 ± 6.08276e-05 (W 0.000148638) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.114736 ± 0.000915223 (W 0.000323218) | 0.318559 ± 0.000704486 (W 0.00110396) | 0.656708 ± 0.00478451 (W 0.00552117) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 5.72× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.121325 ± 0.000248898 (W 0.00032623) | 0.32011 ± 0.000300533 (W 0.00083257) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.227252 ± 0.00188053 (W 0.000859328) | 0.751274 ± 0.0013057 (W 0.00187639) | 0.610019 ± 0.00171609 (W 0.00394357) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.229252 ± 0.00158216 (W 0.00110734) | 0.751725 ± 0.0019155 (W 0.00191542) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.395487 ± 0.00417447 (W 0.00220158) | 1.43034 ± 0.00327406 (W 0.00200289) | 1.09299 ± 0.00408992 (W 0.008176) | 🔵 colmat 3.62× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.397888 ± 0.00172875 (W 0.00166267) | 1.43701 ± 0.0120793 (W 0.00138668) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.38581 ± 0.0056402 (W 0.00383544) | 4.36097 ± 0.0133548 (W 0.00823139) | 4.40218 ± 0.00571223 (W 0.0120878) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.38455 ± 0.00328659 (W 0.00248295) | 4.34185 ± 0.0307076 (W 0.00538146) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.21004 ± 0.0337362 (W 0.0130442) | 15.0031 ± 0.0220165 (W 0.0136867) | 22.7995 ± 0.0167186 (W 0.0255386) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 6.19209 ± 0.0378521 (W 0.0173633) | 15.1563 ± 0.0136135 (W 0.0173832) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.202873 ± 0.000289673 (W 0.000983819) | - | 0.198163 ± 0.000489932 (W 0.0010155) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.916099 ± 0.00123537 (W 0.00118696) | - | 0.87477 ± 0.0022148 (W 0.000550879) | - | · | `*` one row has no measurement here |
| `eig/n96/b1` | 3.08575 ± 0.00338936 (W 0.00358568) | - | 4.06584 ± 0.0178567 (W 0.00202953) | - | 🔵 colmat 1.32× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.22555 ± 0.0159683 (W 0.0028065) | - | 7.60771 ± 0.00638613 (W 0.00444614) | - | 🔵 colmat 1.46× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 22.2038 ± 0.0516092 (W 0.027265) | - | 26.2048 ± 0.0536723 (W 0.0232193) | - | 🔵 colmat 1.18× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 153.235 ± 0.577207 (W 0.0324951) | - | 303.806 ± 0.57422 (W 0.247806) | - | 🔵 colmat 1.98× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0049 ± 4.58258e-05 (W 7.70065e-05) | 0.00454 ± 1.1547e-05 (W 7.12741e-05) | 0.014209 ± 4.95008e-05 (W 4.17768e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 2.90× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00483 ± 6e-05 (W 0.000134648) | 0.0046 ± 3.25115e-05 (W 4.1919e-05) | 0.00665 ± 5.2915e-05 (W 3.38851e-05) | · | 🔵 colmat 1.38× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.012189 ± 0.000112947 (W 0.000278473) | 0.01124 ± 0.000146277 (W 0.000146258) | 0.038358 ± 0.000402613 (W 0.000882868) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 3.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01207 ± 5.13842e-05 (W 0.000116697) | 0.01174 ± 2e-05 (W 0.000192365) | 0.068658 ± 0.000555068 (W 0.00165717) | · | 🔵 colmat 5.69× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.024339 ± 0.000131341 (W 0.00016947) | 0.024229 ± 0.000250599 (W 0.000218128) | 0.049829 ± 0.000749714 (W 0.00228482) | · | 🔵 colmat 2.05× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.024579 ± 3.51188e-05 (W 0.000100276) | 0.02439 ± 7.51465e-05 (W 0.000102323) | 0.122906 ± 0.000636632 (W 0.00406933) | · | 🔵 colmat 5.00× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.043469 ± 0.0001367 (W 0.000300117) | 0.042239 ± 6.40859e-05 (W 0.000259429) | 0.184095 ± 0.00225884 (W 0.0023707) | · | 🔵 colmat 4.24× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.042778 ± 0.000413872 (W 0.00031619) | 0.042369 ± 0.00016563 (W 0.000228581) | 0.29981 ± 0.00307573 (W 0.00733812) | · | 🔵 colmat 7.01× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.240152 ± 0.000232881 (W 0.00178932) | 0.239643 ± 0.000691911 (W 0.00203034) | 0.962909 ± 0.00474545 (W 0.00637719) | · | 🔵 colmat 4.01× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.239502 ± 0.00241001 (W 0.000954185) | 0.242162 ± 0.000789424 (W 0.00110275) | 1.23155 ± 0.00383658 (W 0.0114544) | · | 🔵 colmat 5.14× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.61979 ± 0.00461099 (W 0.00382927) | 1.85251 ± 0.0407925 (W 0.00365893) | 7.98004 ± 0.170971 (W 0.0207778) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 4.93× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.66433 ± 0.0132453 (W 0.00426005) | 1.85461 ± 0.0445717 (W 0.00505801) | 8.47164 ± 0.0280384 (W 0.0172237) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 5.09× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.105426 ± 0.00198028 (W 0.00161903) | 0.096257 ± 0.000129526 (W 0.000576776) | 0.195983 ± 0.00380228 (W 0.00455793) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.86× faster than `lapack-aocl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.105377 ± 0.00043589 (W 0.00143729) | 0.103506 ± 0.00467425 (W 0.00151429) | 0.340989 ± 0.00566236 (W 0.00398884) | · | 🔵 colmat 3.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.44624 ± 0.0254567 (W 0.00708838) | 4.38713 ± 0.0319311 (W 0.006681) | 6.46458 ± 0.57943 (W 0.0253978) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.42739 ± 0.00929539 (W 0.00452038) | 4.41738 ± 0.0310605 (W 0.0197168) | 7.97823 ± 0.574967 (W 0.0254196) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00969 ± 5.68624e-05 (W 7.14857e-05) | 0.006909 ± 2.00083e-05 (W 2.59673e-05) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01104 ± 1.1547e-05 (W 0.000122009) | 0.007409 ± 5.45619e-05 (W 3.68822e-05) | - | 🔴 colmat 1.49× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.037599 ± 0.000698577 (W 0.000775869) | 0.031569 ± 7.57188e-05 (W 0.000152053) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039199 ± 0.000157608 (W 0.000229883) | 0.030589 ± 0.000147309 (W 9.19848e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.078947 ± 0.00131759 (W 0.000897758) | 0.079937 ± 0.000174319 (W 0.000449106) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.118796 ± 0.00028006 (W 0.00104485) | 0.076087 ± 0.00149931 (W 0.00194744) | - | 🔴 colmat 1.56× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.133555 ± 0.000485325 (W 0.000979515) | 0.368169 ± 0.00348979 (W 0.00362756) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.218483 ± 0.000810267 (W 0.00137626) | 0.181404 ± 0.00176469 (W 0.00277518) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.491785 ± 0.00165442 (W 0.00192124) | 2.73075 ± 0.0672096 (W 0.0764336) | - | 🔵 colmat 5.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.907549 ± 0.00445379 (W 0.00206945) | 1.04896 ± 0.0194772 (W 0.00792185) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.18162 ± 0.000812884 (W 0.00265518) | 11.04 ± 0.233622 (W 0.316535) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.77984 ± 0.0147682 (W 0.00539978) | 5.02622 ± 0.0626171 (W 0.0700991) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.34927 ± 0.000969248 (W 0.00169425) | 0.818801 ± 0.02984 (W 0.00992694) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.386749 ± 0.00133367 (W 0.00165799) | 0.454624 ± 0.00243407 (W 0.00165565) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.82727 ± 0.0029569 (W 0.0395982) | 41.7608 ± 0.0672037 (W 0.189556) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.2788 ± 0.0658239 (W 0.106533) | 17.3183 ± 0.0405896 (W 0.0212752) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.56512 ± 0.0256924 (W 0.0106691) | 40.5243 ± 0.0663856 (W 8.80415) | - | 🔵 colmat 8.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.37478 ± 0.201473 (W 0.0256169) | 13.189 ± 1.93171 (W 0.80973) | - | 🔵 colmat 1.57× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.162925 ± 0.00125946 (W 0.000681601) | 1.17548 ± 0.261366 (W 0.198723) | - | 🔵 colmat 7.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.2419 ± 0.00815276 (W 0.00139652) | 0.30714 ± 0.0209352 (W 0.0256391) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010019 ± 0.000110259 (W 6.79721e-05) | 0.00942 ± 5.95007e-05 (W 5.73524e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01309 ± 1.00167e-05 (W 6.28912e-05) | 0.01045 ± 5.1316e-05 (W 6.9139e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.066237 ± 0.000659265 (W 0.000328892) | 0.056448 ± 7.76745e-05 (W 0.000217187) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077008 ± 6.26126e-05 (W 0.000806586) | 0.060278 ± 9.29157e-05 (W 0.000274354) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.165685 ± 0.00158412 (W 0.00137401) | 0.173474 ± 0.000178979 (W 0.000990369) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.225212 ± 0.000526391 (W 0.00151941) | 0.175304 ± 0.000140119 (W 0.0010216) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.271952 ± 0.00176297 (W 0.00143121) | 0.525663 ± 0.00622916 (W 0.00474453) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.381257 ± 0.00278893 (W 0.00198628) | 0.509345 ± 0.00530832 (W 0.00502848) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.19236 ± 0.00492892 (W 0.00363581) | 4.2421 ± 0.0202891 (W 0.00667002) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.61063 ± 0.00544952 (W 0.00403674) | 4.17043 ± 0.120111 (W 0.00501995) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 6.65903 ± 0.0168081 (W 0.00960597) | 18.8581 ± 0.0513894 (W 0.0190764) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.30249 ± 0.0117859 (W 0.0141723) | 19.4402 ± 0.0351375 (W 0.292359) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.553615 ± 0.00116754 (W 0.00138015) | 1.80946 ± 0.0407087 (W 0.0118455) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.59721 ± 0.00249349 (W 0.00264257) | 1.19402 ± 0.00155612 (W 0.00177381) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 20.0879 ± 0.0212116 (W 0.0327312) | 55.707 ± 0.093625 (W 0.0732259) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.856 ± 0.119123 (W 0.0665909) | 34.1392 ± 0.0574249 (W 0.0208535) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 18.1074 ± 0.0529342 (W 0.0143642) | 20.8899 ± 0.076097 (W 0.0308264) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 23.9572 ± 0.286788 (W 0.032749) | 44.6003 ± 3.78682 (W 0.0815119) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.424838 ± 0.00258917 (W 0.00197046) | 1.07906 ± 0.00168296 (W 0.00137263) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.640061 ± 0.00683576 (W 0.00177322) | 1.69628 ± 0.0940973 (W 0.00788419) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.004 ± 7.93725e-05 (W 1.9601e-05) | 0.00684 ± 2e-05 (W 1.35351e-05) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0035 ± 7.54983e-05 (W 3.34664e-05) | 0.00349 ± 5.50757e-05 (W 3.39116e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01851 ± 0.0002105 (W 7.95758e-05) | 0.050278 ± 2.51661e-05 (W 0.00017415) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018039 ± 0.000276062 (W 0.000105249) | 0.02042 ± 0.000123249 (W 6.42666e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.043569 ± 0.000168622 (W 0.000196352) | 0.083757 ± 0.00114468 (W 0.0958492) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.043969 ± 0.000303447 (W 0.000115885) | 0.049968 ± 0.000869205 (W 0.000641966) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.076487 ± 0.000316255 (W 0.000295295) | 0.489774 ± 0.000873632 (W 0.0689358) | - | 🔵 colmat 6.40× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.084418 ± 0.000200799 (W 0.000268465) | 0.108107 ± 0.00201186 (W 0.00166387) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.267132 ± 0.00123618 (W 0.0015878) | 1.04299 ± 0.0773362 (W 0.0652121) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.30583 ± 0.00485865 (W 0.00105726) | 0.493765 ± 0.0035391 (W 0.00534614) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.0475 ± 0.00183286 (W 0.00197388) | 2.85292 ± 0.123857 (W 0.0627098) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.40761 ± 0.0251635 (W 0.0143542) | 2.14447 ± 0.0485373 (W 0.0305925) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00086 ± 1.1547e-05 (W 2.23607e-05) | 0.00071 ± 1.52753e-05 (W 1.51658e-05) | 0.00086 ± 5.7735e-06 (W 1.52381e-05) | 🔴 colmat 1.21× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00204 ± 0.000179258 (W 2.70185e-05) | 0.00176 ± 2e-05 (W 2.16795e-05) | 0.00182 ± 1e-05 (W 1.48324e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00357 ± 1.1547e-05 (W 4.16437e-05) | 0.00321 ± 5.50757e-05 (W 3.36155e-05) | 0.00304 ± 1.52753e-05 (W 2.1312e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00531 ± 1e-05 (W 2.65932e-05) | 0.00479 ± 3.05505e-05 (W 4.43757e-05) | 0.0045 ± 2.3094e-05 (W 2.17761e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01394 ± 0.000116762 (W 7.62384e-05) | 0.015319 ± 0.000177755 (W 4.82628e-05) | 0.013049 ± 0.000140607 (W 4.40829e-05) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.037208 ± 0.000337076 (W 0.000169057) | 0.041899 ± 0.0002004 (W 0.00031727) | 0.047838 ± 0.00109698 (W 0.000333257) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0098 ± 9.43416e-05 (W 2.86042e-05) | 0.007689 ± 0.0002045 (W 5.84055e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.012189 ± 5.50757e-06 (W 5.7064e-05) | 0.00835 ± 5.50757e-05 (W 5.56974e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.034079 ± 0.000180093 (W 0.00017855) | 0.033489 ± 0.000579983 (W 0.000217176) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040798 ± 0.000130104 (W 0.000688079) | 0.032369 ± 8.3865e-05 (W 9.79796e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068328 ± 0.000197536 (W 0.000533044) | 0.081678 ± 0.00035311 (W 0.000992442) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.081117 ± 0.000253812 (W 0.000344485) | 0.079587 ± 0.00103079 (W 0.00119081) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.113036 ± 0.000196927 (W 0.00035623) | 0.259322 ± 0.00218303 (W 0.00218417) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.140565 ± 0.000415428 (W 0.000286969) | 0.174264 ± 0.00180825 (W 0.00151904) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.473574 ± 0.00118684 (W 0.00227521) | 2.17015 ± 0.00936975 (W 0.0374629) | - | 🔵 colmat 4.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.565712 ± 0.00262373 (W 0.00233803) | 0.958387 ± 0.0153009 (W 0.0107359) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.12972 ± 0.00732137 (W 0.00489465) | 8.56723 ± 0.11565 (W 0.219454) | - | 🔵 colmat 4.02× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.79779 ± 0.0109314 (W 0.0101073) | 4.8289 ± 0.0584488 (W 0.064159) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024579 ± 9.29157e-05 (W 0.000149957) | 0.039089 ± 0.000229566 (W 0.000329782) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.059178 ± 0.000321299 (W 0.000196672) | 0.184394 ± 0.000942946 (W 0.00116762) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.180764 ± 0.000881438 (W 0.000697093) | 0.367567 ± 0.00045962 (W 0.00237058) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.285591 ± 0.0044167 (W 0.00141794) | 0.647407 ± 0.00235215 (W 0.00214505) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.916059 ± 0.00296085 (W 0.00169137) | 3.22722 ± 0.0234581 (W 0.00813113) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.40464 ± 0.00612978 (W 0.00749885) | 13.4226 ± 0.0339682 (W 0.0703371) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.648195 ± 0.00118426 (W 0.00315225) | 2.43377 ± 0.072843 (W 0.0436467) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 14.2293 ± 0.0569848 (W 0.0483777) | 80.407 ± 0.0772532 (W 0.633403) | - | 🔵 colmat 5.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 11.9327 ± 0.2657 (W 0.027474) | 12.4573 ± 0.296277 (W 0.00992319) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.533243 ± 0.00229815 (W 0.00358778) | 0.59218 ± 0.00222546 (W 0.00483417) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.045759 ± 0.00035689 (W 0.000252324) | 0.060478 ± 0.000290918 (W 0.000333122) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024739 ± 9.55528e-05 (W 8.6771e-05) | 0.054148 ± 0.000384877 (W 0.000264857) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.102087 ± 0.00155217 (W 0.000194652) | 0.245861 ± 0.001646 (W 0.000723036) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.104776 ± 0.00161939 (W 0.000488367) | 0.211853 ± 0.00198155 (W 0.00245758) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.265921 ± 0.000672012 (W 0.0017442) | 0.469414 ± 0.00272081 (W 0.0018453) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.335139 ± 0.000688673 (W 0.00313378) | 0.429536 ± 0.00366453 (W 0.00448204) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.445397 ± 1.50997e-05 (W 0.00145208) | 0.831352 ± 0.0011244 (W 0.00357071) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.57475 ± 0.00591067 (W 0.00220191) | 0.725715 ± 0.00203235 (W 0.0028695) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.54074 ± 0.0102235 (W 0.0107749) | 3.84265 ± 0.108413 (W 0.0108346) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.16344 ± 0.00661798 (W 0.00616232) | 3.01832 ± 0.0166773 (W 0.00455643) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.97022 ± 0.0313909 (W 0.00916083) | 18.404 ± 0.577006 (W 0.0396682) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.713 ± 0.0245625 (W 0.00780491) | 13.4888 ± 0.0298256 (W 0.023631) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.916354 ± 0.003015 (W 0.00295352) | 2.6801 ± 0.0278386 (W 0.0383896) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.33741 ± 0.00153978 (W 0.00324097) | 1.67321 ± 0.0198801 (W 0.0271144) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 33.0972 ± 0.363933 (W 0.452663) | 94.4996 ± 0.396095 (W 0.430445) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 37.4885 ± 0.0665273 (W 0.0961244) | 50.3346 ± 4.46124 (W 0.31747) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 12.6975 ± 0.303301 (W 0.0248533) | 12.9985 ± 0.273859 (W 0.0166504) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 13.7997 ± 0.175809 (W 0.0467465) | 15.597 ± 0.0171179 (W 0.0198601) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.57123 ± 0.0034599 (W 0.00390808) | 0.63635 ± 0.00191398 (W 0.00336492) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.47189 ± 0.00184215 (W 0.00146766) | 0.570203 ± 0.00242253 (W 0.00313016) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049988 ± 0.000290741 (W 3.54302e-05) | 0.106817 ± 0.000141905 (W 0.000120055) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.050238 ± 0.000259808 (W 8.2117e-05) | 0.106936 ± 0.000335012 (W 0.000161741) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.218903 ± 0.00106719 (W 0.000919785) | 0.427126 ± 0.000851587 (W 0.00125272) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.218662 ± 0.000646991 (W 0.000641553) | 0.427196 ± 0.00239177 (W 0.00100396) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.528932 ± 8.7409e-05 (W 0.002368) | 0.988946 ± 0.00292411 (W 0.000654428) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.530112 ± 0.000143643 (W 0.00137304) | 0.991016 ± 0.00265041 (W 0.00743549) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.02652 ± 0.00457269 (W 0.0052707) | 1.95435 ± 0.00188676 (W 0.00326448) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.0334 ± 0.00598541 (W 0.00629113) | 1.96305 ± 0.000922601 (W 0.00252995) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.96022 ± 0.0282946 (W 0.0312715) | 10.8242 ± 0.0555489 (W 0.0189903) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 4.99407 ± 0.0337393 (W 0.0255687) | 10.9255 ± 0.101009 (W 0.00679009) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 25.4137 ± 0.736193 (W 0.0794386) | 39.8324 ± 0.818508 (W 0.287241) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 24.3143 ± 0.617409 (W 0.295994) | 39.97 ± 0.950362 (W 0.497588) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.969782 ± 0.00318235 (W 0.00355632) | 1.4639 ± 0.00931723 (W 0.00309278) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.977468 ± 0.00442592 (W 0.00210506) | 1.45357 ± 0.00280343 (W 0.00285291) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.7091 ± 0.0333352 (W 0.0283975) | 39.3395 ± 2.5034 (W 0.0638696) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 27.7562 ± 0.112394 (W 0.0302811) | 39.1382 ± 0.0949762 (W 0.0462077) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 19.0411 ± 0.0259515 (W 0.0451421) | 30.1726 ± 0.0602755 (W 0.0294342) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 19.0567 ± 0.0163236 (W 0.0347105) | 30.2155 ± 0.0702558 (W 0.0310164) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.909023 ± 0.00130797 (W 0.00206593) | 1.39282 ± 0.00355222 (W 0.00643756) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.910654 ± 0.00362898 (W 0.00294365) | 1.38791 ± 0.000943928 (W 0.00514102) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.125896 ± 0.00017706 (W 0.000911816) | 0.154934 ± 0.000141529 (W 0.000788389) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.127395 ± 0.000452869 (W 0.000764043) | 0.155285 ± 0.00737054 (W 0.000883321) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.434735 ± 0.00410936 (W 0.00123555) | 0.737085 ± 0.00117473 (W 0.00132743) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.436385 ± 0.000828002 (W 0.00205943) | 0.736856 ± 0.000384105 (W 0.00121646) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.919299 ± 0.0026005 (W 0.00405557) | 1.78346 ± 0.000429349 (W 0.00437362) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.925578 ± 0.00622188 (W 0.00216524) | 1.78784 ± 0.00192121 (W 0.00235641) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.69297 ± 0.00822818 (W 0.00526737) | 2.55182 ± 0.00344564 (W 0.00309377) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.70475 ± 0.00684063 (W 0.00527281) | 2.5522 ± 0.00688314 (W 0.0110998) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.4924 ± 0.0449349 (W 0.0233458) | 13.4123 ± 0.0109373 (W 0.0243384) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.5295 ± 0.0243499 (W 0.0139863) | 13.5875 ± 0.0513894 (W 0.0374242) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 38.1137 ± 0.275485 (W 0.39776) | 52.7423 ± 0.859136 (W 0.29642) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 38.4979 ± 0.0206892 (W 0.0840814) | 52.9518 ± 0.08029 (W 0.385802) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.41266 ± 0.00445622 (W 0.00306161) | 2.08015 ± 0.00465239 (W 0.00912276) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.42522 ± 0.00292984 (W 0.00444809) | 2.12143 ± 0.0185937 (W 0.00550062) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 43.8994 ± 0.0331471 (W 0.0344427) | 55.7662 ± 0.135707 (W 0.0508785) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 44.1179 ± 0.0943335 (W 0.056018) | 56.1289 ± 0.0594043 (W 0.0615291) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 35.6387 ± 0.0298347 (W 0.0358418) | 47.3712 ± 0.0505898 (W 0.028692) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 35.7036 ± 0.0716881 (W 0.032937) | 47.5492 ± 0.0918912 (W 0.0345518) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.36902 ± 0.00537997 (W 0.00321721) | 2.03822 ± 0.00650605 (W 0.00502964) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.38591 ± 0.00684602 (W 0.00380646) | 2.04947 ± 0.0127732 (W 0.00291038) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052328 ± 0.000323471 (W 0.000144925) | 0.093697 ± 0.000427676 (W 0.000138102) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052688 ± 0.000111505 (W 0.000149058) | 0.093757 ± 0.000361156 (W 0.000353143) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.167464 ± 0.000894001 (W 0.00105924) | 0.394656 ± 0.00071333 (W 0.00109722) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.167394 ± 0.000353883 (W 0.00154227) | 0.395726 ± 0.000300017 (W 0.00127874) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.347598 ± 0.00135242 (W 0.00150255) | 0.923079 ± 0.00169009 (W 0.00132997) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.351498 ± 0.00109919 (W 0.00196317) | 0.927839 ± 0.0015165 (W 0.00271873) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.603209 ± 0.00410983 (W 0.00226764) | 1.81138 ± 0.00218007 (W 0.00167183) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.608422 ± 0.00136031 (W 0.00186536) | 1.80918 ± 0.000534461 (W 0.00207024) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.4528 ± 0.00166056 (W 0.00476685) | 7.03809 ± 0.0204262 (W 0.00521496) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.47056 ± 0.00644544 (W 0.00821197) | 7.12316 ± 0.0569504 (W 0.00812643) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.3094 ± 0.0153836 (W 0.00882086) | 26.9323 ± 0.0416194 (W 0.0151947) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 13.4344 ± 0.0173797 (W 0.0132964) | 27.1137 ± 0.0580008 (W 0.387372) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.408186 ± 0.00110585 (W 0.00113157) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.1964 ± 0.000745326 (W 0.00332874) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.69978 ± 0.0140299 (W 0.00436786) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.2226 ± 0.0150769 (W 0.0133918) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 46.7082 ± 0.256631 (W 0.0658627) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 191.855 ± 1.30648 (W 0.187104) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00952 ± 2e-05 (W 7.06916e-05) | 0.013809 ± 5.50757e-06 (W 8.35602e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00961 ± 2.3094e-05 (W 0.000244412) | 0.01384 ± 3.05505e-05 (W 8.8713e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.036869 ± 0.000377097 (W 0.000337242) | 0.035779 ± 0.000221814 (W 0.000125257) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.036429 ± 0.000258423 (W 0.000159679) | 0.036459 ± 0.000203634 (W 0.000178615) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.076868 ± 0.000267359 (W 0.000775451) | 0.078292 ± 0.000154029 (W 0.000291342) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.077077 ± 0.000390224 (W 0.000920007) | 0.079027 ± 0.00048205 (W 0.000395107) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.124697 ± 0.000365591 (W 0.000899786) | 0.124417 ± 0.000517653 (W 0.00101377) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.124996 ± 0.000816884 (W 0.000960405) | 0.124136 ± 0.00072 (W 0.000306531) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.781593 ± 0.00725347 (W 0.00361236) | 0.788836 ± 0.00421664 (W 0.0020956) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.782717 ± 0.00826602 (W 0.00203122) | 0.785977 ± 0.00803301 (W 0.00168196) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.34356 ± 0.104595 (W 0.00329546) | 5.29071 ± 0.00927954 (W 0.0231186) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.33211 ± 0.119571 (W 0.00857389) | 5.29652 ± 0.158374 (W 0.00583553) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.213553 ± 0.000300361 (W 0.00173389) | 0.228592 ± 0.000962468 (W 0.00208826) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.214212 ± 0.00108964 (W 0.000925273) | 0.227722 ± 0.000207464 (W 0.00154539) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.9377 ± 0.156042 (W 0.157605) | 13.2133 ± 0.0638201 (W 0.076174) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.8981 ± 0.053994 (W 0.0801346) | 13.2989 ± 0.0170686 (W 0.066362) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008499 ± 0.00011682 (W 6.84639e-05) | 0.006489 ± 5.45008e-05 (W 2.94822e-05) | 0.00445 ± 1.52753e-05 (W 3.22211e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.91× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00976 ± 4.6188e-05 (W 7.41707e-05) | 0.00749 ± 3.15753e-05 (W 5.67292e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030809 ± 4.93288e-05 (W 0.000226009) | 0.026219 ± 2.64575e-05 (W 5.09902e-05) | 0.022309 ± 0.000106927 (W 0.000181269) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.38× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034609 ± 0.000419404 (W 0.000293649) | 0.029489 ± 0.000115902 (W 4.97996e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062268 ± 0.000365923 (W 0.000342272) | 0.068448 ± 0.000752861 (W 0.000888053) | 0.050798 ± 0.000245832 (W 0.00033844) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107976 ± 0.00131362 (W 0.00111546) | 0.073888 ± 0.00143099 (W 0.00124647) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.111127 ± 0.00124263 (W 0.000926164) | 0.145895 ± 0.00142088 (W 0.00332247) | 0.071957 ± 0.000876858 (W 0.00109351) | 🔵 colmat 1.31× faster than `faer` | 🔴 colmat 1.54× slower than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.202323 ± 0.00131614 (W 0.00114985) | 0.159945 ± 0.0022006 (W 0.00270642) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.429826 ± 0.000375868 (W 0.00266466) | 0.711748 ± 0.0110689 (W 0.0115878) | 0.534974 ± 0.00154346 (W 0.00342064) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.831144 ± 0.00424332 (W 0.00150722) | 0.770826 ± 0.00352621 (W 0.00786106) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.97276 ± 0.00454418 (W 0.00314008) | 3.04468 ± 0.0312977 (W 0.0598016) | 3.04745 ± 0.0122065 (W 0.00888467) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 3.45603 ± 0.00839008 (W 0.00468715) | 3.13908 ± 0.0655697 (W 0.083238) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.280982 ± 0.000725386 (W 0.00208316) | 0.355928 ± 0.00342926 (W 0.00212469) | 0.29827 ± 0.000207897 (W 0.00204346) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.322001 ± 0.00299258 (W 0.00204069) | 0.388547 ± 0.000178124 (W 0.00245481) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.26785 ± 0.0243279 (W 0.0205853) | 7.77423 ± 0.0204338 (W 0.0154609) | 6.39267 ± 0.0401541 (W 0.0121307) | 🔵 colmat 1.24× faster than `faer` | · |  |
| `lu/4096x256/b1 [api-inclusive]` | 6.83733 ± 0.0166048 (W 0.0138958) | 8.35137 ± 0.0177641 (W 0.0154652) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.49682 ± 0.0189636 (W 0.00577627) | 7.74593 ± 0.714237 (W 0.712073) | 12.0496 ± 0.00661575 (W 0.0135063) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.99897 ± 0.00680337 (W 0.00586092) | 8.02634 ± 0.354597 (W 0.856001) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.137585 ± 0.000349481 (W 0.00121889) | 0.184895 ± 0.0221334 (W 0.0219205) | 0.128875 ± 0.000427563 (W 0.00163113) | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.92 of the difference) | 🔴 colmat 1.07× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.166465 ± 0.000249717 (W 0.00153571) | 0.185674 ± 0.0163899 (W 0.021568) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01026 ± 5.50757e-05 (W 2.5499e-05) | 0.009419 ± 2.0664e-05 (W 4.57854e-05) | 0.111356 ± 0.00170858 (W 0.00116133) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 10.85× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01172 ± 7.05006e-05 (W 7.04436e-05) | 0.01047 ± 0.000100167 (W 5.53191e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.067978 ± 0.000226789 (W 0.00035552) | 0.056118 ± 0.000222785 (W 0.000160406) | 1.82527 ± 0.00131211 (W 0.00795314) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 26.85× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071628 ± 0.00034 (W 0.000183511) | 0.058918 ± 0.000177858 (W 0.00111246) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.167455 ± 0.000521786 (W 0.00149798) | 0.173664 ± 0.00010116 (W 0.000854705) | 6.26578 ± 0.00963212 (W 0.00712514) | · | 🔵 colmat 37.42× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.212933 ± 0.00135293 (W 0.00161334) | 0.173664 ± 0.000279344 (W 0.000757377) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.278541 ± 0.00227394 (W 0.00150037) | 0.493964 ± 0.00320273 (W 0.00348287) | 14.8118 ± 0.0412456 (W 0.024084) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 53.18× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.359909 ± 0.00352174 (W 0.00285274) | 0.490403 ± 0.0025515 (W 0.00497875) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.19186 ± 0.00691192 (W 0.00135035) | 3.94747 ± 0.0311188 (W 0.00169553) | 117.739 ± 0.740372 (W 0.0423267) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 98.79× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.52612 ± 0.00603828 (W 0.0030248) | 3.84012 ± 0.00437175 (W 0.00422879) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 6.98436 ± 0.0464284 (W 0.00746764) | 17.3006 ± 0.0360897 (W 0.015652) | 971.44 ± 6.98368 (W 1.82823) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 139.09× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.98127 ± 0.0148418 (W 0.00857227) | 16.338 ± 0.0663928 (W 0.0315665) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.491406 ± 0.00389293 (W 0.00230887) | 1.13092 ± 0.00272884 (W 0.00170269) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.529321 ± 0.00262379 (W 0.00203348) | 1.11643 ± 0.00224119 (W 0.00160265) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.1198 ± 0.0876502 (W 0.0126017) | 21.3522 ± 0.019312 (W 0.0261317) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.8901 ± 0.0196881 (W 0.0190479) | 20.8265 ± 0.0284495 (W 0.0168788) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 23.2908 ± 0.341014 (W 0.0461283) | 41.2662 ± 0.0521435 (W 0.0712737) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 21.2098 ± 0.10047 (W 0.0252454) | 39.2533 ± 0.0824962 (W 0.0696951) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.581374 ± 0.0013911 (W 0.00258302) | 1.5482 ± 0.021942 (W 0.00604439) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.556064 ± 0.00112263 (W 0.0014819) | 1.50047 ± 0.00404683 (W 0.00574295) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00285 ± 6.4291e-05 (W 3.64692e-05) | 0.00303 ± 5.7735e-06 (W 1.73205e-05) | 0.029189 ± 0.000180093 (W 6.02495e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.67 of the difference) | 🔵 colmat 10.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00344 ± 0.000102144 (W 2.97691e-05) | 0.00349 ± 5.7735e-06 (W 4.08656e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01557 ± 0.000205013 (W 8.38588e-05) | 0.018599 ± 0.00013191 (W 3.87724e-05) | 0.060468 ± 0.000367151 (W 0.00167613) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.88× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017909 ± 0.000262584 (W 0.000119626) | 0.02006 ± 5.50757e-05 (W 6.79205e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.037959 ± 0.00024173 (W 0.000128094) | 0.045069 ± 0.000142011 (W 0.000696114) | 0.094407 ± 0.000150997 (W 0.00145283) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043808 ± 0.000271423 (W 0.000200749) | 0.049749 ± 0.000243476 (W 0.000580521) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.065838 ± 0.000137477 (W 0.000174792) | 0.089317 ± 0.00117926 (W 0.00202956) | 0.132756 ± 0.00181605 (W 0.00272257) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.076587 ± 0.00016544 (W 0.000216382) | 0.097277 ± 0.000347898 (W 0.00196763) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.235322 ± 0.00143377 (W 0.00115026) | 0.354368 ± 0.00479213 (W 0.00490798) | 0.374448 ± 0.00410813 (W 0.00251657) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.272961 ± 0.000718919 (W 0.00118145) | 0.405676 ± 0.0022946 (W 0.00542879) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.956187 ± 0.00173386 (W 0.00218153) | 1.26723 ± 0.043694 (W 0.0438935) | 1.25148 ± 0.00258414 (W 0.00712193) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.26339 ± 0.00282917 (W 0.0214113) | 1.4066 ± 0.0101661 (W 0.051949) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0009 ± 1.1547e-05 (W 1.73205e-05) | 0.00084 ± 5.7735e-06 (W 1.22474e-05) | 0.0008 ± 2.64575e-05 (W 2.68328e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00216 ± 1.52753e-05 (W 3.39116e-05) | 0.00205 ± 1.57162e-05 (W 1.63463e-05) | 0.001659 ± 5.50757e-06 (W 1.67332e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00379 ± 5.7735e-06 (W 3.72183e-05) | 0.00358 ± 2.58908e-05 (W 2.28035e-05) | 0.0028 ± 1.52753e-05 (W 2.34521e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00562 ± 1.52753e-05 (W 3.66497e-05) | 0.00511 ± 1.52753e-05 (W 4.48687e-05) | 0.004269 ± 2.91605e-05 (W 3.9105e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.32× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.019069 ± 0.000370595 (W 0.000638399) | 0.017109 ± 0.000114849 (W 7.56062e-05) | 0.013279 ± 0.000173494 (W 0.000109856) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.049198 ± 0.00112579 (W 0.00218321) | 0.043068 ± 0.000591817 (W 0.000204383) | 0.050879 ± 0.000130001 (W 0.000286406) | 🔴 colmat 1.14× slower than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009309 ± 6.12127e-05 (W 3.90167e-05) | 0.00709 ± 0.00017673 (W 4.93781e-05) | 0.00507 ± 8.02081e-05 (W 3.45282e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.84× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010619 ± 5.0797e-05 (W 5.27475e-05) | 0.008279 ± 5.82266e-05 (W 4.19082e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031869 ± 0.00016563 (W 0.000197914) | 0.027699 ± 0.000860484 (W 9.52365e-05) | 0.021769 ± 0.000229566 (W 0.000139224) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.46× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.035599 ± 0.000193477 (W 0.000578658) | 0.031099 ± 2.88675e-05 (W 5.33854e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062168 ± 0.000305669 (W 0.000447373) | 0.070898 ± 0.000836475 (W 0.000948163) | 0.043838 ± 0.000775816 (W 0.00063216) | 🔵 colmat 1.14× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.107856 ± 0.000444882 (W 0.00166599) | 0.076368 ± 0.0012471 (W 0.00186683) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.109996 ± 0.000707086 (W 0.000417552) | 0.141535 ± 0.00157327 (W 0.00246414) | 0.066077 ± 0.00126853 (W 0.000246252) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.66× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.120456 ± 0.000917406 (W 0.000338736) | 0.152475 ± 0.000912858 (W 0.00142623) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.415156 ± 0.000754271 (W 0.00230111) | 0.63901 ± 0.00871758 (W 0.00990297) | 0.358428 ± 0.000710507 (W 0.0019703) | 🔵 colmat 1.54× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.494832 ± 0.00468011 (W 0.0014445) | 0.690007 ± 0.00747199 (W 0.0120479) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.93769 ± 0.00708194 (W 0.00256234) | 2.86325 ± 0.0508249 (W 0.0514273) | 2.10132 ± 0.00203306 (W 0.00295147) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 3.42981 ± 0.0176395 (W 0.00547483) | 3.05645 ± 0.0326494 (W 0.0463932) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00987 ± 0.000323358 (W 3.79513e-05) | 0.031059 ± 0.000160104 (W 0.000410305) | 0.01287 ± 8.08723e-05 (W 6.11253e-05) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051538 ± 0.00081304 (W 7.58696e-05) | 0.133536 ± 0.000135574 (W 0.00132548) | 0.061028 ± 0.000222336 (W 0.000142197) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.165524 ± 0.000338093 (W 0.00111185) | 0.267461 ± 0.00166049 (W 0.00104965) | 0.172434 ± 0.00111195 (W 0.000560986) | 🔵 colmat 1.62× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.267061 ± 0.00047786 (W 0.00179518) | 0.410056 ± 0.00579017 (W 0.00199747) | 0.374458 ± 0.00127873 (W 0.00194275) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.853821 ± 0.00693671 (W 0.00169221) | 1.43717 ± 0.00354413 (W 0.0042085) | 1.84401 ± 0.0241425 (W 0.00679308) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 4.20959 ± 0.00485085 (W 0.0116554) | 5.16642 ± 0.0252828 (W 0.0121722) | 8.38686 ± 0.0345878 (W 0.0252101) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.597453 ± 0.000949034 (W 0.00194039) | 0.906979 ± 0.00752032 (W 0.00264507) | 0.842546 ± 0.00997249 (W 0.00358264) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 12.466 ± 0.00660421 (W 0.0180368) | 18.8574 ± 0.441116 (W 0.0154511) | 34.1127 ± 0.376477 (W 0.336799) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.53067 ± 0.0381682 (W 0.0246331) | 9.64267 ± 0.0150051 (W 0.0136903) | 47.9356 ± 0.280846 (W 0.0546923) | · | 🔵 colmat 5.03× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.33137 ± 0.00109513 (W 0.000838135) | 0.36132 ± 0.00138999 (W 0.00204481) | 1.24496 ± 0.0288292 (W 0.00351533) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.76× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021119 ± 6.55515e-05 (W 2.30478e-05) | 0.052798 ± 0.000683837 (W 0.000571104) | 0.024579 ± 0.000240069 (W 8.99122e-05) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023269 ± 0.000645892 (W 0.000133309) | 0.054179 ± 0.000184762 (W 0.000531977) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.093797 ± 0.000536687 (W 0.000471751) | 0.189894 ± 0.00208885 (W 0.000624467) | 0.159255 ± 0.000306159 (W 0.00124862) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.099887 ± 0.000357529 (W 0.000328448) | 0.210293 ± 0.000463573 (W 0.00217322) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.244532 ± 0.00138264 (W 0.00145489) | 0.358568 ± 0.00247079 (W 0.00221148) | 0.341668 ± 0.00105713 (W 0.00378872) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.324419 ± 0.000783986 (W 0.00182201) | 0.427435 ± 0.00214157 (W 0.00167737) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.410398 ± 0.00434176 (W 0.00170679) | 0.573251 ± 0.000525635 (W 0.00222683) | 0.662957 ± 0.00178298 (W 0.00237265) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.553523 ± 0.00374585 (W 0.00260838) | 0.708156 ± 0.00164862 (W 0.00233221) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.44542 ± 0.00280584 (W 0.00187499) | 2.05397 ± 0.00773691 (W 0.00417492) | 3.26857 ± 0.00551259 (W 0.0105366) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.08742 ± 0.00644427 (W 0.00340272) | 2.68405 ± 0.0073595 (W 0.00536027) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.07524 ± 0.0120331 (W 0.00967379) | 9.12203 ± 0.0510877 (W 0.0100282) | 15.3076 ± 0.0154533 (W 0.0305056) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 10.4221 ± 0.0386856 (W 0.0115448) | 11.6218 ± 0.0583147 (W 0.0159218) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.863875 ± 0.000854392 (W 0.00209134) | 1.17237 ± 0.00326607 (W 0.00563967) | 1.50943 ± 0.0116399 (W 0.00904193) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.26231 ± 0.00324038 (W 0.00376719) | 1.5967 ± 0.026717 (W 0.0259376) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 26.6832 ± 0.13061 (W 0.0252655) | 32.551 ± 0.0682854 (W 0.0235689) | 57.2587 ± 0.508341 (W 0.329751) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 34.2232 ± 0.177334 (W 0.102625) | 41.8353 ± 0.276138 (W 0.147796) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.1284 ± 0.0357397 (W 0.0213649) | 10.3176 ± 0.0500294 (W 0.0275102) | 49.3537 ± 0.34882 (W 0.0777645) | · | 🔵 colmat 4.87× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.5266 ± 0.0598409 (W 0.0251706) | 10.8072 ± 0.0433178 (W 0.0245135) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.365659 ± 0.000859611 (W 0.0015833) | 0.407448 ± 0.00174833 (W 0.00164292) | 1.33245 ± 0.018304 (W 0.00484962) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 3.64× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.39815 ± 0.000336384 (W 0.00147336) | 0.445877 ± 0.00063237 (W 0.00165391) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050538 ± 0.000175015 (W 7.51552e-05) | 0.105117 ± 0.000238132 (W 6.61158e-05) | 0.063938 ± 0.000172975 (W 0.000210521) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050728 ± 0.000179536 (W 7.728e-05) | 0.105516 ± 0.000354791 (W 9.0351e-05) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.216812 ± 0.00059569 (W 0.000718184) | 0.409866 ± 0.000304467 (W 0.00110546) | 0.231052 ± 0.00385959 (W 0.00139767) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.217812 ± 0.000179862 (W 0.000931644) | 0.410916 ± 0.0014901 (W 0.00116988) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.530042 ± 0.00238664 (W 0.00191597) | 0.970797 ± 0.00214752 (W 0.00115526) | 0.566871 ± 0.00671826 (W 0.00146925) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.529332 ± 0.00110369 (W 0.00124969) | 0.971548 ± 0.00227375 (W 0.000650801) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.02035 ± 0.00763171 (W 0.00466905) | 1.93191 ± 0.000885747 (W 0.00370364) | 1.15579 ± 0.00219095 (W 0.00239326) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.02465 ± 0.00916281 (W 0.00557413) | 1.9356 ± 0.00239392 (W 0.00435891) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.722 ± 0.0100147 (W 0.0268847) | 10.4077 ± 0.0929564 (W 0.0141988) | 6.82466 ± 0.0708304 (W 0.0149535) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 4.74806 ± 0.00759927 (W 0.018397) | 10.4669 ± 0.06292 (W 0.00878726) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.2082 ± 0.0837031 (W 0.118422) | 38.0697 ± 0.341863 (W 0.0828872) | 33.7104 ± 0.110681 (W 0.170955) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 22.2309 ± 0.0329169 (W 0.0639378) | 37.6719 ± 0.0539334 (W 0.159588) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.916475 ± 0.000170462 (W 0.00244014) | 1.40249 ± 0.00531655 (W 0.00343147) | 1.17719 ± 0.00804123 (W 0.0046776) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.923067 ± 0.00250938 (W 0.00306191) | 1.40142 ± 0.00456694 (W 0.0056476) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 19.0106 ± 0.0174424 (W 0.0189281) | 30.1174 ± 0.0556946 (W 0.0220188) | 42.9048 ± 0.564052 (W 0.066642) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 19.0351 ± 0.00730752 (W 0.0413721) | 30.1474 ± 0.0601684 (W 0.030763) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.7877 ± 0.0911823 (W 0.0691392) | 38.9369 ± 0.0543546 (W 0.0369947) | 128.148 ± 0.393861 (W 0.150313) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 4.61× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.7011 ± 0.10146 (W 0.0583784) | 38.9693 ± 0.0726684 (W 0.0665417) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.97066 ± 0.00276572 (W 0.00137122) | 1.46517 ± 0.00788367 (W 0.00431579) | 2.42927 ± 0.0564035 (W 0.0064462) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.972932 ± 0.00185642 (W 0.00205738) | 1.456 ± 0.00241335 (W 0.00268596) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.124786 ± 0.000393107 (W 0.000150934) | 0.154495 ± 0.00129526 (W 0.000212276) | 0.137516 ± 0.0004105 (W 0.000570194) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.130485 ± 0.00533932 (W 0.00112438) | 0.153724 ± 0.000230695 (W 0.000350102) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.432065 ± 0.000638402 (W 0.00137884) | 0.756244 ± 0.000887487 (W 0.00131787) | 0.538131 ± 0.000230515 (W 0.00123615) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.435735 ± 0.00189787 (W 0.001639) | 0.757534 ± 0.000751117 (W 0.00113239) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.914269 ± 0.002942 (W 0.00141266) | 1.75645 ± 0.000829691 (W 0.0019655) | 1.29402 ± 0.000905344 (W 0.00457775) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.921909 ± 0.00366759 (W 0.00266891) | 1.75931 ± 0.000393947 (W 0.0014746) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.67952 ± 0.000993369 (W 0.00657702) | 2.53822 ± 0.00544121 (W 0.00569762) | 2.34246 ± 0.00864044 (W 0.00701074) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.69164 ± 0.00777797 (W 0.00502591) | 2.54067 ± 0.00478382 (W 0.00564483) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.24223 ± 0.0161772 (W 0.0228031) | 12.9512 ± 0.103035 (W 0.0301037) | 12.0825 ± 0.135721 (W 0.0125398) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 7.24526 ± 0.0283489 (W 0.0236284) | 13.0805 ± 0.0473955 (W 0.0426152) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 35.2373 ± 0.125861 (W 0.137924) | 51.1077 ± 0.588284 (W 0.0901143) | 69.2347 ± 3.26929 (W 1.25378) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 35.407 ± 0.0166776 (W 0.086546) | 51.0184 ± 0.421604 (W 0.14207) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.34712 ± 0.00432676 (W 0.00287837) | 2.02106 ± 0.000284228 (W 0.00747377) | 2.42061 ± 0.0339757 (W 0.00527908) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.36237 ± 0.00335227 (W 0.00287491) | 2.03136 ± 0.00225058 (W 0.00586528) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 35.3009 ± 0.0443292 (W 0.0472948) | 47.0165 ± 0.0940941 (W 0.0575574) | 87.6421 ± 0.735102 (W 0.106028) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 35.5447 ± 0.026746 (W 0.0367767) | 47.3325 ± 0.0771435 (W 0.0603733) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 44.2207 ± 0.104743 (W 0.044725) | 56.2025 ± 0.187842 (W 0.0690791) | 241.185 ± 3.94017 (W 4.7869) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 5.45× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 44.3884 ± 0.0366746 (W 0.0464101) | 56.5442 ± 0.0356748 (W 0.0428343) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.4377 ± 0.00505788 (W 0.00561502) | 2.10927 ± 0.00223975 (W 0.00272137) | 4.92744 ± 0.0408498 (W 0.00618378) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 3.43× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.4439 ± 0.00517469 (W 0.00392774) | 2.12653 ± 0.00561514 (W 0.00384332) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052208 ± 0.000206108 (W 0.000107216) | 0.093207 ± 0.000202609 (W 0.000159374) | 0.098137 ± 0.000388562 (W 0.000951716) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.052888 ± 0.000164621 (W 0.000565538) | 0.094097 ± 0.000301054 (W 0.00074108) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.167404 ± 0.00088404 (W 0.000424465) | 0.394587 ± 0.000468757 (W 0.00106192) | 0.420396 ± 0.000512475 (W 0.0017347) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.167304 ± 0.000571839 (W 0.00035201) | 0.395226 ± 0.00136806 (W 0.00145325) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.347708 ± 0.00202012 (W 0.0020145) | 0.922669 ± 0.000724523 (W 0.00245419) | 1.0146 ± 0.00902551 (W 0.00251237) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.350468 ± 0.00125695 (W 0.00192486) | 0.925858 ± 0.00071419 (W 0.00123328) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.59421 ± 0.00262214 (W 0.00233414) | 1.80275 ± 0.00143861 (W 0.0015439) | 1.94803 ± 0.0069206 (W 0.00202474) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.598302 ± 0.00225477 (W 0.00164068) | 1.80134 ± 0.00167334 (W 0.00219066) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.41556 ± 0.00406121 (W 0.00387601) | 6.94798 ± 0.00985202 (W 0.0116262) | 10.6795 ± 0.130283 (W 0.00827325) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 4.42× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.42932 ± 0.0046973 (W 0.00982872) | 6.94538 ± 0.00827637 (W 0.0114198) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.1471 ± 0.0205783 (W 0.0106694) | 25.636 ± 0.208059 (W 0.031444) | 69.8578 ± 1.04272 (W 0.272661) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 5.31× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 13.2988 ± 0.00225646 (W 0.017899) | 25.8315 ± 0.0449915 (W 0.164595) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.409856 ± 0.00122075 (W 0.00165737) | - | 1.09328 ± 0.00951966 (W 0.000779175) | - | 🔵 colmat 2.67× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.18587 ± 0.00419028 (W 0.00177667) | - | 5.85116 ± 0.0159732 (W 0.0083893) | - | 🔵 colmat 2.68× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.87101 ± 0.0152931 (W 0.00878618) | - | 11.1433 ± 0.0329562 (W 0.0136432) | - | 🔵 colmat 1.90× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.2173 ± 0.0197651 (W 0.0168654) | - | 20.768 ± 0.0295837 (W 0.0235658) | - | 🔵 colmat 2.03× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 46.0593 ± 0.0630176 (W 0.0903739) | - | 70.8013 ± 0.403318 (W 0.110281) | - | 🔵 colmat 1.54× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 186.879 ± 0.59585 (W 0.315389) | - | 422.688 ± 3.21115 (W 0.8805) | - | 🔵 colmat 2.26× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.009609 ± 0.000127362 (W 0.000146725) | 0.013679 ± 3.08923e-05 (W 8.28873e-05) | 0.04259 ± 0.000476057 (W 0.00130156) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 4.43× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00974 ± 3.27159e-05 (W 0.000120416) | 0.01374 ± 4.16333e-05 (W 6.50707e-05) | 0.01111 ± 3.05505e-05 (W 4.54456e-05) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.036469 ± 0.000277755 (W 0.000204453) | 0.036159 ± 0.00022919 (W 0.000335559) | 0.079577 ± 0.000560933 (W 0.000813804) | · | 🔵 colmat 2.18× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.03629 ± 0.000482221 (W 0.000181814) | 0.036389 ± 8.03762e-05 (W 0.000247264) | 0.095277 ± 0.000713869 (W 0.00155149) | · | 🔵 colmat 2.63× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.075078 ± 0.000258543 (W 0.000502215) | 0.076727 ± 0.000155345 (W 0.000462726) | 0.119183 ± 0.00213062 (W 0.00108203) | · | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.074452 ± 0.000402464 (W 0.000160375) | 0.077277 ± 0.000203643 (W 0.000981259) | 0.167654 ± 0.00275093 (W 0.00419359) | · | 🔵 colmat 2.25× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.122136 ± 0.000407308 (W 0.000814555) | 0.122016 ± 0.000431915 (W 0.000750107) | 0.375259 ± 0.0110176 (W 0.00176963) | · | 🔵 colmat 3.07× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.122266 ± 0.00032187 (W 0.000695789) | 0.121676 ± 0.000510816 (W 0.0005942) | 0.285022 ± 0.00245909 (W 0.00322192) | · | 🔵 colmat 2.33× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.765485 ± 0.000888523 (W 0.0023751) | 0.772307 ± 0.00992047 (W 0.00268163) | 2.35495 ± 0.0207067 (W 0.00862173) | · | 🔵 colmat 3.08× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.765155 ± 0.00123257 (W 0.00246678) | 0.771467 ± 0.000360933 (W 0.00223434) | 1.42487 ± 0.0132799 (W 0.00602811) | · | 🔵 colmat 1.86× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.27771 ± 0.00311079 (W 0.00539894) | 5.25111 ± 0.00882317 (W 0.00495884) | 12.1078 ± 0.526871 (W 0.0158422) | · | 🔵 colmat 2.29× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.2785 ± 0.00170845 (W 0.0057161) | 5.24813 ± 0.00222523 (W 0.00392715) | 6.9269 ± 0.309853 (W 0.013533) | · | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.222153 ± 0.000566775 (W 0.00142422) | 0.261891 ± 0.00126305 (W 0.00152837) | 0.424006 ± 0.00307345 (W 0.00358739) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.223572 ± 0.000279446 (W 0.00101642) | 0.26302 ± 0.000581738 (W 0.00139933) | 0.643267 ± 0.0121448 (W 0.00545961) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.1876 ± 0.0232028 (W 0.0275814) | 15.2318 ± 0.200861 (W 0.0256881) | 15.5883 ± 0.760868 (W 0.0263528) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.1632 ± 0.0397051 (W 0.0198202) | 14.9208 ± 0.170124 (W 0.0195554) | 22.0845 ± 0.398978 (W 0.0419382) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00422 ± 0 (W 4.32435e-05) | 0.005059 ± 5.50757e-06 (W 2.78604e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00547 ± 8.14453e-05 (W 6.84105e-05) | 0.00477 ± 0.000109986 (W 8.52713e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01305 ± 4.50925e-05 (W 7.57384e-05) | 0.022929 ± 0.000408057 (W 0.000202554) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01729 ± 0.000104882 (W 0.00010462) | 0.016851 ± 6.84178e-05 (W 0.000417174) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.034939 ± 0.00043346 (W 0.00120765) | 0.057568 ± 0.000641737 (W 0.000446397) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036269 ± 0.000273839 (W 9.74844e-05) | 0.038609 ± 0.000130082 (W 0.00066301) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056698 ± 0.000690635 (W 0.0015165) | 0.116396 ± 0.000671044 (W 0.000598791) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059958 ± 0.000796074 (W 0.000488635) | 0.075778 ± 0.0010242 (W 0.00112571) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.184185 ± 0.000957056 (W 0.00177644) | 0.979738 ± 0.026898 (W 0.022433) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.29127 ± 0.000928914 (W 0.00187447) | 0.375028 ± 0.00207335 (W 0.00565181) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.715759 ± 0.00378121 (W 0.00316481) | 5.25782 ± 0.0663314 (W 0.189335) | - | 🔵 colmat 7.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.22308 ± 0.00380513 (W 0.00439998) | 1.89287 ± 0.0551236 (W 0.0267719) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.141235 ± 0.00110517 (W 0.00151531) | 0.503542 ± 0.0113056 (W 0.00347992) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161254 ± 0.000820053 (W 0.000742072) | 0.195564 ± 0.00244892 (W 0.00386134) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.12614 ± 0.00976108 (W 0.0113034) | 15.793 ± 0.00632961 (W 0.0143412) | - | 🔵 colmat 7.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.80579 ± 0.0219338 (W 0.0384756) | 4.86207 ± 0.0114081 (W 0.0312943) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.963379 ± 0.00385515 (W 0.00305408) | 22.5426 ± 5.50731 (W 5.07905) | - | 🔵 colmat 23.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.34095 ± 0.0499887 (W 0.0860386) | 14.8131 ± 4.61795 (W 0.398775) | - | 🔵 colmat 4.43× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.051229 ± 0.000353695 (W 0.000469004) | 1.08223 ± 0.261033 (W 0.20483) | - | 🔵 colmat 21.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126726 ± 0.000480555 (W 0.000792252) | 0.221283 ± 0.00607422 (W 0.00974461) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00688 ± 5.51392e-05 (W 2.3776e-05) | 0.005561 ± 6.32218e-05 (W 3.24838e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00847 ± 5.68624e-05 (W 6.45391e-05) | 0.0067 ± 5e-05 (W 6.81777e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025909 ± 0.000837765 (W 4.63595e-05) | 0.023061 ± 8.25288e-05 (W 4.54555e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030251 ± 0.000103769 (W 4.18127e-05) | 0.025399 ± 0.000132855 (W 5.98331e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.063018 ± 0.000318756 (W 0.000489868) | 0.056829 ± 0.000284433 (W 4.47582e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071397 ± 0.000110699 (W 0.000100585) | 0.059941 ± 0.000902711 (W 0.000850676) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137436 ± 0.000947187 (W 0.000514364) | 0.127646 ± 0.000103558 (W 0.000956247) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.157426 ± 0.00269794 (W 0.000978837) | 0.133326 ± 7.71557e-05 (W 0.00102472) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.565281 ± 0.00111698 (W 0.00228521) | 0.86919 ± 0.00303205 (W 0.00950491) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.669322 ± 0.00391887 (W 0.00246305) | 0.841662 ± 0.0041424 (W 0.00291149) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.19047 ± 0.0108643 (W 0.00602727) | 6.79049 ± 0.0198223 (W 0.0151509) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.69609 ± 0.0031931 (W 0.00717921) | 6.30346 ± 0.0196337 (W 0.0063687) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.258521 ± 0.000251293 (W 0.00161879) | 0.593955 ± 0.00899967 (W 0.003259) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.277721 ± 0.00158925 (W 0.00136176) | 0.338761 ± 0.0118127 (W 0.00718016) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.25225 ± 0.0232957 (W 0.0182916) | 18.8134 ± 0.0921369 (W 0.110026) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.97529 ± 0.040202 (W 0.0228016) | 8.19218 ± 0.0227445 (W 0.0871341) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.5093 ± 0.00251285 (W 0.00503313) | 6.18741 ± 0.0129399 (W 0.00956031) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.17844 ± 0.0108151 (W 0.0605697) | 21.8033 ± 3.08969 (W 0.0381131) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.176945 ± 0.00170566 (W 0.00113214) | 0.30433 ± 0.00200505 (W 0.00186174) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.368507 ± 0.0333408 (W 0.00129156) | 0.692518 ± 0.000807231 (W 0.0032555) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00236 ± 1.52753e-05 (W 2.19089e-05) | 0.00267 ± 5.50757e-05 (W 1.67332e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00193 ± 1.47309e-05 (W 3.97643e-05) | 0.00173 ± 2.08167e-05 (W 4.38178e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.010029 ± 0.00057655 (W 3.1148e-05) | 0.019309 ± 0.000211014 (W 1.52742e-05) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0076 ± 0.000570468 (W 3.64582e-05) | 0.00681 ± 5.7735e-06 (W 3.97643e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017939 ± 0.000620387 (W 3.46598e-05) | 0.030249 ± 0.00467357 (W 0.0269193) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014359 ± 0.000577426 (W 3.60181e-05) | 0.017109 ± 0.000389166 (W 0.00030539) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029037 ± 3.57957e-05 (W 0.000156684) | 0.120685 ± 0.000203003 (W 0.0447186) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024469 ± 0.000161205 (W 0.00102443) | 0.032278 ± 0.000655874 (W 0.000916876) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.092502 ± 0.00238292 (W 0.000658005) | 0.328699 ± 0.0347749 (W 0.0534022) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.109111 ± 0.00185148 (W 0.000658347) | 0.171694 ± 0.00196087 (W 0.00632084) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.370177 ± 0.00326943 (W 0.00364813) | 0.935068 ± 0.0502079 (W 0.0578852) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.393947 ± 0.00289392 (W 0.00164876) | 0.751935 ± 0.0558066 (W 0.0267298) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00053 ± 1e-05 (W 2.07364e-05) | 0.00047 ± 1e-05 (W 1.48324e-05) | 0.00058 ± 0 (W 1.41421e-05) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0011 ± 1.1547e-05 (W 2.28035e-05) | 0.00098 ± 1.1547e-05 (W 1.34164e-05) | 0.00109 ± 0 (W 2.60768e-05) | 🔴 colmat 1.12× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00183 ± 2.08167e-05 (W 2.34521e-05) | 0.00165 ± 5.7735e-06 (W 1.747e-05) | 0.00162 ± 0 (W 2.50998e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00251 ± 2.51661e-05 (W 3.16228e-05) | 0.00228 ± 5.7735e-06 (W 2.80036e-05) | 0.00218 ± 1e-05 (W 1.30384e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00631 ± 6.97161e-05 (W 3.49743e-05) | 0.00589 ± 6.80686e-05 (W 7.45131e-05) | 0.00467 ± 1e-05 (W 1.747e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01489 ± 0.000129152 (W 4.33624e-05) | 0.01381 ± 0.000145866 (W 0.000109295) | 0.012029 ± 0.000120554 (W 5.31065e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00488 ± 2.88675e-05 (W 3.36779e-05) | 0.00551 ± 2.91605e-05 (W 3.99525e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006539 ± 2.00083e-05 (W 2.89016e-05) | 0.005389 ± 0.00010635 (W 9.00011e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012879 ± 6.05833e-05 (W 4.67151e-05) | 0.023579 ± 7.76745e-05 (W 0.000309401) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018389 ± 0.000161205 (W 0.000109596) | 0.017199 ± 0.000147582 (W 0.000477214) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029579 ± 0.000427824 (W 0.000627877) | 0.055298 ± 3.21455e-05 (W 0.000285888) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037789 ± 0.000107858 (W 0.000254207) | 0.037449 ± 0.000289367 (W 0.000288708) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046879 ± 0.000363905 (W 0.000496907) | 0.108327 ± 0.0009155 (W 0.00170483) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062818 ± 0.000462623 (W 0.000529323) | 0.074407 ± 0.000845127 (W 0.000702131) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.185833 ± 0.000587665 (W 0.00190442) | 0.685976 ± 0.0103212 (W 0.0152159) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.211823 ± 0.000606987 (W 0.00165844) | 0.362518 ± 0.0041528 (W 0.00570046) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.689198 ± 0.00267148 (W 0.00211928) | 4.10127 ± 0.0743875 (W 0.11152) | - | 🔵 colmat 5.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.855372 ± 0.00169352 (W 0.00452873) | 1.91761 ± 0.183286 (W 0.0417419) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.012859 ± 0.00016784 (W 7.17029e-05) | 0.025649 ± 5.83124e-05 (W 0.00021845) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.024409 ± 0.000270617 (W 0.000149158) | 0.130466 ± 0.0013102 (W 0.00152792) | - | 🔵 colmat 5.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.053409 ± 0.000329495 (W 0.000407812) | 0.271061 ± 0.00152839 (W 0.00237111) | - | 🔵 colmat 5.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.093697 ± 0.000528488 (W 0.000501169) | 0.433185 ± 0.00252054 (W 0.00219609) | - | 🔵 colmat 4.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.380847 ± 0.000448442 (W 0.00168046) | 1.53249 ± 0.00788532 (W 0.007916) | - | 🔵 colmat 4.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.37759 ± 0.000887244 (W 0.00262965) | 7.60216 ± 0.150808 (W 0.0370732) | - | 🔵 colmat 5.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.29047 ± 0.0016242 (W 0.00165661) | 1.43942 ± 0.00584002 (W 0.0301413) | - | 🔵 colmat 4.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.9008 ± 0.00264376 (W 0.0138092) | 33.3725 ± 0.189395 (W 0.168142) | - | 🔵 colmat 8.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.07333 ± 0.0594954 (W 0.00719183) | 4.33175 ± 0.119908 (W 0.0151522) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.382277 ± 0.00395011 (W 0.00313261) | 0.431688 ± 0.000872742 (W 0.00440068) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.019629 ± 6.4291e-05 (W 0.000101697) | 0.032109 ± 0.000160728 (W 0.00108519) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01391 ± 0.00019186 (W 0.000176704) | 0.027929 ± 4.3589e-05 (W 0.000266177) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.045698 ± 0.000179268 (W 0.000211571) | 0.157474 ± 0.00313417 (W 0.00125836) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046559 ± 0.000436357 (W 0.000250871) | 0.119006 ± 0.0016391 (W 0.00113435) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.096297 ± 0.000515073 (W 0.000231517) | 0.323819 ± 0.00169474 (W 0.00182099) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.099627 ± 0.000689319 (W 0.000355894) | 0.231652 ± 0.00245773 (W 0.000949153) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.166694 ± 0.00140467 (W 0.00124417) | 0.505973 ± 0.00578892 (W 0.00407915) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.184384 ± 0.00171442 (W 0.00157331) | 0.363197 ± 0.00330757 (W 0.00322116) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.509023 ± 0.00149219 (W 0.00147582) | 1.66431 ± 0.00515659 (W 0.00597663) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.673737 ± 0.00275643 (W 0.00297537) | 1.11092 ± 0.00496557 (W 0.00282696) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.11324 ± 0.00394535 (W 0.00464658) | 8.24289 ± 0.0387071 (W 0.0536303) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.79692 ± 0.00580353 (W 0.00302915) | 4.16072 ± 0.280487 (W 0.0139779) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.377838 ± 0.0138519 (W 0.00815093) | 1.49548 ± 0.0191413 (W 0.0282694) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.457544 ± 0.00185176 (W 0.00227208) | 0.614773 ± 0.00232317 (W 0.0135992) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.27115 ± 0.00856064 (W 0.0267788) | 35.1916 ± 0.204885 (W 0.104503) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 8.58569 ± 0.0279393 (W 0.016492) | 11.2631 ± 0.838855 (W 0.015397) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.15388 ± 0.0616953 (W 0.0103155) | 4.51746 ± 0.0113861 (W 0.0163741) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 4.58068 ± 0.0292385 (W 0.0319566) | 7.88899 ± 3.26754 (W 0.0249113) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.393568 ± 0.000579277 (W 0.00394207) | 0.444335 ± 0.000919437 (W 0.00372752) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.233953 ± 0.00148142 (W 0.00470143) | 0.31469 ± 0.00218351 (W 0.00122348) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032589 ± 0.000123423 (W 5.63028e-05) | 0.073998 ± 0.000103925 (W 0.000801519) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032079 ± 6.55744e-05 (W 9.81081e-05) | 0.073377 ± 0.000105263 (W 0.000140561) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.113876 ± 0.000260251 (W 0.000221926) | 0.265281 ± 0.000350714 (W 0.000916904) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114756 ± 0.000720278 (W 0.00134604) | 0.266031 ± 0.000520285 (W 0.00146858) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.255621 ± 0.0011794 (W 0.000994545) | 0.587791 ± 0.00101982 (W 0.00133873) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.254751 ± 0.00105887 (W 0.00104609) | 0.587782 ± 0.000379806 (W 0.00116671) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.468645 ± 0.000702005 (W 0.00142137) | 0.951977 ± 0.000535121 (W 0.00170261) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.471724 ± 0.0015214 (W 0.0012991) | 0.951018 ± 0.00267679 (W 0.00133499) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.02607 ± 0.0110306 (W 0.00336012) | 4.35783 ± 0.00109318 (W 0.00558237) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.02612 ± 0.0035678 (W 0.00569147) | 4.36217 ± 0.0442405 (W 0.00263281) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.31462 ± 0.0812829 (W 0.00993904) | 18.7544 ± 0.255646 (W 0.020596) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.33889 ± 0.0481296 (W 0.0104637) | 19.315 ± 0.0760407 (W 0.0250046) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.451955 ± 0.0031142 (W 0.00438272) | 0.818928 ± 0.000552043 (W 0.00526875) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.453018 ± 0.0023961 (W 0.00490275) | 0.819848 ± 0.00107462 (W 0.0025948) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.59319 ± 0.0338176 (W 0.00950858) | 13.3987 ± 0.00531403 (W 0.014026) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.5839 ± 0.00706388 (W 0.0136522) | 13.3645 ± 0.0213847 (W 0.01823) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.49507 ± 0.0209255 (W 0.00933253) | 11.2262 ± 0.0318446 (W 0.0182526) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.50095 ± 0.00326796 (W 0.00978488) | 11.1799 ± 0.0411069 (W 0.0201802) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.416719 ± 0.00171678 (W 0.00137938) | 0.799267 ± 0.00427371 (W 0.00357586) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.419076 ± 0.000375386 (W 0.00164922) | 0.796329 ± 0.00242035 (W 0.00240611) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082517 ± 0.00119132 (W 0.000274082) | 0.090786 ± 0.000216966 (W 0.00011101) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082548 ± 0.000720831 (W 0.00039188) | 0.091147 ± 0.000595313 (W 0.000103779) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.243661 ± 0.00211077 (W 0.00103053) | 0.358658 ± 0.00863008 (W 0.000946188) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.250891 ± 0.00300275 (W 0.00122201) | 0.360008 ± 0.000997081 (W 0.0016847) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.462694 ± 0.00143657 (W 0.00144112) | 1.00899 ± 0.000197021 (W 0.00159219) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.463254 ± 0.00132546 (W 0.00104937) | 1.01056 ± 0.00167663 (W 0.00202061) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.793063 ± 0.00327377 (W 0.00142391) | 1.18938 ± 0.00428544 (W 0.00323403) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.798663 ± 0.00307262 (W 0.00146146) | 1.18907 ± 0.00961635 (W 0.00500768) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.87948 ± 0.0145622 (W 0.0056163) | 5.34349 ± 0.0303669 (W 0.022217) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.88535 ± 0.0288604 (W 0.00723716) | 5.38638 ± 0.00868728 (W 0.0236293) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 11.7027 ± 0.0797871 (W 0.0170489) | 22.7451 ± 0.0858741 (W 0.0366699) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.8241 ± 0.178514 (W 0.0271326) | 22.8714 ± 0.446005 (W 0.294735) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.608399 ± 0.00417542 (W 0.00291067) | 0.983044 ± 0.0101633 (W 0.00335049) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.610651 ± 0.0031669 (W 0.00243078) | 0.986814 ± 0.00242384 (W 0.00343545) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.194 ± 0.0214179 (W 0.0171238) | 16.4517 ± 0.0741439 (W 0.0272622) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.3315 ± 0.0237882 (W 0.0201219) | 16.4224 ± 0.0612953 (W 0.0325782) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.1537 ± 0.0189512 (W 0.016603) | 14.6757 ± 0.05798 (W 0.0310156) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.24882 ± 0.0142736 (W 0.0181625) | 14.6883 ± 0.0278971 (W 0.0267084) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.574393 ± 0.00153134 (W 0.00204475) | 0.973799 ± 0.00343685 (W 0.00428341) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.577976 ± 0.00107028 (W 0.00163565) | 0.975015 ± 0.00529639 (W 0.00527305) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.038099 ± 0.00025697 (W 0.000110608) | 0.057998 ± 6.4291e-05 (W 0.00096799) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038418 ± 0.000476435 (W 0.000223907) | 0.058728 ± 0.00023516 (W 0.00011887) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103766 ± 0.000359954 (W 0.000473993) | 0.217452 ± 0.000735049 (W 0.00101577) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103947 ± 0.000490266 (W 0.000358284) | 0.217202 ± 0.000792585 (W 0.000876134) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.212883 ± 0.00177272 (W 0.00149199) | 0.497452 ± 0.00201535 (W 0.00185391) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.223312 ± 0.000932307 (W 0.00177025) | 0.498782 ± 0.00209583 (W 0.00149409) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.350459 ± 0.00171683 (W 0.00165274) | 0.958059 ± 0.00247849 (W 0.00216474) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.349589 ± 0.00385631 (W 0.00132715) | 0.960877 ± 0.000549752 (W 0.00160267) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.15697 ± 0.00616931 (W 0.00424286) | 2.66139 ± 0.0126119 (W 0.0110659) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.16096 ± 0.0026862 (W 0.00291041) | 2.66722 ± 0.0113288 (W 0.0108142) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.45895 ± 0.0340224 (W 0.0085352) | 9.24652 ± 0.00892633 (W 0.0170319) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.46565 ± 0.00571678 (W 0.012426) | 9.27813 ± 0.0189512 (W 0.0278607) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00427 ± 8.0829e-05 (W 0.000269606) | 0.00402 ± 2.08167e-05 (W 3.60555e-05) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.004129 ± 5.48361e-05 (W 5.40768e-05) | 0.00399 ± 3.15753e-05 (W 1.30077e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01055 ± 0.000271539 (W 0.000312716) | 0.00948 ± 0.000175594 (W 0.000350654) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.010279 ± 0.000317459 (W 0.000339275) | 0.00975 ± 0.000159615 (W 0.00043745) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.019779 ± 9.84886e-05 (W 0.00024959) | 0.019169 ± 6.61085e-05 (W 0.000400058) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02105 ± 0.000377823 (W 0.000319664) | 0.019439 ± 0.000285144 (W 0.000383552) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.031059 ± 0.000325115 (W 0.000434166) | 0.028159 ± 0.000244404 (W 0.000252527) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.031089 ± 0.000309892 (W 0.000324238) | 0.029089 ± 0.000170978 (W 0.00060663) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.134665 ± 0.000510816 (W 0.000835706) | 0.135266 ± 0.000534871 (W 0.00109129) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.135476 ± 0.000752733 (W 0.000728697) | 0.135345 ± 0.000277627 (W 0.000782994) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.8597 ± 0.000728012 (W 0.00252904) | 0.847081 ± 0.0071239 (W 0.00603748) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.857522 ± 0.00359607 (W 0.00315875) | 0.846782 ± 0.00985763 (W 0.00382256) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.048569 ± 0.000672012 (W 0.000896331) | 0.044558 ± 0.000270501 (W 0.000545552) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048609 ± 0.00168686 (W 0.00168609) | 0.044039 ± 0.000111072 (W 0.000809824) | - | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.71185 ± 0.00445087 (W 0.00482109) | 1.69158 ± 0.00157165 (W 0.00422116) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.69995 ± 0.00696841 (W 0.00388869) | 1.70639 ± 0.0219131 (W 0.00478199) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00329 ± 2.64575e-05 (W 3.64692e-05) | 0.00366 ± 1.52753e-05 (W 2.09332e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00425 ± 2.04206e-05 (W 4.08656e-05) | 0.00442 ± 6.245e-05 (W 3.6813e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011499 ± 9.00019e-05 (W 0.000123447) | 0.01393 ± 5.61278e-05 (W 0.000364961) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013149 ± 6.44541e-05 (W 0.000155323) | 0.015939 ± 6.31744e-05 (W 0.000501504) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023569 ± 0.000251098 (W 0.000178528) | 0.033591 ± 5.82065e-05 (W 0.000515421) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026679 ± 0.000109576 (W 0.000202379) | 0.036799 ± 0.000360528 (W 0.000402967) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039809 ± 0.000154662 (W 0.000345749) | 0.064388 ± 0.000565007 (W 0.00122331) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044589 ± 0.000189834 (W 0.000415108) | 0.070527 ± 0.00073207 (W 0.00129359) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.129086 ± 0.00133125 (W 0.000417341) | 0.28252 ± 0.0034621 (W 0.00870939) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222763 ± 0.000730637 (W 0.00144183) | 0.30686 ± 0.00267922 (W 0.00685186) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.545671 ± 0.00193358 (W 0.00334593) | 1.18857 ± 0.0187804 (W 0.0341583) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.935778 ± 0.00130901 (W 0.00340203) | 1.27957 ± 0.020965 (W 0.0451505) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086258 ± 0.00118852 (W 0.000926839) | 0.156255 ± 0.000838674 (W 0.00139908) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095337 ± 0.000634322 (W 0.00121816) | 0.163515 ± 0.00114129 (W 0.00153604) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.38621 ± 0.00498214 (W 0.00351065) | 2.50965 ± 0.00214122 (W 0.00464886) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.53918 ± 0.00299665 (W 0.00406054) | 2.64452 ± 0.00843923 (W 0.0130412) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02287 ± 0.00409546 (W 0.00269849) | 1.63927 ± 0.0844945 (W 0.1276) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.14897 ± 0.00603148 (W 0.00508432) | 1.82152 ± 0.00812995 (W 0.12566) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050659 ± 0.000345558 (W 0.000240342) | 0.077248 ± 0.00802415 (W 0.00978714) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057289 ± 0.000193745 (W 0.000338866) | 0.084787 ± 0.00212325 (W 0.00879963) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00639 ± 1.1547e-05 (W 3.36184e-05) | 0.00559 ± 5.85947e-05 (W 5.02991e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0073 ± 7.62911e-05 (W 4.29325e-05) | 0.00633 ± 3.21455e-05 (W 4.03733e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.024499 ± 0.000171546 (W 4.74342e-05) | 0.022699 ± 0.000162053 (W 3.35902e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.026151 ± 0.000111899 (W 5.7369e-05) | 0.02413 ± 0.00034682 (W 9.85053e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061071 ± 0.000302219 (W 0.000479479) | 0.057158 ± 0.000429246 (W 6.73662e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061658 ± 0.000409055 (W 0.000179944) | 0.059118 ± 0.000418314 (W 7.08322e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136608 ± 0.00123534 (W 0.000331578) | 0.127206 ± 0.000504146 (W 0.00103567) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.139858 ± 0.000945792 (W 0.00142193) | 0.127916 ± 0.000316546 (W 0.000771221) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.535313 ± 0.00369553 (W 0.00195268) | 0.820548 ± 0.00131748 (W 0.00255474) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.608007 ± 0.0080031 (W 0.00232549) | 0.771005 ± 0.00219822 (W 0.0028862) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.22952 ± 0.0120821 (W 0.00968941) | 5.8531 ± 0.0257146 (W 0.00897027) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.41652 ± 0.0169786 (W 0.00974902) | 5.67791 ± 0.0148949 (W 0.0152734) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.207245 ± 0.000578655 (W 0.00106723) | 0.316609 ± 0.00119583 (W 0.00178327) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.208723 ± 0.00139262 (W 0.000715652) | 0.300773 ± 0.000365467 (W 0.00138373) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.94647 ± 0.011636 (W 0.00524405) | 6.19451 ± 0.0315682 (W 0.018751) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.67007 ± 0.0309196 (W 0.00263515) | 5.95653 ± 0.0198464 (W 0.012165) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.63855 ± 0.0616116 (W 0.00673314) | 12.0014 ± 0.0598639 (W 0.0269167) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.96522 ± 0.0102401 (W 0.00544651) | 11.5014 ± 0.197466 (W 0.0370322) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.30777 ± 0.00162195 (W 0.00158278) | 0.547071 ± 0.00203035 (W 0.00247256) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.299372 ± 0.000900952 (W 0.00105184) | 0.543863 ± 0.00761616 (W 0.00564279) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00135 ± 9.64365e-05 (W 1.66193e-05) | 0.00133 ± 2.88675e-05 (W 1.56589e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0018 ± 8.54225e-05 (W 2.95669e-05) | 0.00166 ± 1.52753e-05 (W 2.94958e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00654 ± 0.000572504 (W 1.37913e-05) | 0.00568 ± 3.78594e-05 (W 2.48032e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0077 ± 0.000544757 (W 2.62145e-05) | 0.00664 ± 3.17857e-05 (W 4.20714e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01215 ± 0.000647905 (W 3.44137e-05) | 0.01446 ± 0.000152753 (W 0.000147398) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01455 ± 0.000588982 (W 5.85261e-05) | 0.01657 ± 0.000267427 (W 0.000260443) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.021928 ± 0.00114546 (W 8.89944e-05) | 0.026687 ± 0.000657694 (W 0.000595374) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.026749 ± 0.00110514 (W 0.000780285) | 0.031219 ± 0.000339472 (W 0.00055163) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.068238 ± 0.000297602 (W 0.000861388) | 0.131726 ± 0.00337306 (W 0.0058495) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.084927 ± 0.000217332 (W 0.000334168) | 0.147437 ± 0.00539416 (W 0.00642385) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.227803 ± 0.00357337 (W 0.00150863) | 0.409876 ± 0.00497213 (W 0.0192175) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.29517 ± 0.00425883 (W 0.00108695) | 0.478814 ± 0.0182544 (W 0.0200145) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 1e-05 (W 2.68328e-05) | 0.0005 ± 5.7735e-06 (W 1.34164e-05) | 0.00051 ± 5.7735e-06 (W 2.60768e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00122 ± 5.7735e-06 (W 1.78885e-05) | 0.00112 ± 1.52753e-05 (W 1.94936e-05) | 0.00092 ± 1e-05 (W 2.2676e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00192 ± 5.7735e-06 (W 1.52381e-05) | 0.00176 ± 5.7735e-06 (W 2.09332e-05) | 0.00133 ± 1.1547e-05 (W 2.70185e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00299 ± 3.51188e-05 (W 1.6947e-05) | 0.00277 ± 1.1547e-05 (W 2.07364e-05) | 0.00184 ± 5.7735e-06 (W 2.58844e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00738 ± 4.16333e-05 (W 5.01418e-05) | 0.00712 ± 6.39296e-05 (W 2.71698e-05) | 0.00391 ± 1.1547e-05 (W 1.92354e-05) | · | 🔴 colmat 1.89× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01745 ± 0.000209643 (W 0.000603153) | 0.017669 ± 0.000166794 (W 0.000317672) | 0.01093 ± 0.000146868 (W 9.86169e-05) | · | 🔴 colmat 1.60× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00415 ± 1.73205e-05 (W 3.36155e-05) | 0.00396 ± 5.7735e-06 (W 3.72586e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00521 ± 5.32948e-05 (W 4.64241e-05) | 0.004829 ± 0.000102357 (W 3.22986e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01224 ± 0.000179536 (W 2.68924e-05) | 0.0144 ± 8.02517e-05 (W 0.000291925) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.013859 ± 0.000216049 (W 0.000112873) | 0.01632 ± 0.000529132 (W 0.000638064) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024999 ± 0.000295127 (W 0.000103258) | 0.032259 ± 0.000100167 (W 0.000226657) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027389 ± 0.000195533 (W 0.000133575) | 0.035109 ± 0.000384669 (W 0.000494881) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041179 ± 0.000325208 (W 0.000339665) | 0.062848 ± 0.000519647 (W 0.000503041) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045559 ± 0.000355992 (W 0.000464027) | 0.067127 ± 0.000932919 (W 0.000841981) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.129316 ± 0.000485212 (W 0.00126972) | 0.268682 ± 0.00570722 (W 0.0102352) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.222962 ± 0.00283083 (W 0.00164371) | 0.29484 ± 0.00229369 (W 0.00765188) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.515814 ± 0.00156277 (W 0.00204287) | 1.11166 ± 0.00775843 (W 0.0216673) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.919 ± 0.00659529 (W 0.00481134) | 1.19232 ± 0.0104789 (W 0.0226714) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005799 ± 5.67186e-05 (W 4.1415e-05) | 0.019879 ± 0.000189033 (W 0.000323264) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.019199 ± 7e-05 (W 0.000139328) | 0.092147 ± 0.000890524 (W 0.000839334) | - | 🔵 colmat 4.80× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042709 ± 0.000343114 (W 0.000261705) | 0.183024 ± 0.00314523 (W 0.000987046) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.080087 ± 0.00010504 (W 0.000736321) | 0.261301 ± 0.00131668 (W 0.00158688) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.32562 ± 0.00124693 (W 0.00115785) | 0.748636 ± 0.00812602 (W 0.00201712) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.2091 ± 0.00437729 (W 0.00157268) | 2.14589 ± 0.00581583 (W 0.00912578) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.234612 ± 0.000892177 (W 0.00154325) | 0.483683 ± 0.00382979 (W 0.00363163) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.28758 ± 0.0108342 (W 0.00570004) | 6.57385 ± 0.0634666 (W 0.0200776) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.02763 ± 0.00662181 (W 0.00527333) | 2.18271 ± 0.00666372 (W 0.00576291) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.105307 ± 0.000396796 (W 0.000117343) | 0.134086 ± 0.000694188 (W 0.00146666) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01125 ± 0.000220303 (W 7.85704e-05) | 0.026369 ± 5.19615e-05 (W 0.000394571) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01291 ± 0.000251131 (W 0.000184511) | 0.02749 ± 0.000236221 (W 0.000308869) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.040199 ± 0.000285272 (W 0.000262307) | 0.112487 ± 0.00067812 (W 0.000576654) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.042809 ± 0.000341931 (W 0.000263661) | 0.116066 ± 0.000334714 (W 0.000780023) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.084597 ± 0.000767941 (W 0.000309483) | 0.220433 ± 0.00405129 (W 0.00164875) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.089787 ± 0.000337244 (W 0.000473743) | 0.224823 ± 0.00353148 (W 0.00160458) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.143995 ± 0.000658255 (W 0.000709566) | 0.331729 ± 0.00482448 (W 0.00202813) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.167734 ± 0.00126427 (W 0.00128144) | 0.356338 ± 0.00439273 (W 0.00183635) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.455985 ± 0.00226194 (W 0.00192415) | 0.888181 ± 0.0121557 (W 0.00317998) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.604999 ± 0.000709871 (W 0.00187792) | 1.03554 ± 0.0284603 (W 0.0025035) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.86595 ± 0.00387344 (W 0.00592017) | 2.81389 ± 0.0144864 (W 0.00996445) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.50861 ± 0.013165 (W 0.00618323) | 3.44378 ± 0.0130227 (W 0.00607853) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.29476 ± 0.000347565 (W 0.00111118) | 0.540542 ± 0.00203406 (W 0.00349876) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.385567 ± 0.00153496 (W 0.00142188) | 0.580611 ± 0.003984 (W 0.0124116) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.98213 ± 0.00969578 (W 0.00611072) | 8.65833 ± 0.0854727 (W 0.0208391) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.47992 ± 0.02281 (W 0.00974721) | 9.13503 ± 0.851066 (W 0.0223959) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.15141 ± 0.00357839 (W 0.00447014) | 2.31886 ± 0.00480179 (W 0.00381192) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 2.3304 ± 0.026018 (W 0.00306404) | 2.52174 ± 0.0164623 (W 0.00653654) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.115706 ± 0.000392989 (W 0.000270641) | 0.151126 ± 0.00120023 (W 0.000750886) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.164995 ± 0.00314681 (W 0.0037865) | 0.162814 ± 0.000419854 (W 0.00138525) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033629 ± 0.000125527 (W 0.000115612) | 0.073297 ± 9.48701e-05 (W 6.31284e-05) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032899 ± 0.000195398 (W 0.000122769) | 0.072738 ± 8.14269e-05 (W 9.43467e-05) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.116416 ± 0.000475009 (W 0.000476515) | 0.265641 ± 0.000751022 (W 0.000968444) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116326 ± 0.000104403 (W 0.00113091) | 0.266701 ± 0.00042194 (W 0.00103792) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.258921 ± 0.0009195 (W 0.000850104) | 0.577082 ± 0.00139855 (W 0.00197555) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.259572 ± 0.000270223 (W 0.00126577) | 0.57724 ± 0.00126959 (W 0.00131358) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.467285 ± 0.00144974 (W 0.000900419) | 0.932758 ± 0.000540356 (W 0.00211952) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.466974 ± 0.00153867 (W 0.00137777) | 0.932258 ± 0.00174829 (W 0.000754897) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.96807 ± 0.00419577 (W 0.00404341) | 4.2461 ± 0.00371235 (W 0.00565465) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.96581 ± 0.000412931 (W 0.00532097) | 4.24569 ± 0.00371363 (W 0.00900283) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.71629 ± 0.0102275 (W 0.00889652) | 18.1334 ± 0.0758899 (W 0.0112441) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.6983 ± 0.0184805 (W 0.00862784) | 18.2141 ± 0.0875404 (W 0.0307381) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.421259 ± 0.00108125 (W 0.00111136) | 0.796139 ± 0.00219808 (W 0.00221846) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.421925 ± 0.00164698 (W 0.000867197) | 0.795144 ± 0.000655665 (W 0.00212917) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.44599 ± 0.00836192 (W 0.00919916) | 11.2241 ± 0.0363531 (W 0.0157282) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.42972 ± 0.00580299 (W 0.0175864) | 11.1994 ± 0.0256463 (W 0.015337) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.47793 ± 0.0237806 (W 0.00739487) | 13.4394 ± 0.0398393 (W 0.0139923) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.46953 ± 0.0170376 (W 0.0127471) | 13.3908 ± 0.57314 (W 0.0159745) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.451376 ± 0.00250679 (W 0.00298367) | 0.827019 ± 0.00341113 (W 0.00335002) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.451278 ± 0.0019052 (W 0.00152212) | 0.824039 ± 0.00194484 (W 0.00400329) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085737 ± 0.00031749 (W 0.000208433) | 0.098356 ± 0.00128394 (W 0.00020495) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.085707 ± 0.000993244 (W 0.000357125) | 0.098117 ± 8.07279e-05 (W 0.000775211) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.241062 ± 0.00114715 (W 0.00111338) | 0.360738 ± 0.000377955 (W 0.00169775) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.248153 ± 0.000470512 (W 0.0016627) | 0.366067 ± 0.00734062 (W 0.00202728) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.468205 ± 0.00233592 (W 0.00179478) | 1.00836 ± 0.0016792 (W 0.00130884) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.470823 ± 0.00271687 (W 0.00140093) | 1.00894 ± 0.0010382 (W 0.00136052) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.797004 ± 0.00412335 (W 0.00160936) | 1.18975 ± 0.00370092 (W 0.00318905) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.794973 ± 0.00209067 (W 0.00197679) | 1.19241 ± 0.00247777 (W 0.00421925) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.83077 ± 0.00393518 (W 0.00499454) | 5.33979 ± 0.0144519 (W 0.0205534) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.83008 ± 0.00384217 (W 0.00370848) | 5.4023 ± 0.0913085 (W 0.0234876) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 11.0208 ± 0.0664554 (W 0.00945018) | 22.14 ± 0.0259588 (W 0.0258691) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.0223 ± 0.0157795 (W 0.0152075) | 22.2869 ± 0.0380659 (W 0.103877) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.580081 ± 0.000986725 (W 0.00215878) | 0.981594 ± 0.0030481 (W 0.00437676) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.584535 ± 0.00154404 (W 0.00176272) | 0.981584 ± 0.0147647 (W 0.00461543) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.19807 ± 0.0147344 (W 0.0118747) | 14.7527 ± 0.0985162 (W 0.070776) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.28715 ± 0.0132175 (W 0.0231193) | 14.7771 ± 0.0900637 (W 0.035311) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.193 ± 0.0310571 (W 0.028516) | 16.3644 ± 0.0492051 (W 0.0126815) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.3084 ± 0.0144061 (W 0.0189637) | 16.2877 ± 0.0377997 (W 0.0234928) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.607822 ± 0.00332105 (W 0.00718665) | 0.975332 ± 0.00645474 (W 0.00383643) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.609845 ± 0.0014339 (W 0.00254831) | 0.973622 ± 0.00989293 (W 0.00299696) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037739 ± 0.000286235 (W 0.000224903) | 0.058138 ± 0.000105987 (W 0.000766759) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038048 ± 0.00018155 (W 0.000376007) | 0.058819 ± 0.000199452 (W 0.000105977) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103976 ± 0.000732353 (W 0.000263042) | 0.216893 ± 0.000387467 (W 0.0010653) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.104466 ± 0.000276225 (W 0.000269372) | 0.218452 ± 0.00111146 (W 0.000968749) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.213533 ± 0.000934641 (W 0.00141568) | 0.496195 ± 0.00110328 (W 0.00105895) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.222256 ± 0.00116571 (W 0.00235367) | 0.497255 ± 0.00233948 (W 0.00183825) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.353828 ± 0.00445172 (W 0.00121637) | 0.955388 ± 0.000777357 (W 0.00194357) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.354078 ± 0.00166064 (W 0.000832544) | 0.959507 ± 0.00243389 (W 0.00140983) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.12803 ± 0.00640862 (W 0.00313374) | 2.64876 ± 0.00578566 (W 0.00602235) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.13724 ± 0.00711566 (W 0.00277592) | 2.65846 ± 0.00677565 (W 0.0109377) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.36951 ± 0.0364819 (W 0.00524665) | 9.05294 ± 0.00350284 (W 0.0105013) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.35612 ± 0.0332438 (W 0.00880823) | 9.06611 ± 0.0125377 (W 0.0143443) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00421 ± 8.02081e-05 (W 3.56371e-05) | 0.004459 ± 4.0129e-05 (W 6.61906e-05) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00417 ± 2.88675e-05 (W 8.17313e-05) | 0.00446 ± 2.51661e-05 (W 3.16907e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00864 ± 0.000360417 (W 0.000114761) | 0.00826 ± 7.68136e-05 (W 0.000138218) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00936 ± 0.00023029 (W 0.000255224) | 0.008689 ± 8.19776e-05 (W 0.000212485) | - | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018419 ± 0.000195021 (W 0.000460752) | 0.01757 ± 4.04145e-05 (W 0.000225589) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01826 ± 0.000319891 (W 0.000237129) | 0.017539 ± 0.000100732 (W 0.000170113) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.031099 ± 0.000122202 (W 0.000287454) | 0.029829 ± 0.000274044 (W 0.00023467) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030719 ± 0.000671218 (W 0.000245296) | 0.030069 ± 0.000251197 (W 0.0003695) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.141235 ± 0.00183442 (W 0.00108497) | 0.141125 ± 0.000673573 (W 0.000513049) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.141336 ± 0.00047 (W 0.000632473) | 0.140696 ± 0.000330485 (W 0.000569725) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.87081 ± 0.00334237 (W 0.00325225) | 0.847481 ± 0.00219946 (W 0.00302893) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.865772 ± 0.00058789 (W 0.00390841) | 0.85024 ± 0.0131737 (W 0.0028508) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.053329 ± 0.00033451 (W 0.000331661) | 0.049939 ± 0.000300511 (W 0.000630738) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.053169 ± 0.000345312 (W 0.00135829) | 0.050359 ± 0.000216703 (W 0.000276536) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.72494 ± 0.0070686 (W 0.00288861) | 1.93515 ± 0.00112789 (W 0.00549442) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.72205 ± 0.00242886 (W 0.00330932) | 1.92949 ± 0.0101922 (W 0.00650708) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007249 ± 6.00028e-05 (W 0.000226253) | 0.00669 ± 9.81495e-05 (W 3.37668e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008519 ± 6.02246e-05 (W 8.08035e-05) | 0.00645 ± 5.1316e-05 (W 6.85653e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030339 ± 0.000562661 (W 0.000506509) | 0.029989 ± 0.000345977 (W 0.000630233) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02905 ± 2.52389e-05 (W 0.000147263) | 0.025499 ± 0.000858388 (W 0.000787981) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.060989 ± 0.000412004 (W 0.000906004) | 0.072838 ± 0.000305942 (W 0.000837032) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.068697 ± 0.000171931 (W 0.00151472) | 0.061297 ± 5.87736e-05 (W 0.00179475) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.101597 ± 0.00090651 (W 0.00129725) | 0.199783 ± 0.00368383 (W 0.00195464) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.101756 ± 4.72582e-05 (W 0.000341806) | 0.122676 ± 0.00142375 (W 0.00167987) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.357638 ± 0.00144335 (W 0.00152813) | 1.58586 ± 0.00780438 (W 0.00805988) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.563261 ± 0.00137685 (W 0.00167024) | 0.558541 ± 0.0186569 (W 0.00647539) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.55367 ± 0.00315398 (W 0.00226139) | 9.51198 ± 0.0937887 (W 0.333855) | - | 🔵 colmat 6.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.4844 ± 0.00447997 (W 0.00459294) | 4.00939 ± 0.0413288 (W 0.0494854) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.30226 ± 0.00261553 (W 0.00141399) | 0.592091 ± 0.00913866 (W 0.00311026) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.322924 ± 0.000694908 (W 0.00135074) | 0.31382 ± 0.000776206 (W 0.00326339) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.15477 ± 0.0233258 (W 0.00701481) | 21.7474 ± 0.150446 (W 0.0903607) | - | 🔵 colmat 4.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.34952 ± 0.0169372 (W 0.0574256) | 8.96162 ± 0.0218872 (W 0.0348005) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.7057 ± 0.0120305 (W 0.00614883) | 39.0817 ± 3.45962 (W 0.36072) | - | 🔵 colmat 14.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.5626 ± 0.0250024 (W 0.0852603) | 9.42443 ± 0.0663961 (W 0.673057) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.116476 ± 0.00116502 (W 0.000917004) | 1.18847 ± 0.255533 (W 0.262517) | - | 🔵 colmat 10.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.181985 ± 0.00101336 (W 0.00187625) | 0.289801 ± 0.0151724 (W 0.0250016) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00811 ± 8.44808e-05 (W 2.31776e-05) | 0.00702 ± 4.50925e-05 (W 4.04252e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010639 ± 2.00083e-05 (W 0.000100495) | 0.00812 ± 2.25167e-05 (W 3.27445e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037379 ± 5.03322e-05 (W 7.27406e-05) | 0.035029 ± 0.000156526 (W 8.84873e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044909 ± 0.000101737 (W 0.000235062) | 0.037779 ± 9.45163e-05 (W 0.000788029) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.113778 ± 0.00116227 (W 0.000849979) | 0.100756 ± 0.000150048 (W 0.000826892) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.137786 ± 0.000189388 (W 0.00157731) | 0.108617 ± 0.000295635 (W 0.00143833) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.208533 ± 0.00256876 (W 0.00148825) | 0.235352 ± 0.00084309 (W 0.00100267) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.235382 ± 0.00181642 (W 0.00178721) | 0.252342 ± 0.000770031 (W 0.00266606) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.841592 ± 0.00437486 (W 0.0016344) | 2.25627 ± 0.00916766 (W 0.00829799) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.04464 ± 0.00302649 (W 0.00167255) | 2.18623 ± 0.0189492 (W 0.00758141) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.95058 ± 0.00971388 (W 0.00404998) | 12.8581 ± 0.0211425 (W 0.00961508) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.86939 ± 0.0130229 (W 0.00687235) | 13.0812 ± 0.0610818 (W 0.0169452) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.415187 ± 0.000824865 (W 0.00231495) | 0.881746 ± 0.00224069 (W 0.00211878) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.438763 ± 0.000828315 (W 0.00215575) | 0.664618 ± 0.00635939 (W 0.00417777) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0417 ± 0.0162443 (W 0.0287541) | 32.8195 ± 0.0271497 (W 0.0250607) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.3151 ± 0.0361745 (W 0.0605688) | 17.7967 ± 0.0350368 (W 0.0187923) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.28623 ± 0.0155553 (W 0.0177075) | 11.3993 ± 0.0157765 (W 0.0112857) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.3866 ± 0.0201359 (W 0.0391791) | 28.5623 ± 2.69419 (W 0.337302) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.260573 ± 0.000859978 (W 0.00147769) | 0.570576 ± 0.00220692 (W 0.00195025) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.487156 ± 0.00129851 (W 0.00146158) | 0.955646 ± 0.00162098 (W 0.00206398) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00849 ± 2e-05 (W 2.67806e-05) | 0.005999 ± 9.50438e-06 (W 1.22556e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008099 ± 4.95681e-05 (W 4.56859e-05) | 0.00805 ± 2.58908e-05 (W 4.51686e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047538 ± 0.000245561 (W 0.000115888) | 0.046209 ± 0.000106397 (W 2.25655e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.04453 ± 7.91896e-05 (W 0.000158004) | 0.044618 ± 5.77437e-05 (W 0.000162115) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070928 ± 0.000312714 (W 0.000166641) | 0.098466 ± 0.108702 (W 0.108046) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.067999 ± 5.5109e-05 (W 0.00015459) | 0.071579 ± 6.72904e-05 (W 0.000207512) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.121636 ± 0.000321921 (W 0.000159913) | 0.333499 ± 0.113581 (W 0.166807) | - | 🔵 colmat 2.74× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.120506 ± 0.000195517 (W 0.000293253) | 0.132115 ± 0.00120711 (W 0.00192938) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.362538 ± 0.000924554 (W 0.00170765) | 0.987598 ± 0.119819 (W 0.192211) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.346799 ± 0.000867082 (W 0.00130166) | 0.438415 ± 0.00837389 (W 0.0040101) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.11142 ± 0.00222847 (W 0.00194724) | 2.34332 ± 0.103163 (W 0.174311) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.09415 ± 0.0025937 (W 0.00287758) | 1.94236 ± 0.365341 (W 0.0441701) | - | 🔵 colmat 1.78× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00075 ± 5.7735e-06 (W 1.92354e-05) | 0.00063 ± 2.08167e-05 (W 1.81659e-05) | 0.00095 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0017 ± 1.73205e-05 (W 2.50998e-05) | 0.00146 ± 5.7735e-06 (W 2.28035e-05) | 0.00188 ± 5.7735e-06 (W 2.03027e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00296 ± 1e-05 (W 2.7133e-05) | 0.00256 ± 6.08276e-06 (W 2.60768e-05) | 0.00287 ± 1.09697e-05 (W 1.22474e-05) | 🔴 colmat 1.16× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00417 ± 1.52753e-05 (W 4.08656e-05) | 0.00367 ± 1.73205e-05 (W 1.89789e-05) | 0.004 ± 0 (W 1.89526e-05) | 🔴 colmat 1.14× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010589 ± 4.38216e-05 (W 8.60599e-05) | 0.010069 ± 7.57188e-05 (W 3.39882e-05) | 0.009529 ± 5.67186e-05 (W 3.82792e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.026289 ± 0.000282135 (W 0.000746448) | 0.025609 ± 0.000112947 (W 0.000202064) | 0.029119 ± 0.00081941 (W 0.000323682) | · | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007899 ± 0.0001905 (W 3.24068e-05) | 0.0073 ± 0.000130767 (W 5.0052e-05) | - | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00957 ± 5.2915e-05 (W 5.795e-05) | 0.00736 ± 0.000142514 (W 5.98515e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02758 ± 0.000265908 (W 0.000468814) | 0.030639 ± 0.000393573 (W 0.000363139) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030469 ± 5.91636e-05 (W 6.69798e-05) | 0.026309 ± 0.000210079 (W 0.000615299) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.055178 ± 0.000251728 (W 0.000794521) | 0.071999 ± 0.000134686 (W 0.000794857) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068857 ± 0.000116967 (W 0.00119354) | 0.061289 ± 0.000635529 (W 0.00139643) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.086817 ± 0.000925545 (W 0.000384773) | 0.163824 ± 0.000774102 (W 0.00164147) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.102927 ± 0.000145935 (W 0.000430579) | 0.120515 ± 0.000359954 (W 0.00241336) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.349188 ± 0.00179973 (W 0.00166497) | 1.18414 ± 0.0185038 (W 0.0174989) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.386666 ± 0.00152111 (W 0.0023079) | 0.518543 ± 0.000617042 (W 0.00623277) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.43445 ± 0.000737176 (W 0.00270713) | 7.26625 ± 0.221392 (W 0.210057) | - | 🔵 colmat 5.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.716 ± 0.000676799 (W 0.00519521) | 3.82169 ± 0.0406678 (W 0.0553809) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.020029 ± 0.000285015 (W 0.00017589) | 0.033019 ± 0.000266333 (W 0.000452768) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.046449 ± 0.000485929 (W 0.000884489) | 0.161697 ± 0.00123712 (W 0.00136463) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.136576 ± 0.000446693 (W 0.000601739) | 0.325924 ± 0.000577372 (W 0.001725) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.212082 ± 0.000688361 (W 0.00117207) | 0.527412 ± 0.00318836 (W 0.00220281) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.63059 ± 0.00179358 (W 0.00225404) | 2.09267 ± 0.0112226 (W 0.011933) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.72688 ± 0.00253361 (W 0.00289039) | 12.4634 ± 0.630647 (W 0.0316517) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.484676 ± 0.00195619 (W 0.00140113) | 2.06554 ± 0.0358106 (W 0.0735815) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 8.46518 ± 0.0328601 (W 0.013932) | 47.0116 ± 0.162491 (W 0.290413) | - | 🔵 colmat 5.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.4687 ± 0.12174 (W 0.00809928) | 7.83061 ± 0.036269 (W 0.0168686) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.437646 ± 0.0012551 (W 0.00307068) | 0.448765 ± 0.00117277 (W 0.00211124) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.03436 ± 0.000175984 (W 9.73653e-05) | 0.047168 ± 0.000429582 (W 0.000378923) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024319 ± 0.000822904 (W 5.68348e-05) | 0.041988 ± 0.00041151 (W 0.000386676) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.080848 ± 0.000667643 (W 0.000430791) | 0.204952 ± 0.000893468 (W 0.00162211) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.080787 ± 0.000269735 (W 0.000873055) | 0.152865 ± 0.000764218 (W 0.00154645) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.195802 ± 0.000379548 (W 0.00119518) | 0.391076 ± 0.00440866 (W 0.00147107) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.223033 ± 0.00111657 (W 0.0016893) | 0.312259 ± 0.00533748 (W 0.00236739) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.328329 ± 0.00212316 (W 0.00100495) | 0.660418 ± 0.0024219 (W 0.00189567) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.386348 ± 0.00169063 (W 0.00173676) | 0.519321 ± 0.000734911 (W 0.00265879) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.965686 ± 0.000863148 (W 0.00165446) | 2.40769 ± 0.0200005 (W 0.0106634) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.30306 ± 0.0055275 (W 0.00470824) | 1.81591 ± 0.0132032 (W 0.0055339) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 5.0587 ± 0.0274303 (W 0.00843836) | 14.1801 ± 0.0444645 (W 0.0292731) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 6.08908 ± 0.0199238 (W 0.00721279) | 8.97092 ± 0.211027 (W 0.00951339) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.645343 ± 0.00144459 (W 0.0022808) | 2.16099 ± 0.0297161 (W 0.0665047) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.846838 ± 0.00359005 (W 0.00238532) | 1.18167 ± 0.0242989 (W 0.0275909) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.9514 ± 0.0574551 (W 0.0647674) | 54.2458 ± 0.271384 (W 0.202541) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 20.1782 ± 0.0240441 (W 0.0393953) | 25.2128 ± 1.93838 (W 0.0399528) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.79698 ± 0.143252 (W 0.0130364) | 8.15354 ± 0.0276377 (W 0.0145508) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 8.76496 ± 0.0708546 (W 0.0264581) | 11.7355 ± 0.238329 (W 0.0243172) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.457095 ± 0.00140486 (W 0.00472524) | 0.478198 ± 0.000504585 (W 0.0039182) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.331832 ± 0.0018597 (W 0.00162507) | 0.450986 ± 0.0190565 (W 0.00193178) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039679 ± 0.000168277 (W 0.000142152) | 0.078517 ± 0.000114548 (W 0.00011929) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040109 ± 0.000393417 (W 0.000150371) | 0.078659 ± 0.000133832 (W 0.000625936) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148234 ± 0.000624227 (W 0.00015729) | 0.30222 ± 0.000217093 (W 0.00108316) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148715 ± 0.000362493 (W 0.000275554) | 0.302 ± 0.000457656 (W 0.0010787) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.357696 ± 0.00143646 (W 0.00133434) | 0.686926 ± 0.00101102 (W 0.00123893) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.356826 ± 0.00248023 (W 0.00271594) | 0.692806 ± 0.00395368 (W 0.00113372) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.684118 ± 0.00392493 (W 0.00194046) | 1.21438 ± 0.00230197 (W 0.00610136) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.686367 ± 0.000652508 (W 0.00341924) | 1.21626 ± 0.00445097 (W 0.00704687) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.85955 ± 0.0106692 (W 0.00735085) | 6.37936 ± 0.0342967 (W 0.0300415) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.86437 ± 0.0114741 (W 0.00994598) | 6.43246 ± 0.0292774 (W 0.0338165) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 15.3673 ± 0.0311831 (W 0.0346224) | 29.3029 ± 0.122105 (W 0.045724) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 15.3514 ± 0.100509 (W 0.0246747) | 29.3892 ± 0.705485 (W 0.332464) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.689162 ± 0.00311662 (W 0.00326082) | 1.15881 ± 0.0103988 (W 0.00302442) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.691879 ± 0.00531127 (W 0.00294574) | 1.15952 ± 0.00362306 (W 0.00529244) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.7383 ± 0.0317519 (W 0.0147072) | 23.981 ± 0.0232868 (W 0.0214866) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.7198 ± 0.0141722 (W 0.0205263) | 23.9933 ± 0.0273066 (W 0.0402905) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.8212 ± 0.00322247 (W 0.0160673) | 19.9996 ± 0.0299489 (W 0.0336961) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.8434 ± 0.0235788 (W 0.0133852) | 20.0065 ± 0.0335352 (W 0.0204354) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.64763 ± 0.00130583 (W 0.00199413) | 1.09318 ± 0.00312199 (W 0.00304777) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.64914 ± 0.00155344 (W 0.0016736) | 1.09096 ± 0.00218935 (W 0.00354709) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101976 ± 0.000640147 (W 0.000655952) | 0.113366 ± 0.000177148 (W 0.000110133) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102126 ± 0.000463452 (W 0.000957695) | 0.114166 ± 0.000716569 (W 0.00014121) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.305374 ± 0.00154467 (W 0.00111212) | 0.422401 ± 0.00176425 (W 0.00110781) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.306628 ± 0.000542011 (W 0.00170799) | 0.423336 ± 0.000413111 (W 0.00123333) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.629206 ± 0.00114658 (W 0.000914384) | 1.19284 ± 0.00332514 (W 0.00689175) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.628589 ± 0.00225602 (W 0.00203413) | 1.19518 ± 0.00117782 (W 0.00183475) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.12406 ± 0.00491397 (W 0.0023094) | 1.59581 ± 0.00168537 (W 0.00683209) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.12762 ± 0.00367268 (W 0.00394838) | 1.59856 ± 0.00333657 (W 0.00544568) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.2638 ± 0.0148767 (W 0.00790075) | 8.02705 ± 0.0262074 (W 0.0393349) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.26214 ± 0.00571826 (W 0.00574857) | 8.0598 ± 0.0328987 (W 0.0321657) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.0537 ± 0.115237 (W 0.0617951) | 36.9955 ± 1.05762 (W 0.0465393) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 22.0167 ± 0.63605 (W 0.0360182) | 36.8837 ± 0.0394978 (W 0.101625) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.963095 ± 0.00325755 (W 0.00556733) | 1.4074 ± 0.00767092 (W 0.00474486) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.97219 ± 0.0129665 (W 0.0045364) | 1.41929 ± 0.00538427 (W 0.0047331) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 23.9674 ± 0.0271443 (W 0.0297327) | 32.6252 ± 0.0194476 (W 0.0558192) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 24.2297 ± 0.0212299 (W 0.0838888) | 32.6692 ± 0.0130764 (W 0.0564846) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 20.2537 ± 0.0342306 (W 0.0259937) | 28.8132 ± 0.0216685 (W 0.0586866) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 20.4185 ± 0.0386149 (W 0.0436039) | 28.8414 ± 0.0076229 (W 0.0451887) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.933536 ± 0.00199191 (W 0.00254428) | 1.41239 ± 0.00500798 (W 0.00332716) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.93785 ± 0.000771681 (W 0.00222575) | 1.41583 ± 0.00253741 (W 0.00310005) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047438 ± 0.00167946 (W 8.34883e-05) | 0.069069 ± 0.000349644 (W 0.000114587) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n32/b1 [api-inclusive]` | 0.048459 ± 0.00140479 (W 0.000135116) | 0.069507 ± 0.000294636 (W 0.000114036) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1` | 0.135615 ± 0.000719775 (W 0.000289106) | 0.257041 ± 0.000791149 (W 0.000843183) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.136595 ± 0.00031642 (W 0.000968728) | 0.257615 ± 0.000311196 (W 0.00131608) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.29277 ± 0.000590946 (W 0.000849286) | 0.573308 ± 0.00177143 (W 0.00209718) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.293494 ± 0.00120728 (W 0.00150754) | 0.575128 ± 0.000963258 (W 0.00108414) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.501853 ± 0.00111828 (W 0.00187341) | 1.16141 ± 0.00342311 (W 0.00191389) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.504663 ± 0.000280678 (W 0.00199054) | 1.16221 ± 0.0031207 (W 0.0017094) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.78806 ± 0.00649879 (W 0.00156846) | 4.11804 ± 0.0767928 (W 0.0605038) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.78485 ± 0.00336011 (W 0.00643893) | 4.23688 ± 0.00304772 (W 0.0627161) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.38072 ± 0.0188168 (W 0.0124219) | 15.8565 ± 0.319616 (W 0.0104086) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.39617 ± 0.0164352 (W 0.013905) | 16.5395 ± 0.0457835 (W 0.00878779) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.006709 ± 0.000174586 (W 0.000166373) | 0.00924 ± 0.000104403 (W 6.3461e-05) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00662 ± 0.000134536 (W 0.000141415) | 0.00926 ± 0.000100167 (W 4.49922e-05) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.022209 ± 0.00030788 (W 0.000535211) | 0.021599 ± 8.14453e-05 (W 0.000209853) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022309 ± 0.000175643 (W 0.000221179) | 0.02225 ± 0.00025743 (W 0.000236914) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.046198 ± 7.47685e-05 (W 0.000449633) | 0.046368 ± 0.000301464 (W 0.000656591) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.046018 ± 7.69502e-05 (W 0.000296999) | 0.04663 ± 0.000189088 (W 0.0010202) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.074178 ± 0.000411303 (W 0.000705438) | 0.073367 ± 0.000405586 (W 0.000320236) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.074247 ± 0.000517249 (W 0.000380092) | 0.073578 ± 0.00021185 (W 0.000443929) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.420905 ± 0.000623186 (W 0.00192567) | 0.418826 ± 0.00203983 (W 0.00144343) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.418005 ± 0.00247111 (W 0.00173019) | 0.417085 ± 0.00195839 (W 0.00217685) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.8089 ± 0.005386 (W 0.00508846) | 2.88417 ± 0.0130141 (W 0.00360835) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.80813 ± 0.00794268 (W 0.00339131) | 2.88132 ± 0.0731407 (W 0.00551357) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.134816 ± 0.00158302 (W 0.00109244) | 0.127136 ± 0.00162779 (W 0.000984368) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.133506 ± 0.000502693 (W 0.0014947) | 0.126545 ± 0.000735924 (W 0.00104079) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.38361 ± 0.0102311 (W 0.0102763) | 6.19998 ± 0.00935054 (W 0.0057916) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.36763 ± 0.0068539 (W 0.00866397) | 6.20542 ± 0.00688315 (W 0.00955858) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00607 ± 9.86577e-05 (W 3.77518e-05) | 0.00535 ± 6.08276e-05 (W 3.06301e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00723 ± 6.60328e-05 (W 0.000866716) | 0.00638 ± 9.29157e-05 (W 6.12372e-05) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02147 ± 0.0001805 (W 0.000167198) | 0.021789 ± 9.60902e-05 (W 0.000417604) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023999 ± 0.000180832 (W 0.000123666) | 0.024609 ± 0.000236714 (W 0.000591308) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.045779 ± 0.000457085 (W 0.000346298) | 0.050589 ± 0.00155291 (W 0.00134591) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.058129 ± 0.000289759 (W 0.000289433) | 0.060168 ± 0.000610246 (W 0.00191645) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077187 ± 0.00013191 (W 0.000639623) | 0.098666 ± 0.000704727 (W 0.001255) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.085757 ± 0.000548574 (W 0.0004189) | 0.109216 ± 0.000450463 (W 0.00131138) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.29996 ± 0.000721411 (W 0.00185915) | 0.428996 ± 0.00147346 (W 0.0100598) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.495563 ± 0.00428454 (W 0.00257213) | 0.466353 ± 0.00271152 (W 0.00361338) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.35732 ± 0.002459 (W 0.00270152) | 1.93773 ± 0.0231977 (W 0.0368198) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.15585 ± 0.0101909 (W 0.00607155) | 1.9869 ± 0.0227244 (W 0.0351836) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.238344 ± 0.000991906 (W 0.00109978) | 0.246154 ± 0.00120758 (W 0.00251488) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.256443 ± 0.0019471 (W 0.00115769) | 0.264506 ± 0.00191271 (W 0.00262933) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.26583 ± 0.020417 (W 0.00479445) | 4.64482 ± 0.00362667 (W 0.00904388) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.46555 ± 0.0310797 (W 0.00386565) | 4.85913 ± 0.0106843 (W 0.00842545) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.65978 ± 0.00284094 (W 0.00810102) | 3.24083 ± 0.180666 (W 0.264019) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.89496 ± 0.0048854 (W 0.00853103) | 3.62296 ± 0.0169792 (W 0.242065) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.096437 ± 0.000364651 (W 0.000222942) | 0.121446 ± 0.0218552 (W 0.0223005) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109677 ± 4e-05 (W 0.000443701) | 0.133816 ± 0.011435 (W 0.0165523) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00826 ± 2.51661e-05 (W 1.3274e-05) | 0.00703 ± 9.50438e-06 (W 4.85922e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00926 ± 0.000100898 (W 4.72144e-05) | 0.00807 ± 7.63763e-05 (W 4.93579e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.038129 ± 0.000235867 (W 6.51943e-05) | 0.034869 ± 0.000195192 (W 7.79179e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040229 ± 0.00026 (W 5.12855e-05) | 0.037079 ± 3.60555e-05 (W 6.1018e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.118966 ± 0.000550918 (W 0.000550112) | 0.100567 ± 8.56174e-05 (W 0.000751019) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.128076 ± 0.000547239 (W 0.00205384) | 0.107476 ± 0.000156251 (W 0.000674544) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.216313 ± 0.00144417 (W 0.00165675) | 0.233062 ± 0.000595007 (W 0.00118622) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.219023 ± 0.000495359 (W 0.00133564) | 0.234923 ± 0.000390816 (W 0.0012067) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.808943 ± 0.00911434 (W 0.00182248) | 2.06565 ± 0.00816825 (W 0.00594661) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.965707 ± 0.00430468 (W 0.00371018) | 2.06075 ± 0.00493039 (W 0.00741905) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.04468 ± 0.0021151 (W 0.00549607) | 11.2662 ± 0.0239609 (W 0.0105355) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.57317 ± 0.00620749 (W 0.010085) | 10.9914 ± 0.069125 (W 0.0100221) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.347581 ± 0.000299921 (W 0.00268857) | 0.605654 ± 0.000935268 (W 0.00153866) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.365714 ± 0.000300703 (W 0.00201463) | 0.61061 ± 0.000908174 (W 0.00280461) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.6751 ± 0.00622362 (W 0.0110249) | 11.6417 ± 0.00285761 (W 0.0163514) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.5866 ± 0.0133927 (W 0.0116324) | 11.5138 ± 0.00511932 (W 0.0099319) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 12.2509 ± 0.0272627 (W 0.0141628) | 23.7239 ± 0.00457106 (W 0.0431068) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.7304 ± 0.0233805 (W 0.00440253) | 22.4809 ± 0.123412 (W 0.0211966) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.438747 ± 0.000738805 (W 0.00175513) | 0.809467 ± 0.000987017 (W 0.002075) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.418656 ± 0.00153826 (W 0.00160257) | 0.798597 ± 0.00156495 (W 0.00293041) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00769 ± 6.08276e-06 (W 3.90666e-05) | 0.00766 ± 1.76163e-05 (W 1.49399e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00806 ± 4.04145e-05 (W 4.1427e-05) | 0.00802 ± 1.1547e-05 (W 3.22366e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043539 ± 3.60555e-05 (W 0.000118025) | 0.043639 ± 5.45619e-05 (W 9.62356e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044509 ± 9.50438e-05 (W 0.000130013) | 0.044609 ± 5.68624e-05 (W 0.000138384) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.065168 ± 0.000181348 (W 0.000121406) | 0.068418 ± 0.000326538 (W 0.000851612) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067818 ± 0.000108167 (W 0.000137281) | 0.071548 ± 0.000286706 (W 0.00029734) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111017 ± 0.000300511 (W 0.000204013) | 0.122766 ± 0.00105958 (W 0.00197381) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116656 ± 0.00015308 (W 0.00025046) | 0.127826 ± 0.000407419 (W 0.00267502) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.29586 ± 0.000462267 (W 0.001026) | 0.363777 ± 0.00396175 (W 0.0031815) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.3177 ± 0.00077291 (W 0.00120836) | 0.390136 ± 0.00475743 (W 0.00804838) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.885499 ± 0.000933924 (W 0.00230328) | 1.05319 ± 0.00796922 (W 0.0206837) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.969578 ± 0.00734907 (W 0.00201105) | 1.17648 ± 0.0446186 (W 0.0412956) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00079 ± 5.7735e-06 (W 1.92354e-05) | 0.00076 ± 0 (W 1.67332e-05) | 0.00073 ± 1.1547e-05 (W 1.67332e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00185 ± 1.1547e-05 (W 1.78885e-05) | 0.00177 ± 2.08167e-05 (W 1.87083e-05) | 0.00148 ± 5.19615e-06 (W 2.38747e-05) | · | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00309 ± 3.05505e-05 (W 3.56371e-05) | 0.00299 ± 3.78594e-05 (W 2.73861e-05) | 0.00239 ± 5.7735e-06 (W 1.89789e-05) | · | 🔴 colmat 1.29× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0044 ± 2.52389e-05 (W 5.35276e-05) | 0.00427 ± 1.47309e-05 (W 3.14356e-05) | 0.0035 ± 5.19615e-06 (W 2.07364e-05) | · | 🔴 colmat 1.26× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01072 ± 2.08167e-05 (W 0.000185227) | 0.01042 ± 3.60555e-05 (W 5.36405e-05) | 0.00965 ± 8.36082e-05 (W 2.45418e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.032099 ± 0.000479618 (W 0.000257041) | 0.030669 ± 0.000604345 (W 0.000410402) | 0.032229 ± 0.000226053 (W 0.000315643) | · | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00702 ± 6.65833e-05 (W 2.94958e-05) | 0.00602 ± 6.08276e-05 (W 8.60233e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00814 ± 4.16333e-05 (W 4.52018e-05) | 0.00708 ± 5.62168e-05 (W 4.31068e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02311 ± 9.17624e-05 (W 0.000122956) | 0.02286 ± 4.00042e-05 (W 0.000322269) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025579 ± 6e-05 (W 7.813e-05) | 0.02558 ± 0.000290964 (W 0.000667574) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.047089 ± 0.000232451 (W 0.000263306) | 0.050569 ± 0.000113578 (W 0.00066383) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.058599 ± 0.000925947 (W 0.000173911) | 0.060019 ± 2.58908e-05 (W 0.0016274) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.076748 ± 0.000135242 (W 0.000423674) | 0.098427 ± 0.000620511 (W 0.00138316) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.085117 ± 0.000459601 (W 0.000445974) | 0.105887 ± 0.000716129 (W 0.00102531) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.29107 ± 0.00160513 (W 0.00154134) | 0.399417 ± 0.00815276 (W 0.00663596) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.319079 ± 0.00120323 (W 0.00265189) | 0.434395 ± 0.00126665 (W 0.00500619) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.24451 ± 0.0015923 (W 0.0030103) | 1.6374 ± 0.0358517 (W 0.0347778) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.41302 ± 0.00588663 (W 0.003527) | 1.81136 ± 0.0344906 (W 0.0344792) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00909 ± 0.000188237 (W 3.8304e-05) | 0.026139 ± 4.2194e-05 (W 0.000246413) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040549 ± 0.00178214 (W 6.8558e-05) | 0.112336 ± 0.000871838 (W 0.000694064) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.124986 ± 0.000204546 (W 0.000356539) | 0.223091 ± 0.000760406 (W 0.000931952) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.195643 ± 0.00123077 (W 0.00112145) | 0.331608 ± 0.00307219 (W 0.00100111) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.57064 ± 0.00190785 (W 0.00114532) | 1.07819 ± 0.00493555 (W 0.00201871) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.53058 ± 0.00157382 (W 0.0047778) | 3.59564 ± 0.0165557 (W 0.00830037) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.426789 ± 0.00125349 (W 0.00207125) | 0.758236 ± 0.00223599 (W 0.00429224) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.79128 ± 0.00901504 (W 0.0104137) | 13.5187 ± 0.0496098 (W 0.0229907) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.48923 ± 0.0691874 (W 0.0101351) | 5.6662 ± 0.0807413 (W 0.00799683) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.221183 ± 0.000359676 (W 0.00119313) | 0.251643 ± 0.00125231 (W 0.00127195) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0215 ± 0.000180408 (W 2.53041e-05) | 0.040059 ± 6.5041e-05 (W 0.000300904) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.022889 ± 2.58908e-05 (W 5.63232e-05) | 0.041679 ± 6.7159e-05 (W 0.000239013) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.071337 ± 0.000263572 (W 0.000212175) | 0.146837 ± 0.00211971 (W 0.000990439) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.075627 ± 0.000221202 (W 0.000981486) | 0.151235 ± 0.00164724 (W 0.00122731) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.182443 ± 0.000260133 (W 0.00112922) | 0.283259 ± 0.00323261 (W 0.00189528) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.212801 ± 0.000677574 (W 0.00278819) | 0.311297 ± 0.00314271 (W 0.00177597) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.29782 ± 0.00099626 (W 0.0017616) | 0.446835 ± 0.00393208 (W 0.00265782) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.367368 ± 0.000706824 (W 0.00215978) | 0.505462 ± 0.00238143 (W 0.0025286) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.904389 ± 0.00212609 (W 0.00252361) | 1.4023 ± 0.00508872 (W 0.00354301) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.22966 ± 0.00325415 (W 0.00555872) | 1.71424 ± 0.00559874 (W 0.00860362) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.58272 ± 0.0115185 (W 0.00732675) | 5.67883 ± 0.0392044 (W 0.0115698) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.78222 ± 0.015853 (W 0.00873314) | 6.89993 ± 0.201809 (W 0.0203365) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.573692 ± 0.00172032 (W 0.00185344) | 0.901405 ± 0.000999557 (W 0.00391159) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.77681 ± 0.00070158 (W 0.00259574) | 1.14186 ± 0.0039893 (W 0.0264839) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 15.1638 ± 0.0305585 (W 0.013783) | 20.2099 ± 0.0287123 (W 0.0227326) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 18.4844 ± 0.0239146 (W 0.00730644) | 20.9297 ± 1.8466 (W 0.0237251) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.85651 ± 0.0410929 (W 0.00831263) | 6.02752 ± 0.00492001 (W 0.00822144) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 6.04786 ± 0.00950472 (W 0.0080229) | 6.42306 ± 0.0530476 (W 0.0109003) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.242624 ± 0.000900023 (W 0.00130548) | 0.281161 ± 0.000952387 (W 0.00165604) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.259112 ± 0.000302866 (W 0.00126504) | 0.302161 ± 0.001411 (W 0.00202515) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040069 ± 0.000164621 (W 0.000130254) | 0.078668 ± 0.000174586 (W 6.65973e-05) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040569 ± 9.64365e-05 (W 0.00037656) | 0.078628 ± 0.000129516 (W 0.000730042) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.147497 ± 0.000669277 (W 0.000280482) | 0.298279 ± 0.000412105 (W 0.00209988) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148117 ± 0.000225436 (W 0.001185) | 0.29805 ± 0.000246731 (W 0.000795711) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.360178 ± 0.000916342 (W 0.00124102) | 0.687156 ± 0.00122067 (W 0.00139098) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.359823 ± 0.000384074 (W 0.0016773) | 0.691827 ± 0.0040091 (W 0.00110105) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.667728 ± 0.00216204 (W 0.00343537) | 1.20013 ± 0.00434289 (W 0.00699288) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.671568 ± 0.00380359 (W 0.00116619) | 1.20289 ± 0.00292293 (W 0.00360554) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.76773 ± 0.0097792 (W 0.00829534) | 6.28248 ± 0.0196472 (W 0.0239625) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.76686 ± 0.00870816 (W 0.00851956) | 6.34014 ± 0.0212466 (W 0.0144756) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.148 ± 0.115192 (W 0.0181628) | 27.8479 ± 0.217591 (W 0.0494849) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.1557 ± 0.0386811 (W 0.0105186) | 27.3652 ± 0.0491173 (W 0.0733204) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.648653 ± 0.00151173 (W 0.00170101) | 1.09994 ± 0.00132106 (W 0.00288621) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.64985 ± 0.00277667 (W 0.00223795) | 1.10016 ± 0.00499856 (W 0.00485997) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 11.7678 ± 0.0169023 (W 0.0165013) | 19.9875 ± 0.0532309 (W 0.0382195) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.7872 ± 0.0125102 (W 0.0371153) | 20.0168 ± 0.0456284 (W 0.0460951) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 15.743 ± 0.0168019 (W 0.0146813) | 24.0606 ± 0.0610402 (W 0.0408648) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 15.7349 ± 0.00688602 (W 0.021888) | 23.9507 ± 0.0528408 (W 0.0430555) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.689088 ± 0.00164803 (W 0.00473086) | 1.14838 ± 0.0102799 (W 0.00420034) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.696299 ± 0.00142656 (W 0.00494978) | 1.14407 ± 0.00513439 (W 0.00335598) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104128 ± 0.00225849 (W 0.000170382) | 0.118336 ± 0.00181076 (W 0.000654546) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.101556 ± 0.00181865 (W 0.000931524) | 0.115346 ± 0.00078454 (W 0.000921732) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.304364 ± 0.000457314 (W 0.00104095) | 0.427106 ± 0.00532474 (W 0.00102163) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.305858 ± 0.000728429 (W 0.0016768) | 0.427193 ± 0.00076366 (W 0.00150807) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.625666 ± 0.0012458 (W 0.0024605) | 1.20278 ± 0.00309066 (W 0.00165486) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.627909 ± 0.00226157 (W 0.00242708) | 1.20744 ± 0.00396229 (W 0.00278562) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.10533 ± 0.00426708 (W 0.00150723) | 1.57898 ± 0.000903852 (W 0.00377244) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.11082 ± 0.00260321 (W 0.00319998) | 1.58727 ± 0.00549236 (W 0.00637665) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.1767 ± 0.013558 (W 0.0092846) | 7.91614 ± 0.0301388 (W 0.0494018) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.17941 ± 0.00751977 (W 0.00908197) | 8.00001 ± 0.0022066 (W 0.0309011) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.7635 ± 0.055978 (W 0.0236371) | 35.4271 ± 0.133948 (W 0.0747803) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 18.8125 ± 0.0670978 (W 0.0296089) | 34.9556 ± 0.0336549 (W 0.0530563) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.921705 ± 0.00265728 (W 0.00130635) | 1.39646 ± 0.00114013 (W 0.00377376) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.928546 ± 0.00546453 (W 0.00220469) | 1.40397 ± 0.00295647 (W 0.0051987) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.9485 ± 0.0302653 (W 0.0381322) | 28.5471 ± 0.0447056 (W 0.0467899) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 20.174 ± 0.0229419 (W 0.0230218) | 28.6548 ± 0.0741843 (W 0.0422431) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 24.2561 ± 0.0205362 (W 0.0364606) | 32.7763 ± 0.0109335 (W 0.0455927) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 24.4655 ± 0.0240722 (W 0.0274931) | 32.8431 ± 0.0702992 (W 0.0505457) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.983848 ± 0.00256947 (W 0.00444051) | 1.43385 ± 0.0068468 (W 0.00538848) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.98711 ± 0.00171641 (W 0.00506381) | 1.44139 ± 0.00667815 (W 0.00549172) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047478 ± 0.000248818 (W 0.000142583) | 0.069128 ± 0.000169512 (W 0.000919186) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047858 ± 0.000158767 (W 0.000192172) | 0.069777 ± 0.000494379 (W 0.000145909) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.135805 ± 0.000378289 (W 0.00111577) | 0.255375 ± 0.000848217 (W 0.000683484) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135815 ± 0.000498537 (W 0.000727949) | 0.256305 ± 0.000829279 (W 0.000946907) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.292014 ± 0.000472755 (W 0.000953043) | 0.574001 ± 0.00151518 (W 0.00128763) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.293364 ± 0.000903407 (W 0.00106942) | 0.57504 ± 0.000943737 (W 0.0016202) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.497343 ± 0.00189172 (W 0.00120882) | 1.15841 ± 0.000212166 (W 0.00100555) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.501602 ± 0.000879347 (W 0.0019776) | 1.16006 ± 0.0013886 (W 0.00130656) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.7571 ± 0.00569573 (W 0.0035172) | 4.19734 ± 0.00680153 (W 0.0637858) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.7577 ± 0.00441754 (W 0.00354532) | 4.06603 ± 0.00932232 (W 0.0678862) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.2508 ± 0.0253625 (W 0.0179062) | 15.0344 ± 0.0132857 (W 0.00947626) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.27516 ± 0.0157027 (W 0.0133322) | 15.1641 ± 0.0502295 (W 0.0180708) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00657 ± 6.98594e-05 (W 0.000105845) | 0.0094 ± 2.08167e-05 (W 5.39648e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00679 ± 7.50555e-05 (W 0.000133567) | 0.00943 ± 2.12211e-05 (W 0.000762144) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.021659 ± 5.54106e-05 (W 0.000270037) | 0.0208 ± 0.000106522 (W 9.49737e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.021669 ± 4.00042e-05 (W 0.000123929) | 0.02137 ± 0.000251496 (W 0.000190159) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.045448 ± 0.000110937 (W 0.000252753) | 0.045509 ± 0.000173494 (W 0.000787303) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.045018 ± 0.000397367 (W 0.00020731) | 0.045808 ± 0.000210064 (W 0.000858644) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.074208 ± 0.000170119 (W 0.000302953) | 0.073388 ± 0.00040764 (W 0.000368537) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.073987 ± 0.000944002 (W 0.000285185) | 0.073588 ± 0.00047411 (W 0.000263491) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.422566 ± 0.000835304 (W 0.00157878) | 0.417035 ± 0.00037117 (W 0.00132196) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.424157 ± 0.00113132 (W 0.00232973) | 0.418077 ± 0.0014717 (W 0.00142785) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.84334 ± 0.0022723 (W 0.00509818) | 2.82298 ± 0.00318302 (W 0.00760133) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.84227 ± 0.00634694 (W 0.00358837) | 2.81965 ± 0.0027475 (W 0.00473218) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.147485 ± 0.00221359 (W 0.000540132) | 0.144377 ± 0.00356944 (W 0.00077397) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.147866 ± 0.0048336 (W 0.00119426) | 0.148775 ± 0.00267699 (W 0.000984251) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.34319 ± 0.0212466 (W 0.00603837) | 7.20051 ± 0.0125051 (W 0.0191676) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.34964 ± 0.0226562 (W 0.00522103) | 7.22717 ± 0.0168177 (W 0.0205808) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/extern/upstream-faer --label evo2-small-aocl-j8584 --reps 5 --aa 3 --prime-ms 250 --threads 4 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T102921Z-evo2-small-aocl-j8584/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2950176.222 kHz, median 2969921.0 kHz; max 48.25 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 13482 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (517 sample(s) across 20 cell(s); recorded; run kept).**
</details>

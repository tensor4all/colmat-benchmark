# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T06:10:17.703914Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.81%, worst 62.59% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 110 of 1128 engine cells exceed 5% and carry `!`; median within-process relative SD 0.39%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 0.000108167 (W 6.68581e-05) | 0.00211 ± 6.50641e-05 (W 0.000163401) | 0.00088 ± 5.7735e-06 (W 4.30116e-05) | 🔵 colmat 2.20× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00242 ± 0.000128582 (W 0.000123791) | 0.01133 ± 0.000456107 (W 0.000785753) | 0.003279 ± 5.89661e-05 (W 0.000111311) | 🔵 colmat 4.68× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00596 ± 0.000257527 (W 5.75691e-05) | 0.038668 ± 0.000473716 (W 0.00838159) | 0.0066 ± 2.51661e-05 (W 0.000119876) | 🔵 colmat 6.49× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01372 ± 0.000117475 (W 4.76896e-05) | 0.052239 ± 0.00663544 (W 0.00151699) | 0.01359 ± 6.10765e-05 (W 7.15346e-05) | 🔵 colmat 3.81× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041678 ± 0.000164318 (W 8.96454e-05) | 0.077688 ± 0.00102578 (W 0.00236) | 0.039739 ± 0.00012897 (W 9.56724e-05) | 🔵 colmat 1.86× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.096947 ± 0.000822739 (W 0.000802683) | 0.111677 ± 0.014852 (W 0.0138117) | 0.098037 ± 0.00292622 (W 0.00118999) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.324421 ± 0.00271077 (W 0.00125997) | 0.327379 ± 0.00272261 (W 0.00292153) | 0.317129 ± 0.0166447 (W 0.000902595) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.781285 ± 0.00312528 (W 0.00406073) | 0.782316 ± 0.00195791 (W 0.00328146) | 1.11531 ± 0.0379211 (W 0.0218146) | · | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.59563 ± 0.00287939 (W 0.00864203) | 2.6119 ± 0.00593326 (W 0.00417428) | 2.58367 ± 0.257606 (W 0.00408874) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133986 ± 0.000196977 (W 0.000508845) | 0.186584 ± 0.000641756 (W 0.00129381) | 0.112786 ± 0.000661226 (W 0.000909681) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.144876 ± 0.000732776 (W 0.00205512) | 0.208723 ± 0.000669054 (W 0.0180946) | 0.177065 ± 0.00112579 (W 0.00190607) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.098947 ± 0.000627073 (W 0.000522303) | 0.120137 ± 0.0019948 (W 0.00197135) | 0.096717 ± 0.000103923 (W 0.000239123) | 🔵 colmat 1.21× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106547 ± 0.000958659 (W 0.000542962) | 0.117757 ± 0.00104534 (W 0.000784533) | 0.129986 ± 0.00182557 (W 0.000515394) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0009 ± 4.93288e-05 (W 5.68331e-05) | 0.00212 ± 3e-05 (W 9.85901e-05) | 0.00086 ± 5.7735e-06 (W 3.1305e-05) | 🔵 colmat 2.36× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00236 ± 1.1547e-05 (W 4.60435e-05) | 0.01126 ± 0.000275222 (W 0.000646754) | 0.00332 ± 2.64575e-05 (W 5.80362e-05) | 🔵 colmat 4.77× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00591 ± 6.08276e-05 (W 4.81664e-05) | 0.038399 ± 0.00927517 (W 0.00697905) | 0.00661 ± 3e-05 (W 0.000126219) | 🔵 colmat 6.50× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0137 ± 4.0129e-05 (W 7.29884e-05) | 0.049648 ± 0.0017568 (W 0.00497514) | 0.01345 ± 3.61985e-05 (W 0.000100096) | 🔵 colmat 3.62× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041719 ± 0.000228496 (W 0.000112722) | 0.078437 ± 0.000730573 (W 0.00159043) | 0.039749 ± 9.20887e-05 (W 0.000121352) | 🔵 colmat 1.88× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.098327 ± 0.000355949 (W 0.000230799) | 0.123887 ± 0.00863344 (W 0.012469) | 0.093807 ± 0.003537 (W 0.000380815) | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.64 of the difference) | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32085 ± 0.003584 (W 0.00153606) | 0.329019 ± 0.00232754 (W 0.00370172) | 0.31576 ± 0.0155911 (W 0.00162751) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.784457 ± 0.00374301 (W 0.00273622) | 0.782136 ± 0.000394893 (W 0.00338081) | 1.12676 ± 0.0025316 (W 0.00911967) | · | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60123 ± 0.0145708 (W 0.00553855) | 2.60612 ± 0.00478776 (W 0.00724264) | 2.96444 ± 0.0323481 (W 0.011909) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095787 ± 0.000150111 (W 0.00112153) | 0.405198 ± 0.00174387 (W 0.00579335) | 0.100307 ± 0.000927811 (W 0.00057483) | 🔵 colmat 4.23× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.145635 ± 0.00036795 (W 0.00220346) | 0.184535 ± 0.000953906 (W 0.00151137) | 0.182814 ± 0.000815341 (W 0.000941327) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.107707 ± 0.000542052 (W 0.000441667) | 0.118636 ± 0.000628517 (W 0.00136291) | 0.129696 ± 0.00154477 (W 0.00138846) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097207 ± 0.000450333 (W 0.000297555) | 0.120456 ± 0.000614519 (W 0.00112174) | 0.099047 ± 0.000859089 (W 0.000440616) | 🔵 colmat 1.24× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001499 ± 2.52389e-05 (W 4.14729e-05) | 0.00329 ± 1.52753e-05 (W 3.56371e-05) | 0.00244 ± 2.3094e-05 (W 4.27785e-05) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00693 ± 0.000242487 (W 5.04401e-05) | 0.019759 ± 0.000984122 (W 0.00198361) | 0.007849 ± 9.9985e-05 (W 6.87837e-05) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02047 ± 6.05558e-05 (W 4.87678e-05) | 0.041818 ± 0.000971049 (W 0.00274122) | 0.021429 ± 8.55395e-05 (W 6.85004e-05) | 🔵 colmat 2.04× faster than `faer` | · |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047079 ± 0.000290552 (W 5.63915e-05) | 0.065288 ± 0.000744849 (W 0.00197874) | 0.049209 ± 0.00045235 (W 0.000245694) | 🔵 colmat 1.39× faster than `faer` | · |  |
| `gemm/192x192x192/b1` | 0.155745 ± 0.000627933 (W 0.000464403) | 0.159545 ± 0.000499537 (W 0.00205841) | 0.164275 ± 0.000454313 (W 0.000832223) | · | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.376448 ± 0.00400393 (W 0.00137077) | 0.381919 ± 0.00133617 (W 0.00120972) | 0.484666 ± 0.00315091 (W 0.00164254) | · | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23339 ± 0.00294202 (W 0.00374476) | 1.23363 ± 0.00174358 (W 0.00401908) | 1.32291 ± 0.00320928 (W 0.00362918) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.91664 ± 0.00804053 (W 0.00620293) | 2.92081 ± 0.00245501 (W 0.00652923) | 3.85823 ± 0.00430722 (W 0.00558507) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.96904 ± 0.0111267 (W 0.00686452) | 9.94646 ± 0.0234119 (W 0.0119434) | 13.0698 ± 0.0115726 (W 0.0155382) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.391958 ± 0.00480184 (W 0.00153823) | 0.558283 ± 0.00173007 (W 0.00150899) | 0.395617 ± 0.00465178 (W 0.00253908) | 🔵 colmat 1.42× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.409376 ± 0.00133859 (W 0.00318103) | 0.489314 ± 0.000380114 (W 0.00238524) | 0.375478 ± 0.00809855 (W 0.00156664) | 🔵 colmat 1.20× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.375858 ± 0.00251096 (W 0.00137605) | 0.406917 ± 0.00326555 (W 0.00550698) | 0.390688 ± 0.000325115 (W 0.00108107) | 🔵 colmat 1.08× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385108 ± 0.00326538 (W 0.00185536) | 0.396678 ± 0.00174869 (W 0.00174568) | 0.467395 ± 0.00541607 (W 0.00179944) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00154 ± 2e-05 (W 3.96232e-05) | 0.0033 ± 1.52753e-05 (W 3.20936e-05) | 0.00247 ± 5e-05 (W 0.00011349) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006889 ± 0.000187981 (W 2.23674e-05) | 0.019559 ± 0.000714633 (W 0.00168758) | 0.00784 ± 1.1547e-05 (W 6.25476e-05) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020489 ± 0.000110604 (W 3.75127e-05) | 0.039999 ± 0.000765398 (W 0.00287336) | 0.021409 ± 6.15386e-05 (W 6.39789e-05) | 🔵 colmat 1.95× faster than `faer` | · |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047168 ± 0.000233303 (W 6.53475e-05) | 0.065028 ± 0.001321 (W 0.00199769) | 0.049408 ± 0.000182758 (W 0.000843707) | 🔵 colmat 1.38× faster than `faer` | · |  |
| `gemm/192x192x192/b1` | 0.156125 ± 0.00018735 (W 0.000284289) | 0.159165 ± 0.000631691 (W 0.00100479) | 0.163865 ± 0.000469539 (W 0.000844039) | · | · |  |
| `gemm/256x256x256/b1` | 0.380208 ± 0.00666922 (W 0.00131941) | 0.382658 ± 0.000273008 (W 0.00171453) | 0.486304 ± 0.000781646 (W 0.00121835) | · | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23432 ± 0.00361893 (W 0.00307646) | 1.23203 ± 0.000485003 (W 0.00386501) | 1.32668 ± 0.00502384 (W 0.00379529) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.91514 ± 0.00136398 (W 0.00365073) | 2.92423 ± 0.0126406 (W 0.0027182) | 3.86122 ± 0.00898186 (W 0.00620768) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.94095 ± 0.0263712 (W 0.00971195) | 9.95982 ± 0.0120484 (W 0.0102609) | 13.0979 ± 0.0171655 (W 0.00803329) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345739 ± 0.000450408 (W 0.0014283) | 0.982109 ± 0.00308633 (W 0.00228099) | 0.392378 ± 0.000959448 (W 0.00141508) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.409717 ± 0.000794393 (W 0.00154408) | 0.465176 ± 0.0010087 (W 0.00317763) | 0.416528 ± 0.00110222 (W 0.00174481) | 🔵 colmat 1.14× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.381648 ± 0.00230128 (W 0.00127107) | 0.397638 ± 0.00115675 (W 0.00150406) | 0.465046 ± 0.0027201 (W 0.00124666) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.375828 ± 0.00204075 (W 0.00122399) | 0.407897 ± 0.00137129 (W 0.0027101) | 0.393418 ± 0.000665307 (W 0.00148548) | 🔵 colmat 1.09× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1e-05 (W 3.91152e-05) | 0.00177 ± 7.54983e-05 (W 0.000105972) | 0.00173 ± 3.05505e-05 (W 8.41427e-05) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00186 ± 2.3094e-05 (W 0.000191233) | 0.00579 ± 0.000257747 (W 0.000391788) | 0.00296 ± 5.7735e-06 (W 4.20714e-05) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00348 ± 0.000141892 (W 0.000136858) | 0.019209 ± 0.000560063 (W 0.000946401) | 0.00483 ± 3.64737e-05 (W 0.000123102) | 🔵 colmat 5.52× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00704 ± 0.000190526 (W 0.000114936) | 0.045578 ± 0.0008468 (W 0.00119951) | 0.00764 ± 2.51661e-05 (W 5.06379e-05) | 🔵 colmat 6.47× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020819 ± 0.000100732 (W 5.68524e-05) | 0.115037 ± 0.0158729 (W 0.0240515) | 0.027359 ± 4.62637e-05 (W 0.000115022) | 🔵 colmat 5.53× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050678 ± 6.55744e-05 (W 0.000252455) | 0.122076 ± 0.00796274 (W 0.0139376) | 0.048118 ± 0.000173877 (W 0.000125293) | 🔵 colmat 2.41× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158065 ± 0.000531256 (W 0.00108211) | 0.230863 ± 0.00181302 (W 0.00427474) | 0.154755 ± 0.000880852 (W 0.000909102) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.376269 ± 0.00571135 (W 0.0015859) | 0.447726 ± 0.00756952 (W 0.0163993) | 0.489495 ± 0.0127431 (W 0.00243629) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29463 ± 0.00479496 (W 0.0055489) | 1.28795 ± 0.00336 (W 0.00315067) | 1.32815 ± 0.00576339 (W 0.00249944) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063668 ± 0.000690604 (W 0.000267357) | 0.178104 ± 0.000675006 (W 0.000692774) | 0.063508 ± 0.00628735 (W 0.00108557) | 🔵 colmat 2.80× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.053118 ± 0.00206278 (W 0.000808505) | 0.085667 ± 0.00259977 (W 0.000521881) | 0.049758 ± 0.000154791 (W 0.000178185) | 🔵 colmat 1.61× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.046728 ± 0.000603217 (W 0.000130307) | 0.060848 ± 0.00111429 (W 0.000950747) | 0.047468 ± 4.74377e-05 (W 0.000106678) | 🔵 colmat 1.30× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.055238 ± 0.00182897 (W 0.000297485) | 0.065868 ± 0.000471204 (W 0.00103305) | 0.057798 ± 0.000566304 (W 0.000816407) | 🔵 colmat 1.19× faster than `faer` | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 2e-05 (W 3.16228e-05) | 0.00168 ± 0.000102144 (W 0.000118533) | 0.00171 ± 5.7735e-06 (W 7.92465e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00175 ± 7e-05 (W 7.96254e-05) | 0.00578 ± 0.000350357 (W 0.000633501) | 0.00296 ± 6.35085e-06 (W 3.84708e-05) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00353 ± 0.000121244 (W 7.84615e-05) | 0.019169 ± 0.000246408 (W 0.00060741) | 0.00475 ± 1.52753e-05 (W 0.000142282) | 🔵 colmat 5.43× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0073 ± 0.000117189 (W 0.000109978) | 0.045178 ± 0.00483449 (W 0.00399312) | 0.007639 ± 3.00056e-05 (W 0.000122585) | 🔵 colmat 6.19× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02081 ± 9.50438e-06 (W 3.44572e-05) | 0.114606 ± 0.0245162 (W 0.0254773) | 0.027449 ± 4.6188e-05 (W 7.28375e-05) | 🔵 colmat 5.51× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050749 ± 0.000373547 (W 0.000819885) | 0.117026 ± 0.0104582 (W 0.0173102) | 0.048239 ± 0.000115023 (W 0.000154325) | 🔵 colmat 2.31× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158465 ± 0.000140475 (W 0.00027941) | 0.231633 ± 0.00103274 (W 0.0038514) | 0.154335 ± 0.000482113 (W 0.000765974) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.371668 ± 0.000707201 (W 0.00115267) | 0.436687 ± 0.018157 (W 0.0225308) | 0.488715 ± 0.0270321 (W 0.00151513) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.29332 ± 0.00427548 (W 0.00484824) | 1.29272 ± 0.00304314 (W 0.00392467) | 1.33895 ± 0.00676927 (W 0.00448404) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084747 ± 0.000170432 (W 0.000201366) | 0.237912 ± 0.00200694 (W 0.00454656) | 0.126276 ± 0.000629391 (W 0.000588277) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.057329 ± 8.98907e-05 (W 0.000152381) | 0.067578 ± 0.000362537 (W 0.000838302) | 0.056338 ± 0.000477619 (W 0.000434543) | 🔵 colmat 1.18× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.055339 ± 0.000923158 (W 0.000452847) | 0.066038 ± 0.00120658 (W 0.00187106) | 0.058538 ± 0.000319531 (W 0.00121934) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046639 ± 0.000825389 (W 0.000151262) | 0.060698 ± 0.00101799 (W 0.00158473) | 0.047549 ± 0.000104403 (W 9.52113e-05) | 🔵 colmat 1.30× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00116 ± 2.08167e-05 (W 3.11448e-05) | 0.00279 ± 0.000122202 (W 0.000115629) | 0.00214 ± 5.91636e-05 (W 0.000124419) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00386 ± 6.55744e-05 (W 4.03733e-05) | 0.01372 ± 0.000284623 (W 0.000861868) | 0.00457 ± 4.93288e-05 (W 6.2779e-05) | 🔵 colmat 3.55× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010619 ± 0.000289621 (W 5.79422e-05) | 0.042998 ± 0.00157617 (W 0.000910869) | 0.0113 ± 8.32666e-05 (W 7.46076e-05) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024579 ± 8.66025e-05 (W 6.2075e-05) | 0.052498 ± 0.00883666 (W 0.00511264) | 0.025109 ± 5.2915e-05 (W 8.61638e-05) | 🔵 colmat 2.14× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077708 ± 0.000223681 (W 0.000145894) | 0.109536 ± 0.00114561 (W 0.00171915) | 0.077617 ± 0.000217946 (W 0.000643334) | 🔵 colmat 1.41× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.182934 ± 0.00105241 (W 0.000751526) | 0.211383 ± 0.00136803 (W 0.00595349) | 0.188104 ± 0.00547272 (W 0.000996399) | 🔵 colmat 1.16× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.61592 ± 0.000160001 (W 0.001994) | 0.615411 ± 0.00199701 (W 0.00262083) | 0.612441 ± 0.00222919 (W 0.00149838) | · | · |  |
| `gemm/512x512x512/b1` | 1.48013 ± 0.00192151 (W 0.00407447) | 1.47632 ± 0.0017573 (W 0.00275735) | 2.20106 ± 0.0164229 (W 0.00625899) | · | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.94111 ± 0.0056688 (W 0.00654628) | 4.93772 ± 0.00541736 (W 0.0045181) | 5.06532 ± 0.0702908 (W 0.0101412) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.208504 ± 0.000646295 (W 0.00110129) | 0.281371 ± 0.000555068 (W 0.00164512) | 0.208363 ± 0.000809673 (W 0.00117832) | 🔵 colmat 1.35× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.206653 ± 0.0017693 (W 0.00220688) | 0.260451 ± 0.000695658 (W 0.00877728) | 0.191444 ± 0.0014243 (W 0.00132507) | 🔵 colmat 1.26× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.193714 ± 0.000274955 (W 0.000944334) | 0.216424 ± 0.000815351 (W 0.00112329) | 0.185334 ± 0.00143017 (W 0.000869184) | 🔵 colmat 1.12× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194484 ± 0.000667308 (W 0.00098953) | 0.204403 ± 0.00103392 (W 0.00135257) | 0.239803 ± 0.000621954 (W 0.00187503) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00116 ± 3.51188e-05 (W 5.26308e-05) | 0.00283 ± 1.52753e-05 (W 0.000124579) | 0.00206 ± 2e-05 (W 3.50714e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00392 ± 7.57188e-05 (W 4.82701e-05) | 0.013769 ± 0.000347132 (W 0.00108088) | 0.00455 ± 4e-05 (W 9.75203e-05) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01065 ± 9.65419e-05 (W 5.59848e-05) | 0.043838 ± 0.000224878 (W 0.0008904) | 0.01129 ± 1.18462e-05 (W 9.02569e-05) | 🔵 colmat 4.12× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024609 ± 3.25115e-05 (W 6.03017e-05) | 0.044518 ± 0.00771335 (W 0.00560798) | 0.025149 ± 6.94286e-05 (W 7.90462e-05) | 🔵 colmat 1.81× faster than `faer` (marginal: spread 0.76 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077748 ± 4.04145e-05 (W 9.69907e-05) | 0.109577 ± 0.000829719 (W 0.00238369) | 0.077468 ± 0.000205508 (W 7.91221e-05) | 🔵 colmat 1.41× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.184064 ± 0.0012183 (W 0.00102433) | 0.211234 ± 0.00163919 (W 0.0033756) | 0.192054 ± 0.00810656 (W 0.0010704) | 🔵 colmat 1.15× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.61419 ± 0.0015913 (W 0.0021424) | 0.618581 ± 0.00209383 (W 0.00169773) | 0.610522 ± 0.00206405 (W 0.00110657) | · | · |  |
| `gemm/512x512x512/b1` | 1.47696 ± 0.0011147 (W 0.00407757) | 1.4758 ± 0.00482655 (W 0.00216421) | 2.21639 ± 0.015329 (W 0.0139229) | · | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.94854 ± 0.0065089 (W 0.00676779) | 4.93518 ± 0.0029797 (W 0.00459444) | 5.08797 ± 0.0526842 (W 0.0152014) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.201663 ± 0.000500687 (W 0.000970782) | 0.520053 ± 0.00144113 (W 0.00452987) | 0.172795 ± 0.00141912 (W 0.00155302) | 🔵 colmat 2.58× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.204033 ± 0.000773421 (W 0.00190947) | 0.233922 ± 0.000351236 (W 0.00327253) | 0.227433 ± 0.000757914 (W 0.00354422) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.194554 ± 0.00138676 (W 0.00109146) | 0.204883 ± 0.00120764 (W 0.0011528) | 0.240043 ± 0.000245126 (W 0.00163008) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193374 ± 0.000416773 (W 0.00130999) | 0.216134 ± 0.000498769 (W 0.00241482) | 0.183595 ± 0.0012374 (W 0.00122354) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.174315 ± 0.00136344 (W 0.000911553) | 0.601242 ± 0.00910816 (W 0.00659988) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.183384 ± 0.00565949 (W 0.000932603) | 0.277261 ± 0.00285163 (W 0.00325592) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.72614 ± 0.0405081 (W 0.00665982) | 22.0222 ± 0.238749 (W 0.0615144) | - | 🔵 colmat 8.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.38666 ± 0.0418973 (W 0.00696879) | 7.97837 ± 0.0253353 (W 0.0198433) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.64206 ± 0.0419561 (W 0.00425031) | 34.74 ± 10.2565 (W 6.72756) | - | 🔵 colmat 21.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.93321 ± 0.0931817 (W 0.158073) | 8.15522 ± 0.279935 (W 0.472846) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.078067 ± 0.00114586 (W 0.00225336) | 0.671558 ± 0.241252 (W 0.25497) | - | 🔵 colmat 8.60× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.134036 ± 0.00392997 (W 0.000353945) | 0.252442 ± 0.00693238 (W 0.0116482) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32374 ± 0.00133135 (W 0.00185118) | 0.789105 ± 0.0298196 (W 0.0029239) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.333569 ± 0.0024265 (W 0.00125716) | 0.545613 ± 0.00265734 (W 0.00511762) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.6621 ± 0.0201299 (W 0.0365755) | 31.7199 ± 0.0807436 (W 0.0466993) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.58549 ± 0.0288382 (W 0.0350509) | 16.0964 ± 0.0597966 (W 0.192092) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.25433 ± 0.00797605 (W 0.00812163) | 10.4308 ± 0.0163321 (W 0.0103352) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5499 ± 0.0983845 (W 0.0158895) | 27.3464 ± 4.33207 (W 0.255264) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.232762 ± 0.00164453 (W 0.0018169) | 0.510884 ± 0.000495948 (W 0.00108821) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.358409 ± 0.0108 (W 0.00167113) | 0.832651 ± 0.00404855 (W 0.00277495) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.363018 ± 0.00105089 (W 0.00158044) | 1.96458 ± 0.0336987 (W 0.0778141) | - | 🔵 colmat 5.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.27694 ± 0.0092818 (W 0.0119397) | 48.3013 ± 1.82916 (W 0.211017) | - | 🔵 colmat 7.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.54289 ± 0.0899456 (W 0.0213731) | 5.67046 ± 0.14473 (W 0.0103617) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.388487 ± 0.000195977 (W 0.00445935) | 0.440956 ± 0.0032052 (W 0.00259197) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.457236 ± 0.00318804 (W 0.00223684) | 2.01084 ± 0.108676 (W 0.0354901) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.657229 ± 0.00354103 (W 0.00288291) | 0.881312 ± 0.0200659 (W 0.0142138) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.6284 ± 0.183991 (W 0.0249474) | 52.1925 ± 0.0881313 (W 0.153454) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 14.5861 ± 0.083802 (W 0.0200423) | 16.9262 ± 1.99278 (W 0.279331) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.678 ± 0.0430545 (W 0.0163313) | 5.80603 ± 0.115198 (W 0.0257938) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 5.59167 ± 0.104793 (W 0.0381861) | 9.01689 ± 0.417956 (W 0.0154942) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.402077 ± 0.0025516 (W 0.00371921) | 0.453516 ± 0.00333104 (W 0.00415585) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.216553 ± 0.00735973 (W 0.00125989) | 0.33179 ± 0.0029645 (W 0.00154049) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.563992 ± 0.00269373 (W 0.00373797) | 0.998288 ± 0.00726842 (W 0.00502626) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.569163 ± 0.00223003 (W 0.00506435) | 0.99284 ± 0.00786362 (W 0.00380824) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.5195 ± 0.0188143 (W 0.0206478) | 19.6086 ± 0.0200265 (W 0.0275015) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.5823 ± 0.0377344 (W 0.0283545) | 19.5963 ± 0.0852 (W 0.0255179) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.49722 ± 0.0131522 (W 0.0111624) | 15.5507 ± 0.0199685 (W 0.023444) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.482 ± 0.00931348 (W 0.0132024) | 15.5528 ± 0.0120509 (W 0.0185419) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.515184 ± 0.00187192 (W 0.00177323) | 0.94393 ± 0.00197566 (W 0.00371452) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.514663 ± 0.000200866 (W 0.00206384) | 0.947 ± 0.00389393 (W 0.00800907) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.833954 ± 0.0159616 (W 0.00329108) | 1.36035 ± 0.00285454 (W 0.00244623) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.839014 ± 0.010514 (W 0.00159483) | 1.36726 ± 0.00289756 (W 0.00605521) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.3833 ± 0.0076574 (W 0.0192592) | 25.3782 ± 0.0275117 (W 0.059665) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.4833 ± 0.0574127 (W 0.0412503) | 25.5273 ± 0.0393796 (W 0.0422839) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.3789 ± 0.018742 (W 0.0221091) | 21.4692 ± 0.010633 (W 0.0446748) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.3962 ± 0.0173828 (W 0.0197083) | 21.548 ± 0.0179548 (W 0.0717325) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.781136 ± 0.00255605 (W 0.0032856) | 1.32741 ± 0.00247005 (W 0.00535949) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.785206 ± 0.00279175 (W 0.00170729) | 1.32813 ± 0.00720255 (W 0.00336024) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.082728 ± 0.00245963 (W 0.00198652) | 0.075298 ± 0.00146029 (W 0.0014546) | - | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.080157 ± 0.00210163 (W 0.00188203) | 0.074198 ± 0.000756446 (W 0.000733002) | - | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.75723 ± 0.00469803 (W 0.0064646) | 3.60796 ± 0.0137492 (W 0.0846161) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.75118 ± 0.00990984 (W 0.00750256) | 3.61206 ± 0.0220999 (W 0.0219375) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.110236 ± 0.000162973 (W 0.00053485) | 0.211553 ± 0.000783858 (W 0.00137216) | 0.134496 ± 0.000578129 (W 0.000972918) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129016 ± 0.000783518 (W 0.000755546) | 0.228163 ± 0.000575007 (W 0.00156175) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.00098 ± 0.0158858 (W 0.00368334) | 3.65275 ± 0.00807792 (W 0.0079473) | 4.57367 ± 0.102762 (W 0.010747) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.21665 ± 0.0116561 (W 0.0070145) | 3.89755 ± 0.00544844 (W 0.0087636) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.52903 ± 0.00788928 (W 0.00379884) | 3.00995 ± 0.150303 (W 0.197526) | 4.71256 ± 0.00403772 (W 0.0114472) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 3.08× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.77237 ± 0.00647519 (W 0.00883624) | 2.77046 ± 0.118549 (W 0.1513) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.058488 ± 0.000251595 (W 0.000311175) | 0.088518 ± 0.00322811 (W 0.0099899) | 0.066407 ± 0.000846198 (W 0.000347903) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071328 ± 0.000613841 (W 0.000372034) | 0.099586 ± 0.00988213 (W 0.00825905) | - | 🔵 colmat 1.40× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.259952 ± 0.00151218 (W 0.00231183) | 0.526903 ± 0.0019616 (W 0.00244711) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.277401 ± 0.00252243 (W 0.00171041) | 0.490105 ± 0.0076981 (W 0.00201658) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.69739 ± 0.00649562 (W 0.00859055) | 10.2837 ± 0.0526344 (W 0.0667553) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.22571 ± 0.00807111 (W 0.0142053) | 9.70806 ± 0.0791401 (W 0.0610475) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.69711 ± 0.0312272 (W 0.0109706) | 22.4702 ± 0.0255954 (W 0.0984248) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.42431 ± 0.0290051 (W 0.0107155) | 20.7452 ± 0.056215 (W 0.101095) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.296531 ± 0.000740345 (W 0.00141987) | 0.721677 ± 0.00101072 (W 0.00220461) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.29955 ± 0.00210333 (W 0.00153468) | 0.690418 ± 0.0038313 (W 0.00273372) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.32316 ± 0.000325935 (W 0.00172391) | 0.529023 ± 0.00145324 (W 0.00344326) | 0.402397 ± 0.00347379 (W 0.00303987) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 5.83403 ± 0.00768967 (W 0.00483431) | 8.46752 ± 0.144149 (W 0.0114917) | 4.37971 ± 0.0175105 (W 0.00764137) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.91776 ± 0.00382139 (W 0.00514212) | 3.03342 ± 0.00599347 (W 0.00839493) | 16.0416 ± 0.0243168 (W 0.0274865) | · | 🔵 colmat 5.50× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.126116 ± 0.000285518 (W 0.000451227) | 0.155475 ± 0.000818372 (W 0.000850189) | 0.663849 ± 0.002815 (W 0.00382389) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 5.26× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.411287 ± 0.00164648 (W 0.00165242) | 0.617661 ± 0.00236159 (W 0.0028623) | 0.748607 ± 0.00911527 (W 0.0104087) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.592232 ± 0.00374234 (W 0.00257749) | 0.817275 ± 0.00959247 (W 0.0203529) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 9.54854 ± 0.00986721 (W 0.0185911) | 11.9148 ± 0.0161201 (W 0.0428184) | 12.6749 ± 0.0474747 (W 0.0274486) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 12.9264 ± 0.0250631 (W 0.0254734) | 15.8853 ± 1.86558 (W 0.0266598) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.11081 ± 0.00584901 (W 0.00495684) | 3.24104 ± 0.0107325 (W 0.00568871) | 17.2139 ± 0.0290783 (W 0.0374191) | · | 🔵 colmat 5.53× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 3.44429 ± 0.00483116 (W 0.00576121) | 3.6175 ± 0.0803702 (W 0.0140462) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.137795 ± 0.000419941 (W 0.000630584) | 0.167725 ± 0.0013826 (W 0.00132988) | 0.731777 ± 0.00265905 (W 0.0046423) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 5.31× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.151895 ± 0.000390193 (W 0.00106424) | 0.187524 ± 0.00106028 (W 0.000707835) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.517214 ± 0.00174846 (W 0.00169681) | 0.936521 ± 0.00122308 (W 0.00366846) | 0.65272 ± 0.00413088 (W 0.00297026) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.515784 ± 0.00181298 (W 0.00216635) | 0.938151 ± 0.00139394 (W 0.0038413) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 9.42659 ± 0.00780324 (W 0.0147987) | 15.5765 ± 0.0249525 (W 0.0248437) | 10.6847 ± 0.0328021 (W 0.0193979) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.44042 ± 0.0130523 (W 0.0167327) | 15.5608 ± 0.00553231 (W 0.0144829) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.4656 ± 0.0272518 (W 0.0274216) | 19.651 ± 0.019767 (W 0.0238591) | 40.1102 ± 0.0821636 (W 0.105266) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.98× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.4956 ± 0.0232193 (W 0.0297576) | 19.6636 ± 0.0275584 (W 0.0190903) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.561732 ± 0.00161174 (W 0.00422935) | 0.97834 ± 0.00879419 (W 0.00500104) | 1.36276 ± 0.00381247 (W 0.00416233) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.561362 ± 0.000469716 (W 0.00353195) | 0.982939 ± 0.00312148 (W 0.00488042) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.787685 ± 0.00275509 (W 0.00328439) | 1.323 ± 0.00116453 (W 0.00270964) | 1.31003 ± 0.00778792 (W 0.00530273) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.793655 ± 0.00179528 (W 0.0022595) | 1.33317 ± 0.00203271 (W 0.0051329) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.397 ± 0.0133734 (W 0.0337002) | 21.4121 ± 0.0430003 (W 0.0285363) | 25.2517 ± 0.139848 (W 0.0356462) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.4337 ± 0.0187872 (W 0.0270286) | 21.4925 ± 0.0558943 (W 0.0318195) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.3158 ± 0.00782843 (W 0.0284936) | 25.3468 ± 0.0263039 (W 0.04068) | 78.1164 ± 0.233999 (W 1.72515) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 4.04× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.4317 ± 0.00801493 (W 0.0204004) | 25.5038 ± 0.0482348 (W 0.063482) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.837044 ± 0.00180286 (W 0.00558265) | 1.36315 ± 0.0038021 (W 0.00409243) | 2.83853 ± 0.0280585 (W 0.0427369) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.838363 ± 0.00216693 (W 0.00421651) | 1.375 ± 0.00664301 (W 0.00439374) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.104887 ± 0.00306837 (W 0.00150966) | 0.096997 ± 0.00269438 (W 0.000592891) | 0.196413 ± 0.00306338 (W 0.00162659) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.75 of the difference) | 🔵 colmat 1.87× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.104636 ± 0.00178102 (W 0.00164272) | 0.097177 ± 0.000725695 (W 0.000994168) | 0.34106 ± 0.00209775 (W 0.00408342) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 3.26× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.49547 ± 0.0264469 (W 0.0129806) | 4.37161 ± 0.0705132 (W 0.0217823) | 6.244 ± 0.144208 (W 0.0120529) | · | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.55795 ± 0.122593 (W 0.102664) | 4.37467 ± 0.0315911 (W 0.0163771) | 7.6255 ± 0.0578038 (W 0.0134675) | · | 🔵 colmat 1.67× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.33708 ± 0.000982528 (W 0.00133749) | 0.880383 ± 0.0226802 (W 0.00961493) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.374648 ± 0.000382466 (W 0.00110677) | 0.487765 ± 0.00440314 (W 0.00187206) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.66039 ± 0.0514026 (W 0.0333409) | 41.3872 ± 0.200136 (W 0.164965) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.9041 ± 0.169689 (W 0.0871472) | 17.7122 ± 0.0369408 (W 0.0347567) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.63729 ± 0.0408596 (W 0.0186688) | 40.4705 ± 0.220755 (W 7.1719) | - | 🔵 colmat 8.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.14428 ± 0.0319332 (W 0.023649) | 13.1968 ± 1.55145 (W 0.538071) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.160655 ± 0.00108786 (W 0.0013341) | 1.15558 ± 0.277043 (W 0.226838) | - | 🔵 colmat 7.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.238503 ± 0.000273191 (W 0.000803432) | 0.30276 ± 0.00371801 (W 0.0205221) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.557172 ± 0.00376512 (W 0.00209586) | 1.81428 ± 0.055711 (W 0.0197636) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.608821 ± 0.00387923 (W 0.00252684) | 1.18139 ± 0.00643179 (W 0.00277034) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 20.3957 ± 0.0339343 (W 0.0310763) | 55.6342 ± 0.191703 (W 0.0707368) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 22.2445 ± 0.134583 (W 0.0898597) | 33.8825 ± 0.67597 (W 0.0424259) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 18.0508 ± 0.0422185 (W 0.0276714) | 20.7123 ± 0.0502562 (W 0.026407) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 22.7986 ± 0.155889 (W 0.0270329) | 48.181 ± 1.68219 (W 0.0611752) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.405417 ± 0.00177972 (W 0.00226635) | 1.06714 ± 0.00558897 (W 0.00213414) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.532273 ± 0.00106284 (W 0.00236464) | 1.68591 ± 0.046891 (W 0.00767478) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.664139 ± 0.00211462 (W 0.00160205) | 2.40071 ± 0.0185265 (W 0.0300822) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 16.4045 ± 0.0651131 (W 0.0347756) | 81.6488 ± 3.97971 (W 0.195749) | - | 🔵 colmat 4.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 11.9836 ± 0.127405 (W 0.0135857) | 12.4913 ± 0.33937 (W 0.0169408) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.535593 ± 0.00488157 (W 0.00234707) | 0.596601 ± 0.00170004 (W 0.00252664) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.927701 ± 0.00144762 (W 0.00335432) | 2.65785 ± 0.0292983 (W 0.0256816) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.36431 ± 0.00404666 (W 0.00609648) | 1.68653 ± 0.0283714 (W 0.0252449) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 31.3771 ± 0.0483936 (W 0.144694) | 94.2878 ± 0.529073 (W 0.87788) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 39.582 ± 0.312253 (W 0.104737) | 50.6899 ± 0.128851 (W 0.168154) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 12.6717 ± 0.224739 (W 0.0214339) | 13.0429 ± 0.086579 (W 0.0169368) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 13.841 ± 0.0960734 (W 0.0405943) | 15.6602 ± 0.0459666 (W 0.0203755) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.572352 ± 0.00351563 (W 0.00432216) | 0.640929 ± 0.0014538 (W 0.00302294) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.471295 ± 0.000799661 (W 0.00204374) | 0.570991 ± 0.0014517 (W 0.00221479) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.96419 ± 0.0259891 (W 0.00467903) | 1.45736 ± 0.0159233 (W 0.00895818) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.969159 ± 0.00243151 (W 0.00138492) | 1.45937 ± 0.00182828 (W 0.0019439) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 28.8949 ± 0.0531227 (W 0.0626062) | 39.1496 ± 0.0263952 (W 0.050984) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 28.8081 ± 0.0072656 (W 0.0583307) | 39.1553 ± 0.0620347 (W 0.0500637) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 20.1345 ± 0.335712 (W 0.0486403) | 30.0076 ± 0.0655507 (W 0.0226134) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 20.1897 ± 0.26393 (W 0.0505471) | 30.0936 ± 0.0135952 (W 0.0471749) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.90434 ± 0.00684054 (W 0.00311507) | 1.39708 ± 0.00382902 (W 0.00243472) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.907271 ± 0.00434829 (W 0.00260585) | 1.39986 ± 0.00185211 (W 0.00343985) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.45837 ± 0.00734635 (W 0.00506582) | 2.08223 ± 0.00907672 (W 0.00279727) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.4749 ± 0.0229821 (W 0.0044404) | 2.09967 ± 0.00416358 (W 0.00523851) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 45.8347 ± 0.122302 (W 0.059121) | 55.8257 ± 0.129424 (W 0.0801397) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 46.0507 ± 0.109315 (W 0.0338976) | 56.2125 ± 0.162515 (W 0.0914016) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 37.7649 ± 0.0416859 (W 0.0608512) | 47.3901 ± 0.105985 (W 0.027576) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 37.9126 ± 0.0164437 (W 0.0407272) | 47.6609 ± 0.122686 (W 0.0330741) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.413 ± 0.00861984 (W 0.00405088) | 2.04191 ± 0.00561345 (W 0.00332478) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.42151 ± 0.012967 (W 0.003414) | 2.06031 ± 0.0160072 (W 0.00880851) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.241861 ± 0.00218152 (W 0.000690287) | 0.227752 ± 0.00198262 (W 0.00160602) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.244392 ± 0.0016964 (W 0.00132568) | 0.227822 ± 0.000148224 (W 0.00142811) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.4594 ± 0.0496965 (W 0.02881) | 13.0429 ± 0.020484 (W 0.0397896) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.4535 ± 0.0117061 (W 0.0390527) | 13.0466 ± 0.0416911 (W 0.0379792) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.267541 ± 0.00150284 (W 0.00173938) | 0.386778 ± 0.00286583 (W 0.00221629) | 0.300401 ± 0.000557393 (W 0.00133141) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.30592 ± 0.00115833 (W 0.00118787) | 0.419606 ± 0.00122519 (W 0.00156754) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.12496 ± 0.00903907 (W 0.0187172) | 8.12044 ± 0.0273001 (W 0.0138471) | 6.41845 ± 0.0666253 (W 0.0175406) | 🔵 colmat 1.33× faster than `faer` | · |  |
| `lu/4096x256/b1 [api-inclusive]` | 6.68283 ± 0.00921929 (W 0.0176312) | 8.71508 ± 0.0226286 (W 0.0193488) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.56618 ± 0.0234989 (W 0.00850342) | 8.457 ± 0.404461 (W 0.642695) | 12.0825 ± 0.00435728 (W 0.00866208) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.15022 ± 0.00565606 (W 0.0184078) | 7.46743 ± 0.793825 (W 0.695173) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.135396 ± 0.000374767 (W 0.00033003) | 0.201933 ± 0.00759016 (W 0.0298908) | 0.128886 ± 0.000121533 (W 0.000765003) | 🔵 colmat 1.49× faster than `faer` | · | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.164345 ± 0.000704245 (W 0.000787963) | 0.216254 ± 0.022836 (W 0.0182512) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.495424 ± 0.00164545 (W 0.00138611) | 1.09797 ± 0.00365037 (W 0.00200657) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.530384 ± 0.0010434 (W 0.00196999) | 1.10177 ± 0.00339095 (W 0.00247831) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.4301 ± 0.022753 (W 0.0285956) | 20.8487 ± 0.00888101 (W 0.0254458) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 19.1923 ± 0.094966 (W 0.0232774) | 20.5545 ± 0.0400103 (W 0.0213628) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 22.1856 ± 0.576341 (W 0.0404439) | 40.7926 ± 0.213308 (W 0.0493971) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 19.9199 ± 0.0919881 (W 0.0161324) | 39.2689 ± 0.099092 (W 0.0723712) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.438186 ± 0.00541825 (W 0.00267654) | 1.52248 ± 0.00148229 (W 0.0060754) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.448686 ± 0.00342786 (W 0.0025485) | 1.49448 ± 0.0244884 (W 0.00902872) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.62471 ± 0.00177004 (W 0.00287003) | 0.911272 ± 0.00236154 (W 0.00339034) | 0.854404 ± 0.0103813 (W 0.00562415) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 14.6319 ± 0.0239459 (W 0.0189737) | 18.8495 ± 0.0349889 (W 0.0164239) | 34.6206 ± 0.393953 (W 0.0383645) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.49513 ± 0.0188777 (W 0.0114915) | 9.67669 ± 0.0436018 (W 0.0235196) | 47.0385 ± 0.183607 (W 0.139076) | · | 🔵 colmat 4.95× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.328239 ± 0.000385522 (W 0.00117422) | 0.362489 ± 0.000185014 (W 0.00133307) | 1.25175 ± 0.0154267 (W 0.00558904) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.81× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.900991 ± 0.0025565 (W 0.00327866) | 1.17225 ± 0.00432142 (W 0.00482016) | 1.52822 ± 0.0126165 (W 0.00293538) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.28341 ± 0.00403356 (W 0.00422231) | 1.60082 ± 0.0284937 (W 0.00254742) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 28.1294 ± 0.112258 (W 0.0159449) | 32.3889 ± 0.0671135 (W 0.024129) | 57.0288 ± 1.5174 (W 0.38298) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 36.8811 ± 0.153396 (W 0.121868) | 41.4021 ± 4.47469 (W 0.315674) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.1218 ± 0.0503973 (W 0.0231754) | 10.3895 ± 0.0414103 (W 0.0229467) | 49.1618 ± 0.540068 (W 0.0716181) | · | 🔵 colmat 4.86× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.5118 ± 0.0272957 (W 0.0145948) | 10.7888 ± 0.0214956 (W 0.0147961) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.363418 ± 0.000664941 (W 0.00145276) | 0.408438 ± 0.00116068 (W 0.00196975) | 1.35635 ± 0.0118592 (W 0.00215958) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.73× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.397498 ± 0.00118569 (W 0.00237762) | 0.446015 ± 0.000216472 (W 0.00176803) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.910351 ± 0.000321865 (W 0.00215925) | 1.40324 ± 0.00352638 (W 0.0034196) | 1.16206 ± 0.0379342 (W 0.0112557) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.912152 ± 0.00299523 (W 0.002559) | 1.4081 ± 0.00267653 (W 0.00402556) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 20.098 ± 0.0251524 (W 0.0615627) | 30.1355 ± 0.128515 (W 0.0380093) | 43.0472 ± 0.0662165 (W 0.0607055) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 20.0784 ± 0.0231993 (W 0.0437021) | 30.0652 ± 0.112428 (W 0.0398137) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 28.836 ± 0.0144835 (W 0.0750033) | 39.0723 ± 2.43922 (W 0.0408256) | 119.775 ± 1.19205 (W 3.43046) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 4.15× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 28.8148 ± 0.0360924 (W 0.0750521) | 39.1936 ± 2.52936 (W 0.0919839) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.969968 ± 0.0633797 (W 0.00279345) | 1.45844 ± 0.0041864 (W 0.00478991) | 2.4509 ± 0.037881 (W 0.0103867) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.970419 ± 0.00194072 (W 0.00375541) | 1.45928 ± 0.00709297 (W 0.00330647) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.38637 ± 0.00188697 (W 0.00423551) | 2.01628 ± 0.00406099 (W 0.00259774) | 2.39558 ± 0.0221371 (W 0.00700508) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.40254 ± 0.00680785 (W 0.00338625) | 2.03656 ± 0.00306607 (W 0.00446429) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 37.2843 ± 0.0647403 (W 0.047288) | 46.9605 ± 0.0285899 (W 0.0448898) | 88.0321 ± 0.309202 (W 0.172115) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 37.5328 ± 0.0505126 (W 0.0265269) | 47.3276 ± 0.0518577 (W 0.0575106) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 46.2036 ± 0.0712415 (W 0.13522) | 56.3065 ± 0.03034 (W 0.0514254) | 237.642 ± 1.84014 (W 3.74268) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 5.14× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 46.4197 ± 0.21478 (W 0.0377687) | 56.5912 ± 0.31941 (W 0.121187) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.49494 ± 0.0117568 (W 0.00767249) | 2.11039 ± 0.0030544 (W 0.00245109) | 4.89425 ± 0.0793694 (W 0.00628707) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.4822 ± 0.014069 (W 0.00412996) | 2.12264 ± 0.00265482 (W 0.00313562) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.290411 ± 0.00306816 (W 0.00195491) | 0.261902 ± 0.0106477 (W 0.00193331) | 0.421507 ± 0.00430114 (W 0.0035967) | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.67 of the difference) | 🔵 colmat 1.45× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.287461 ± 0.00192624 (W 0.00173261) | 0.263012 ± 0.00114579 (W 0.00130523) | 0.62693 ± 0.0137553 (W 0.00408231) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.18× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 15.109 ± 0.144007 (W 0.0321328) | 15.153 ± 0.146961 (W 0.0276939) | 15.2922 ± 0.668442 (W 0.0228798) | · | · | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 15.2667 ± 0.195225 (W 0.0191586) | 14.9948 ± 0.205436 (W 0.04023) | 22.1606 ± 0.523951 (W 0.0316792) | · | 🔵 colmat 1.45× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.140966 ± 0.00128543 (W 0.000877804) | 0.523003 ± 0.00578391 (W 0.005784) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.159875 ± 0.000398037 (W 0.000646746) | 0.195274 ± 0.0011973 (W 0.00419494) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.14484 ± 0.0293656 (W 0.0181092) | 15.8304 ± 0.103216 (W 0.0547393) | - | 🔵 colmat 7.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.84037 ± 0.0116908 (W 0.0257237) | 4.88123 ± 0.0181177 (W 0.0177859) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.976099 ± 0.0134563 (W 0.00656945) | 22.4699 ± 5.60015 (W 5.06002) | - | 🔵 colmat 23.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.38995 ± 0.0433432 (W 0.0658677) | 7.1223 ± 1.83668 (W 0.171462) | - | 🔵 colmat 2.10× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.051578 ± 0.000243379 (W 0.000467435) | 1.07694 ± 0.260569 (W 0.212926) | - | 🔵 colmat 20.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.125837 ± 0.000338492 (W 0.000293017) | 0.223052 ± 0.00273729 (W 0.00985647) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.253822 ± 0.00297686 (W 0.00166057) | 0.61229 ± 0.00182123 (W 0.00560107) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.271871 ± 0.000634114 (W 0.00150053) | 0.339079 ± 0.0045559 (W 0.00351457) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.224 ± 0.0142123 (W 0.043118) | 18.6495 ± 0.0718419 (W 0.0223401) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.95502 ± 0.00784513 (W 0.0654872) | 8.25073 ± 0.0354763 (W 0.0474654) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.48819 ± 0.0196268 (W 0.00767317) | 6.20214 ± 0.0118339 (W 0.00941) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.16836 ± 0.114833 (W 0.132389) | 17.0814 ± 3.19552 (W 0.0404401) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.164614 ± 0.000690507 (W 0.0011643) | 0.30658 ± 0.00142902 (W 0.00146876) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.340019 ± 0.000590957 (W 0.00128956) | 0.699398 ± 0.00277489 (W 0.00210576) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30965 ± 0.000853903 (W 0.00146989) | 1.4078 ± 0.0122378 (W 0.0225525) | - | 🔵 colmat 4.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.60091 ± 0.0417385 (W 0.0230164) | 33.2732 ± 0.123114 (W 0.13253) | - | 🔵 colmat 7.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.31999 ± 0.231859 (W 0.0127321) | 4.44534 ± 0.0693885 (W 0.0199883) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.372938 ± 0.00491456 (W 0.00348746) | 0.427576 ± 0.00193967 (W 0.0030687) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.369358 ± 0.00128784 (W 0.00252496) | 1.5069 ± 0.018044 (W 0.0341368) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.460515 ± 0.000980916 (W 0.00223318) | 0.593731 ± 0.0137305 (W 0.0152868) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.73192 ± 0.0842009 (W 0.0208291) | 35.3087 ± 0.170445 (W 0.109867) | - | 🔵 colmat 5.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 8.56642 ± 0.0935446 (W 0.0182166) | 11.4289 ± 0.843361 (W 0.0245742) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.27158 ± 0.394796 (W 0.0188315) | 4.46434 ± 0.0709047 (W 0.0114605) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.50837 ± 0.0141084 (W 0.0218019) | 7.58362 ± 0.177923 (W 0.0145423) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.387618 ± 0.00166815 (W 0.00302947) | 0.444896 ± 0.00243582 (W 0.00216734) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.229262 ± 0.0028407 (W 0.00347633) | 0.31258 ± 0.00268748 (W 0.00173319) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.454986 ± 0.00289363 (W 0.00257299) | 0.826374 ± 0.00600934 (W 0.00423367) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.453446 ± 0.00303709 (W 0.00469355) | 0.822034 ± 0.001144 (W 0.00493874) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.98316 ± 0.0114744 (W 0.00884517) | 13.4821 ± 0.056672 (W 0.0265931) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.01622 ± 0.0070934 (W 0.0150367) | 13.4318 ± 0.026457 (W 0.0249224) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.85173 ± 0.0051362 (W 0.0212763) | 11.2916 ± 0.0171625 (W 0.0145146) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.80729 ± 0.0103441 (W 0.00898643) | 11.2881 ± 0.0317973 (W 0.0233903) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.414556 ± 0.00099917 (W 0.0011905) | 0.797104 ± 0.00245807 (W 0.00294721) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.413677 ± 0.00159943 (W 0.00103823) | 0.801345 ± 0.00300981 (W 0.00243792) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.64576 ± 0.0121767 (W 0.00164117) | 0.976628 ± 0.00276437 (W 0.00343138) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.645319 ± 0.00397768 (W 0.00242363) | 0.987259 ± 0.018819 (W 0.00486907) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.8421 ± 0.0119496 (W 0.0126997) | 16.4508 ± 0.059201 (W 0.0214185) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 12.0986 ± 0.0911412 (W 0.0191796) | 16.5369 ± 0.108026 (W 0.0461153) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.77171 ± 0.0243583 (W 0.0182281) | 14.6692 ± 0.0475598 (W 0.0168158) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.92057 ± 0.0904905 (W 0.010013) | 14.6641 ± 0.0305847 (W 0.0320686) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.61345 ± 0.00176263 (W 0.00162749) | 0.971979 ± 0.000492524 (W 0.00274433) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.617501 ± 0.0106657 (W 0.00156608) | 0.978459 ± 0.000566951 (W 0.00381219) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.047568 ± 0.00125597 (W 0.00125247) | 0.044438 ± 0.00041282 (W 0.000803335) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048709 ± 0.00113358 (W 0.00138713) | 0.044129 ± 0.000330606 (W 0.000868066) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.67367 ± 0.00381073 (W 0.0105868) | 1.66966 ± 0.00514945 (W 0.00480633) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.67304 ± 0.00228803 (W 0.00383094) | 1.66732 ± 0.00153964 (W 0.00557953) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.084897 ± 0.000316212 (W 0.000658574) | 0.154965 ± 0.00227575 (W 0.00205224) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095027 ± 0.00111969 (W 0.000608865) | 0.163855 ± 0.00155795 (W 0.00167942) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.39066 ± 0.0127634 (W 0.00414641) | 2.51982 ± 0.0108754 (W 0.0112929) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.53028 ± 0.00970155 (W 0.00405877) | 2.66449 ± 0.011685 (W 0.00926657) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02541 ± 0.00346359 (W 0.00389512) | 1.63833 ± 0.00170518 (W 0.0969314) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.15357 ± 0.00324422 (W 0.00327514) | 1.79506 ± 0.105051 (W 0.139487) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.049979 ± 0.000242941 (W 0.000198331) | 0.075728 ± 0.0131453 (W 0.0122521) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.056618 ± 0.000168405 (W 0.000245962) | 0.084177 ± 0.000803561 (W 0.00988579) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.194774 ± 0.000589738 (W 0.00120242) | 0.31924 ± 0.000470415 (W 0.00160959) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.208193 ± 0.000829452 (W 0.00781063) | 0.314499 ± 0.00919655 (W 0.00778001) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 4.8997 ± 0.0232597 (W 0.0172765) | 6.20169 ± 0.0113319 (W 0.0226531) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.65399 ± 0.00656333 (W 0.00428555) | 5.92856 ± 0.018234 (W 0.0579184) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.28678 ± 0.0457935 (W 0.01047) | 12.0641 ± 0.0450575 (W 0.016608) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.9317 ± 0.0305994 (W 0.0063717) | 11.586 ± 0.185755 (W 0.0352064) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.276801 ± 0.00863559 (W 0.00153436) | 0.562522 ± 0.00479006 (W 0.00349866) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.277001 ± 0.00126115 (W 0.00197661) | 0.544603 ± 0.00569189 (W 0.00412816) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.254032 ± 0.000810901 (W 0.0013041) | 0.490593 ± 0.00544405 (W 0.00382273) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.04543 ± 0.00923989 (W 0.00388005) | 6.5986 ± 0.010682 (W 0.0218202) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.99066 ± 0.0182601 (W 0.00709258) | 2.19071 ± 0.00710834 (W 0.00840791) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.100127 ± 0.000181475 (W 0.000204196) | 0.135016 ± 0.000618547 (W 0.00195758) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.30564 ± 0.0013874 (W 0.00118731) | 0.536982 ± 0.00422299 (W 0.00255237) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.389358 ± 0.00179716 (W 0.00197232) | 0.579881 ± 0.0135594 (W 0.0124267) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.05862 ± 0.00695643 (W 0.00909835) | 8.63303 ± 0.0470331 (W 0.0123813) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.60477 ± 0.0554643 (W 0.0173283) | 9.16705 ± 0.0804968 (W 0.0174154) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.12177 ± 0.000336274 (W 0.00464882) | 2.32423 ± 0.00709958 (W 0.0106535) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 2.28554 ± 0.0068047 (W 0.00612056) | 2.5457 ± 0.0180651 (W 0.0117993) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.108766 ± 7.89958e-05 (W 0.000173379) | 0.149795 ± 0.000141774 (W 0.00129753) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.157715 ± 0.00339312 (W 0.00334457) | 0.163255 ± 0.000578475 (W 0.000809126) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.417927 ± 0.000850416 (W 0.00105334) | 0.801134 ± 0.00366574 (W 0.00373745) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.419617 ± 0.000613699 (W 0.00157947) | 0.800445 ± 0.00105455 (W 0.00409496) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.72937 ± 0.00536884 (W 0.0060555) | 11.3315 ± 0.0209443 (W 0.0206335) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.72727 ± 0.0616778 (W 0.0059716) | 11.3123 ± 0.0289603 (W 0.00928686) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.9382 ± 0.0166646 (W 0.00829974) | 13.477 ± 0.0279078 (W 0.0134195) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.93129 ± 0.0345855 (W 0.00467779) | 13.4583 ± 0.0432095 (W 0.0263945) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.456295 ± 0.000548124 (W 0.00266976) | 0.824733 ± 0.00363402 (W 0.00384313) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.456146 ± 0.0020699 (W 0.00213657) | 0.830384 ± 0.00412282 (W 0.00339498) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.61066 ± 0.00146199 (W 0.00182561) | 0.988048 ± 0.00336815 (W 0.00535256) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.61393 ± 0.00114455 (W 0.00156588) | 0.990898 ± 0.00128912 (W 0.00368353) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.79553 ± 0.0603019 (W 0.00806864) | 14.7136 ± 0.0722458 (W 0.0376912) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.93645 ± 0.0663205 (W 0.0125574) | 14.7838 ± 0.0990544 (W 0.0744468) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.8502 ± 0.0537511 (W 0.0216008) | 16.3668 ± 0.0476778 (W 0.035151) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 12.0105 ± 0.0650984 (W 0.038333) | 16.429 ± 0.10877 (W 0.0291269) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.648519 ± 0.00205663 (W 0.00183377) | 0.978969 ± 0.0188319 (W 0.00318309) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.64675 ± 0.000213854 (W 0.00335424) | 0.976139 ± 0.00393699 (W 0.00420146) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.053039 ± 0.000350942 (W 0.000476794) | 0.050219 ± 0.000110259 (W 0.000982411) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.053208 ± 0.00025697 (W 0.000368382) | 0.050058 ± 0.000141387 (W 0.000407392) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.98552 ± 0.0104089 (W 0.00623657) | 1.94499 ± 0.0051359 (W 0.00303369) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.98358 ± 0.00854428 (W 0.00220226) | 1.95676 ± 0.0127618 (W 0.00994926) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.298381 ± 0.00146293 (W 0.00158122) | 0.59316 ± 0.00514325 (W 0.00508567) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.317549 ± 0.000861574 (W 0.00132001) | 0.31704 ± 0.00638517 (W 0.0025569) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.05559 ± 0.0214155 (W 0.0163932) | 21.8728 ± 0.180981 (W 0.088016) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.24666 ± 0.0284342 (W 0.0137905) | 8.96059 ± 0.0165896 (W 0.0138975) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.68767 ± 0.0154463 (W 0.014974) | 27.1221 ± 7.84366 (W 7.01934) | - | 🔵 colmat 10.09× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.61679 ± 0.0263507 (W 0.0282123) | 9.47217 ± 2.36812 (W 0.474639) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.117716 ± 0.00106443 (W 0.00099597) | 1.20065 ± 0.264321 (W 0.263315) | - | 🔵 colmat 10.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.179594 ± 0.000982395 (W 0.00119546) | 0.305671 ± 0.018173 (W 0.0171576) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.411027 ± 0.00114422 (W 0.000954866) | 0.895022 ± 0.00417604 (W 0.0032043) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.433906 ± 0.00276679 (W 0.00230455) | 0.704566 ± 0.00286385 (W 0.00402049) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0132 ± 0.0223836 (W 0.0200684) | 32.7925 ± 0.0286451 (W 0.047734) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.2418 ± 0.0103816 (W 0.0364893) | 18.4067 ± 0.0483652 (W 0.0168871) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.22152 ± 0.0102472 (W 0.0147149) | 11.4172 ± 0.027196 (W 0.0208475) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.9359 ± 0.0497146 (W 0.131889) | 29.2014 ± 2.61632 (W 0.386029) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.252922 ± 0.00189413 (W 0.00154336) | 0.572752 ± 0.00137219 (W 0.00157566) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.405527 ± 0.00436897 (W 0.0035813) | 0.94618 ± 0.00327732 (W 0.00241633) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.476305 ± 0.00130585 (W 0.00168845) | 2.10267 ± 0.0454511 (W 0.0750136) | - | 🔵 colmat 4.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 10.1837 ± 0.0402793 (W 0.012935) | 47.197 ± 0.0549767 (W 0.184434) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.49651 ± 0.0495488 (W 0.0117353) | 7.80424 ± 0.100543 (W 0.0173016) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.430347 ± 0.0012145 (W 0.00183278) | 0.450836 ± 0.00190322 (W 0.00215771) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.62761 ± 0.000536582 (W 0.00218752) | 2.11726 ± 0.100095 (W 0.0546624) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.831003 ± 0.00267075 (W 0.00324002) | 1.17291 ± 0.00648716 (W 0.0262864) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.4228 ± 0.13011 (W 0.0363537) | 54.0867 ± 0.0550393 (W 0.190596) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 21.4917 ± 0.0356056 (W 0.0363022) | 24.8989 ± 1.99112 (W 0.0478165) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.87344 ± 0.258456 (W 0.016018) | 8.19298 ± 0.0192367 (W 0.0149077) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 8.79637 ± 0.0164857 (W 0.0817245) | 11.6322 ± 0.134817 (W 0.0172102) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.453805 ± 0.000583895 (W 0.00220191) | 0.479144 ± 0.00127565 (W 0.00315299) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.32647 ± 0.00205068 (W 0.00103074) | 0.449956 ± 0.004597 (W 0.00235875) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.672699 ± 0.00286974 (W 0.00235204) | 1.1352 ± 0.000228649 (W 0.00382467) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.671659 ± 0.00133849 (W 0.00488517) | 1.13727 ± 0.00331704 (W 0.00617338) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 17.0681 ± 0.0198976 (W 0.0179993) | 23.9292 ± 0.0207644 (W 0.0246745) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 17.0912 ± 0.0655464 (W 0.0230349) | 23.9397 ± 0.0341742 (W 0.0274394) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.1478 ± 0.0149263 (W 0.0107617) | 19.9262 ± 0.0100766 (W 0.0250346) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.1589 ± 0.0152972 (W 0.0127838) | 19.904 ± 0.014852 (W 0.0310153) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.63105 ± 0.0028353 (W 0.00121939) | 1.07471 ± 0.000984788 (W 0.00422706) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.631661 ± 0.00114637 (W 0.00152251) | 1.07759 ± 0.00478969 (W 0.00229059) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.972848 ± 0.00524631 (W 0.00321856) | 1.39836 ± 0.0067673 (W 0.00327952) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.982738 ± 0.00571245 (W 0.00457212) | 1.40496 ± 0.00288177 (W 0.00692652) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 25.5467 ± 0.0438445 (W 0.0705778) | 32.5721 ± 0.0577694 (W 0.0457959) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 25.7551 ± 0.0749898 (W 0.0646113) | 32.6473 ± 0.0433352 (W 0.0466187) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.8589 ± 0.0553821 (W 0.0278413) | 28.7737 ± 0.0345288 (W 0.0329014) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 21.9464 ± 0.0730128 (W 0.051428) | 28.8403 ± 0.044902 (W 0.0220174) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.95139 ± 0.00230226 (W 0.00103653) | 1.39377 ± 0.00886185 (W 0.00432232) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.953629 ± 0.00562676 (W 0.00233751) | 1.39762 ± 0.000913794 (W 0.00410769) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.135026 ± 0.0032376 (W 0.00123373) | 0.126506 ± 0.00194562 (W 0.00111556) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.133986 ± 0.000711787 (W 0.00159926) | 0.126406 ± 0.0003895 (W 0.00147083) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.33261 ± 0.0323657 (W 0.00876019) | 6.18376 ± 0.00766986 (W 0.00824771) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.3239 ± 0.0287978 (W 0.0133353) | 6.16866 ± 0.00192982 (W 0.00857307) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.233593 ± 0.000470698 (W 0.00120978) | 0.245072 ± 0.00116397 (W 0.00190609) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.251632 ± 0.00168589 (W 0.00115796) | 0.263011 ± 0.000711646 (W 0.00147742) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.22767 ± 0.01333 (W 0.00531605) | 4.65101 ± 0.00761431 (W 0.0110202) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.4214 ± 0.0170111 (W 0.00461492) | 4.85686 ± 0.00565843 (W 0.00797909) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.66784 ± 0.00461473 (W 0.00649966) | 3.39058 ± 0.00467435 (W 0.28824) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.93102 ± 0.00386888 (W 0.00465997) | 3.59959 ± 0.0333025 (W 0.323017) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.094327 ± 0.000281129 (W 0.000173235) | 0.122086 ± 0.0112627 (W 0.0182669) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.108077 ± 0.000480867 (W 0.000462265) | 0.133136 ± 0.017767 (W 0.0139867) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.339618 ± 0.000864107 (W 0.00132938) | 0.648639 ± 0.00330397 (W 0.00106107) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.364488 ± 0.0010741 (W 0.00166082) | 0.649369 ± 0.0013136 (W 0.002975) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.5973 ± 0.0208416 (W 0.00759031) | 12.2857 ± 0.00851142 (W 0.0123729) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.5413 ± 0.0250011 (W 0.0154937) | 12.1394 ± 0.0106784 (W 0.00821816) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.0031 ± 0.0178417 (W 0.0134609) | 23.7296 ± 0.12544 (W 0.113083) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.3023 ± 0.0534047 (W 0.00967094) | 22.5275 ± 0.047428 (W 0.0336118) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32738 ± 0.00162031 (W 0.00139136) | 0.814724 ± 0.0031633 (W 0.00123768) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.332919 ± 0.00174167 (W 0.00243768) | 0.807745 ± 0.00793393 (W 0.00314896) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.428336 ± 0.00241373 (W 0.00165522) | 0.743266 ± 0.0023844 (W 0.00404851) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 9.78102 ± 0.018105 (W 0.00969552) | 13.2132 ± 0.0281384 (W 0.0461336) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.54098 ± 0.058816 (W 0.00729128) | 5.75518 ± 0.0680164 (W 0.00851221) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.214433 ± 0.00163638 (W 0.0013431) | 0.250662 ± 0.000780342 (W 0.00127103) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.570552 ± 0.000988534 (W 0.00203228) | 0.884062 ± 0.00293177 (W 0.00332257) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.759756 ± 0.00242304 (W 0.00381686) | 1.12465 ± 0.00183485 (W 0.00735461) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 16.497 ± 0.0193196 (W 0.0238726) | 19.9086 ± 0.0256207 (W 0.0168723) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 19.6407 ± 0.0614599 (W 0.0197806) | 20.6343 ± 1.92797 (W 0.0255738) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.85966 ± 0.0685773 (W 0.0113192) | 6.02843 ± 0.0107182 (W 0.00647335) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 6.00398 ± 0.00785406 (W 0.00709191) | 6.32283 ± 0.0176807 (W 0.00910254) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.234432 ± 0.000314415 (W 0.00116206) | 0.278871 ± 0.00250755 (W 0.00151662) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.251162 ± 0.000157162 (W 0.00116779) | 0.30257 ± 0.000836799 (W 0.00178932) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.632861 ± 0.000570606 (W 0.00162548) | 1.07617 ± 0.00218968 (W 0.0067565) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.63355 ± 0.00210903 (W 0.00118265) | 1.07441 ± 0.00421335 (W 0.00312629) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.1349 ± 0.0229226 (W 0.0173526) | 19.9085 ± 0.030344 (W 0.0164653) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.1451 ± 0.0102958 (W 0.0153515) | 19.9365 ± 0.0259415 (W 0.00819139) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 17.0679 ± 0.0023288 (W 0.0159158) | 23.936 ± 0.0163042 (W 0.0222622) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 17.1252 ± 0.00792665 (W 0.0253267) | 23.9252 ± 0.03595 (W 0.0311616) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.676429 ± 0.00609627 (W 0.0024589) | 1.11846 ± 0.0128625 (W 0.00515938) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.673488 ± 0.00245695 (W 0.00564786) | 1.12544 ± 0.00661413 (W 0.00333432) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.93871 ± 0.00313821 (W 0.00112834) | 1.37997 ± 0.0196419 (W 0.00370374) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.938251 ± 0.00408487 (W 0.00133694) | 1.38765 ± 0.00397996 (W 0.0044587) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.5416 ± 0.021675 (W 0.0247875) | 28.5638 ± 0.0464064 (W 0.0350985) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.6524 ± 0.0411696 (W 0.0437822) | 28.6674 ± 0.0294939 (W 0.0387664) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 25.8827 ± 0.0484953 (W 0.0779706) | 32.6491 ± 0.0734262 (W 0.0319464) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 25.9471 ± 0.0420415 (W 0.0279261) | 32.8267 ± 0.0408179 (W 0.216998) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.993869 ± 0.0043316 (W 0.00307995) | 1.40815 ± 0.00118013 (W 0.00484802) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.00476 ± 0.00393969 (W 0.00875046) | 1.43302 ± 0.0143825 (W 0.00541956) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.154475 ± 0.0016305 (W 0.00126782) | 0.142965 ± 0.00324603 (W 0.00102124) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.152915 ± 0.00191239 (W 0.0012971) | 0.143536 ± 0.00369089 (W 0.000691853) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 7.2587 ± 0.073114 (W 0.0180851) | 7.15694 ± 0.0316432 (W 0.0140977) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 7.24442 ± 0.0392925 (W 0.0178014) | 7.2136 ± 0.0276147 (W 0.0293591) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `ddb251afe9280b9e146564889ec8cf325162712d`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `d4226c5d8a9e356c6860db92591ac6fb4b907cde3fb3dbd163ea965f372941cc`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-small-aocl-t4-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T054721Z-p276.2-small-aocl-t4-a/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 24 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2928703.01 kHz, median 2968744.0 kHz; max 49.5 °C; observer `8-15`; min_freq_khz 2850000 (18 cell(s), 5235 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (320 sample(s) across 13 cell(s); recorded; run kept).**
</details>

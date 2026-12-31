# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-29T18:29:13.556273Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.07%, worst 302.15% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 92 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.68%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00118 ± 2.08167e-05 (W 2.71698e-05) | 0.00208 ± 6.1101e-05 (W 0.000121943) | 0.00079 ± 1.52753e-05 (W 2.68328e-05) | 🔵 colmat 1.76× faster than `faer` | 🔴 colmat 1.49× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00256 ± 5.2915e-05 (W 3.03315e-05) | 0.01101 ± 0.000462313 (W 0.000715222) | 0.00579 ± 1.73205e-05 (W 2.8376e-05) | 🔵 colmat 4.30× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00603 ± 5.50757e-05 (W 4.41611e-05) | 0.037668 ± 0.00924643 (W 0.00718961) | 0.019329 ± 0.000204647 (W 2.55402e-05) | 🔵 colmat 6.25× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01423 ± 9e-05 (W 9.54427e-05) | 0.038719 ± 0.0054975 (W 0.0102357) | 0.02029 ± 0.000204158 (W 0.000118124) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042439 ± 0.000113725 (W 0.000127076) | 0.078558 ± 0.000869245 (W 0.00345169) | 0.056579 ± 3.64737e-05 (W 0.00031531) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.098027 ± 0.00025658 (W 0.000123167) | 0.130686 ± 0.0144426 (W 0.0127579) | 0.129226 ± 0.000888669 (W 0.00148808) | 🔵 colmat 1.33× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 1.32× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.3199 ± 0.000808352 (W 0.00140579) | 0.329069 ± 0.000326859 (W 0.00385408) | 0.405718 ± 0.000485833 (W 0.00325644) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.785196 ± 0.000924743 (W 0.00292379) | 0.785606 ± 0.00209841 (W 0.00292151) | 0.924061 ± 0.00109197 (W 0.00192134) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.60457 ± 0.00521047 (W 0.00704339) | 2.61599 ± 0.0032686 (W 0.00971739) | 3.04195 ± 0.0204926 (W 0.00542057) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133336 ± 0.000500633 (W 0.000541074) | 0.186764 ± 0.000698642 (W 0.00100156) | 0.201704 ± 0.000407063 (W 0.00114659) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.163715 ± 0.0111868 (W 0.00162184) | 0.209673 ± 0.00131514 (W 0.00130001) | 0.209223 ± 0.000178214 (W 0.00143672) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100377 ± 0.000317857 (W 0.000383049) | 0.122426 ± 0.000936162 (W 0.00100817) | 0.140486 ± 0.00036775 (W 0.00047167) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107387 ± 0.000280643 (W 0.000504845) | 0.119446 ± 0.000807459 (W 0.00124231) | 0.146635 ± 0.000531131 (W 0.00140356) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00122 ± 1.52753e-05 (W 2.30217e-05) | 0.0021 ± 0.000119304 (W 0.000102904) | 0.00078 ± 1e-05 (W 2.60768e-05) | 🔵 colmat 1.72× faster than `faer` | 🔴 colmat 1.56× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00251 ± 1.1547e-05 (W 1.3274e-05) | 0.01086 ± 0.000535659 (W 0.000886555) | 0.00576 ± 5.7735e-06 (W 1.91364e-05) | 🔵 colmat 4.33× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00595 ± 2.0502e-05 (W 4.65854e-05) | 0.022 ± 0.000120652 (W 0.00901487) | 0.019339 ± 2.91605e-05 (W 2.89534e-05) | 🔵 colmat 3.70× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01418 ± 0.00010583 (W 5.65447e-05) | 0.051269 ± 0.0133906 (W 0.00528872) | 0.020089 ± 0.000138684 (W 0.000199136) | 🔵 colmat 3.62× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042229 ± 0.000183576 (W 7.38322e-05) | 0.078087 ± 0.00112398 (W 0.00278613) | 0.056248 ± 0.000312143 (W 0.000133478) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.098417 ± 0.000369098 (W 0.000267731) | 0.133746 ± 0.00751077 (W 0.0144002) | 0.129476 ± 0.000219317 (W 0.00103362) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32146 ± 0.0012265 (W 0.000927836) | 0.33116 ± 0.00224634 (W 0.00253047) | 0.404058 ± 0.00024531 (W 0.00335137) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.785736 ± 0.00193693 (W 0.00297256) | 0.782685 ± 0.00327628 (W 0.00217883) | 0.925321 ± 0.00142553 (W 0.00301797) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.61406 ± 0.00433212 (W 0.0115772) | 2.62568 ± 0.011827 (W 0.00761227) | 3.0463 ± 0.0111369 (W 0.00440617) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096457 ± 0.000445421 (W 0.000283013) | 0.403568 ± 0.00132217 (W 0.00471808) | 0.169355 ± 0.000482942 (W 0.000641612) | 🔵 colmat 4.18× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.147926 ± 0.00966433 (W 0.00992677) | 0.184224 ± 0.000776938 (W 0.00115847) | 0.250582 ± 0.000796371 (W 0.001519) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106637 ± 0.000452806 (W 0.000385577) | 0.119136 ± 0.0002571 (W 0.000701707) | 0.146855 ± 0.000116363 (W 0.000984395) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100746 ± 0.000320094 (W 0.000384127) | 0.122456 ± 0.000244404 (W 0.000974243) | 0.140216 ± 0.000366852 (W 0.000671513) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00166 ± 6.02771e-05 (W 0.000609746) | 0.00327 ± 2.3094e-05 (W 2.8464e-05) | 0.00453 ± 2.51661e-05 (W 1.49399e-05) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.007109 ± 1.70392e-05 (W 2.61591e-05) | 0.01942 ± 0.000634608 (W 0.00233923) | 0.01037 ± 7.2111e-05 (W 7.86651e-05) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020869 ± 0.000132742 (W 6.50323e-05) | 0.041579 ± 0.000861568 (W 0.00167466) | 0.03076 ± 0.000145775 (W 0.00017782) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047319 ± 0.000100167 (W 3.99036e-05) | 0.066138 ± 0.00113735 (W 0.00467547) | 0.067928 ± 0.000316596 (W 0.000320057) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.156455 ± 0.00061403 (W 0.000210428) | 0.159405 ± 1.1547e-05 (W 0.000750147) | 0.209014 ± 0.000258374 (W 0.00117456) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.370248 ± 0.000646452 (W 0.0010801) | 0.383038 ± 0.000917406 (W 0.00123254) | 0.490195 ± 0.000708872 (W 0.00129792) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23554 ± 0.00437691 (W 0.00301685) | 1.23587 ± 0.00340926 (W 0.00304806) | 1.59231 ± 0.00132862 (W 0.00319318) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.93022 ± 0.00293983 (W 0.00607636) | 2.91676 ± 0.00439985 (W 0.0045307) | 3.76741 ± 0.0305556 (W 0.00649028) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.9773 ± 0.0381867 (W 0.0117036) | 9.97928 ± 0.0128174 (W 0.0116301) | 12.63 ± 0.0209589 (W 0.00969497) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.387547 ± 0.00234309 (W 0.00128488) | 0.560802 ± 0.00143138 (W 0.00106505) | 0.661519 ± 0.00063705 (W 0.00248579) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.408707 ± 0.000543078 (W 0.00212973) | 0.490795 ± 0.00176818 (W 0.00563451) | 0.713288 ± 0.00141456 (W 0.00211241) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.377318 ± 0.000998866 (W 0.00210534) | 0.406037 ± 0.00201032 (W 0.00657292) | 0.495315 ± 0.00174178 (W 0.00148416) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.383478 ± 0.000378726 (W 0.00140233) | 0.400918 ± 0.000797308 (W 0.00115416) | 0.564503 ± 0.00229056 (W 0.00157259) | · | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00169 ± 3.78594e-05 (W 3.1305e-05) | 0.00326 ± 1.1547e-05 (W 3.71484e-05) | 0.0045 ± 3.21455e-05 (W 3.94994e-05) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00703 ± 5.51392e-05 (W 2.43967e-05) | 0.01968 ± 0.000932416 (W 0.00221411) | 0.010399 ± 4.57202e-05 (W 0.00013027) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020889 ± 3.05505e-05 (W 5.74395e-05) | 0.040889 ± 0.00113041 (W 0.00337959) | 0.030619 ± 9.29157e-05 (W 0.000165741) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047578 ± 8.5049e-05 (W 3.305e-05) | 0.066477 ± 0.000764762 (W 0.00478455) | 0.068188 ± 0.000196044 (W 0.000357849) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.155485 ± 0.000741912 (W 0.000273989) | 0.159045 ± 0.000299388 (W 0.000498568) | 0.208263 ± 0.000813294 (W 0.00117579) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.371198 ± 0.00106226 (W 0.00140299) | 0.383238 ± 0.0012365 (W 0.00213753) | 0.490215 ± 0.00044658 (W 0.00178391) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23928 ± 0.00325759 (W 0.00104231) | 1.23358 ± 0.000461722 (W 0.00282521) | 1.59365 ± 0.0031184 (W 0.00513906) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.92066 ± 0.00975843 (W 0.00648823) | 2.92222 ± 0.0119608 (W 0.00568184) | 3.76273 ± 0.0268805 (W 0.00435212) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10 ± 0.0142515 (W 0.0115876) | 9.97711 ± 0.039202 (W 0.0117782) | 12.6648 ± 0.00703129 (W 0.00797197) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345659 ± 0.00061773 (W 0.0013832) | 0.987488 ± 0.00122435 (W 0.00333401) | 0.550163 ± 0.00319151 (W 0.00246547) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.411137 ± 0.0013347 (W 0.00215247) | 0.463736 ± 0.002656 (W 0.00320932) | 0.824934 ± 0.00265745 (W 0.00447709) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.382658 ± 0.000851587 (W 0.00146023) | 0.397377 ± 0.000674255 (W 0.00124492) | 0.564082 ± 0.00205598 (W 0.00242388) | · | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376598 ± 0.000315647 (W 0.00123294) | 0.410307 ± 0.00305799 (W 0.00536382) | 0.495554 ± 0.00111821 (W 0.00138138) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 0 (W 2.88097e-05) | 0.001789 ± 3.5171e-05 (W 0.000116748) | 0.00043 ± 5.7735e-06 (W 1.73205e-05) | 🔵 colmat 2.80× faster than `faer` | 🔴 colmat 1.49× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00172 ± 2.51661e-05 (W 3.74166e-05) | 0.00617 ± 0.000414769 (W 0.000597085) | 0.0029 ± 2.08167e-05 (W 2.30261e-05) | 🔵 colmat 3.59× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00335 ± 3.82143e-05 (W 2.11707e-05) | 0.019299 ± 0.000279136 (W 0.000644883) | 0.00951 ± 3e-05 (W 4.70128e-05) | 🔵 colmat 5.76× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00678 ± 4.16333e-05 (W 4.64349e-05) | 0.044228 ± 0.000155532 (W 0.00406853) | 0.00943 ± 0.00013 (W 0.000172424) | 🔵 colmat 6.52× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021339 ± 9.16515e-05 (W 5.47111e-05) | 0.115236 ± 0.00144535 (W 0.0198603) | 0.027009 ± 0.00014 (W 0.000195034) | 🔵 colmat 5.40× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.050868 ± 0.000280999 (W 0.000189162) | 0.119036 ± 0.0132614 (W 0.0123473) | 0.060198 ± 0.000193477 (W 0.000601357) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158775 ± 0.000535288 (W 0.000321279) | 0.230093 ± 0.00156251 (W 0.00501689) | 0.181424 ± 0.00209183 (W 0.00193998) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.373129 ± 0.00543078 (W 0.00117134) | 0.454396 ± 0.00988985 (W 0.00720954) | 0.421717 ± 0.00156272 (W 0.00296635) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.29257 ± 0.00370002 (W 0.00761267) | 1.29823 ± 0.00394429 (W 0.00364033) | 1.3154 ± 0.00289726 (W 0.00133622) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064078 ± 0.000170978 (W 0.000232271) | 0.177925 ± 0.000669801 (W 0.000458286) | 0.109036 ± 0.000807296 (W 0.00043492) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.049408 ± 0.000159939 (W 0.00016294) | 0.081187 ± 0.00179354 (W 0.000829912) | 0.074508 ± 0.000404747 (W 0.00079079) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.048268 ± 8.20183e-05 (W 8.83985e-05) | 0.061128 ± 0.000670224 (W 0.000657594) | 0.063138 ± 0.00135663 (W 0.000807155) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.054179 ± 0.00115732 (W 0.000228609) | 0.065178 ± 0.00126503 (W 0.00148294) | 0.088567 ± 0.00122173 (W 0.00123871) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 0 (W 3.71484e-05) | 0.00178 ± 9.07377e-05 (W 0.000105214) | 0.00045 ± 1.1547e-05 (W 1.78885e-05) | 🔵 colmat 2.83× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0017 ± 3.60555e-05 (W 2.28035e-05) | 0.00583 ± 9.07377e-05 (W 0.000928557) | 0.00288 ± 1.1547e-05 (W 2.50839e-05) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00337 ± 1.73205e-05 (W 0.000167461) | 0.018789 ± 0.000282029 (W 0.000803922) | 0.00954 ± 1.70392e-05 (W 3.79631e-05) | 🔵 colmat 5.58× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00671 ± 5.2915e-05 (W 4.11607e-05) | 0.045348 ± 0.00159418 (W 0.00105743) | 0.00942 ± 0.000214166 (W 0.000224382) | 🔵 colmat 6.76× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021339 ± 5.95007e-05 (W 4.98829e-05) | 0.115486 ± 0.000753804 (W 0.0198473) | 0.027149 ± 0.000204042 (W 0.000294249) | 🔵 colmat 5.41× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051038 ± 0.000264513 (W 0.000149617) | 0.131796 ± 0.000931826 (W 0.0176305) | 0.060499 ± 0.000353596 (W 0.000575085) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.158705 ± 0.00021 (W 0.000372183) | 0.230323 ± 0.0014163 (W 0.00950502) | 0.182125 ± 0.000630254 (W 0.00175824) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.371709 ± 0.00119491 (W 0.00114826) | 0.446566 ± 0.0179745 (W 0.0141763) | 0.409907 ± 0.00321516 (W 0.00241622) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.2979 ± 0.00174365 (W 0.00592556) | 1.29643 ± 0.00256298 (W 0.00466987) | 1.31391 ± 0.00566977 (W 0.00397643) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085198 ± 0.000318821 (W 0.000112606) | 0.243012 ± 0.00182518 (W 0.00372946) | 0.086758 ± 0.000190316 (W 0.000334727) | 🔵 colmat 2.85× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.057278 ± 0.000802247 (W 0.000130115) | 0.067118 ± 0.000836082 (W 0.000599016) | 0.117646 ± 0.00113377 (W 0.000754003) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.054448 ± 0.00125908 (W 0.000123004) | 0.065348 ± 0.000617333 (W 0.000993217) | 0.089637 ± 0.00105685 (W 0.00110683) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048359 ± 0.000277705 (W 0.000119499) | 0.060879 ± 0.000625788 (W 0.00125815) | 0.064258 ± 0.00117053 (W 0.000197408) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0017 ± 1.1547e-05 (W 2.60768e-05) | 0.00277 ± 6.65833e-05 (W 0.00010558) | 0.00225 ± 5.7735e-06 (W 1.64317e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00381 ± 1.1547e-05 (W 4.80957e-05) | 0.013789 ± 0.000446259 (W 0.000777787) | 0.00528 ± 0.000203929 (W 0.000152709) | 🔵 colmat 3.62× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01071 ± 2.51661e-05 (W 5.61266e-05) | 0.042549 ± 0.000687677 (W 0.00120815) | 0.014399 ± 4.00042e-05 (W 0.000150257) | 🔵 colmat 3.97× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02531 ± 5.27289e-05 (W 6.89224e-05) | 0.051389 ± 0.00367048 (W 0.00976695) | 0.030599 ± 0.000451811 (W 0.000278873) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078128 ± 0.0001117 (W 0.000108228) | 0.109457 ± 0.00101745 (W 0.00267413) | 0.089577 ± 0.000550757 (W 0.000685441) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.184764 ± 0.000552627 (W 0.000818155) | 0.211343 ± 0.00130843 (W 0.00520826) | 0.206843 ± 0.000493288 (W 0.00155714) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.617261 ± 0.00194052 (W 0.00165334) | 0.617811 ± 0.00126107 (W 0.00245998) | 0.657229 ± 0.00279303 (W 0.00146523) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47821 ± 0.000472582 (W 0.0045556) | 1.47845 ± 0.00135791 (W 0.00162088) | 1.56898 ± 0.00721079 (W 0.00329714) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.94062 ± 0.0126698 (W 0.00413927) | 4.94786 ± 0.0091134 (W 0.00325333) | 5.19443 ± 0.0291325 (W 0.00705282) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.208794 ± 0.000646323 (W 0.00127962) | 0.282511 ± 0.00104844 (W 0.00138207) | 0.274972 ± 0.00208867 (W 0.00196309) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.206953 ± 0.000794796 (W 0.00121626) | 0.260532 ± 0.00132039 (W 0.00733571) | 0.348879 ± 0.00913053 (W 0.010248) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.197304 ± 0.000255016 (W 0.000942693) | 0.217313 ± 0.00115036 (W 0.00125152) | 0.226033 ± 0.00075798 (W 0.000824103) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196513 ± 0.00115627 (W 0.000885681) | 0.204443 ± 0.000923542 (W 0.00128747) | 0.257272 ± 0.00121858 (W 0.00161984) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00143 ± 4.93288e-05 (W 2.34521e-05) | 0.00284 ± 2.08167e-05 (W 0.000122963) | 0.00225 ± 3.60555e-05 (W 1.67332e-05) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0038 ± 7.2111e-05 (W 0.000713465) | 0.013379 ± 0.000235394 (W 0.000744883) | 0.00512 ± 8.0829e-05 (W 0.000182675) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010719 ± 2.09841e-05 (W 3.0679e-05) | 0.042819 ± 0.000657275 (W 0.0075375) | 0.01442 ± 6.48614e-05 (W 7.00593e-05) | 🔵 colmat 3.99× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02535 ± 8.60252e-05 (W 4.56311e-05) | 0.050579 ± 0.00111191 (W 0.00932994) | 0.030579 ± 0.000263528 (W 0.000388029) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.078378 ± 0.00026727 (W 0.000117372) | 0.109727 ± 0.000408207 (W 0.002686) | 0.089447 ± 2.08167e-05 (W 0.000994047) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.184584 ± 0.000329242 (W 0.00113352) | 0.211333 ± 0.00187064 (W 0.00653903) | 0.208494 ± 0.000988153 (W 0.00204509) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.61584 ± 0.00283579 (W 0.00151546) | 0.618691 ± 0.000938225 (W 0.00208827) | 0.65499 ± 0.00187351 (W 0.00154035) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.48019 ± 0.00103176 (W 0.00198853) | 1.48205 ± 0.0014999 (W 0.00249085) | 1.60053 ± 0.00780166 (W 0.00239553) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.95685 ± 0.00315854 (W 0.00384544) | 4.93097 ± 0.0121327 (W 0.00433023) | 5.16852 ± 0.0318995 (W 0.00616609) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202584 ± 0.000338004 (W 0.00105486) | 0.514444 ± 0.0024215 (W 0.0101964) | 0.246712 ± 0.0007266 (W 0.00146636) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.205743 ± 0.001105 (W 0.00149521) | 0.233863 ± 0.000617549 (W 0.00277382) | 0.404317 ± 0.00295065 (W 0.00241232) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.195184 ± 0.00433975 (W 0.000835266) | 0.204234 ± 0.000325515 (W 0.00136898) | 0.256822 ± 0.00126508 (W 0.00134464) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196593 ± 0.000227377 (W 0.000835063) | 0.216963 ± 0.000806307 (W 0.00214259) | 0.225832 ± 0.000935131 (W 0.00115679) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00464 ± 1.52753e-05 (W 3.36155e-05) | 0.00519 ± 3.51188e-05 (W 3.04335e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00604 ± 1.52753e-05 (W 5.31526e-05) | 0.00488 ± 6.08276e-06 (W 5.77062e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01801 ± 0.000423494 (W 0.000385289) | 0.023789 ± 0.000196977 (W 0.000349787) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.021069 ± 6.65833e-05 (W 9.04389e-05) | 0.019719 ± 4.04145e-05 (W 0.000154354) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.041449 ± 0.00095023 (W 0.00088944) | 0.057879 ± 0.00041039 (W 0.000361363) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.042099 ± 0.000147986 (W 0.000153203) | 0.047209 ± 0.000520032 (W 0.00126722) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074338 ± 0.00147352 (W 0.00132879) | 0.183394 ± 0.00257911 (W 0.00213024) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.073688 ± 0.000294618 (W 0.00053849) | 0.093217 ± 0.00204452 (W 0.00307337) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.238362 ± 0.000712002 (W 0.0021028) | 1.52688 ± 0.00698753 (W 0.0349001) | - | 🔵 colmat 6.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.447916 ± 0.00593324 (W 0.00364105) | 0.497914 ± 0.00476979 (W 0.00747136) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.97471 ± 0.00158568 (W 0.00379082) | 9.92377 ± 0.186088 (W 0.318667) | - | 🔵 colmat 10.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.85677 ± 0.00525949 (W 0.00351213) | 3.91958 ± 0.0269287 (W 0.0450666) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.176134 ± 0.00239716 (W 0.00155101) | 0.605511 ± 0.00730389 (W 0.0114115) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.197704 ± 0.000566657 (W 0.00144243) | 0.278281 ± 0.00559434 (W 0.00370653) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.77877 ± 0.0122798 (W 0.00393004) | 22.4871 ± 0.114783 (W 0.0516227) | - | 🔵 colmat 8.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.58766 ± 0.0532853 (W 0.025341) | 7.98082 ± 0.0197848 (W 0.0231296) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.64765 ± 0.0142863 (W 0.00628925) | 35.9103 ± 8.28516 (W 6.75508) | - | 🔵 colmat 21.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.96849 ± 0.00535393 (W 0.0805492) | 8.90374 ± 0.765607 (W 0.588039) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.075997 ± 0.000692948 (W 0.000924804) | 1.08804 ± 0.00708873 (W 0.239882) | - | 🔵 colmat 14.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.144486 ± 0.00102552 (W 0.000521527) | 0.265542 ± 0.00947251 (W 0.0137493) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00256 ± 5.03322e-05 (W 2.07364e-05) | 0.00263 ± 1.52753e-05 (W 2.23607e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00219 ± 1e-05 (W 2.96648e-05) | 0.00228 ± 1e-05 (W 3.46728e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0086 ± 4.93288e-05 (W 5.57073e-05) | 0.01924 ± 0.00015308 (W 3.5879e-05) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00762 ± 5.56776e-05 (W 4.43757e-05) | 0.011089 ± 2.66521e-05 (W 3.76988e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018669 ± 0.000306464 (W 7.14654e-05) | 0.032139 ± 0.000140119 (W 0.0280278) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01785 ± 0.000495614 (W 0.000112957) | 0.02421 ± 0.000155522 (W 0.000291934) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029499 ± 0.000210792 (W 0.000115845) | 0.125746 ± 0.000207926 (W 0.0447049) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034439 ± 0.0001253 (W 0.000284025) | 0.051018 ± 0.000328025 (W 0.00132141) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.098347 ± 0.000811665 (W 0.00041952) | 0.343519 ± 0.0249602 (W 0.0282741) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.134436 ± 0.000893663 (W 0.000343398) | 0.238133 ± 0.00951817 (W 0.00378827) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.412737 ± 0.00211523 (W 0.00248404) | 1.36224 ± 0.0453009 (W 0.0434373) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.550833 ± 0.00854827 (W 0.00142192) | 1.45808 ± 0.0363477 (W 0.0307185) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00485 ± 1.1547e-05 (W 3.04959e-05) | 0.00562 ± 2.64575e-05 (W 2.14523e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006879 ± 2.0664e-05 (W 3.69486e-05) | 0.00549 ± 4.3589e-05 (W 6.76757e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01706 ± 4.09512e-05 (W 0.000267566) | 0.024979 ± 4e-05 (W 0.000639685) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.022549 ± 5.56507e-05 (W 0.000111773) | 0.020029 ± 0.000736279 (W 0.000624215) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.034769 ± 0.000315753 (W 0.000474073) | 0.055838 ± 0.000151438 (W 0.000371369) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.050548 ± 0.000302947 (W 0.00171517) | 0.045598 ± 0.000467536 (W 0.000630709) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051718 ± 0.000441407 (W 0.00038819) | 0.141406 ± 0.00141989 (W 0.0030226) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.074647 ± 0.000311572 (W 0.000269967) | 0.093517 ± 0.00107587 (W 0.00188016) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.230792 ± 0.000205508 (W 0.00159777) | 1.1118 ± 0.0183747 (W 0.0232021) | - | 🔵 colmat 4.82× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.276812 ± 0.00360805 (W 0.00150083) | 0.453676 ± 0.0078172 (W 0.0088101) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.902911 ± 0.00525251 (W 0.00264753) | 7.35986 ± 0.178924 (W 0.127452) | - | 🔵 colmat 8.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.12119 ± 0.000932434 (W 0.00309797) | 3.6486 ± 0.0236915 (W 0.0564503) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00369 ± 1.52753e-05 (W 2.82843e-05) | 0.00395 ± 2.64575e-05 (W 3.06301e-05) | 0.00484 ± 1.95021e-05 (W 8.52643e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00469 ± 5.50757e-05 (W 5.89763e-05) | 0.00487 ± 4.04145e-05 (W 5.98682e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014319 ± 4.51331e-05 (W 9.56415e-05) | 0.01642 ± 0.000112962 (W 0.000622531) | 0.018259 ± 9.02053e-05 (W 8.95115e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016579 ± 0.000161091 (W 0.000147334) | 0.018899 ± 0.000206132 (W 0.000768231) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027229 ± 0.000165973 (W 0.0001677) | 0.035969 ± 0.000250067 (W 0.00118851) | 0.040569 ± 0.00011415 (W 8.92597e-05) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032009 ± 0.000121655 (W 0.000164712) | 0.046189 ± 0.0003751 (W 0.00121694) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050038 ± 0.000403774 (W 0.000247417) | 0.071658 ± 0.00327276 (W 0.00214711) | 0.077858 ± 0.00010504 (W 0.000148537) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.056899 ± 0.000664365 (W 0.000406452) | 0.080528 ± 0.00141613 (W 0.00193012) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.190074 ± 0.000710587 (W 0.00132768) | 0.393537 ± 0.00496501 (W 0.0109644) | 0.236403 ± 0.00145108 (W 0.00158229) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.377468 ± 0.00377223 (W 0.00192224) | 0.405598 ± 0.011492 (W 0.00883592) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.785086 ± 0.00321196 (W 0.00277031) | 1.81806 ± 0.0541953 (W 0.0325683) | 1.15365 ± 0.000630667 (W 0.002857) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.58476 ± 0.0146338 (W 0.00315029) | 1.86801 ± 0.0817944 (W 0.0376687) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111497 ± 0.000437207 (W 0.000969348) | 0.212154 ± 0.00185949 (W 0.00209432) | 0.107596 ± 0.000670624 (W 0.00108807) | 🔵 colmat 1.90× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.130046 ± 0.000150111 (W 0.00043344) | 0.230012 ± 0.000246982 (W 0.00231628) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.00363 ± 0.0376686 (W 0.00251706) | 3.64504 ± 0.00247873 (W 0.00956399) | 2.74687 ± 0.0060398 (W 0.00443448) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.20516 ± 0.0175299 (W 0.0117904) | 3.90799 ± 0.0117631 (W 0.00909217) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.53981 ± 0.000340196 (W 0.00401622) | 2.84198 ± 0.0830213 (W 0.20294) | 5.60527 ± 0.00385545 (W 0.00844567) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 3.64× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.76407 ± 0.00361663 (W 0.00287377) | 2.59374 ± 0.0936119 (W 0.144885) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.059208 ± 0.000255799 (W 0.000257449) | 0.083997 ± 0.00289918 (W 0.0148578) | 0.273652 ± 0.00108575 (W 0.00119511) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 4.62× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.073328 ± 0.000583124 (W 0.000315194) | 0.098477 ± 0.00952001 (W 0.0127677) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00169 ± 0 (W 7.07107e-06) | 0.00184 ± 5.7735e-06 (W 1.64317e-05) | 0.00191 ± 2.02567e-05 (W 1.87083e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00215 ± 6.08276e-06 (W 2.60768e-05) | 0.00221 ± 2.08167e-05 (W 3.49285e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00615 ± 3.51188e-05 (W 2.80393e-05) | 0.009899 ± 2.28108e-05 (W 2.05232e-05) | 0.00781 ± 4.50925e-05 (W 8.24215e-05) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00751 ± 2.08167e-05 (W 5.80534e-05) | 0.01091 ± 2.3094e-05 (W 4.66283e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01441 ± 0.000379487 (W 5.10323e-05) | 0.02024 ± 0.000110395 (W 0.000380304) | 0.01755 ± 5.23482e-05 (W 5.30028e-05) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01755 ± 2.47049e-05 (W 0.000143472) | 0.023919 ± 0.000309246 (W 0.000269218) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02516 ± 3.80832e-05 (W 0.000147764) | 0.042258 ± 0.000967568 (W 0.00185135) | 0.039409 ± 7.50355e-05 (W 0.000373457) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030519 ± 0.000216033 (W 0.000187617) | 0.044719 ± 0.00171685 (W 0.00200069) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.085857 ± 0.000304357 (W 0.000294201) | 0.173294 ± 0.0035387 (W 0.00358933) | 0.135876 ± 0.00120449 (W 0.00278275) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.104586 ± 0.0010788 (W 0.000401525) | 0.191904 ± 0.00320472 (W 0.00635345) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.371338 ± 0.00378188 (W 0.00163471) | 0.586361 ± 0.0183381 (W 0.0101692) | 0.6556 ± 0.00659568 (W 0.00474888) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.428697 ± 0.00198761 (W 0.00155482) | 0.65811 ± 0.0218118 (W 0.0162488) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004319 ± 2.66521e-05 (W 2.91582e-05) | 0.00447 ± 5.52298e-05 (W 3.38703e-05) | 0.00492 ± 4.16333e-05 (W 4.64134e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00544 ± 1.52753e-05 (W 2.10523e-05) | 0.00521 ± 2.88675e-05 (W 0.000127891) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01518 ± 8.14064e-05 (W 0.000104873) | 0.0166 ± 0.000110151 (W 0.000295723) | 0.01839 ± 0.000218351 (W 6.91542e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01765 ± 5.56776e-05 (W 7.50353e-05) | 0.019069 ± 0.000200749 (W 9.82359e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028959 ± 9.60902e-05 (W 0.000160727) | 0.035399 ± 0.000188468 (W 0.00027646) | 0.040639 ± 4.17971e-05 (W 4.76791e-05) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040658 ± 0.000334321 (W 0.00159459) | 0.044379 ± 0.000439356 (W 0.00150484) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046949 ± 0.000174605 (W 0.00021433) | 0.068018 ± 0.000938953 (W 0.00221854) | 0.062208 ± 0.000297714 (W 0.000446968) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057318 ± 0.000176154 (W 0.000213017) | 0.078728 ± 0.0011313 (W 0.00195572) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.164045 ± 0.00109132 (W 0.000973611) | 0.337849 ± 0.00105029 (W 0.011264) | 0.230133 ± 0.000763545 (W 0.00137974) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.378498 ± 0.00328025 (W 0.00235079) | 0.366179 ± 0.00250504 (W 0.00442535) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.690348 ± 0.00784997 (W 0.00172516) | 1.54473 ± 0.0158887 (W 0.0622916) | 1.14861 ± 0.0309124 (W 0.00397967) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.55358 ± 0.00882139 (W 0.00436248) | 1.65829 ± 0.0364564 (W 0.044095) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00942 ± 4.87545e-05 (W 4.22398e-05) | 0.00684 ± 3.60555e-05 (W 4.22398e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01106 ± 7.2111e-05 (W 7.81166e-05) | 0.00754 ± 4.62637e-05 (W 5.83455e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.037039 ± 0.000195533 (W 0.000375781) | 0.031379 ± 0.000112398 (W 0.000116404) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038769 ± 0.000481224 (W 0.000364555) | 0.030859 ± 9.48174e-05 (W 0.000219477) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.078318 ± 0.000401523 (W 0.000426524) | 0.079017 ± 0.00124572 (W 0.00108347) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119036 ± 0.00125216 (W 0.000988936) | 0.078368 ± 0.000418609 (W 0.00145199) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.131476 ± 0.00141691 (W 0.000857362) | 0.367858 ± 0.00267806 (W 0.00437645) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.217273 ± 0.00211417 (W 0.00177542) | 0.180874 ± 0.00396996 (W 0.00309052) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.472185 ± 0.00126532 (W 0.00213576) | 2.87639 ± 0.018011 (W 0.0600087) | - | 🔵 colmat 6.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.897601 ± 0.00398584 (W 0.00373027) | 1.02951 ± 0.0611556 (W 0.0102158) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.12122 ± 0.0114536 (W 0.00484647) | 10.7886 ± 0.2216 (W 0.427739) | - | 🔵 colmat 5.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.70328 ± 0.0139028 (W 0.00514698) | 5.02148 ± 0.679265 (W 0.0892105) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.34311 ± 0.00286864 (W 0.00257916) | 0.840344 ± 0.0293361 (W 0.00783477) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.369758 ± 0.000714446 (W 0.00149187) | 0.459516 ± 0.00676134 (W 0.00199034) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.52509 ± 0.0274818 (W 0.0814388) | 41.9758 ± 0.0531531 (W 0.112691) | - | 🔵 colmat 4.92× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.804 ± 0.0793484 (W 0.0634047) | 17.322 ± 0.0319647 (W 0.03135) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.58617 ± 0.0125472 (W 0.02447) | 39.7598 ± 8.45396 (W 7.18223) | - | 🔵 colmat 8.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.01961 ± 0.217336 (W 0.0595738) | 13.0967 ± 0.181527 (W 0.755226) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.163785 ± 0.000688573 (W 0.00110743) | 1.18665 ± 0.298325 (W 0.243314) | - | 🔵 colmat 7.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.236073 ± 0.00449269 (W 0.00156251) | 0.33812 ± 0.0222473 (W 0.030372) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0039 ± 0.000144684 (W 2.01296e-05) | 0.00602 ± 1e-05 (W 2.24767e-05) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00341 ± 6.80686e-05 (W 8.88774e-05) | 0.00348 ± 1.47309e-05 (W 3.19092e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01825 ± 0.000166073 (W 0.000113315) | 0.046588 ± 0.000122312 (W 0.000120326) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01782 ± 2.66521e-05 (W 0.00010961) | 0.020329 ± 6.18897e-05 (W 3.26986e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.043999 ± 8.46778e-05 (W 0.000257347) | 0.099597 ± 0.0125302 (W 0.07168) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.044058 ± 0.000104165 (W 0.000107421) | 0.050218 ± 0.000510979 (W 0.00116826) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.076547 ± 0.00046599 (W 0.000269084) | 0.492654 ± 0.00102065 (W 0.0703352) | - | 🔵 colmat 6.44× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.084008 ± 0.000404562 (W 0.000100051) | 0.105467 ± 0.000857123 (W 0.0014829) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.265821 ± 0.00171553 (W 0.00130847) | 1.17972 ± 0.0152795 (W 0.0867972) | - | 🔵 colmat 4.44× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.302881 ± 0.00348312 (W 0.0012565) | 0.500134 ± 0.00831743 (W 0.00393926) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.04859 ± 0.00292696 (W 0.00331875) | 2.88093 ± 0.0729944 (W 0.109324) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.43781 ± 0.00684014 (W 0.0165358) | 2.13575 ± 0.0408144 (W 0.0658948) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00957 ± 3.19427e-05 (W 2.26782e-05) | 0.00754 ± 1.73205e-05 (W 4.58607e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01219 ± 2.64575e-05 (W 3.65964e-05) | 0.008609 ± 6.40859e-05 (W 4.82514e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032899 ± 8.14453e-05 (W 0.000130576) | 0.032549 ± 0.000228692 (W 8.31865e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040129 ± 0.000112694 (W 0.000258556) | 0.032689 ± 0.000153948 (W 7.95613e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.067568 ± 0.000330051 (W 0.000671543) | 0.079217 ± 0.000266209 (W 0.000689007) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079547 ± 0.000254912 (W 0.000266303) | 0.078038 ± 0.00142322 (W 0.00149221) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.110687 ± 0.00091415 (W 0.000406176) | 0.250192 ± 0.00209288 (W 0.00258336) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.138436 ± 0.000536936 (W 0.000215818) | 0.175015 ± 0.00304241 (W 0.00149349) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.480535 ± 0.00315781 (W 0.00223526) | 2.06334 ± 0.0468491 (W 0.0453013) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.550853 ± 0.00332572 (W 0.00240608) | 1.15267 ± 0.0105908 (W 0.0112624) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.10903 ± 0.0193232 (W 0.00816045) | 8.42978 ± 0.220775 (W 0.177635) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.83129 ± 0.023303 (W 0.00772339) | 4.80551 ± 0.0701289 (W 0.0603808) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008489 ± 4.59021e-05 (W 5.38906e-05) | 0.00651 ± 4.58258e-05 (W 3.0679e-05) | 0.00689 ± 2.47049e-05 (W 4.79187e-05) | 🔴 colmat 1.30× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00976 ± 7.14866e-05 (W 0.00010912) | 0.007779 ± 0.000160521 (W 4.28742e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030559 ± 0.000223681 (W 0.000306841) | 0.026239 ± 0.000164621 (W 4.03733e-05) | 0.029659 ± 7.50555e-05 (W 8.5557e-05) | 🔴 colmat 1.16× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034419 ± 0.000425793 (W 0.000193701) | 0.029969 ± 0.000198578 (W 8.27647e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061808 ± 0.000188945 (W 0.000608507) | 0.068997 ± 0.000224878 (W 0.000912322) | 0.076518 ± 6.61589e-05 (W 9.25435e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108797 ± 0.00116594 (W 0.00105943) | 0.074438 ± 0.000836146 (W 0.00122777) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.110137 ± 0.000159478 (W 0.000584696) | 0.146035 ± 0.000602193 (W 0.00391677) | 0.114986 ± 0.000331512 (W 0.000557746) | 🔵 colmat 1.33× faster than `faer` | · |  |
| `lu/n128/b1 [api-inclusive]` | 0.199023 ± 0.000697589 (W 0.00146322) | 0.159575 ± 0.00315666 (W 0.00219815) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.425877 ± 0.00231448 (W 0.00185286) | 0.720448 ± 0.00535171 (W 0.012025) | 0.557623 ± 0.00103808 (W 0.00122453) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.828784 ± 0.00389681 (W 0.00355797) | 0.773975 ± 0.00433591 (W 0.0103207) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.96633 ± 0.0107297 (W 0.00699895) | 2.98194 ± 0.031234 (W 0.0548205) | 2.22592 ± 0.00332821 (W 0.00457089) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.41887 ± 0.00569422 (W 0.0061688) | 3.1694 ± 0.0255963 (W 0.0619941) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.274282 ± 0.00108036 (W 0.00131352) | 0.358968 ± 0.000281727 (W 0.001795) | 0.289241 ± 0.00136288 (W 0.00133989) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31285 ± 0.00137311 (W 0.00195086) | 0.394837 ± 0.00165661 (W 0.00280575) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.15439 ± 0.0115772 (W 0.00909679) | 7.84127 ± 0.0491442 (W 0.0127195) | 9.55571 ± 0.101849 (W 0.0183407) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 6.74162 ± 0.0138003 (W 0.0105842) | 8.38384 ± 0.0078652 (W 0.0197775) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.53719 ± 0.00623616 (W 0.00935577) | 7.76146 ± 0.237393 (W 0.921815) | 13.4541 ± 0.0158074 (W 0.0142385) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.08225 ± 0.00858887 (W 0.0113031) | 8.51049 ± 0.347062 (W 0.781469) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.137885 ± 0.000321092 (W 0.00046241) | 0.200964 ± 0.0256775 (W 0.0253782) | 0.395818 ± 0.00384007 (W 0.00109196) | 🔵 colmat 1.46× faster than `faer` (marginal: spread 0.71 of the difference) | 🔵 colmat 2.87× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.166605 ± 0.000832006 (W 0.000709853) | 0.187624 ± 0.0173843 (W 0.0273561) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00279 ± 1.52753e-05 (W 1.81659e-05) | 0.00296 ± 5.03322e-05 (W 1.78885e-05) | 0.00326 ± 1e-05 (W 2.40832e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00337 ± 3.51188e-05 (W 4.40817e-05) | 0.0035 ± 1.73205e-05 (W 8.89944e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.014979 ± 8.73689e-05 (W 7.41438e-05) | 0.01836 ± 0.000172715 (W 1.90604e-05) | 0.01843 ± 0.000217785 (W 0.000356375) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0177 ± 4.63717e-05 (W 9.94751e-05) | 0.020019 ± 1.1547e-05 (W 4.62093e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.037899 ± 0.00020306 (W 0.000201569) | 0.045889 ± 0.000131493 (W 0.000660607) | 0.042099 ± 0.000297081 (W 0.000795274) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043619 ± 6.75056e-05 (W 0.000151282) | 0.050129 ± 0.000816966 (W 0.000237506) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.066218 ± 0.000283608 (W 0.000152086) | 0.090647 ± 0.000955824 (W 0.00123441) | 0.062858 ± 0.000485833 (W 0.000699836) | 🔵 colmat 1.37× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.076068 ± 5e-05 (W 0.000155207) | 0.100107 ± 0.00261895 (W 0.00277794) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.239823 ± 0.000403361 (W 0.0011787) | 0.362338 ± 0.00305605 (W 0.00444858) | 0.288431 ± 0.00224333 (W 0.00202309) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.271942 ± 0.00125598 (W 0.00116896) | 0.407247 ± 0.00402964 (W 0.00398559) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.974588 ± 0.0137603 (W 0.00278915) | 1.29208 ± 0.0423952 (W 0.0575356) | 1.46337 ± 0.0173819 (W 0.00306223) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.286 ± 0.0176291 (W 0.010549) | 1.46391 ± 0.0329825 (W 0.0492801) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00924 ± 4.58258e-05 (W 3.50599e-05) | 0.00701 ± 1.95021e-05 (W 1.64317e-05) | 0.007649 ± 6.5041e-05 (W 3.1469e-05) | 🔴 colmat 1.32× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01077 ± 3.99625e-05 (W 5.80543e-05) | 0.00844 ± 4.50925e-05 (W 5.94491e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032099 ± 0.000216564 (W 0.000284903) | 0.027649 ± 5.89661e-05 (W 5.54274e-05) | 0.032439 ± 0.000144222 (W 5.89067e-05) | 🔴 colmat 1.16× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035259 ± 0.000216564 (W 0.000210179) | 0.031339 ± 0.000277849 (W 9.2358e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062188 ± 0.000109697 (W 0.000461758) | 0.068358 ± 0.0010777 (W 0.000967538) | 0.082277 ± 0.00041491 (W 8.58155e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.107226 ± 0.000488365 (W 0.00177874) | 0.076908 ± 0.000990353 (W 0.00114686) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.107947 ± 0.000304549 (W 0.00031817) | 0.135796 ± 0.00260912 (W 0.0029403) | 0.114916 ± 5.55908e-05 (W 0.00120529) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.199924 ± 0.00175431 (W 0.00164148) | 0.153846 ± 0.00127604 (W 0.000819042) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.413187 ± 0.00204941 (W 0.00287866) | 0.606321 ± 0.00896556 (W 0.0105322) | 0.567282 ± 0.00213063 (W 0.00238021) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.824394 ± 0.00160507 (W 0.00235858) | 0.683578 ± 0.00297799 (W 0.0120617) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.91634 ± 0.00239434 (W 0.00354491) | 2.80676 ± 0.030933 (W 0.0720529) | 2.24603 ± 0.00421983 (W 0.00795577) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.41016 ± 0.0195854 (W 0.00422177) | 3.05374 ± 0.00832699 (W 0.0990294) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.004229 ± 3.56417e-05 (W 2.49239e-05) | 0.00511 ± 1.58219e-05 (W 3.70702e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00555 ± 5.19615e-05 (W 3.60444e-05) | 0.004719 ± 5.87963e-05 (W 7.41431e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01312 ± 6e-05 (W 5.09637e-05) | 0.02314 ± 0.000376072 (W 0.000289429) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017359 ± 0.000110636 (W 0.00014635) | 0.017259 ± 0.000126623 (W 0.000161249) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035379 ± 0.00018037 (W 0.000965075) | 0.058068 ± 0.00117043 (W 0.000641896) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036478 ± 0.000295195 (W 0.000203924) | 0.039599 ± 0.000336204 (W 0.000586733) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055228 ± 0.000646584 (W 0.00109525) | 0.114786 ± 0.000683837 (W 0.00114996) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059278 ± 0.000381182 (W 0.000162829) | 0.078537 ± 0.00113259 (W 0.0014348) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.177874 ± 0.000983802 (W 0.00118158) | 0.982769 ± 0.0133347 (W 0.0231197) | - | 🔵 colmat 5.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289571 ± 0.000411866 (W 0.00181228) | 0.382508 ± 0.000430155 (W 0.00709434) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.679748 ± 0.0016401 (W 0.00235381) | 5.1761 ± 0.121752 (W 0.196512) | - | 🔵 colmat 7.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.22417 ± 0.00188212 (W 0.00516597) | 2.18346 ± 0.2537 (W 0.0439021) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.137025 ± 0.00022354 (W 0.00138204) | 0.523154 ± 0.00442021 (W 0.00603137) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160695 ± 0.001115 (W 0.000672555) | 0.201054 ± 0.00267036 (W 0.00259901) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.06572 ± 0.0116125 (W 0.0184123) | 15.831 ± 0.0327699 (W 0.0540014) | - | 🔵 colmat 7.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.80542 ± 0.0440664 (W 0.022786) | 4.88927 ± 0.0185009 (W 0.0254935) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.96676 ± 0.00700777 (W 0.00432992) | 22.4769 ± 0.778731 (W 4.13626) | - | 🔵 colmat 23.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.29088 ± 0.0703464 (W 0.303957) | 7.20192 ± 0.793708 (W 0.154137) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.051118 ± 0.000383563 (W 0.000448627) | 0.64303 ± 0.260279 (W 0.258799) | - | 🔵 colmat 12.58× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126366 ± 0.000735278 (W 0.000403898) | 0.221313 ± 0.010451 (W 0.00841506) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00221 ± 5.7735e-06 (W 1.91364e-05) | 0.0026 ± 0 (W 1.80056e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00178 ± 1.1547e-05 (W 2.34521e-05) | 0.00169 ± 1.0504e-05 (W 2.54951e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.009149 ± 2.28108e-05 (W 2.89517e-05) | 0.01886 ± 0.000201785 (W 1.53721e-05) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00672 ± 3.00056e-05 (W 3.12602e-05) | 0.00669 ± 0 (W 3.67178e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01675 ± 0.000820476 (W 2.22329e-05) | 0.038309 ± 0.0344698 (W 0.0315387) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01344 ± 3.05505e-05 (W 6.14516e-05) | 0.016859 ± 0.000880307 (W 0.00027864) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.028389 ± 0.000898128 (W 6.46529e-05) | 0.120746 ± 0.000340441 (W 0.0534638) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.02438 ± 0.000820358 (W 0.000353535) | 0.031299 ± 0.00114762 (W 0.00077377) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.090707 ± 0.000910622 (W 0.000985226) | 0.329019 ± 0.0559971 (W 0.0303691) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.104107 ± 0.000841091 (W 0.0021265) | 0.171005 ± 0.00261381 (W 0.00601162) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.359798 ± 0.00763923 (W 0.00320962) | 0.958279 ± 0.0365164 (W 0.0748425) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.392368 ± 0.0072173 (W 0.00220539) | 0.709578 ± 0.0659566 (W 0.0246504) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00485 ± 4.3589e-05 (W 3.02523e-05) | 0.00554 ± 1e-05 (W 3.17522e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00658 ± 6.22923e-05 (W 4.67033e-05) | 0.005479 ± 6.05007e-05 (W 7.82637e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01298 ± 1.58219e-05 (W 4.57089e-05) | 0.023839 ± 0.000351198 (W 0.000322643) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01889 ± 7.95005e-05 (W 7.51485e-05) | 0.017859 ± 4.12351e-05 (W 0.000464717) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029259 ± 0.000308923 (W 0.000591929) | 0.057408 ± 0.000708684 (W 0.000284915) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038319 ± 0.000130512 (W 0.000219457) | 0.038699 ± 0.000329439 (W 0.00027429) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045099 ± 0.000269463 (W 0.000394994) | 0.111726 ± 0.00039425 (W 0.0019538) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063038 ± 0.00141083 (W 0.000418294) | 0.078498 ± 0.00191414 (W 0.00075243) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.174885 ± 0.0007695 (W 0.0011712) | 0.674089 ± 0.00586076 (W 0.0136807) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.213064 ± 0.000975044 (W 0.00138586) | 0.367248 ± 0.00420827 (W 0.00661676) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.673218 ± 0.000883652 (W 0.00291976) | 4.07716 ± 0.132063 (W 0.0878066) | - | 🔵 colmat 6.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.866623 ± 0.00320008 (W 0.00355327) | 1.81504 ± 0.035654 (W 0.0306318) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00335 ± 4.3589e-05 (W 3.65267e-05) | 0.00362 ± 7.81025e-05 (W 3.57939e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00428 ± 5.63057e-05 (W 8.85506e-05) | 0.004589 ± 8.55005e-05 (W 8.60767e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01164 ± 6.30106e-05 (W 0.000142078) | 0.014169 ± 5.45619e-05 (W 0.000371592) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01309 ± 6.06658e-05 (W 0.000123581) | 0.016519 ± 9.53939e-05 (W 0.000339481) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023749 ± 0.000119862 (W 0.000199758) | 0.033379 ± 0.000714801 (W 0.000808803) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026399 ± 0.000101489 (W 0.000389831) | 0.038119 ± 0.000570602 (W 0.00066177) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039328 ± 0.000405007 (W 0.000313048) | 0.064548 ± 0.0010155 (W 0.000960406) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043248 ± 0.000470921 (W 0.000374628) | 0.073627 ± 0.0017486 (W 0.00123904) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.130326 ± 0.000787147 (W 0.000894606) | 0.286111 ± 0.000746257 (W 0.00538184) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.223373 ± 0.00179626 (W 0.00132436) | 0.31082 ± 0.0035746 (W 0.0072689) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.545533 ± 0.00077938 (W 0.00277066) | 1.16606 ± 0.0334099 (W 0.0381949) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.933181 ± 0.00352844 (W 0.0026195) | 1.29694 ± 0.0359848 (W 0.045336) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086227 ± 0.000556938 (W 0.000805232) | 0.156055 ± 0.000692989 (W 0.00209341) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095128 ± 0.000539658 (W 0.000467087) | 0.163415 ± 0.000988118 (W 0.00121945) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.39158 ± 0.00264878 (W 0.00269576) | 2.50843 ± 0.0146021 (W 0.0151817) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.54295 ± 0.0153915 (W 0.00334732) | 2.65616 ± 0.0118198 (W 0.00793022) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.03565 ± 0.0027359 (W 0.00113594) | 1.65242 ± 0.0205575 (W 0.174676) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.15569 ± 0.0099018 (W 0.00400377) | 1.74794 ± 0.11186 (W 0.154344) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.050498 ± 0.000276104 (W 0.000302034) | 0.075257 ± 0.00107344 (W 0.00982601) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.057478 ± 0.000167432 (W 0.000302076) | 0.085238 ± 0.00418586 (W 0.00886198) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 5.7735e-06 (W 1.34164e-05) | 0.00127 ± 5.7735e-06 (W 1.64317e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00174 ± 1.73205e-05 (W 1.92354e-05) | 0.00169 ± 1.52753e-05 (W 2.70185e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00568 ± 2.51661e-05 (W 1.17132e-05) | 0.00556 ± 4.08697e-05 (W 1.35351e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00668 ± 5.7735e-06 (W 3.42082e-05) | 0.00679 ± 1.48436e-05 (W 3.04828e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.00947 ± 0.00088608 (W 3.86303e-05) | 0.0137 ± 8.72372e-05 (W 0.000300951) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01317 ± 2.64575e-05 (W 5.11889e-05) | 0.017099 ± 9.48701e-05 (W 0.000272478) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019489 ± 9.23598e-05 (W 9.70376e-05) | 0.026749 ± 0.00015308 (W 0.00107384) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.023799 ± 5.13842e-05 (W 0.000245017) | 0.031939 ± 0.000653911 (W 0.00117289) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.066558 ± 0.000499633 (W 0.000885462) | 0.133716 ± 0.00127527 (W 0.00402217) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.081758 ± 0.000656945 (W 0.000409747) | 0.151115 ± 0.00301468 (W 0.00578907) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.230783 ± 0.000904212 (W 0.00228575) | 0.387218 ± 0.0154505 (W 0.0382463) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.283001 ± 0.00225369 (W 0.00126964) | 0.490065 ± 0.0106601 (W 0.0282423) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00417 ± 1.1547e-05 (W 2.01296e-05) | 0.00401 ± 1.76163e-05 (W 3.08253e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005259 ± 2.95014e-05 (W 3.52732e-05) | 0.00502 ± 3.05505e-05 (W 5.38814e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0124 ± 0.000176163 (W 0.000119366) | 0.014879 ± 0.000448776 (W 0.000329222) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01417 ± 0.000193779 (W 7.64938e-05) | 0.016929 ± 0.000158104 (W 0.000475456) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025039 ± 0.000395095 (W 0.000117138) | 0.032549 ± 0.000207445 (W 0.000269314) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028559 ± 8.59089e-05 (W 0.000164967) | 0.036989 ± 0.000189297 (W 0.000173684) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040339 ± 0.000323161 (W 0.000161462) | 0.062968 ± 0.00103713 (W 0.00137316) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044829 ± 0.000235344 (W 0.000212984) | 0.071588 ± 0.0017136 (W 0.000662649) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.124176 ± 0.000557524 (W 0.00105044) | 0.273801 ± 0.00291165 (W 0.00789314) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.220753 ± 0.00272783 (W 0.0021075) | 0.298671 ± 0.0050197 (W 0.00377947) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.484894 ± 0.000510569 (W 0.0015142) | 1.09686 ± 0.0201267 (W 0.0383329) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.925571 ± 0.00794353 (W 0.0049976) | 1.20927 ± 0.0319781 (W 0.0216746) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006959 ± 6.10765e-05 (W 3.12122e-05) | 0.00661 ± 2.08167e-05 (W 3.80552e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008339 ± 3.50761e-05 (W 0.000110686) | 0.00634 ± 3.01164e-05 (W 5.53552e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029249 ± 0.000408575 (W 0.000345398) | 0.029749 ± 0.00029023 (W 0.000267955) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028639 ± 0.000242693 (W 0.000167869) | 0.025299 ± 6.4291e-05 (W 0.000690954) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.059309 ± 0.00128824 (W 0.000929306) | 0.072608 ± 0.000971253 (W 0.000953266) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.066208 ± 0.000272274 (W 0.00142462) | 0.060498 ± 0.000570117 (W 0.00112123) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.097847 ± 0.000803886 (W 0.000871337) | 0.200294 ± 0.00387152 (W 0.0020924) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.098566 ± 0.000568402 (W 0.00019899) | 0.120986 ± 0.00175709 (W 0.0020293) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.347049 ± 0.000680368 (W 0.00161241) | 1.56822 ± 0.0355719 (W 0.0337787) | - | 🔵 colmat 4.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.549043 ± 0.011372 (W 0.00330934) | 0.565582 ± 0.00257635 (W 0.00356483) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.47858 ± 0.00226372 (W 0.00324649) | 9.53458 ± 0.175541 (W 0.331969) | - | 🔵 colmat 6.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.43988 ± 0.00737622 (W 0.0127553) | 3.99919 ± 0.00458295 (W 0.0331326) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.286201 ± 0.00221802 (W 0.000820012) | 0.602631 ± 0.00411223 (W 0.00298972) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.306161 ± 0.00263014 (W 0.000882577) | 0.31399 ± 0.0037308 (W 0.00450752) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.98779 ± 0.0235949 (W 0.00852408) | 21.9608 ± 0.164449 (W 0.0594137) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.09433 ± 0.01039 (W 0.0960981) | 8.95979 ± 0.00819467 (W 0.0129011) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.67897 ± 0.00453371 (W 0.00358709) | 35.5293 ± 8.18763 (W 6.85993) | - | 🔵 colmat 13.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.53601 ± 0.0120261 (W 0.0408043) | 9.24075 ± 1.33673 (W 0.605116) | - | 🔵 colmat 1.67× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.117117 ± 0.00138752 (W 0.00154657) | 0.759286 ± 0.254147 (W 0.231437) | - | 🔵 colmat 6.48× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.180975 ± 0.000735928 (W 0.000283921) | 0.278771 ± 0.010125 (W 0.0112391) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008549 ± 3.04467e-05 (W 4.81581e-05) | 0.00599 ± 5.7735e-06 (W 5.76194e-06) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008099 ± 1.53948e-05 (W 4.22871e-05) | 0.00803 ± 1e-05 (W 3.31391e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047128 ± 0.000187378 (W 0.000135441) | 0.046098 ± 5.50485e-05 (W 3.30197e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044589 ± 6.245e-05 (W 0.000149884) | 0.044518 ± 9.92321e-05 (W 0.000135795) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070717 ± 0.000168138 (W 0.000128009) | 0.071378 ± 0.000686027 (W 0.000194111) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068178 ± 0.000130128 (W 0.000188574) | 0.071608 ± 0.000182867 (W 0.000324159) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.121466 ± 0.000207863 (W 0.000143217) | 0.132286 ± 0.230497 (W 0.109706) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.121026 ± 0.000195977 (W 0.000451968) | 0.133006 ± 0.000170392 (W 0.00113611) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.363298 ± 0.001552 (W 0.0020579) | 0.984639 ± 0.108738 (W 0.195333) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.347749 ± 0.00104328 (W 0.000956974) | 0.433097 ± 0.00418382 (W 0.00745999) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.11228 ± 0.00151342 (W 0.00157172) | 2.27413 ± 0.100337 (W 0.193885) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.09878 ± 0.0100684 (W 0.00502959) | 1.9606 ± 0.0202263 (W 0.0501864) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00767 ± 4.7085e-05 (W 1.82016e-05) | 0.007299 ± 6.56531e-05 (W 3.52307e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00938 ± 2.51661e-05 (W 6.67031e-05) | 0.00724 ± 4.04145e-05 (W 3.13241e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.027139 ± 0.000161967 (W 0.000387579) | 0.031099 ± 7.54983e-05 (W 0.000501478) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030289 ± 0.000300056 (W 0.000112561) | 0.026679 ± 0.000144222 (W 0.000170382) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.052079 ± 0.000216796 (W 0.000330964) | 0.072388 ± 0.000176918 (W 0.000241674) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.066338 ± 0.000356791 (W 0.00166094) | 0.060478 ± 0.000346554 (W 0.00033894) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.078218 ± 0.000148561 (W 0.000287293) | 0.164155 ± 0.000683691 (W 0.00142335) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.099337 ± 0.00037072 (W 0.000292831) | 0.121176 ± 0.000910073 (W 0.00260409) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.32982 ± 0.000121821 (W 0.00225518) | 1.16002 ± 0.0197265 (W 0.0255859) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.375169 ± 0.000920679 (W 0.00212626) | 0.526983 ± 0.00591156 (W 0.00448643) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.3919 ± 0.00363617 (W 0.00499572) | 7.06383 ± 0.148513 (W 0.187756) | - | 🔵 colmat 5.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.66633 ± 0.00228441 (W 0.00248973) | 3.80326 ± 0.0243558 (W 0.0483272) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00597 ± 5.7735e-06 (W 2.32422e-05) | 0.00522 ± 1.73205e-05 (W 3.21279e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00707 ± 2.08167e-05 (W 2.80036e-05) | 0.00621 ± 1.73205e-05 (W 4.45107e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021209 ± 0.000177858 (W 0.000159701) | 0.021619 ± 0.00016773 (W 0.000560301) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023689 ± 1.58219e-05 (W 0.000149757) | 0.02434 ± 7.35323e-05 (W 0.000591854) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044208 ± 0.00032571 (W 0.000279758) | 0.048619 ± 0.000334215 (W 0.000941695) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.055578 ± 0.000275022 (W 0.00163578) | 0.059388 ± 0.000312143 (W 0.00181717) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074247 ± 0.00105702 (W 0.000339557) | 0.097967 ± 0.0016336 (W 0.00177022) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.081177 ± 0.000179519 (W 0.000397741) | 0.106877 ± 0.000459384 (W 0.00162075) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.286201 ± 0.000451331 (W 0.0022767) | 0.422716 ± 0.00730136 (W 0.00519206) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.477585 ± 0.00158421 (W 0.00169533) | 0.462966 ± 0.0010746 (W 0.00543828) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.31552 ± 0.00285512 (W 0.0025432) | 1.92102 ± 0.0349962 (W 0.0510675) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.10588 ± 0.0161688 (W 0.00535749) | 2.00722 ± 0.0261255 (W 0.0366271) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.219034 ± 0.000239931 (W 0.000828539) | 0.241492 ± 0.000665232 (W 0.00209985) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.237913 ± 0.000806831 (W 0.00160971) | 0.259432 ± 0.00081404 (W 0.00135653) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.05898 ± 0.0124537 (W 0.00490194) | 4.65706 ± 0.0153575 (W 0.00862559) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.3155 ± 0.018192 (W 0.00732628) | 4.86771 ± 0.00345451 (W 0.00693207) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.64008 ± 0.00391503 (W 0.00347936) | 3.38727 ± 0.210534 (W 0.354013) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.86968 ± 0.00393683 (W 0.00626822) | 3.65628 ± 0.183856 (W 0.174937) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.094947 ± 0.000285715 (W 0.000269685) | 0.149645 ± 0.0198733 (W 0.0137135) | - | 🔵 colmat 1.58× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109087 ± 0.000155597 (W 0.000316483) | 0.134146 ± 0.0156113 (W 0.0195551) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00764 ± 1.48436e-05 (W 1.77257e-05) | 0.007629 ± 1.12694e-05 (W 3.17836e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00811 ± 2.60832e-05 (W 4.02144e-05) | 0.008049 ± 2.94449e-05 (W 4.41611e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043468 ± 8.12219e-05 (W 0.000824341) | 0.043358 ± 5.7735e-06 (W 8.1757e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044649 ± 0.000139141 (W 0.000122472) | 0.044619 ± 0.000140524 (W 0.000170392) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064298 ± 8.0829e-05 (W 0.000583712) | 0.067718 ± 0.000128415 (W 0.000294907) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067828 ± 0.000196978 (W 0.00017982) | 0.071968 ± 8.14453e-05 (W 0.000359567) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111637 ± 0.000274585 (W 0.000166794) | 0.124306 ± 0.000335083 (W 0.0013912) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116907 ± 0.000152895 (W 0.00024798) | 0.129075 ± 0.00105168 (W 0.00166266) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.298491 ± 0.00180551 (W 0.00168605) | 0.368179 ± 0.00415952 (W 0.0100795) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31775 ± 0.00074272 (W 0.00118961) | 0.388778 ± 0.00233435 (W 0.007193) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.891492 ± 0.00195553 (W 0.000799218) | 1.02294 ± 0.0267287 (W 0.0510237) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.96658 ± 0.0146605 (W 0.00222659) | 1.15786 ± 0.0172895 (W 0.030295) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0068 ± 1.52753e-05 (W 2.55597e-05) | 0.006079 ± 5.00033e-05 (W 5.48926e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00796 ± 1.67432e-05 (W 3.57939e-05) | 0.00693 ± 6.02771e-05 (W 4.34304e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022619 ± 0.000148561 (W 7.57641e-05) | 0.022309 ± 0.000117304 (W 0.000375598) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025359 ± 1.1547e-05 (W 0.000107714) | 0.02561 ± 7.97517e-05 (W 0.000143099) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.044579 ± 0.000104532 (W 0.000172541) | 0.049169 ± 0.000335127 (W 0.000251421) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056198 ± 0.000268514 (W 0.000185524) | 0.058959 ± 0.000402592 (W 0.00145021) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.071967 ± 0.000347501 (W 0.000204984) | 0.097427 ± 0.000810987 (W 0.00185219) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.081858 ± 0.000442651 (W 0.0004671) | 0.105447 ± 0.000398873 (W 0.00109236) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.259921 ± 0.0011135 (W 0.000872134) | 0.393518 ± 0.00450018 (W 0.00606019) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.3047 ± 0.000436616 (W 0.00154391) | 0.433296 ± 0.00215857 (W 0.00604392) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.17495 ± 0.00148338 (W 0.00360905) | 1.67099 ± 0.0123667 (W 0.0277139) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.02996 ± 0.00795574 (W 0.0045249) | 1.80396 ± 0.0128401 (W 0.0263893) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `solve/1024x64`, `solve/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `solve/256x4096`, `solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `8b60775fa138e4ce063958647f83c8643933a761`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `8e5f5915ecc8659f00af8155f6ef4edde0592c29c748f5958d642fb606d58a00`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms openblas --threads 4 --label p177.6-small-openblas-t4`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261229T180310Z-p177.6-small-openblas-t4/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2951750.927 kHz, median 2968717.0 kHz; max 43.875 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4107 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (154 sample(s) across 17 cell(s); recorded; run kept).**
</details>

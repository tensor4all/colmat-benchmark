# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T06:04:46.950539Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.80%, worst 26.43% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 59 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00099 ± 1.18462e-05 (W 3.39882e-05) | 0.00504 ± 0.000150997 (W 0.000601939) | 0.00079 ± 1.52753e-05 (W 3.27109e-05) | 🔵 colmat 5.09× faster than `faer` | 🔴 colmat 1.25× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00325 ± 0.000153731 (W 9.34345e-05) | 0.00612 ± 0.000298664 (W 0.000565018) | 0.00577 ± 1e-05 (W 3.58357e-05) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00458 ± 0.000241316 (W 0.000103199) | 0.01088 ± 0.000374086 (W 0.000634427) | 0.01962 ± 2.66521e-05 (W 0.000772908) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 4.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00684 ± 8.88819e-05 (W 9.78632e-05) | 0.015069 ± 0.000201222 (W 0.00074474) | 0.013589 ± 0.000519647 (W 0.000488281) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015069 ± 0.000146243 (W 0.000323418) | 0.021189 ± 0.000156558 (W 0.000336458) | 0.030129 ± 0.000301054 (W 0.000756591) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.029879 ± 0.000269629 (W 0.000341218) | 0.34574 ± 0.00215212 (W 0.00556908) | 0.047689 ± 0.000168226 (W 0.000390348) | 🔵 colmat 11.57× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.088397 ± 0.00012079 (W 0.00026706) | 0.488085 ± 0.00363056 (W 0.00453857) | 0.129176 ± 0.000305505 (W 0.000779207) | 🔵 colmat 5.52× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.486636 ± 0.00343977 (W 0.00571291) | 0.796845 ± 0.0132836 (W 0.0331111) | 0.292001 ± 0.00112199 (W 0.000966747) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.67× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.18015 ± 0.00421314 (W 0.0109771) | 1.9239 ± 0.0266048 (W 0.0990086) | 0.824984 ± 0.0024959 (W 0.00159994) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037169 ± 0.000591805 (W 0.00115457) | 0.208364 ± 0.00110669 (W 0.00274041) | 0.129327 ± 0.00122715 (W 0.000807118) | 🔵 colmat 5.61× faster than `faer` | 🔵 colmat 3.48× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.086987 ± 0.00973767 (W 0.00130923) | 0.149455 ± 0.0202818 (W 0.0048754) | 0.079487 ± 0.00288766 (W 0.204495) | 🔵 colmat 1.72× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.037279 ± 0.000340049 (W 0.00301955) | 0.160795 ± 0.000853046 (W 0.0169023) | 0.056548 ± 5.68624e-05 (W 0.000362248) | 🔵 colmat 4.31× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.034689 ± 0.000196868 (W 0.00184358) | 0.048718 ± 0.00136836 (W 0.00182262) | 0.066988 ± 0.000817985 (W 0.000424057) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00105 ± 2.51661e-05 (W 5.59464e-05) | 0.00488 ± 0.000445013 (W 0.000330651) | 0.00077 ± 1.1547e-05 (W 3.08221e-05) | 🔵 colmat 4.65× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00325 ± 0.000188768 (W 0.000530961) | 0.006499 ± 0.000275984 (W 0.000371606) | 0.00575 ± 6.08276e-06 (W 3.1356e-05) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00428 ± 0.00010583 (W 0.000117513) | 0.011079 ± 0.000342404 (W 0.000586103) | 0.019549 ± 3.09892e-05 (W 6.06407e-05) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 4.57× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00643 ± 6.55744e-05 (W 0.000148896) | 0.01522 ± 0.000457857 (W 0.000509838) | 0.013909 ± 0.000320874 (W 0.000379035) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01421 ± 0.000160416 (W 0.000292245) | 0.02146 ± 0.0002503 (W 0.000582679) | 0.030419 ± 0.000558301 (W 0.000300262) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030149 ± 0.000241937 (W 0.000159406) | 0.3497 ± 0.00204035 (W 0.00610999) | 0.048199 ± 0.000357957 (W 0.0003753) | 🔵 colmat 11.60× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.085548 ± 0.000191572 (W 0.00035075) | 0.491595 ± 0.00147357 (W 0.00572214) | 0.129466 ± 0.000335112 (W 0.000886152) | 🔵 colmat 5.75× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.484485 ± 0.00189331 (W 0.0035371) | 0.793786 ± 0.00226862 (W 0.0347701) | 0.291001 ± 0.0010732 (W 0.00151174) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.66× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.18134 ± 0.00784292 (W 0.00696021) | 1.92714 ± 0.0826746 (W 0.120968) | 0.823515 ± 0.0010622 (W 0.00320524) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02854 ± 0.000538049 (W 0.000242734) | 0.077948 ± 0.00320085 (W 0.00302035) | 0.064098 ± 0.00107373 (W 0.000395158) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.076048 ± 0.00986061 (W 0.039648) | 0.203414 ± 0.00559737 (W 0.0134688) | 0.108638 ± 0.00946402 (W 0.00291262) | 🔵 colmat 2.67× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.035229 ± 0.000108167 (W 0.00197476) | 0.049518 ± 0.00130011 (W 0.00160262) | 0.066819 ± 0.00118322 (W 0.00117913) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037539 ± 0.000502315 (W 0.000728777) | 0.161235 ± 0.00189272 (W 0.0142301) | 0.056808 ± 0.000450408 (W 0.000209093) | 🔵 colmat 4.30× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0031 ± 6.65833e-05 (W 7.39608e-05) | 0.00324 ± 0 (W 3.1305e-05) | 0.00454 ± 2.08167e-05 (W 2.45805e-05) | · | 🔵 colmat 1.46× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00449 ± 4.7648e-05 (W 7.88048e-05) | 0.01293 ± 0.000150111 (W 0.000363661) | 0.011029 ± 8.07486e-05 (W 0.000289629) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00849 ± 0.00017673 (W 0.000137037) | 0.01731 ± 7.53459e-05 (W 0.000935871) | 0.022719 ± 2.51661e-05 (W 0.000219673) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01589 ± 6.55744e-05 (W 0.000204749) | 0.022389 ± 0.000274287 (W 0.00038909) | 0.037709 ± 0.000108167 (W 0.000289438) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044169 ± 0.00032377 (W 0.000227851) | 0.058258 ± 0.00100534 (W 0.000459406) | 0.073067 ± 7.3146e-05 (W 0.000387629) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.101127 ± 0.000559404 (W 0.000279341) | 0.409218 ± 0.0197348 (W 0.0126487) | 0.154075 ± 0.000280957 (W 0.0018202) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.565873 ± 0.00127832 (W 0.00301676) | 0.935411 ± 0.00118504 (W 0.00599065) | 0.462596 ± 0.00163983 (W 0.00171016) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.08768 ± 0.00235416 (W 0.00702237) | 1.16636 ± 0.118551 (W 0.0954958) | 1.06884 ± 0.0378942 (W 0.0682928) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.1375 ± 0.0435293 (W 0.051569) | 3.13081 ± 0.0186199 (W 0.0284185) | 3.32853 ± 0.0229087 (W 0.00422842) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.110678 ± 0.000755705 (W 0.000268956) | 0.307971 ± 0.00257265 (W 0.00467708) | 0.373669 ± 0.00380506 (W 0.00128053) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 3.38× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.136836 ± 0.000108167 (W 0.00379376) | 0.269891 ± 0.00187751 (W 0.00249135) | 0.283272 ± 0.0123846 (W 0.00203663) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.102267 ± 0.000664056 (W 0.000956491) | 0.253173 ± 0.00421018 (W 0.00913615) | 0.178145 ± 0.00110092 (W 0.00140486) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099897 ± 0.000367741 (W 0.000210357) | 0.116287 ± 0.0012396 (W 0.00220773) | 0.203283 ± 0.00146489 (W 0.00359185) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00319 ± 1.1547e-05 (W 0.000107564) | 0.00327 ± 0 (W 3.64692e-05) | 0.00455 ± 2.64575e-05 (W 3.56371e-05) | · | 🔵 colmat 1.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00459 ± 0.000156205 (W 6.89072e-05) | 0.01266 ± 0.000481069 (W 0.000535021) | 0.01098 ± 7.82326e-05 (W 0.000219552) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.008549 ± 9.26841e-05 (W 0.000153958) | 0.018139 ± 0.000291256 (W 0.000548633) | 0.022769 ± 0.000110151 (W 0.000115374) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01569 ± 6.40859e-05 (W 0.000134366) | 0.021809 ± 0.000365559 (W 0.000327159) | 0.037649 ± 9.79302e-05 (W 0.000398058) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043189 ± 0.00018791 (W 0.000133294) | 0.058278 ± 0.000538919 (W 0.00190503) | 0.072328 ± 0.000314437 (W 0.000356571) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.099137 ± 0.000757914 (W 0.000269128) | 0.403498 ± 0.0174463 (W 0.0135993) | 0.153505 ± 0.000209094 (W 0.00139494) | 🔵 colmat 4.07× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.566473 ± 0.00431191 (W 0.00402939) | 0.930401 ± 0.00854801 (W 0.0756915) | 0.462346 ± 0.0012695 (W 0.0014616) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.08865 ± 0.00149096 (W 0.00329451) | 1.28479 ± 0.143742 (W 0.128735) | 1.06681 ± 0.00460175 (W 0.00167037) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.18346 ± 0.0332529 (W 0.0567768) | 3.1667 ± 0.0359942 (W 0.0682305) | 3.31178 ± 0.00460665 (W 0.0236724) | · | · |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101868 ± 0.00048239 (W 0.000346454) | 1.82924 ± 0.0614559 (W 0.0941188) | 0.174735 ± 0.00125508 (W 0.00126652) | 🔵 colmat 17.96× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.147806 ± 0.00169145 (W 0.00196779) | 0.33046 ± 0.00534416 (W 0.00660377) | 0.329291 ± 0.00841423 (W 0.0135896) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100507 ± 0.000513333 (W 0.000313815) | 0.116887 ± 0.00131306 (W 0.00173526) | 0.204614 ± 9.80833e-05 (W 0.00166632) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.102257 ± 0.000480139 (W 0.000916332) | 0.256682 ± 0.00993576 (W 0.00859994) | 0.178484 ± 0.000493559 (W 0.000873451) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 3.63318e-05) | 0.00505 ± 0.000228108 (W 0.000479177) | 0.00045 ± 1.1547e-05 (W 1.78885e-05) | 🔵 colmat 8.15× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00333 ± 7.5368e-05 (W 0.000641601) | 0.004959 ± 0.000107643 (W 0.000396351) | 0.00288 ± 1e-05 (W 2.1822e-05) | 🔵 colmat 1.49× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00415 ± 7.54983e-05 (W 0.000204287) | 0.00686 ± 0.000307604 (W 0.000412514) | 0.009579 ± 3.4356e-05 (W 3.65828e-05) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00478 ± 4.04145e-05 (W 0.00010531) | 0.010099 ± 0.000175605 (W 0.000415564) | 0.00864 ± 0.000300222 (W 0.000376321) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.008569 ± 0.000197553 (W 0.00027534) | 0.019739 ± 0.000473329 (W 0.000389514) | 0.01827 ± 0.000435546 (W 0.000274928) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017459 ± 0.000343657 (W 0.000231701) | 0.394487 ± 0.00422602 (W 0.00627995) | 0.027379 ± 0.000485181 (W 0.000538721) | 🔵 colmat 22.60× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045049 ± 8.03762e-05 (W 0.000232998) | 0.64461 ± 0.0017057 (W 0.00702995) | 0.063258 ± 0.000826579 (W 0.00052738) | 🔵 colmat 14.31× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.104597 ± 7.60285e-05 (W 0.00037292) | 0.835824 ± 0.0579535 (W 0.108914) | 0.137606 ± 0.00155039 (W 0.0011615) | 🔵 colmat 7.99× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.676731 ± 0.00225193 (W 0.0038689) | 1.15263 ± 0.00598638 (W 0.00746019) | 0.380668 ± 0.00198001 (W 0.00226259) | 🔵 colmat 1.70× faster than `faer` | 🔴 colmat 1.78× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031179 ± 0.00013 (W 0.000228721) | 0.196184 ± 0.00269399 (W 0.00195276) | 0.064818 ± 0.00110278 (W 0.000829752) | 🔵 colmat 6.29× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.052809 ± 2e-05 (W 0.000151427) | 0.081887 ± 0.00390566 (W 0.00449366) | 0.054089 ± 0.000230775 (W 0.000417888) | 🔵 colmat 1.55× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.018199 ± 6.08276e-06 (W 0.000491835) | 0.083477 ± 0.000636087 (W 0.00122257) | 0.030179 ± 6.0803e-05 (W 0.000246475) | 🔵 colmat 4.59× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.022719 ± 0.000159061 (W 0.000262551) | 0.027489 ± 0.000943098 (W 0.000982258) | 0.050939 ± 0.000603352 (W 0.000749244) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.73205e-05 (W 3.70135e-05) | 0.00535 ± 0.000345881 (W 0.000379713) | 0.00045 ± 0 (W 1.92354e-05) | 🔵 colmat 8.77× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00318 ± 5.03322e-05 (W 6.58498e-05) | 0.00539 ± 0.000172143 (W 0.000377889) | 0.00288 ± 5.7735e-06 (W 2.78783e-05) | 🔵 colmat 1.69× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0039 ± 1e-05 (W 0.000127606) | 0.0071 ± 0.000242487 (W 0.000549125) | 0.009559 ± 4.53909e-05 (W 3.73135e-05) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00501 ± 0.000216564 (W 8.63145e-05) | 0.010709 ± 0.000283244 (W 0.000458343) | 0.00819 ± 0.000122882 (W 0.00024795) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00872 ± 0.000152317 (W 0.000174998) | 0.0201 ± 0.000246395 (W 0.000578031) | 0.01729 ± 0.000527039 (W 0.000667668) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01652 ± 2.51064e-05 (W 0.000325663) | 0.393737 ± 0.00167924 (W 0.00450268) | 0.027199 ± 0.0001249 (W 0.000507592) | 🔵 colmat 23.83× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044639 ± 0.000181751 (W 0.000269671) | 0.641381 ± 0.00209082 (W 0.0583862) | 0.063868 ± 0.00032 (W 0.00136472) | 🔵 colmat 14.37× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.104557 ± 0.000395011 (W 0.000347317) | 0.871622 ± 0.115367 (W 0.154335) | 0.134276 ± 0.00138284 (W 0.00106648) | 🔵 colmat 8.34× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.676359 ± 0.00378022 (W 0.0252576) | 1.15459 ± 0.00564255 (W 0.00500024) | 0.378089 ± 0.00183693 (W 0.00254633) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.79× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.026939 ± 0.000410313 (W 0.000197386) | 0.489204 ± 0.0128133 (W 0.0143886) | 0.031719 ± 0.000402161 (W 0.00108075) | 🔵 colmat 18.16× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.056348 ± 0.0043344 (W 0.000586057) | 0.070868 ± 0.00200529 (W 0.00376581) | 0.089467 ± 0.00032278 (W 0.00244759) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.022699 ± 0.000327735 (W 0.000316273) | 0.027019 ± 0.00120001 (W 0.00135532) | 0.049989 ± 0.0006644 (W 0.00129408) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.018699 ± 0.000340783 (W 0.000387217) | 0.082207 ± 0.0013094 (W 0.00216158) | 0.02995 ± 0.000284166 (W 0.000388754) | 🔵 colmat 4.40× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00301 ± 4.50925e-05 (W 7.98123e-05) | 0.00537 ± 0.000279643 (W 0.000602627) | 0.00227 ± 1.52753e-05 (W 3.76829e-05) | 🔵 colmat 1.78× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00403 ± 0.000144338 (W 0.00016288) | 0.00934 ± 0.000300389 (W 0.000415607) | 0.005269 ± 4.50592e-05 (W 0.000172395) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00553 ± 0.000123654 (W 0.000149215) | 0.017699 ± 0.000768082 (W 0.000667615) | 0.01101 ± 0.000195533 (W 0.000118951) | 🔵 colmat 3.20× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00983 ± 0.0001245 (W 0.000130423) | 0.021569 ± 0.000197569 (W 0.000263179) | 0.018219 ± 0.000120085 (W 0.000150241) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023649 ± 0.0001249 (W 0.000263723) | 0.030799 ± 0.000263881 (W 0.000559804) | 0.036659 ± 0.000166533 (W 0.000309183) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052178 ± 0.000524707 (W 0.000257251) | 0.356229 ± 0.00276241 (W 0.00353506) | 0.068168 ± 0.000459239 (W 0.000445836) | 🔵 colmat 6.83× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.161216 ± 0.00066571 (W 0.00096934) | 0.553083 ± 0.000132842 (W 0.00372266) | 0.196694 ± 0.00102997 (W 0.00124926) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.67054 ± 0.000979815 (W 0.00283644) | 0.96957 ± 0.00376118 (W 0.0233917) | 0.539203 ± 0.00328582 (W 0.00216043) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.85738 ± 0.00227183 (W 0.00626077) | 2.50302 ± 0.00484782 (W 0.0350733) | 1.375 ± 0.000879654 (W 0.00470484) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064359 ± 0.00165718 (W 0.000364027) | 0.308601 ± 0.00271593 (W 0.00387866) | 0.159315 ± 0.000877907 (W 0.00174216) | 🔵 colmat 4.79× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.071278 ± 0.000315769 (W 0.00134624) | 0.153676 ± 0.00176709 (W 0.00204682) | 0.133546 ± 0.00645724 (W 0.00345898) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052688 ± 0.000167033 (W 0.000270648) | 0.175904 ± 0.00151573 (W 0.0152632) | 0.084257 ± 0.000165107 (W 0.000349957) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052138 ± 0.000266333 (W 0.000287924) | 0.062228 ± 0.000108583 (W 0.00171027) | 0.107487 ± 0.00173183 (W 0.00239015) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00268 ± 2.64575e-05 (W 5.52268e-05) | 0.00511 ± 0.0003139 (W 0.000463407) | 0.00226 ± 1e-05 (W 4.2228e-05) | 🔵 colmat 1.91× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00389 ± 5.56776e-05 (W 0.000132137) | 0.00864 ± 0.000415692 (W 0.00048315) | 0.00533 ± 0.000123843 (W 0.000122177) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00541 ± 0.000130512 (W 9.17071e-05) | 0.017689 ± 0.000176485 (W 0.000744479) | 0.01107 ± 3.72872e-05 (W 0.000136764) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.009569 ± 0.00037152 (W 0.000178129) | 0.021509 ± 0.000357631 (W 0.000564951) | 0.01804 ± 0.000117886 (W 0.000244158) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023189 ± 0.000298385 (W 0.000218914) | 0.030739 ± 0.000584836 (W 0.000463983) | 0.036529 ± 0.000412593 (W 0.000789082) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052048 ± 0.000677569 (W 0.000483063) | 0.353259 ± 0.00122791 (W 0.00740683) | 0.067788 ± 0.000415812 (W 0.00027344) | 🔵 colmat 6.79× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.158155 ± 0.000476393 (W 0.00105082) | 0.549652 ± 0.000743896 (W 0.0079792) | 0.195714 ± 0.000843267 (W 0.001021) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.668613 ± 0.000160017 (W 0.00480081) | 0.967176 ± 0.00821562 (W 0.0385084) | 0.494828 ± 0.00169931 (W 0.00425695) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.86149 ± 0.00659942 (W 0.00615413) | 2.52034 ± 0.0105793 (W 0.0103292) | 1.36567 ± 0.116915 (W 0.00156471) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059199 ± 0.000643962 (W 0.00048648) | 1.02132 ± 0.0234592 (W 0.0546718) | 0.080828 ± 0.000294511 (W 0.0011254) | 🔵 colmat 17.25× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.074329 ± 0.000540112 (W 0.00337) | 0.193785 ± 0.00579114 (W 0.00938045) | 0.152736 ± 0.00152078 (W 0.00196919) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.051819 ± 0.000235026 (W 0.000206316) | 0.061658 ± 0.00182844 (W 0.00221136) | 0.104777 ± 0.00204305 (W 0.00219036) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052508 ± 0.000147615 (W 0.000263014) | 0.177454 ± 0.0020004 (W 0.00248276) | 0.084077 ± 0.00219641 (W 0.000255965) | 🔵 colmat 3.38× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |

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
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-openblas-16t --job-id 4621 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T055812Z-p281.5-before-colmat-kernels-openblas-16t/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2915575.029 kHz, median 2970451.5 kHz; max 54.625 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1220 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (116 sample(s) across 9 cell(s); recorded; run kept).**
</details>

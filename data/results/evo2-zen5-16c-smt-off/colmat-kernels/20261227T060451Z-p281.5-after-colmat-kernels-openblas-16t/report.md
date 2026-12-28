# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T06:11:56.387186Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.50%, worst 939.04% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 48 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00147 ± 5.7735e-06 (W 1.92354e-05) | 0.00511 ± 0.000130512 (W 0.000378193) | 0.00079 ± 1.52753e-05 (W 2.86356e-05) | 🔵 colmat 3.48× faster than `faer` | 🔴 colmat 1.86× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00313 ± 7.02377e-05 (W 0.000257451) | 0.00627 ± 0.000447907 (W 0.000417356) | 0.00578 ± 6.35085e-06 (W 2.55969e-05) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00578 ± 9.29157e-05 (W 0.000146287) | 0.010649 ± 0.000409146 (W 0.000542084) | 0.019569 ± 8.44808e-05 (W 6.29301e-05) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00828 ± 0.000212211 (W 0.000337267) | 0.01488 ± 8.5049e-05 (W 0.000530985) | 0.014219 ± 0.000179519 (W 0.000225638) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01604 ± 0.000410618 (W 0.000248476) | 0.02161 ± 0.00038723 (W 0.000415445) | 0.030819 ± 0.000244404 (W 0.00080877) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030929 ± 0.000243311 (W 0.000270705) | 0.347539 ± 0.00322447 (W 0.00301646) | 0.047918 ± 3.21455e-05 (W 0.000296605) | 🔵 colmat 11.24× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.089408 ± 0.000418848 (W 0.000198643) | 0.487765 ± 0.00024325 (W 0.00380536) | 0.128816 ± 8.0829e-05 (W 0.000871074) | 🔵 colmat 5.46× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.486435 ± 0.00170537 (W 0.0030964) | 0.798655 ± 0.00496883 (W 0.0273517) | 0.289202 ± 0.00127356 (W 0.0901071) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.68× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.37725 ± 0.00550708 (W 0.0410266) | 1.93269 ± 0.0129579 (W 0.0546449) | 0.825035 ± 0.00832353 (W 0.0823525) | 🔵 colmat 1.40× faster than `faer` | 🔴 colmat 1.67× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037319 ± 0.000355293 (W 0.000420871) | 0.209403 ± 0.00167936 (W 0.00223705) | 0.129016 ± 0.000332315 (W 0.000584991) | 🔵 colmat 5.61× faster than `faer` | 🔵 colmat 3.46× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.071828 ± 0.000352184 (W 0.00113694) | 0.151406 ± 0.000747634 (W 0.00322289) | 0.075337 ± 0.000392913 (W 0.0061272) | 🔵 colmat 2.11× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.038019 ± 0.000298719 (W 0.000643024) | 0.159505 ± 0.00142211 (W 0.00552475) | 0.056939 ± 0.00041261 (W 0.00124282) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038099 ± 0.0014206 (W 0.00181211) | 0.048198 ± 0.000493954 (W 0.00261269) | 0.066008 ± 6.65833e-05 (W 0.000857271) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 2.3388e-05 (W 2.60768e-05) | 0.00524 ± 0.000185562 (W 0.000734646) | 0.00077 ± 0 (W 3.1305e-05) | 🔵 colmat 3.69× faster than `faer` | 🔴 colmat 1.84× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003149 ± 1.47309e-05 (W 1.13225e-05) | 0.00701 ± 0.000466605 (W 0.000622449) | 0.005779 ± 1.51767e-05 (W 3.2453e-05) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00588 ± 5.89661e-05 (W 0.000152906) | 0.011629 ± 0.00043473 (W 0.000538967) | 0.01942 ± 0.000230515 (W 5.2213e-05) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00813 ± 0.000153731 (W 0.000175767) | 0.01529 ± 0.000190579 (W 0.000506109) | 0.01437 ± 0.000225227 (W 0.000291337) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.0151 ± 0.000232638 (W 0.000210305) | 0.02125 ± 0.00015695 (W 0.000529773) | 0.030379 ± 0.000579741 (W 0.000704535) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030589 ± 5.7735e-06 (W 0.000132778) | 0.343879 ± 0.00156219 (W 0.00340064) | 0.047738 ± 0.000261133 (W 0.00027852) | 🔵 colmat 11.24× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.087338 ± 0.000175984 (W 0.000347337) | 0.490665 ± 0.00374588 (W 0.0082352) | 0.128596 ± 0.000175214 (W 0.000834916) | 🔵 colmat 5.62× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.487845 ± 0.00199069 (W 0.00493354) | 0.799475 ± 0.00409597 (W 0.0169641) | 0.289771 ± 0.000889408 (W 0.00163811) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.68× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.33292 ± 0.0378412 (W 0.0284139) | 1.93971 ± 0.0140589 (W 0.169044) | 0.824074 ± 0.00110812 (W 0.00455604) | 🔵 colmat 1.46× faster than `faer` | 🔴 colmat 1.62× slower than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.029409 ± 0.000489932 (W 0.000379051) | 0.080617 ± 0.00150188 (W 0.00288667) | 0.062768 ± 0.00116835 (W 0.000337743) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.075488 ± 0.000332341 (W 0.000789113) | 0.194994 ± 0.00251565 (W 0.00836296) | 0.109466 ± 0.00211505 (W 0.00287268) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.039348 ± 0.0488329 (W 0.00525746) | 0.048719 ± 0.00107334 (W 0.00114791) | 0.066587 ± 0.000196359 (W 0.000498774) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037969 ± 0.000325935 (W 0.000506123) | 0.159585 ± 0.00148233 (W 0.00548344) | 0.056419 ± 0.000148561 (W 0.000196901) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00221 ± 2.51661e-05 (W 0.000297943) | 0.00327 ± 1e-05 (W 4.08656e-05) | 0.00455 ± 1e-05 (W 2.07654e-05) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00575 ± 0.000110092 (W 0.000101372) | 0.01216 ± 0.000224812 (W 0.000315502) | 0.011039 ± 2.62742e-05 (W 0.000147178) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00933 ± 7.17658e-05 (W 0.000267612) | 0.017839 ± 0.000683601 (W 0.000314931) | 0.022549 ± 1.52753e-05 (W 0.000206943) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01685 ± 0.000341585 (W 0.00324782) | 0.022139 ± 0.00064036 (W 0.00054821) | 0.037809 ± 0.000186815 (W 0.000436611) | 🔵 colmat 1.31× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 2.24× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045078 ± 0.000254808 (W 0.000158522) | 0.057858 ± 0.0695981 (W 0.00458911) | 0.073448 ± 0.0003455 (W 0.000381597) | · | 🔵 colmat 1.63× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.100257 ± 0.000890019 (W 0.00121899) | 0.388428 ± 0.0106483 (W 0.0156368) | 0.153665 ± 0.000468935 (W 0.000924374) | 🔵 colmat 3.87× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.65732 ± 0.00713893 (W 0.00619117) | 0.930041 ± 0.00345717 (W 0.0042354) | 0.461256 ± 0.000590531 (W 0.00197187) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.16266 ± 0.0461951 (W 0.0379597) | 1.20764 ± 0.0686478 (W 0.136763) | 1.06609 ± 0.00200529 (W 0.0557939) | · | 🔴 colmat 1.09× slower than `lapack-openblas` (marginal: spread 0.86 of the difference) | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.13609 ± 0.0564535 (W 0.0566235) | 3.11406 ± 0.0443722 (W 0.0482527) | 3.31984 ± 0.0831083 (W 0.0785258) | · | 🔵 colmat 1.06× faster than `lapack-openblas` (marginal: spread 0.80 of the difference) |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.112237 ± 6.16468e-05 (W 0.00125792) | 0.31352 ± 0.00198908 (W 0.00308811) | 0.371839 ± 0.00211257 (W 0.00192644) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.137906 ± 0.00126764 (W 0.00193399) | 0.270931 ± 0.00265068 (W 0.00436297) | 0.262831 ± 0.0118354 (W 0.00145057) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.102547 ± 0.00101326 (W 0.00242699) | 0.250562 ± 0.00132757 (W 0.0110997) | 0.178424 ± 0.000313082 (W 0.00044153) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100616 ± 0.000506222 (W 0.000789269) | 0.117396 ± 0.00128035 (W 0.00195747) | 0.202974 ± 0.00221509 (W 0.00350332) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002219 ± 1.12694e-05 (W 0.0004813) | 0.00329 ± 1.1547e-05 (W 3.22831e-05) | 0.00456 ± 1.52753e-05 (W 2.48032e-05) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00618 ± 7.80833e-05 (W 0.000100947) | 0.01213 ± 0.000213589 (W 0.000386095) | 0.01094 ± 8.73689e-05 (W 0.000152788) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0093 ± 7e-05 (W 0.000155239) | 0.018009 ± 0.0908496 (W 0.000692771) | 0.022749 ± 9.50438e-05 (W 0.000151206) | · | 🔵 colmat 2.45× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01631 ± 2.64575e-05 (W 0.000178018) | 0.021769 ± 0.000168791 (W 0.000329791) | 0.037719 ± 0.00012741 (W 0.00014752) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044078 ± 4.99032e-05 (W 0.000317105) | 0.057968 ± 3.25115e-05 (W 0.000663031) | 0.073318 ± 0.000239653 (W 0.000292865) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.100077 ± 0.000460905 (W 0.000277705) | 0.403147 ± 0.00274022 (W 0.00300912) | 0.154145 ± 0.000240278 (W 0.0009449) | 🔵 colmat 4.03× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.65843 ± 0.00352942 (W 0.00210108) | 0.928731 ± 0.00479914 (W 0.00445328) | 0.460796 ± 0.000146401 (W 0.00166266) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.16536 ± 0.00577527 (W 0.00628867) | 1.24889 ± 0.110521 (W 0.138911) | 1.06557 ± 0.000744863 (W 0.00167012) | · | 🔴 colmat 1.09× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.13487 ± 0.00343143 (W 0.0550577) | 3.10598 ± 0.00897399 (W 0.0434486) | 3.32055 ± 0.0416505 (W 0.0634434) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102167 ± 0.000661614 (W 0.000295161) | 1.74752 ± 0.0648275 (W 0.110437) | 0.177214 ± 0.00201771 (W 0.0013922) | 🔵 colmat 17.10× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.147735 ± 0.000270217 (W 0.00227016) | 0.33244 ± 0.00781836 (W 0.00760898) | 0.31624 ± 0.00233252 (W 0.00716632) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.100907 ± 0.000334515 (W 0.000455593) | 0.115916 ± 0.000945798 (W 0.00189118) | 0.200334 ± 0.000764461 (W 0.0035354) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.101947 ± 0.00124617 (W 0.00202675) | 0.254952 ± 0.00241725 (W 0.0118598) | 0.177695 ± 0.000385949 (W 0.00119965) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1.52753e-05 (W 0.00010642) | 0.00502 ± 0.00045954 (W 0.000393891) | 0.00043 ± 1.1547e-05 (W 2.48998e-05) | 🔵 colmat 7.72× faster than `faer` | 🔴 colmat 1.51× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00235 ± 0.000112694 (W 0.000583978) | 0.00546 ± 0.000445758 (W 0.000709582) | 0.00289 ± 5.7735e-06 (W 3.39116e-05) | 🔵 colmat 2.32× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00454 ± 6.245e-05 (W 7.93045e-05) | 0.006719 ± 0.000536936 (W 0.000729122) | 0.009579 ± 1.95021e-05 (W 2.6025e-05) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00724 ± 0.000103923 (W 0.00015403) | 0.01023 ± 0.000246591 (W 0.000560769) | 0.00835 ± 0.000116991 (W 0.000417908) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.009019 ± 0.000151889 (W 0.000257655) | 0.02032 ± 0.000138276 (W 0.000510182) | 0.018299 ± 9.53939e-05 (W 0.000671963) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.018189 ± 6.08276e-05 (W 0.000250033) | 0.399218 ± 0.00290443 (W 0.00326491) | 0.027449 ± 0.000141067 (W 0.000504609) | 🔵 colmat 21.95× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045928 ± 0.000121533 (W 0.000119089) | 0.644589 ± 0.00323249 (W 0.00464755) | 0.063688 ± 0.000268514 (W 0.000687292) | 🔵 colmat 14.03× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.105097 ± 0.00026 (W 0.000278143) | 0.795374 ± 0.0308648 (W 0.135088) | 0.137286 ± 0.000649769 (W 0.00129127) | 🔵 colmat 7.57× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.678359 ± 0.00258061 (W 0.00244272) | 1.15648 ± 0.00286514 (W 0.00554006) | 0.377468 ± 0.00216038 (W 0.00569254) | 🔵 colmat 1.70× faster than `faer` | 🔴 colmat 1.80× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031299 ± 0.000140475 (W 0.000414512) | 0.198374 ± 0.00133927 (W 0.00294217) | 0.064178 ± 0.0006595 (W 0.000507434) | 🔵 colmat 6.34× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.053758 ± 0.000323574 (W 0.000312039) | 0.084927 ± 0.00193036 (W 0.00268703) | 0.054308 ± 0.000255147 (W 0.000451293) | 🔵 colmat 1.58× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.019079 ± 0.000351412 (W 0.000647025) | 0.080927 ± 0.0838579 (W 0.00218926) | 0.030359 ± 7.23418e-05 (W 0.00019383) | · | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.023849 ± 0.000135031 (W 0.000224565) | 0.026999 ± 0.00112942 (W 0.00164957) | 0.051418 ± 0.00161989 (W 0.00170667) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 2.16× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.1547e-05 (W 2.70185e-05) | 0.005279 ± 6.97878e-05 (W 0.000500475) | 0.00044 ± 2.08167e-05 (W 2.60768e-05) | 🔵 colmat 8.25× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00239 ± 7.50555e-05 (W 0.000612133) | 0.00524 ± 0.000173877 (W 0.000459518) | 0.00289 ± 5.7735e-06 (W 2.39625e-05) | 🔵 colmat 2.19× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00329 ± 2.64575e-05 (W 6.28586e-05) | 0.00668 ± 0.000456545 (W 0.000462006) | 0.00957 ± 1.73205e-05 (W 4.14029e-05) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00585 ± 0.000153461 (W 9.96203e-05) | 0.01075 ± 0.000457832 (W 0.000370865) | 0.008429 ± 0.000185014 (W 0.000216671) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00897 ± 0.000289656 (W 0.000161493) | 0.02035 ± 0.000155854 (W 0.000487428) | 0.0181 ± 0.00311625 (W 0.000904318) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` (marginal: spread 0.60 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017229 ± 0.000321455 (W 0.000344718) | 0.394498 ± 0.00148987 (W 0.0101951) | 0.02732 ± 0.000180334 (W 0.000611841) | 🔵 colmat 22.90× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044838 ± 0.00033447 (W 0.000222106) | 0.643269 ± 0.00332527 (W 0.00438434) | 0.063888 ± 0.000897385 (W 0.000519898) | 🔵 colmat 14.35× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.105107 ± 0.000327159 (W 0.000453579) | 0.775756 ± 0.0232229 (W 0.129742) | 0.135256 ± 0.00102286 (W 0.00145948) | 🔵 colmat 7.38× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.675779 ± 0.00205652 (W 0.00464138) | 1.15167 ± 0.00203807 (W 0.00315069) | 0.376899 ± 0.000878078 (W 0.0023655) | 🔵 colmat 1.70× faster than `faer` | 🔴 colmat 1.79× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02716 ± 4.14769e-05 (W 0.000240365) | 0.499415 ± 0.0103265 (W 0.0181903) | 0.033239 ± 0.00056003 (W 0.000920799) | 🔵 colmat 18.39× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.053629 ± 0.00207578 (W 0.00154978) | 0.073348 ± 0.00160799 (W 0.00547355) | 0.088167 ± 0.00123557 (W 0.00425558) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.023469 ± 6.06658e-05 (W 0.000399192) | 0.026399 ± 0.00126556 (W 0.00118972) | 0.050519 ± 0.000913043 (W 0.00125704) | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 2.15× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.01958 ± 0.000190788 (W 0.000497359) | 0.082497 ± 0.000571168 (W 0.00144485) | 0.030019 ± 0.000283608 (W 0.000300333) | 🔵 colmat 4.21× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00203 ± 3.4641e-05 (W 1.51658e-05) | 0.00558 ± 0.000464794 (W 0.000422059) | 0.00228 ± 1e-05 (W 1.747e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00476 ± 2.02567e-05 (W 4.13787e-05) | 0.00929 ± 0.0503634 (W 0.00117411) | 0.00518 ± 9.71253e-05 (W 0.000104265) | · | 🔵 colmat 1.09× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009729 ± 0.00013027 (W 0.000218285) | 0.01695 ± 0.00032187 (W 0.000387798) | 0.011159 ± 0.000109409 (W 0.000144628) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010799 ± 9.09414e-05 (W 0.000121005) | 0.021249 ± 0.000328406 (W 0.000459283) | 0.018209 ± 7.45676e-05 (W 0.000216121) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02462 ± 0.000240001 (W 0.000205447) | 0.030919 ± 0.000525738 (W 0.000451697) | 0.036298 ± 0.000325562 (W 0.00043188) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052408 ± 0.00041351 (W 0.000192806) | 0.355389 ± 0.00214988 (W 0.00563766) | 0.068438 ± 0.00088636 (W 0.000641483) | 🔵 colmat 6.78× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.161915 ± 0.000401232 (W 0.000902764) | 0.552803 ± 0.00125937 (W 0.00526529) | 0.197174 ± 0.000298664 (W 0.00126283) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.669459 ± 0.00175925 (W 0.00655376) | 0.96984 ± 0.0128148 (W 0.0399841) | 0.534853 ± 0.00135918 (W 0.0021479) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.25× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.95012 ± 0.00232056 (W 0.0883078) | 2.50914 ± 0.0461532 (W 0.0982452) | 1.37407 ± 0.000621604 (W 0.00406363) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064328 ± 0.00037018 (W 0.000321028) | 0.3107 ± 0.00433528 (W 0.00473049) | 0.160175 ± 0.00134838 (W 0.000922426) | 🔵 colmat 4.83× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.072517 ± 0.000442874 (W 0.00154298) | 0.152776 ± 0.00181633 (W 0.00361039) | 0.132775 ± 0.000159615 (W 0.000484226) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.053338 ± 0.000357911 (W 0.000259508) | 0.176924 ± 0.0013259 (W 0.0134708) | 0.084527 ± 0.00021 (W 0.000315087) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052878 ± 0.000500899 (W 0.000201723) | 0.064278 ± 0.00131994 (W 0.00127382) | 0.106976 ± 0.00284757 (W 0.00175121) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00173 ± 2.51661e-05 (W 3e-05) | 0.00491 ± 0.000514238 (W 0.000409829) | 0.00226 ± 5.7735e-06 (W 2.1822e-05) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00366 ± 1.1547e-05 (W 0.000471508) | 0.01007 ± 8.937e-05 (W 0.00039162) | 0.00515 ± 0.000147422 (W 0.000159374) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00688 ± 8.84892e-05 (W 0.0001249) | 0.016869 ± 0.000424421 (W 0.000937111) | 0.01101 ± 0.000140524 (W 6.36891e-05) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010399 ± 0.000130985 (W 0.000210662) | 0.021379 ± 0.000979066 (W 0.000344186) | 0.018199 ± 9.56574e-05 (W 0.000121397) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02389 ± 0.000151064 (W 0.000364788) | 0.030929 ± 1e-05 (W 0.000456925) | 0.036679 ± 0.000236291 (W 0.000777249) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052238 ± 6.1101e-05 (W 0.00277185) | 0.353978 ± 0.00491405 (W 0.00527761) | 0.067418 ± 0.000417892 (W 0.00054171) | 🔵 colmat 6.78× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.159005 ± 0.000369369 (W 0.000810049) | 0.554132 ± 0.000964711 (W 0.00354874) | 0.194593 ± 0.000895811 (W 0.00124674) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.669578 ± 0.0019275 (W 0.19964) | 0.96779 ± 0.0104139 (W 0.0378024) | 0.494545 ± 0.00115069 (W 0.00334078) | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.67 of the difference) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) |  |
| `gemm/768x768x768/b1` | 1.95201 ± 0.00848294 (W 0.0268097) | 2.51642 ± 0.00467236 (W 0.0382199) | 1.36644 ± 0.00450669 (W 0.00884722) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059688 ± 0.000381357 (W 0.000403525) | 0.947769 ± 0.0309702 (W 0.0931323) | 0.081777 ± 0.000442505 (W 0.000485842) | 🔵 colmat 15.88× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.076818 ± 0.000658347 (W 0.00164121) | 0.192724 ± 0.00526694 (W 0.0123292) | 0.155285 ± 0.0042615 (W 0.00452687) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053049 ± 0.00012329 (W 0.000341302) | 0.062118 ± 0.00235679 (W 0.00122026) | 0.103817 ± 0.00105945 (W 0.00137412) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053188 ± 7.2111e-05 (W 0.000124564) | 0.176284 ± 0.0157622 (W 0.00336379) | 0.084287 ± 0.000532009 (W 0.000380751) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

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
- measured binary SHA-256: `5702a169472b545ca4ab202734717b1bf207879a45dfaec6f9d216445a281cdd`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-openblas-16t --job-id 4621 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T060451Z-p281.5-after-colmat-kernels-openblas-16t/`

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
  - 16T: min 2000000 kHz, mean 2894721.47 kHz, median 2970060.5 kHz; max 55.625 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1228 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (176 sample(s) across 9 cell(s); recorded; run kept).**
</details>

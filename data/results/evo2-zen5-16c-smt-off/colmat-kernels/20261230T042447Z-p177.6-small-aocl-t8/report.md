# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T05:27:20.337296Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.01%, worst 571.77% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 293 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.53%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00128 ± 1.52753e-05 (W 2.23607e-05) | 0.00235 ± 3.21455e-05 (W 0.000145716) | 0.0009 ± 1.73205e-05 (W 3.70135e-05) | 🔵 colmat 1.84× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0027 ± 6.1101e-05 (W 4.96991e-05) | 0.00461 ± 0.000104403 (W 0.000105688) | 0.00335 ± 5.85947e-05 (W 7.12615e-05) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003909 ± 5.70117e-05 (W 3.19406e-05) | 0.009359 ± 9.66282e-05 (W 0.000131115) | 0.00504 ± 1.52753e-05 (W 7.15276e-05) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00756 ± 5.23482e-05 (W 3.22211e-05) | 0.069178 ± 0.017022 (W 0.0133804) | 0.00889 ± 2.51661e-05 (W 0.000160506) | 🔵 colmat 9.15× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021459 ± 6.08276e-05 (W 7.7597e-05) | 0.122016 ± 0.00328503 (W 0.00489225) | 0.02164 ± 2.91605e-05 (W 0.000136082) | 🔵 colmat 5.69× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.052328 ± 0.000270062 (W 0.00029046) | 0.142936 ± 0.0312577 (W 0.0402553) | 0.054978 ± 0.00477045 (W 0.000607767) | 🔵 colmat 2.73× faster than `faer` (marginal: spread 0.66 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.161275 ± 0.000534634 (W 0.000940311) | 0.242732 ± 0.000697209 (W 0.00393716) | 0.172725 ± 0.000631871 (W 0.00131595) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.418117 ± 0.000370671 (W 0.00439423) | 0.463966 ± 0.00541174 (W 0.0148204) | 0.812414 ± 0.00251695 (W 0.00597101) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.3365 ± 0.00846151 (W 0.0068517) | 1.34114 ± 0.00206803 (W 0.00607015) | 1.5955 ± 0.13792 (W 0.00528234) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.069208 ± 0.000281603 (W 0.000465054) | 0.188764 ± 0.00113518 (W 0.00182038) | 0.066268 ± 0.00488181 (W 0.000703753) | 🔵 colmat 2.73× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.137886 ± 0.00643546 (W 0.00179212) | 0.140265 ± 0.000850575 (W 0.00323305) | 0.137856 ± 0.000548222 (W 0.000624244) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.050828 ± 0.000145248 (W 0.000192962) | 0.095067 ± 0.000679289 (W 0.00478365) | 0.051328 ± 0.000430639 (W 0.000212392) | 🔵 colmat 1.87× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053498 ± 0.000467055 (W 0.000104481) | 0.075507 ± 0.000692806 (W 0.000707927) | 0.072428 ± 0.0229666 (W 0.00116068) | 🔵 colmat 1.41× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00133 ± 2.51661e-05 (W 1.64317e-05) | 0.002269 ± 0.000180408 (W 0.000233054) | 0.00087 ± 9.50438e-06 (W 2.82843e-05) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00289 ± 3.51188e-05 (W 1.8061e-05) | 0.00469 ± 7.37111e-05 (W 0.000139047) | 0.00329 ± 2.3094e-05 (W 8.37568e-05) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00379 ± 6.35085e-06 (W 4.39113e-05) | 0.0095 ± 0.000207926 (W 0.000169246) | 0.00499 ± 8.02081e-05 (W 5.63915e-05) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00829 ± 2.08167e-05 (W 7.36023e-05) | 0.041368 ± 0.016105 (W 0.0148033) | 0.00888 ± 4.10731e-05 (W 9.37721e-05) | 🔵 colmat 4.99× faster than `faer` (marginal: spread 0.88 of the difference) | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022819 ± 5.56776e-05 (W 6.76018e-05) | 0.122456 ± 0.0022477 (W 0.00409848) | 0.021579 ± 5.80259e-05 (W 0.000100465) | 🔵 colmat 5.37× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.051328 ± 0.000253792 (W 0.000176086) | 0.141585 ± 0.029771 (W 0.0329068) | 0.052928 ± 0.000670025 (W 0.000505884) | 🔵 colmat 2.76× faster than `faer` (marginal: spread 0.64 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.170585 ± 0.00187224 (W 0.000919447) | 0.242302 ± 0.00154423 (W 0.00315066) | 0.165885 ± 0.00158544 (W 0.00118774) | 🔵 colmat 1.42× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.418237 ± 0.00171354 (W 0.00311305) | 0.469095 ± 0.00627004 (W 0.0129095) | 0.538732 ± 0.111936 (W 0.0114074) | 🔵 colmat 1.12× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.3413 ± 0.00512423 (W 0.00452431) | 1.34082 ± 0.00252064 (W 0.0057892) | 1.51587 ± 0.00705179 (W 0.00504497) | · | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052939 ± 0.000300495 (W 7.46545e-05) | 0.758746 ± 0.000490561 (W 0.00584863) | 0.054499 ± 0.00114258 (W 0.000325939) | 🔵 colmat 14.33× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.139056 ± 0.0072062 (W 0.00139019) | 0.167044 ± 0.0123794 (W 0.00162491) | 0.170395 ± 0.0120136 (W 0.00122909) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 1.23× faster than `lapack-aocl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052668 ± 7.55447e-05 (W 0.00011497) | 0.075538 ± 0.000593032 (W 0.00125912) | 0.059639 ± 0.00548143 (W 0.000494506) | 🔵 colmat 1.43× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050529 ± 0.00341361 (W 0.00193497) | 0.095767 ± 0.00100759 (W 0.00266023) | 0.050808 ± 0.000195244 (W 0.000318949) | 🔵 colmat 1.90× faster than `faer` | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00183 ± 1.1547e-05 (W 3.08221e-05) | 0.00324 ± 5.7735e-06 (W 3.06301e-05) | 0.002869 ± 4.0501e-05 (W 6.91462e-05) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0043 ± 6.4291e-05 (W 7.4674e-05) | 0.01051 ± 5.1449e-05 (W 0.000116423) | 0.0058 ± 3e-05 (W 7.56968e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0113 ± 4.6188e-05 (W 3.00549e-05) | 0.01487 ± 0.000138854 (W 0.00017318) | 0.01272 ± 8.55589e-05 (W 0.000120475) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025449 ± 8.0829e-05 (W 6.50385e-05) | 0.060588 ± 0.00983387 (W 0.00995773) | 0.028719 ± 0.000156462 (W 0.000125419) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078807 ± 0.000294551 (W 0.000134146) | 0.116827 ± 0.00144144 (W 0.00223722) | 0.084547 ± 0.000920018 (W 0.000328099) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.187194 ± 0.000852467 (W 0.00101749) | 0.215503 ± 0.00388166 (W 0.00378375) | 0.253151 ± 0.00278122 (W 0.00179591) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.62992 ± 0.00303875 (W 0.00293499) | 0.630061 ± 0.00058077 (W 0.00245072) | 0.682199 ± 0.00234385 (W 0.00113286) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49754 ± 0.00534187 (W 0.00195473) | 1.49908 ± 0.00279431 (W 0.00208625) | 1.965 ± 0.0114899 (W 0.00434251) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.02637 ± 0.00208468 (W 0.0120649) | 5.02767 ± 0.00996396 (W 0.00519628) | 6.36787 ± 0.0527868 (W 0.00533033) | · | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.215124 ± 0.00205926 (W 0.00145739) | 0.288791 ± 0.000618088 (W 0.00128019) | 0.245642 ± 0.00413857 (W 0.001208) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.31577 ± 0.00291076 (W 0.00470926) | 0.289661 ± 0.0163233 (W 0.00217332) | 0.28488 ± 0.0212882 (W 0.0222827) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.188644 ± 0.000320832 (W 0.001273) | 0.220463 ± 0.0144609 (W 0.0131974) | 0.198914 ± 0.00118914 (W 0.000955526) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.84 of the difference) | 🔵 colmat 1.05× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196144 ± 0.00122442 (W 0.000895769) | 0.201534 ± 0.000551471 (W 0.00108886) | 0.240482 ± 0.0468104 (W 0.00153692) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00187 ± 7.0946e-05 (W 3.49285e-05) | 0.00326 ± 2.51661e-05 (W 2.96007e-05) | 0.00292 ± 0.00010583 (W 0.000261781) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00442 ± 4.07063e-05 (W 2.78604e-05) | 0.010539 ± 9.13072e-05 (W 0.000212904) | 0.00572 ± 5.2915e-05 (W 9.04942e-05) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01146 ± 4.46132e-05 (W 2.48254e-05) | 0.015039 ± 0.000177004 (W 0.000123054) | 0.01247 ± 7.0946e-05 (W 0.000133219) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024679 ± 6.08276e-05 (W 7.2479e-05) | 0.068028 ± 0.00293577 (W 0.00529793) | 0.02766 ± 4.03361e-05 (W 0.000101751) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080357 ± 0.000316592 (W 0.00186083) | 0.117106 ± 0.00122427 (W 0.00313596) | 0.081118 ± 0.000287484 (W 0.00102736) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.197693 ± 0.00113711 (W 0.00114003) | 0.217493 ± 0.00288958 (W 0.00371805) | 0.229243 ± 0.00410004 (W 0.000963906) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.629329 ± 0.00112013 (W 0.00231298) | 0.631689 ± 0.00104011 (W 0.00285918) | 0.648798 ± 0.00237721 (W 0.00154579) | · | · |  |
| `gemm/512x512x512/b1` | 1.49796 ± 0.00232316 (W 0.00397875) | 1.49194 ± 0.00315574 (W 0.00419442) | 1.75183 ± 0.0229692 (W 0.00345863) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.04244 ± 0.0168496 (W 0.0105037) | 5.01356 ± 0.00535851 (W 0.00735931) | 6.41281 ± 0.0138646 (W 0.00832986) | · | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188734 ± 0.000689807 (W 0.0012584) | 1.60084 ± 0.0099948 (W 0.011948) | 0.206513 ± 0.00135281 (W 0.000933946) | 🔵 colmat 8.48× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.277841 ± 0.0223311 (W 0.00291776) | 0.324341 ± 0.00144482 (W 0.0106816) | 0.335769 ± 0.00119118 (W 0.00214247) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.84 of the difference) | 🔵 colmat 1.21× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.195734 ± 0.00215343 (W 0.000967848) | 0.200933 ± 0.000910703 (W 0.000746974) | 0.218023 ± 0.00437951 (W 0.00100431) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.187965 ± 0.000666354 (W 0.00101826) | 0.243102 ± 0.00204097 (W 0.0159257) | 0.189834 ± 0.000380044 (W 0.00104757) | 🔵 colmat 1.29× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1e-05 (W 3.03315e-05) | 0.00207 ± 6.50641e-05 (W 0.000161462) | 0.00259 ± 7.63763e-05 (W 9.2358e-05) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 4.05× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0019 ± 2.02567e-05 (W 2.50998e-05) | 0.003029 ± 5.70117e-05 (W 0.000156109) | 0.00314 ± 4.93288e-05 (W 7.56783e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00415 ± 4.93288e-05 (W 4.18234e-05) | 0.00509 ± 2.46374e-05 (W 0.000163876) | 0.003919 ± 2.66521e-05 (W 5.80362e-05) | 🔵 colmat 1.23× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00477 ± 7.50555e-05 (W 7.32803e-05) | 0.044978 ± 0.000438665 (W 0.00391452) | 0.00561 ± 5.08626e-05 (W 7.30904e-05) | 🔵 colmat 9.43× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011639 ± 6.46555e-05 (W 1.84743e-05) | 0.089338 ± 0.040935 (W 0.0421846) | 0.015549 ± 0.000147604 (W 0.000120703) | 🔵 colmat 7.68× faster than `faer` (marginal: spread 0.92 of the difference) | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025639 ± 2e-05 (W 3.50714e-05) | 0.094887 ± 0.0812206 (W 0.0656512) | 0.02602 ± 0.000109865 (W 0.000115974) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080058 ± 0.000356941 (W 5.20701e-05) | 0.270632 ± 0.00225959 (W 0.0495019) | 0.079308 ± 0.000258864 (W 0.000829883) | 🔵 colmat 3.38× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.197534 ± 0.000614945 (W 0.00121533) | 0.398007 ± 0.00305974 (W 0.0496413) | 0.254052 ± 0.00405892 (W 0.00189203) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 0.686288 ± 0.00108568 (W 0.00299169) | 0.805345 ± 0.0033197 (W 0.00611394) | 0.644139 ± 0.00842274 (W 0.00197759) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037079 ± 0.000115902 (W 9.76791e-05) | 0.179004 ± 0.000467582 (W 0.00148741) | 0.054678 ± 0.000101573 (W 0.000307828) | 🔵 colmat 4.83× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.026359 ± 0.000620833 (W 0.000103586) | 0.059358 ± 0.00388626 (W 0.00244026) | 0.029999 ± 8.7178e-05 (W 0.000361428) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.024729 ± 0.000361663 (W 6.77436e-05) | 0.048669 ± 0.000877559 (W 0.00132547) | 0.025499 ± 0.000143643 (W 9.96654e-05) | 🔵 colmat 1.97× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027729 ± 0.000157608 (W 8.50294e-05) | 0.038089 ± 0.00111939 (W 0.00018795) | 0.036899 ± 0.00441439 (W 0.0003772) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` (marginal: spread 0.95 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1.95021e-05 (W 3.03315e-05) | 0.00224 ± 0.000113725 (W 0.000257196) | 0.00252 ± 4.3589e-05 (W 8.59069e-05) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 3.88× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00197 ± 6.06658e-05 (W 3.03315e-05) | 0.00294 ± 0.000157162 (W 0.000115906) | 0.00309 ± 5.45619e-05 (W 8.26571e-05) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00293 ± 1.52753e-05 (W 2.93292e-05) | 0.00492 ± 8.24035e-05 (W 0.000135212) | 0.0039 ± 8.62168e-05 (W 9.86408e-05) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00437 ± 6e-05 (W 7.62443e-05) | 0.045759 ± 0.00161877 (W 0.0046325) | 0.00557 ± 8.13654e-05 (W 0.000166971) | 🔵 colmat 10.47× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01179 ± 7.2111e-05 (W 3.35306e-05) | 0.157635 ± 0.0407998 (W 0.0395605) | 0.01531 ± 2.02567e-05 (W 0.000163567) | 🔵 colmat 13.37× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027119 ± 5.03322e-05 (W 8.61974e-05) | 0.226503 ± 0.0544859 (W 0.0550921) | 0.025529 ± 0.000220107 (W 0.000128075) | 🔵 colmat 8.35× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082287 ± 0.000345977 (W 0.000318027) | 0.274191 ± 0.0018446 (W 0.0466187) | 0.078048 ± 0.000265192 (W 0.00011656) | 🔵 colmat 3.33× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.196894 ± 0.000985275 (W 0.000993424) | 0.373569 ± 0.0128748 (W 0.0567826) | 0.247921 ± 0.00350612 (W 0.00161809) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.687188 ± 0.000817666 (W 0.00523751) | 0.802814 ± 0.00270163 (W 0.00416593) | 0.655409 ± 0.00935654 (W 0.00217352) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045869 ± 0.000133717 (W 0.000675994) | 0.388479 ± 0.00186225 (W 0.00560465) | 0.063868 ± 9.53939e-05 (W 0.000250739) | 🔵 colmat 8.47× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.029049 ± 0.000365923 (W 0.000299445) | 0.047598 ± 0.000448297 (W 0.000582033) | 0.033119 ± 0.00196238 (W 0.000744399) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.027779 ± 0.000329864 (W 0.000117686) | 0.040349 ± 0.00294761 (W 0.000667191) | 0.033099 ± 0.00156947 (W 0.000331361) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02445 ± 0.000249841 (W 5.28886e-05) | 0.049408 ± 0.000401448 (W 0.0010593) | 0.025479 ± 0.000157162 (W 8.01873e-05) | 🔵 colmat 2.02× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0019 ± 0.000173494 (W 0.000168375) | 0.00302 ± 5.50757e-05 (W 6.73053e-05) | 0.00271 ± 7.37111e-05 (W 9.6204e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00447 ± 2.08167e-05 (W 4.32435e-05) | 0.00766 ± 3.64737e-05 (W 0.000173549) | 0.00403 ± 4.6188e-05 (W 0.000110947) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0061 ± 3.78594e-05 (W 3.98271e-05) | 0.014549 ± 8.68351e-05 (W 0.000178531) | 0.0073 ± 2.13776e-05 (W 0.000138442) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01292 ± 6.97161e-05 (W 4.55115e-05) | 0.074598 ± 0.0167928 (W 0.0133971) | 0.014229 ± 3.55949e-05 (W 0.000103857) | 🔵 colmat 5.77× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040218 ± 0.000788385 (W 0.000172158) | 0.138996 ± 0.00890146 (W 0.0125799) | 0.040389 ± 1.09697e-05 (W 0.000150168) | 🔵 colmat 3.46× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.097476 ± 0.00182017 (W 0.00104703) | 0.162705 ± 0.0172129 (W 0.0229616) | 0.095296 ± 0.00259832 (W 0.000242281) | 🔵 colmat 1.67× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.308621 ± 0.000786344 (W 0.00169828) | 0.378038 ± 0.000551936 (W 0.00360599) | 0.312351 ± 0.00235435 (W 0.00159609) | 🔵 colmat 1.22× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.763795 ± 0.00210393 (W 0.00257118) | 0.788255 ± 0.00632095 (W 0.00325883) | 1.64515 ± 0.00923551 (W 0.0368489) | · | 🔵 colmat 2.15× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50672 ± 0.00173796 (W 0.00933688) | 2.5058 ± 0.00528729 (W 0.00885522) | 2.65013 ± 0.00450665 (W 0.00803955) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101377 ± 0.000799719 (W 0.00138456) | 0.284921 ± 0.000642806 (W 0.0015415) | 0.108386 ± 0.000325695 (W 0.000943111) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.162785 ± 0.000976166 (W 0.00185682) | 0.173104 ± 0.000445253 (W 0.0025846) | 0.174614 ± 0.00100042 (W 0.00719447) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.61 of the difference) |  |
| `gemm/4096x64x64/b1` | 0.097917 ± 0.000236136 (W 0.000152217) | 0.142515 ± 0.00731974 (W 0.00876653) | 0.093417 ± 0.00062963 (W 0.000394804) | 🔵 colmat 1.46× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097437 ± 0.00114212 (W 0.000642939) | 0.109986 ± 0.000277849 (W 0.000371926) | 0.125776 ± 0.000268514 (W 0.000700264) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00154 ± 2.51661e-05 (W 2.30217e-05) | 0.00285 ± 0.000126623 (W 0.000104738) | 0.00271 ± 7.23418e-05 (W 7.86842e-05) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003419 ± 4.62637e-05 (W 2.58844e-05) | 0.007599 ± 7.50355e-05 (W 9.4606e-05) | 0.00396 ± 2.82902e-05 (W 4.34304e-05) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00638 ± 6.98594e-05 (W 2.29608e-05) | 0.014699 ± 6.02771e-05 (W 0.000154894) | 0.00733 ± 5.85947e-05 (W 7.2541e-05) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013399 ± 4.98698e-05 (W 3.37979e-05) | 0.074678 ± 0.00141383 (W 0.0162208) | 0.014059 ± 6.68356e-05 (W 0.000149105) | 🔵 colmat 5.57× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040259 ± 9.43416e-05 (W 7.07552e-05) | 0.139566 ± 0.00066109 (W 0.00712026) | 0.040309 ± 0.000166533 (W 9.57251e-05) | 🔵 colmat 3.47× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.093177 ± 0.0010153 (W 0.000144568) | 0.164204 ± 0.0224992 (W 0.0135643) | 0.093937 ± 0.00190301 (W 0.00108482) | 🔵 colmat 1.76× faster than `faer` (marginal: spread 0.63 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.31138 ± 0.00139715 (W 0.000801573) | 0.378368 ± 0.00108187 (W 0.00268211) | 0.31092 ± 0.000477661 (W 0.0011578) | 🔵 colmat 1.22× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.761575 ± 0.00110177 (W 0.00247887) | 0.789596 ± 0.00331597 (W 0.00597646) | 1.32464 ± 0.0184626 (W 0.0344044) | · | 🔵 colmat 1.74× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.49836 ± 0.00337848 (W 0.00772644) | 2.49855 ± 0.00461802 (W 0.00288129) | 2.61608 ± 0.00748579 (W 0.0105427) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.108907 ± 0.000222622 (W 0.000523835) | 0.792635 ± 0.00396417 (W 0.00857257) | 0.093767 ± 0.000456216 (W 0.000235975) | 🔵 colmat 7.28× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.139056 ± 0.00371528 (W 0.00514635) | 0.166674 ± 0.00328409 (W 0.000779057) | 0.166844 ± 0.0116921 (W 0.00111139) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096887 ± 0.000187705 (W 0.000310355) | 0.109667 ± 0.000181632 (W 0.000197611) | 0.113057 ± 0.000289621 (W 0.000891223) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098046 ± 0.00108995 (W 0.000943675) | 0.142766 ± 0.00229313 (W 0.00589595) | 0.093227 ± 0.000439242 (W 0.000149265) | 🔵 colmat 1.46× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0047 ± 1.73205e-05 (W 5.10412e-05) | 0.00529 ± 4.3589e-05 (W 2.26539e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.006009 ± 2.85832e-05 (W 4.73835e-05) | 0.00504 ± 6.08276e-06 (W 3.12282e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01698 ± 0.000126716 (W 9.37673e-05) | 0.023629 ± 0.000131683 (W 0.000599619) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020799 ± 9.87269e-05 (W 0.000139202) | 0.020039 ± 7.0946e-05 (W 0.000185939) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.038359 ± 0.000490816 (W 0.000655145) | 0.057808 ± 0.000595427 (W 0.000752105) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.042449 ± 0.000205264 (W 0.000297722) | 0.049559 ± 0.000295399 (W 0.0016903) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.076117 ± 0.00153874 (W 0.00145609) | 0.177744 ± 0.00103436 (W 0.00161696) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100657 ± 0.000456216 (W 0.000358326) | 0.093767 ± 8.3668e-05 (W 0.00103786) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.203463 ± 0.000502584 (W 0.00158217) | 1.49341 ± 0.0142751 (W 0.0138691) | - | 🔵 colmat 7.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.436786 ± 0.00536068 (W 0.00102209) | 0.519453 ± 0.0217155 (W 0.0147518) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.744596 ± 0.00204063 (W 0.00244612) | 8.5753 ± 0.0389635 (W 0.113349) | - | 🔵 colmat 11.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.76108 ± 0.00786867 (W 0.00562744) | 3.90329 ± 0.0187304 (W 0.032455) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.160655 ± 0.00129016 (W 0.00128382) | 0.619681 ± 0.00261313 (W 0.0114858) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.193444 ± 0.00419919 (W 0.00439889) | 0.286011 ± 0.00451383 (W 0.00434893) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.87441 ± 0.00548144 (W 0.00657081) | 21.9917 ± 0.0747618 (W 0.0473389) | - | 🔵 colmat 11.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.11725 ± 0.02423 (W 0.0207496) | 7.70772 ± 0.0141818 (W 0.0280584) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.05173 ± 0.0156854 (W 0.00443815) | 20.9562 ± 2.93499 (W 0.107373) | - | 🔵 colmat 19.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.25819 ± 0.019013 (W 0.0210013) | 7.84795 ± 5.51591 (W 0.0754135) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.063049 ± 0.00080101 (W 0.000892597) | 0.62952 ± 0.00510271 (W 0.00555484) | - | 🔵 colmat 9.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.128276 ± 0.00297088 (W 0.000862708) | 0.240352 ± 0.00538147 (W 0.00485695) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006889 ± 0.000396039 (W 4.02393e-05) | 0.00592 ± 1.78979e-05 (W 3.78444e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00877 ± 7e-05 (W 5.91718e-05) | 0.00702 ± 4.16333e-05 (W 7.43182e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030189 ± 0.000314696 (W 4.15933e-05) | 0.027629 ± 0.000121244 (W 5.11859e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036269 ± 0.000600444 (W 5.77062e-05) | 0.031089 ± 0.000335012 (W 9.20337e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100087 ± 0.000459384 (W 0.000960635) | 0.079618 ± 0.00076587 (W 0.000620838) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.121347 ± 0.000320765 (W 0.0018542) | 0.089717 ± 0.000381357 (W 0.000711688) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.209293 ± 0.000616625 (W 0.0015801) | 0.207303 ± 0.000407296 (W 0.00165702) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.230993 ± 0.000236496 (W 0.000983657) | 0.206493 ± 0.000743236 (W 0.00239344) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.750075 ± 0.00282386 (W 0.0017793) | 2.07859 ± 0.00604121 (W 0.00497917) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.978629 ± 0.00163445 (W 0.00243867) | 1.82938 ± 0.0153567 (W 0.00726013) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.62605 ± 0.00986601 (W 0.00459605) | 11.6739 ± 0.0522803 (W 0.0190043) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.49192 ± 0.015906 (W 0.0101802) | 11.3401 ± 0.695419 (W 0.01539) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32544 ± 0.0036142 (W 0.00183243) | 0.805925 ± 0.00336565 (W 0.00753482) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.356708 ± 0.00231348 (W 0.00246165) | 0.543153 ± 0.00287021 (W 0.00367898) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.25029 ± 0.0115735 (W 0.0154697) | 27.471 ± 0.0687364 (W 0.0253493) | - | 🔵 colmat 5.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.41038 ± 0.0269343 (W 0.0155579) | 10.8265 ± 1.67221 (W 0.0321877) | - | 🔵 colmat 1.69× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.84961 ± 0.0209539 (W 0.00547246) | 7.77489 ± 0.487169 (W 0.0297583) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.95373 ± 0.0594912 (W 0.03332) | 26.3106 ± 20.7681 (W 0.115023) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.239532 ± 0.00250257 (W 0.0021587) | 0.513472 ± 0.000617861 (W 0.00112658) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.528522 ± 0.00125773 (W 0.0028334) | 0.828876 ± 0.00313766 (W 0.00344963) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00257 ± 4.04145e-05 (W 1.48728e-05) | 0.00272 ± 1e-05 (W 1.30384e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00215 ± 5.7735e-06 (W 2.48998e-05) | 0.00212 ± 0.000119304 (W 5.67027e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00848 ± 9.29157e-05 (W 4.0721e-05) | 0.01958 ± 6.97639e-05 (W 1.65015e-05) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00763 ± 6.55515e-05 (W 6.69194e-05) | 0.01002 ± 0.000800895 (W 5.01528e-05) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018819 ± 5.08953e-05 (W 5.21757e-05) | 0.032689 ± 0.00019894 (W 0.000237853) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.018019 ± 4.57202e-05 (W 9.17131e-05) | 0.02375 ± 0.00118832 (W 0.00033365) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029949 ± 0.000245832 (W 0.000141492) | 0.063697 ± 0.00146486 (W 0.0284627) | - | 🔵 colmat 2.13× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034579 ± 0.000121244 (W 0.000251933) | 0.046598 ± 0.00185404 (W 0.000265609) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.097096 ± 0.00109195 (W 0.000579458) | 0.350058 ± 0.0197334 (W 0.0178343) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.130695 ± 0.00103729 (W 0.000461602) | 0.226412 ± 0.00650365 (W 0.0150101) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.325709 ± 0.00201725 (W 0.00244186) | 1.25347 ± 0.0044052 (W 0.0142624) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.499813 ± 0.0138251 (W 0.00356455) | 1.41592 ± 0.0124473 (W 0.0268867) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 5.7735e-06 (W 1.64317e-05) | 0.00045 ± 1e-05 (W 2.20726e-05) | 0.00063 ± 1.1547e-05 (W 2.48998e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00111 ± 1.52753e-05 (W 2.54951e-05) | 0.000989 ± 5.50757e-06 (W 1.81659e-05) | 0.0012 ± 5.7735e-06 (W 1.67093e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00185 ± 1.73205e-05 (W 2.30217e-05) | 0.00175 ± 3.60555e-05 (W 2.86356e-05) | 0.0018 ± 5.7735e-06 (W 1.78885e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.70 of the difference) | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00293 ± 3.01164e-05 (W 3.11448e-05) | 0.00271 ± 4.04145e-05 (W 3.71484e-05) | 0.00241 ± 5.7735e-06 (W 2.68328e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00842 ± 5.2915e-05 (W 9.84393e-05) | 0.00834 ± 5e-05 (W 9.49168e-05) | 0.00538 ± 1e-05 (W 2.97691e-05) | · | 🔴 colmat 1.57× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.020179 ± 0.000173811 (W 0.00012084) | 0.019239 ± 2.02567e-05 (W 0.000158077) | 0.019549 ± 0.000145535 (W 0.000213942) | · | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00491 ± 1.73205e-05 (W 2.09093e-05) | 0.00556 ± 1e-05 (W 2.96648e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006859 ± 3.56417e-05 (W 4.14512e-05) | 0.005579 ± 2.0664e-05 (W 4.91955e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01653 ± 0.000144627 (W 0.000233294) | 0.024649 ± 0.000260404 (W 0.000162297) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02217 ± 4.0501e-05 (W 8.82117e-05) | 0.020069 ± 0.000190386 (W 0.000134314) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.033539 ± 0.000127671 (W 0.000528556) | 0.055589 ± 0.000123087 (W 0.000580989) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.043919 ± 0.00027324 (W 0.000723861) | 0.047509 ± 0.00052898 (W 0.0014935) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.060508 ± 0.000149332 (W 0.000581618) | 0.141205 ± 0.00021166 (W 0.0015154) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.073568 ± 6.16468e-05 (W 0.000367019) | 0.090427 ± 0.000549939 (W 0.00092964) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.200154 ± 0.000778152 (W 0.00120859) | 1.10245 ± 0.0221778 (W 0.0176368) | - | 🔵 colmat 5.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.265062 ± 0.000585685 (W 0.00174547) | 0.472304 ± 0.00323844 (W 0.0134481) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.707847 ± 0.00249571 (W 0.00299226) | 6.61718 ± 0.049883 (W 0.0532724) | - | 🔵 colmat 9.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.998119 ± 0.00480474 (W 0.0030055) | 3.67206 ± 0.0190241 (W 0.0350723) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01367 ± 0.000209523 (W 8.14942e-05) | 0.034149 ± 0.000615549 (W 0.000554437) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026699 ± 0.000115326 (W 0.00030468) | 0.163504 ± 0.000585073 (W 0.00193813) | - | 🔵 colmat 6.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.059708 ± 0.000173494 (W 0.000206071) | 0.340609 ± 0.00685207 (W 0.00334044) | - | 🔵 colmat 5.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.116827 ± 0.000202584 (W 0.000153474) | 0.549492 ± 0.00534338 (W 0.00534969) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.423327 ± 0.000990695 (W 0.00181582) | 2.24234 ± 0.0171177 (W 0.0143388) | - | 🔵 colmat 5.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.25297 ± 0.00807523 (W 0.00126009) | 12.6358 ± 0.0687821 (W 0.0376655) | - | 🔵 colmat 10.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.356209 ± 0.0011253 (W 0.0014338) | 2.09117 ± 0.0490509 (W 0.0712124) | - | 🔵 colmat 5.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.0822 ± 0.00158462 (W 0.00719733) | 47.7426 ± 0.262012 (W 0.103642) | - | 🔵 colmat 11.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.72436 ± 0.50129 (W 0.0262908) | 8.65291 ± 2.3113 (W 0.075054) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.359428 ± 0.00214368 (W 0.00331555) | 0.481286 ± 0.00308973 (W 0.00415641) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02199 ± 0.000302821 (W 0.00012028) | 0.042939 ± 0.000469468 (W 0.000331487) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01418 ± 2.58908e-05 (W 5.33038e-05) | 0.036569 ± 0.000520032 (W 0.000628471) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.055708 ± 0.000434856 (W 0.000721724) | 0.191163 ± 0.00348599 (W 0.00213419) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.052349 ± 3.84318e-05 (W 0.000206752) | 0.158405 ± 0.00292746 (W 0.000867191) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.115786 ± 0.000657501 (W 0.000900591) | 0.385128 ± 0.00514485 (W 0.00423625) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.134326 ± 0.000622682 (W 0.000888369) | 0.32888 ± 0.00360298 (W 0.00268969) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.214463 ± 0.000719328 (W 0.0026764) | 0.637779 ± 0.00558811 (W 0.00231975) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.265371 ± 0.000511909 (W 0.00111889) | 0.511343 ± 0.00149065 (W 0.00312192) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.562392 ± 0.000891383 (W 0.00115127) | 2.50269 ± 0.0266392 (W 0.0169336) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.909462 ± 0.00467377 (W 0.00302846) | 1.46344 ± 0.0470297 (W 0.00895539) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.22807 ± 0.0129972 (W 0.00562402) | 14.0579 ± 0.0883272 (W 0.0440723) | - | 🔵 colmat 6.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.32782 ± 0.0225552 (W 0.00720603) | 6.35086 ± 0.00875775 (W 0.0228492) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.473875 ± 0.00493488 (W 0.00541209) | 2.11747 ± 0.0294685 (W 0.0446693) | - | 🔵 colmat 4.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.63822 ± 0.00251931 (W 0.00279595) | 0.760526 ± 0.00842087 (W 0.0171615) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.10155 ± 0.0782779 (W 0.012728) | 51.3972 ± 0.120312 (W 0.111313) | - | 🔵 colmat 6.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 11.1969 ± 0.0417794 (W 0.0377008) | 18.7625 ± 0.629041 (W 1.60688) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.7113 ± 6.22982 (W 0.0252662) | 5.7922 ± 0.215243 (W 0.0629136) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.25349 ± 0.0593068 (W 0.0176053) | 9.20481 ± 11.3288 (W 0.0544802) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.379419 ± 0.00299309 (W 0.0023272) | 0.497334 ± 0.00466399 (W 0.00284622) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.205323 ± 0.00348882 (W 0.00174758) | 0.383757 ± 0.00238127 (W 0.00765909) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039318 ± 0.000191956 (W 0.000129214) | 0.093467 ± 0.000170392 (W 0.000104785) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040898 ± 0.000185608 (W 0.000129276) | 0.094277 ± 0.000400666 (W 0.00012818) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148295 ± 0.000778332 (W 0.000515752) | 0.34731 ± 0.000560631 (W 0.00129104) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143425 ± 0.000565562 (W 0.000897947) | 0.342689 ± 0.000161298 (W 0.000956609) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.355759 ± 0.00159826 (W 0.00160689) | 0.786325 ± 0.000823428 (W 0.00161084) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.357839 ± 0.0121872 (W 0.00100814) | 0.788416 ± 0.00206063 (W 0.00095658) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.686409 ± 0.00278025 (W 0.00218885) | 1.4407 ± 0.00221149 (W 0.00410664) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.682898 ± 0.00265185 (W 0.00219157) | 1.44122 ± 0.00168909 (W 0.00413653) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.93009 ± 0.00473107 (W 0.007893) | 6.93169 ± 0.00961515 (W 0.00666557) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.92766 ± 0.00413233 (W 0.00983457) | 6.93343 ± 0.00638922 (W 0.00749001) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.2431 ± 0.775712 (W 0.0193254) | 29.3099 ± 0.109468 (W 0.0187055) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 13.2503 ± 0.0267058 (W 0.024147) | 29.3668 ± 0.0520026 (W 0.0320356) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.566342 ± 0.00243284 (W 0.00485664) | 1.055 ± 0.00544829 (W 0.00449659) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.564983 ± 0.00400631 (W 0.00436462) | 1.06096 ± 0.0119485 (W 0.00576431) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.0388 ± 0.0753126 (W 0.0226447) | 20.7871 ± 0.0408993 (W 0.0258174) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.0502 ± 0.0513805 (W 0.014964) | 20.8532 ± 0.0274233 (W 0.0548233) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 7.98335 ± 0.0578897 (W 0.0456473) | 16.7418 ± 0.06109 (W 0.0562503) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.00538 ± 0.0301228 (W 0.0182588) | 16.6694 ± 0.158878 (W 0.0375372) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.515275 ± 0.00101064 (W 0.00170588) | 1.00866 ± 0.00516493 (W 0.00628356) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.517145 ± 0.00134772 (W 0.0020731) | 1.01529 ± 0.00634045 (W 0.00326259) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096227 ± 0.000722934 (W 0.000521517) | 0.121876 ± 0.000186815 (W 0.00107524) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097007 ± 0.000556447 (W 0.00030835) | 0.122267 ± 9.51332e-05 (W 0.000699121) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31402 ± 0.00488428 (W 0.0010454) | 0.60669 ± 0.00154641 (W 0.00200326) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31925 ± 0.00817413 (W 0.00143614) | 0.605712 ± 0.000589836 (W 0.00143492) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.644229 ± 0.00516669 (W 0.00260068) | 1.39713 ± 0.00344081 (W 0.00443362) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.642931 ± 0.0026805 (W 0.00188439) | 1.4055 ± 0.00146529 (W 0.00399478) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.14352 ± 0.00517415 (W 0.00253156) | 1.8395 ± 0.00372473 (W 0.00420971) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.14547 ± 0.00524266 (W 0.00477434) | 1.84541 ± 0.00108647 (W 0.00390898) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.18384 ± 0.003211 (W 0.00860662) | 8.55048 ± 0.0180028 (W 0.0200317) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.20773 ± 0.0038408 (W 0.00921945) | 8.59626 ± 0.0135261 (W 0.0165978) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.9256 ± 0.021845 (W 0.0231244) | 35.7603 ± 0.071044 (W 0.0767315) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 18.025 ± 0.032255 (W 0.0228497) | 36.2097 ± 0.559482 (W 0.774201) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.760955 ± 0.00374561 (W 0.0030614) | 1.43782 ± 0.000825827 (W 0.0039671) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.764256 ± 0.00957821 (W 0.00385314) | 1.45281 ± 0.00447992 (W 0.00300904) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.1436 ± 0.0242515 (W 0.0265053) | 27.2271 ± 0.138051 (W 0.0480782) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.2761 ± 0.0530423 (W 0.0210137) | 27.5729 ± 0.645278 (W 0.622048) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.1923 ± 0.0462115 (W 0.0216247) | 23.1466 ± 0.138386 (W 0.0323252) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.3249 ± 0.0323706 (W 0.0224122) | 23.3093 ± 0.0385126 (W 0.0610328) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.707678 ± 0.00182843 (W 0.00219789) | 1.39901 ± 0.0108224 (W 0.00543682) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.720046 ± 0.00089864 (W 0.00174052) | 1.41305 ± 0.00174793 (W 0.00510743) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041349 ± 0.000109697 (W 0.000137107) | 0.075827 ± 0.000316986 (W 0.000108882) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.041989 ± 0.000112398 (W 0.000914175) | 0.076538 ± 0.00057931 (W 0.000892567) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112606 ± 0.00083869 (W 0.000289659) | 0.32069 ± 0.00126162 (W 0.00153999) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.121096 ± 0.000987664 (W 0.00234628) | 0.32271 ± 0.000456107 (W 0.00108029) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.217083 ± 0.00107342 (W 0.00101059) | 0.755275 ± 0.00236344 (W 0.00214736) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.217333 ± 0.00141954 (W 0.0010377) | 0.758766 ± 0.00139636 (W 0.00178179) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.374927 ± 0.00230716 (W 0.00196541) | 1.44521 ± 0.00116599 (W 0.00295638) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.376178 ± 0.00276259 (W 0.00136627) | 1.45162 ± 0.00378076 (W 0.00314088) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.2374 ± 0.00326131 (W 0.00402883) | 4.39873 ± 0.0208739 (W 0.0181244) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.23823 ± 0.00495729 (W 0.00246531) | 4.43988 ± 0.0407043 (W 0.0130226) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.64319 ± 0.0251773 (W 0.0134853) | 15.8322 ± 0.353292 (W 0.0308228) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.54206 ± 0.041912 (W 0.0120464) | 15.3797 ± 0.0424071 (W 0.0347904) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.189044 ± 0.000703017 (W 0.00109908) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.927491 ± 0.00159545 (W 0.00118846) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.24517 ± 0.00172026 (W 0.00666194) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.43574 ± 0.0120998 (W 0.00767171) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.8397 ± 0.0206996 (W 0.0349764) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 148.775 ± 1.00247 (W 0.738231) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00541 ± 0.000188768 (W 0.000241148) | 0.00457 ± 4.16333e-05 (W 6.32076e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0053 ± 6.11583e-05 (W 0.000186468) | 0.004609 ± 3.4356e-05 (W 2.50998e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.011039 ± 0.000129114 (W 0.000417897) | 0.013019 ± 0.000145535 (W 0.000380211) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00974 ± 9.13072e-05 (W 0.00016758) | 0.013239 ± 0.000334066 (W 0.000446988) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.020849 ± 0.000217025 (W 0.000400773) | 0.034459 ± 0.000525462 (W 0.000831059) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.019779 ± 0.00010583 (W 0.000264698) | 0.034629 ± 0.000425245 (W 0.000938132) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.036879 ± 0.00064526 (W 0.000840524) | 0.055998 ± 0.000425245 (W 0.00579321) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.036669 ± 0.000286182 (W 0.000677333) | 0.055908 ± 0.000349042 (W 0.0016985) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.145845 ± 0.0016218 (W 0.00136723) | 0.223023 ± 0.0029418 (W 0.00884551) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.145396 ± 0.00103582 (W 0.00174816) | 0.224673 ± 0.0070253 (W 0.00973673) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.927081 ± 0.0137539 (W 0.00420181) | 1.15178 ± 0.0169655 (W 0.113615) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.923341 ± 0.00939947 (W 0.00677751) | 1.31297 ± 0.0366134 (W 0.110489) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.063798 ± 0.000624046 (W 0.00220604) | 0.073777 ± 0.00101183 (W 0.00270256) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065738 ± 0.00122479 (W 0.00201462) | 0.073518 ± 0.000811468 (W 0.00261809) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.1537 ± 0.0417952 (W 0.0210249) | 2.24011 ± 0.290034 (W 0.24778) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.18899 ± 0.033753 (W 0.0101313) | 2.71216 ± 0.00655437 (W 0.239575) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00367 ± 3.4641e-05 (W 6.59105e-05) | 0.00393 ± 5.54106e-05 (W 3.28634e-05) | 0.00282 ± 6.35085e-05 (W 4.54973e-05) | 🔵 colmat 1.07× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00471 ± 1.73205e-05 (W 5.43139e-05) | 0.00492 ± 1.52753e-05 (W 3.2345e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014289 ± 0.000164348 (W 0.00012221) | 0.016739 ± 0.000303052 (W 0.000161429) | 0.01792 ± 0.000264387 (W 4.02405e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016419 ± 9.83379e-05 (W 0.000121587) | 0.01948 ± 0.000279702 (W 0.000138222) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026929 ± 0.00011756 (W 0.000180194) | 0.036849 ± 0.00026 (W 0.000329136) | 0.046429 ± 0.000282902 (W 0.000126425) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032189 ± 0.000518588 (W 0.00122566) | 0.048489 ± 0.000137477 (W 0.0016041) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049628 ± 0.000138529 (W 0.000468743) | 0.070098 ± 0.000981037 (W 0.00140124) | 0.081948 ± 0.000124781 (W 0.000372022) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.084107 ± 0.000138529 (W 0.000297851) | 0.078978 ± 0.00121218 (W 0.00115686) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.174335 ± 0.000856637 (W 0.000891821) | 0.413786 ± 0.0151124 (W 0.0148794) | 0.212243 ± 0.00174821 (W 0.00360231) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.368268 ± 0.00217998 (W 0.00220414) | 0.400817 ± 0.0117658 (W 0.0159578) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.642419 ± 0.000201793 (W 0.0016359) | 1.75861 ± 0.0118759 (W 0.0408392) | 1.63051 ± 0.00761184 (W 0.00742377) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.4258 ± 0.00390914 (W 0.00489449) | 1.87146 ± 0.0164138 (W 0.054597) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.110106 ± 0.000898263 (W 0.000803753) | 0.212393 ± 0.000985713 (W 0.00170798) | 0.167065 ± 0.000502006 (W 0.0013916) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128536 ± 0.00127583 (W 0.00102792) | 0.230383 ± 0.000492859 (W 0.00112689) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.52824 ± 0.0381513 (W 0.00513558) | 3.36347 ± 0.00632494 (W 0.0131303) | 4.37705 ± 0.188929 (W 0.0079855) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 1.81047 ± 0.0402607 (W 0.00535239) | 3.67819 ± 0.0197862 (W 0.0125226) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.882865 ± 0.00214091 (W 0.00189607) | 1.76686 ± 0.034411 (W 0.0961629) | 4.64681 ± 0.00929821 (W 0.0110081) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 5.26× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.15721 ± 0.00454375 (W 0.00322985) | 1.88911 ± 0.0652488 (W 0.0563544) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.039149 ± 0.000226053 (W 0.000388542) | 0.069728 ± 0.00247879 (W 0.00531163) | 0.063868 ± 0.000581922 (W 0.000762083) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.055948 ± 0.000163464 (W 0.000400454) | 0.088857 ± 0.000100664 (W 0.000735142) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00657 ± 9.49228e-05 (W 3.52165e-05) | 0.00585 ± 4.3589e-05 (W 4.16077e-05) | 0.02314 ± 0.000107503 (W 0.000159553) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 3.52× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007529 ± 0.000204696 (W 4.9982e-05) | 0.00683 ± 3.51188e-05 (W 5.46553e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029319 ± 0.000290918 (W 7.79744e-05) | 0.027639 ± 2.64575e-05 (W 5.32748e-05) | 0.155465 ± 0.000225462 (W 0.00155634) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 5.30× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031629 ± 0.000653937 (W 6.64695e-05) | 0.030309 ± 0.000100167 (W 6.05805e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100506 ± 0.000234756 (W 0.000478362) | 0.079418 ± 0.000115052 (W 0.000106425) | 0.503593 ± 0.00167247 (W 0.00108614) | 🔴 colmat 1.27× slower than `faer` | 🔵 colmat 5.01× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.111967 ± 0.000415079 (W 0.00118146) | 0.088007 ± 0.000278747 (W 0.00152778) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.212593 ± 0.00114335 (W 0.00106385) | 0.203293 ± 0.000231589 (W 0.000982512) | 1.1818 ± 0.00110331 (W 0.00109141) | · | 🔵 colmat 5.56× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.213713 ± 0.0010551 (W 0.00108905) | 0.191614 ± 0.00114713 (W 0.00139564) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.763236 ± 0.00370743 (W 0.00311388) | 1.87752 ± 0.0148663 (W 0.00532849) | 10.1481 ± 0.0235 (W 0.0169694) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 13.30× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.913711 ± 0.00295363 (W 0.00197513) | 1.73522 ± 0.00120939 (W 0.00583532) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.65809 ± 0.00948345 (W 0.00665986) | 9.8614 ± 0.0489513 (W 0.0185342) | 277.534 ± 9.38463 (W 1.84787) | 🔵 colmat 3.71× faster than `faer` | 🔵 colmat 104.41× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.2175 ± 0.0183449 (W 0.00762394) | 9.37628 ± 0.0447366 (W 0.0272739) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.271392 ± 0.00122922 (W 0.00202007) | 0.531503 ± 0.00134537 (W 0.00208608) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.288511 ± 0.000660328 (W 0.00276822) | 0.486854 ± 0.000126532 (W 0.00299637) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.28411 ± 0.0149835 (W 0.00602172) | 6.99336 ± 3.12139 (W 0.034317) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.18744 ± 0.010855 (W 0.00663972) | 6.77136 ± 2.04578 (W 0.018024) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 6.33917 ± 0.0173551 (W 0.00963954) | 18.3144 ± 0.0183965 (W 0.0162808) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.83788 ± 0.0857516 (W 0.0115527) | 17.2212 ± 0.0618741 (W 0.0535103) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.472843 ± 0.00113554 (W 0.00115364) | 0.735275 ± 0.00368663 (W 0.00231895) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.459885 ± 0.00126264 (W 0.00122247) | 0.676137 ± 0.00629609 (W 0.00255918) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00169 ± 2.08167e-05 (W 2.07364e-05) | 0.00186 ± 0.000251197 (W 2.16795e-05) | 0.00173 ± 3.78594e-05 (W 4.3589e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00217 ± 3.51188e-05 (W 2.50998e-05) | 0.0023 ± 0.000109697 (W 3.34664e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006229 ± 5.04017e-05 (W 2.73898e-05) | 0.00885 ± 0.000779487 (W 1.53395e-05) | 0.00887 ± 0.00118673 (W 5.21373e-05) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007689 ± 4.0501e-05 (W 6.22752e-05) | 0.0102 ± 0.000705479 (W 4.85211e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.015079 ± 0.000412985 (W 8.12607e-05) | 0.0213 ± 0.000175415 (W 0.000270254) | 0.016619 ± 1.58219e-05 (W 6.05252e-05) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.018109 ± 0.000439242 (W 5.12377e-05) | 0.025269 ± 7.05715e-05 (W 0.000407462) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025189 ± 0.000514238 (W 9.86017e-05) | 0.037039 ± 0.00130553 (W 0.0002179) | 0.029859 ± 0.000332466 (W 0.000279911) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.031289 ± 4.58258e-05 (W 0.000145705) | 0.042668 ± 0.00147209 (W 0.000216026) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.081558 ± 0.000715703 (W 0.000676729) | 0.183874 ± 0.0131193 (W 0.0163945) | 0.097807 ± 0.000327522 (W 0.0015105) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.103956 ± 0.000725004 (W 0.000340666) | 0.185024 ± 0.00562677 (W 0.013335) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.30396 ± 0.00108885 (W 0.00195068) | 0.566881 ± 0.0193167 (W 0.0241615) | 0.371168 ± 0.00255962 (W 0.0032526) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.377408 ± 0.00402259 (W 0.00158163) | 0.62907 ± 0.0182648 (W 0.0213837) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00058 ± 1.1547e-05 (W 2.68328e-05) | 0.0005 ± 5.7735e-06 (W 1.09545e-05) | 0.00051 ± 5.7735e-06 (W 1.64317e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00124 ± 1.52753e-05 (W 2.38747e-05) | 0.00112 ± 1.1547e-05 (W 1.78885e-05) | 0.00095 ± 1e-05 (W 1.94936e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00203 ± 1e-05 (W 3.04828e-05) | 0.00192 ± 4.3589e-05 (W 1.81659e-05) | 0.00144 ± 5.7735e-06 (W 1.747e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.73 of the difference) | 🔴 colmat 1.41× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00318 ± 4.16333e-05 (W 3.36155e-05) | 0.003 ± 2e-05 (W 2.64575e-05) | 0.00196 ± 0 (W 1.51658e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.009529 ± 8.07486e-05 (W 0.000160285) | 0.009529 ± 0.000147309 (W 3.15167e-05) | 0.00447 ± 1e-05 (W 1.96774e-05) | · | 🔴 colmat 2.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.022679 ± 0.000238307 (W 0.00152163) | 0.0225 ± 5.50757e-06 (W 0.000199141) | 0.017539 ± 0.00105187 (W 0.00012221) | · | 🔴 colmat 1.29× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004389 ± 3.61985e-05 (W 3.16101e-05) | 0.0042 ± 4.50925e-05 (W 3.23141e-05) | 0.00327 ± 6.245e-05 (W 3.17836e-05) | · | 🔴 colmat 1.34× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00543 ± 1.73205e-05 (W 5.37513e-05) | 0.00524 ± 3e-05 (W 4.10999e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01516 ± 0.000120001 (W 9.83224e-05) | 0.016339 ± 0.000100664 (W 7.63891e-05) | 0.017269 ± 0.000898287 (W 4.36955e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` (marginal: spread 0.80 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017429 ± 9.57096e-05 (W 8.95673e-05) | 0.019119 ± 0.000110395 (W 0.000139206) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028939 ± 0.000114762 (W 0.000174155) | 0.035159 ± 0.000105987 (W 0.00120861) | 0.042779 ± 0.000319531 (W 0.000193624) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033399 ± 0.00016 (W 9.56556e-05) | 0.046019 ± 9.16515e-05 (W 0.00164059) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051148 ± 0.000528488 (W 0.000285286) | 0.066188 ± 0.000552748 (W 0.000513773) | 0.070198 ± 0.000409964 (W 0.000374571) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.056909 ± 8.44808e-05 (W 0.00070998) | 0.075407 ± 0.000415536 (W 0.000678569) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.166095 ± 0.000725252 (W 0.00140756) | 0.319119 ± 0.0152061 (W 0.0154252) | 0.170795 ± 0.00201175 (W 0.00247361) | 🔵 colmat 1.92× faster than `faer` | · | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.369278 ± 0.00372832 (W 0.00406083) | 0.354439 ± 0.00168162 (W 0.0137392) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.604589 ± 0.00020027 (W 0.00203459) | 1.5448 ± 0.00970186 (W 0.0541564) | 0.733445 ± 0.00181391 (W 0.00449289) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.41423 ± 0.00863068 (W 0.00210976) | 1.61095 ± 0.00450845 (W 0.034009) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00569 ± 0.000111805 (W 3.58218e-05) | 0.027309 ± 0.000455668 (W 0.000602661) | 0.00478 ± 2.3094e-05 (W 2.80036e-05) | 🔵 colmat 4.80× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020659 ± 9.71253e-05 (W 5.41784e-05) | 0.128796 ± 0.00145507 (W 0.00220489) | 0.025529 ± 0.000220749 (W 6.78616e-05) | 🔵 colmat 6.23× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.051638 ± 0.000155039 (W 9.86727e-05) | 0.245882 ± 0.0014229 (W 0.00255188) | 0.076548 ± 0.000261069 (W 0.000630727) | 🔵 colmat 4.76× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107747 ± 0.000417429 (W 0.000201234) | 0.364719 ± 0.00783947 (W 0.00198501) | 0.165424 ± 0.00214899 (W 0.00263794) | 🔵 colmat 3.38× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.390068 ± 0.00191586 (W 0.00116981) | 1.0491 ± 0.0094338 (W 0.00566411) | 0.504643 ± 0.00453611 (W 0.00882616) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 1.14794 ± 0.000490052 (W 0.00218403) | 2.90454 ± 0.00685588 (W 0.00403914) | 1.93039 ± 0.00549811 (W 0.0177877) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30444 ± 0.00206282 (W 0.000839841) | 0.589151 ± 0.00716233 (W 0.00391624) | 0.406837 ± 0.000514717 (W 0.00436383) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 3.93852 ± 0.0514222 (W 0.00780425) | 9.27262 ± 0.0789861 (W 0.049455) | 3.7137 ± 0.0232667 (W 0.00974504) | 🔵 colmat 2.35× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.81071 ± 0.00239874 (W 0.00287641) | 2.71604 ± 0.0380312 (W 0.0521647) | 10.9202 ± 0.0380159 (W 0.0453043) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 6.03× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.108157 ± 0.00076431 (W 0.000794103) | 0.207804 ± 0.00277018 (W 0.00306241) | 0.659669 ± 0.00961867 (W 0.00462792) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 6.10× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01133 ± 9.86577e-05 (W 4.03646e-05) | 0.034689 ± 0.000307463 (W 0.000594954) | 0.01152 ± 0.000160936 (W 3.97014e-05) | 🔵 colmat 3.06× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01284 ± 0.000160935 (W 5.60295e-05) | 0.036469 ± 0.00028 (W 0.000348109) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.043719 ± 0.000846249 (W 0.00013533) | 0.147156 ± 0.00261246 (W 0.000866744) | 0.130176 ± 0.00117129 (W 0.00371397) | 🔵 colmat 3.37× faster than `faer` | 🔵 colmat 2.98× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.047648 ± 5.52298e-05 (W 0.000131016) | 0.154145 ± 0.00105494 (W 0.000981698) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.094658 ± 0.000176421 (W 0.000312037) | 0.299851 ± 0.00338435 (W 0.00205727) | 0.258221 ± 0.00690963 (W 0.00483338) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.123376 ± 0.000403774 (W 0.0012149) | 0.332359 ± 0.00722284 (W 0.00172769) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.178654 ± 0.000870201 (W 0.000870539) | 0.444216 ± 0.00819912 (W 0.00259842) | 0.514084 ± 0.0027485 (W 0.00569201) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.247932 ± 0.00107912 (W 0.00333911) | 0.507214 ± 0.00660829 (W 0.00270545) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.514973 ± 0.00152619 (W 0.00209993) | 1.29297 ± 0.0274205 (W 0.00789696) | 1.89264 ± 0.0171142 (W 0.0192628) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 3.68× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.840411 ± 0.00214091 (W 0.00221429) | 1.35748 ± 0.0150193 (W 0.00919844) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.81203 ± 0.00386694 (W 0.00331312) | 4.14262 ± 0.0203207 (W 0.015243) | 10.3149 ± 0.0566048 (W 0.0362221) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 5.69× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.05421 ± 0.0077464 (W 0.00493331) | 4.29902 ± 0.0284677 (W 0.0305658) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.368798 ± 0.000943027 (W 0.00197276) | 0.686949 ± 0.00570259 (W 0.00367284) | 0.739766 ± 0.00936077 (W 0.0057711) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.561982 ± 0.00167745 (W 0.00423128) | 0.727137 ± 0.0196246 (W 0.0210392) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.43822 ± 0.103609 (W 0.0138501) | 13.3948 ± 0.111631 (W 0.0475166) | 10.9547 ± 2.64567 (W 0.0382127) | 🔵 colmat 2.08× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 9.6162 ± 0.0143451 (W 0.0185372) | 14.2026 ± 0.20757 (W 0.321428) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.94716 ± 0.00840344 (W 0.00442914) | 2.94818 ± 0.0308835 (W 0.0672655) | 12.2009 ± 0.0560821 (W 0.037418) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 6.27× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.22956 ± 0.00668444 (W 0.00470654) | 3.261 ± 0.0388377 (W 0.057106) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.122376 ± 0.00108251 (W 0.000440293) | 0.221274 ± 0.00100415 (W 0.00230976) | 0.760238 ± 0.00718591 (W 0.0101678) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 6.21× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.139575 ± 0.00140374 (W 0.00135887) | 0.245383 ± 0.00308675 (W 0.0026873) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039508 ± 0.000129114 (W 7.32612e-05) | 0.095077 ± 0.000185023 (W 0.000104738) | 0.079377 ± 0.000113271 (W 0.000837267) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040919 ± 0.000100167 (W 0.000134474) | 0.095347 ± 0.000162583 (W 0.00119586) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150685 ± 0.000566657 (W 0.0001985) | 0.360169 ± 0.000226805 (W 0.00120904) | 0.143106 ± 0.00123932 (W 0.000705813) | 🔵 colmat 2.39× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146376 ± 0.000462393 (W 0.000881896) | 0.356059 ± 0.000355949 (W 0.00114981) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.360758 ± 0.00185284 (W 0.000923622) | 0.789134 ± 0.00079282 (W 0.00135052) | 0.343509 ± 0.00099922 (W 0.000824578) | 🔵 colmat 2.19× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.363598 ± 0.00173795 (W 0.00101239) | 0.792725 ± 0.00101304 (W 0.00163019) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.673108 ± 0.00220073 (W 0.00187562) | 1.39395 ± 0.00111854 (W 0.00310577) | 0.721185 ± 0.00341483 (W 0.00174028) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.674527 ± 0.00318385 (W 0.00111906) | 1.39583 ± 0.00182526 (W 0.00341271) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.86208 ± 0.00114749 (W 0.00658263) | 6.83399 ± 0.00846166 (W 0.00752578) | 3.96372 ± 0.0162277 (W 0.0096502) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.86262 ± 0.00506175 (W 0.0110191) | 6.8362 ± 0.00559266 (W 0.00760799) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.2638 ± 0.0289566 (W 0.0218788) | 27.3491 ± 0.0316637 (W 0.0299092) | 31.6688 ± 0.830094 (W 0.0712107) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 11.2573 ± 0.0170076 (W 0.0163505) | 27.9582 ± 0.370807 (W 0.0249862) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.514214 ± 0.00149882 (W 0.00200988) | 1.0013 ± 0.0104022 (W 0.00322206) | 0.61011 ± 0.00556445 (W 0.00386546) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.513874 ± 0.00127995 (W 0.00199103) | 1.00608 ± 0.00395055 (W 0.00822227) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 7.93608 ± 0.0354299 (W 0.00762535) | 16.831 ± 0.196102 (W 0.0621518) | 9.9091 ± 0.100111 (W 0.0165827) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 7.92791 ± 0.0385488 (W 0.0111839) | 16.8172 ± 0.114407 (W 0.038467) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.9181 ± 0.0148426 (W 0.0206766) | 20.9383 ± 0.0636758 (W 0.0509343) | 39.8955 ± 0.527424 (W 0.134927) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 3.35× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.9559 ± 0.0282586 (W 0.0305257) | 20.9002 ± 0.043106 (W 0.0494731) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.559814 ± 0.00300619 (W 0.00331328) | 1.03874 ± 0.00593933 (W 0.00663999) | 1.36117 ± 0.00369293 (W 0.00434906) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.562024 ± 0.000826621 (W 0.00350053) | 1.04657 ± 0.00678907 (W 0.00422541) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.097297 ± 0.0104444 (W 0.000234564) | 0.123146 ± 0.000248462 (W 0.000720743) | 0.112306 ± 0.000280732 (W 0.000849073) | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.70 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097067 ± 0.0001249 (W 0.000209476) | 0.124256 ± 0.000564388 (W 0.000856078) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31725 ± 0.00134059 (W 0.000786675) | 0.63519 ± 0.00157035 (W 0.00138881) | 0.442716 ± 0.00131532 (W 0.00517553) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31669 ± 0.00127059 (W 0.000856315) | 0.635519 ± 0.00139709 (W 0.00137516) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.642629 ± 0.00331628 (W 0.00102729) | 1.39593 ± 0.00208646 (W 0.00294876) | 0.899682 ± 0.0025331 (W 0.00345669) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.64575 ± 0.0017412 (W 0.00168016) | 1.40444 ± 0.001683 (W 0.00237834) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.13127 ± 0.00672254 (W 0.00375104) | 1.82048 ± 0.00413616 (W 0.00193819) | 1.60212 ± 0.00337089 (W 0.00757341) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13301 ± 0.00118367 (W 0.00436296) | 1.82624 ± 0.00339265 (W 0.00245111) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.10651 ± 0.00815445 (W 0.0078726) | 8.46081 ± 0.0192148 (W 0.0183167) | 7.27219 ± 0.0259626 (W 0.0187223) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.13349 ± 0.00152435 (W 0.0116119) | 8.5208 ± 0.011917 (W 0.0183785) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 15.9757 ± 0.0434815 (W 0.019684) | 33.8392 ± 0.0468264 (W 0.0355522) | 54.7114 ± 1.92598 (W 0.307311) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 16.0221 ± 0.0599249 (W 0.0201272) | 34.2561 ± 0.325464 (W 0.357158) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.713597 ± 0.00455106 (W 0.0021303) | 1.40758 ± 0.00862271 (W 0.00473754) | 1.30222 ± 0.00584046 (W 0.00802871) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.723857 ± 0.00264334 (W 0.00217365) | 1.41595 ± 0.0067972 (W 0.00397765) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.1827 ± 0.0282859 (W 0.011733) | 23.1684 ± 0.179328 (W 0.0779707) | 21.3279 ± 0.178762 (W 0.0339093) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.3255 ± 0.0345666 (W 0.0212436) | 23.3688 ± 0.174857 (W 0.0633122) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.2076 ± 0.111181 (W 0.037161) | 27.0931 ± 0.0746312 (W 0.0386612) | 81.7629 ± 0.647986 (W 0.269114) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 5.38× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.2891 ± 0.00837897 (W 0.0399919) | 27.4439 ± 0.831439 (W 2.26033) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.756168 ± 0.000897129 (W 0.00267098) | 1.44305 ± 0.00859795 (W 0.00476651) | 2.99229 ± 0.0669958 (W 0.0403366) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 3.96× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.768319 ± 0.00229641 (W 0.00344098) | 1.45064 ± 0.00357718 (W 0.0051359) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041518 ± 0.000206027 (W 0.000197061) | 0.075718 ± 0.000201396 (W 7.63826e-05) | 0.072208 ± 0.000225389 (W 0.000110586) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.041739 ± 0.000113578 (W 0.000202512) | 0.075988 ± 0.000232616 (W 0.00137672) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112256 ± 0.000623555 (W 0.000296007) | 0.32078 ± 0.000498631 (W 0.00134161) | 0.786206 ± 0.00739142 (W 0.00504336) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 7.00× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.120206 ± 0.000309823 (W 0.000570819) | 0.322141 ± 0.00035347 (W 0.00125142) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.216972 ± 0.00100553 (W 0.000753495) | 0.757776 ± 0.00236677 (W 0.00172791) | 0.664249 ± 0.0025879 (W 0.00755369) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 3.06× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.217933 ± 0.000729644 (W 0.000764513) | 0.761575 ± 0.000935069 (W 0.00213818) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.371028 ± 0.00347329 (W 0.00135601) | 1.44352 ± 0.00130407 (W 0.00244486) | 1.17108 ± 0.000975767 (W 0.0140218) | 🔵 colmat 3.89× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.374868 ± 0.000425245 (W 0.00189897) | 1.44996 ± 0.000634502 (W 0.0040277) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.20573 ± 0.00725436 (W 0.00287457) | 4.37496 ± 0.010838 (W 0.0141516) | 4.5525 ± 0.0300251 (W 0.0144674) | 🔵 colmat 3.63× faster than `faer` | 🔵 colmat 3.78× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.20529 ± 0.00239983 (W 0.00181357) | 4.39004 ± 0.0145584 (W 0.016802) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.48462 ± 0.00933278 (W 0.00963207) | 14.4482 ± 0.0233678 (W 0.0121249) | 22.362 ± 0.073526 (W 0.039307) | 🔵 colmat 3.22× faster than `faer` | 🔵 colmat 4.99× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 4.40693 ± 0.0019254 (W 0.01023) | 14.6252 ± 0.0381464 (W 0.0435785) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.203593 ± 0.000213417 (W 0.00115655) | - | 0.203003 ± 0.0006295 (W 0.00116046) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.917731 ± 0.00109627 (W 0.00228176) | - | 0.92536 ± 0.00551612 (W 0.00278362) | - | · | `*` one row has no measurement here |
| `eig/n96/b1` | 3.10078 ± 0.00558045 (W 0.00268132) | - | 4.10431 ± 0.00802222 (W 0.00384407) | - | 🔵 colmat 1.32× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.25801 ± 0.017073 (W 0.00757) | - | 7.75842 ± 0.047923 (W 0.00336144) | - | 🔵 colmat 1.48× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 22.3035 ± 0.10772 (W 0.0189302) | - | 27.0834 ± 0.0719312 (W 0.0554037) | - | 🔵 colmat 1.21× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 148.801 ± 0.114018 (W 0.120165) | - | 314.358 ± 0.480391 (W 0.345338) | - | 🔵 colmat 2.11× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00497 ± 8.73689e-05 (W 0.000147808) | 0.00457 ± 2.51661e-05 (W 5.11859e-05) | 0.0143 ± 8.5773e-05 (W 4.15849e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.88× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00502 ± 2.51661e-05 (W 0.000129708) | 0.004549 ± 6.22923e-05 (W 7.79102e-05) | 0.00684 ± 0.000296896 (W 2.86566e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00966 ± 3.60555e-05 (W 0.000179025) | 0.01219 ± 4.46132e-05 (W 0.000342075) | 0.048149 ± 0.000663446 (W 0.00161787) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 4.98× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00973 ± 4.50925e-05 (W 0.000159042) | 0.01243 ± 0.000551755 (W 0.000280983) | 0.103406 ± 0.000431428 (W 0.00272252) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 10.63× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018209 ± 0.000310624 (W 0.000205894) | 0.032199 ± 0.000456545 (W 0.000675494) | 0.060478 ± 0.000521115 (W 0.00205698) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.018549 ± 0.000236897 (W 0.000233404) | 0.032699 ± 0.000305014 (W 0.000592073) | 0.183794 ± 0.00243219 (W 0.00608981) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 9.91× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.032599 ± 0.000389744 (W 0.000306219) | 0.055638 ± 0.0013155 (W 0.000912312) | 0.183254 ± 0.0023512 (W 0.00210785) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 5.62× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.033339 ± 0.000491664 (W 0.000416437) | 0.055328 ± 0.000211897 (W 0.00107893) | 0.352918 ± 0.00219867 (W 0.0039494) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 10.59× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.143895 ± 0.000446599 (W 0.00158507) | 0.218253 ± 0.00376338 (W 0.00586671) | 0.886911 ± 0.00914512 (W 0.00668095) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 6.16× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.145006 ± 0.00135682 (W 0.00164852) | 0.213883 ± 0.00187742 (W 0.00533481) | 1.37095 ± 0.00973723 (W 0.0173865) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 9.45× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.905971 ± 0.010222 (W 0.00501316) | 1.34243 ± 0.141764 (W 0.137463) | 7.32493 ± 0.0164512 (W 0.0137299) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 8.09× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.904669 ± 0.00137572 (W 0.00302054) | 1.36751 ± 0.0168074 (W 0.125011) | 8.34757 ± 0.112777 (W 0.0326892) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 9.23× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.070227 ± 0.00126906 (W 0.000493133) | 0.098167 ± 0.0039845 (W 0.0048951) | 0.184884 ± 0.00180628 (W 0.00358893) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.070618 ± 0.0017048 (W 0.000361056) | 0.098786 ± 0.0033663 (W 0.00356158) | 0.344579 ± 0.00122464 (W 0.00396985) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 4.88× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.91565 ± 0.0965804 (W 0.00597387) | 3.12 ± 2.47718 (W 0.305471) | 5.04272 ± 0.37703 (W 0.0216323) | · | 🔵 colmat 2.63× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.88567 ± 0.0504792 (W 0.0089251) | 3.2282 ± 2.27949 (W 0.305149) | 8.64005 ± 2.67425 (W 0.0365372) | · | 🔵 colmat 4.58× faster than `lapack-aocl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00955 ± 9.97848e-05 (W 4.34546e-05) | 0.007 ± 0.000133167 (W 1.80887e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01108 ± 0.000125831 (W 9.04118e-05) | 0.00753 ± 5.7735e-06 (W 5.59393e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.034448 ± 0.0001595 (W 0.000229428) | 0.031349 ± 0.000161967 (W 0.000155338) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039239 ± 0.000202633 (W 0.000173958) | 0.030759 ± 0.000848929 (W 0.000469391) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.081638 ± 0.00107402 (W 0.00132018) | 0.079808 ± 0.000521572 (W 0.000608539) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119836 ± 0.00147392 (W 0.00108113) | 0.078558 ± 0.000131112 (W 0.000244169) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.130535 ± 0.000396254 (W 0.000735961) | 0.361229 ± 0.00170745 (W 0.00197455) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.214003 ± 0.00126647 (W 0.00114575) | 0.169224 ± 0.00103843 (W 0.00231914) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.404678 ± 0.00183372 (W 0.00225808) | 2.69138 ± 0.0354398 (W 0.0255179) | - | 🔵 colmat 6.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.848383 ± 0.0038317 (W 0.00301356) | 1.00549 ± 0.00623992 (W 0.00622295) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.51142 ± 0.0232594 (W 0.00367267) | 9.20834 ± 0.0279725 (W 0.138428) | - | 🔵 colmat 6.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.25054 ± 0.0179611 (W 0.0157651) | 4.48222 ± 0.00753044 (W 0.00878067) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32542 ± 0.000903389 (W 0.00158395) | 0.879834 ± 0.0297059 (W 0.00602564) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.365448 ± 0.00304828 (W 0.00162606) | 0.451026 ± 0.00601516 (W 0.00241946) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.80548 ± 0.0528245 (W 0.0196508) | 40.4627 ± 0.0552595 (W 0.0930317) | - | 🔵 colmat 6.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 9.00108 ± 0.0611814 (W 0.0332945) | 15.991 ± 0.248301 (W 0.0287843) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.84764 ± 0.122313 (W 0.0105076) | 23.1664 ± 23.4061 (W 0.476313) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.89933 ± 0.0710622 (W 0.0244327) | 23.1276 ± 8.59136 (W 1.68714) | - | 🔵 colmat 3.92× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.114407 ± 0.000577786 (W 0.0005532) | 0.69302 ± 0.0124925 (W 0.105935) | - | 🔵 colmat 6.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.187094 ± 0.000377501 (W 0.00135455) | 0.695288 ± 0.25931 (W 0.0127028) | - | 🔵 colmat 3.72× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01015 ± 0.00021166 (W 6.76631e-05) | 0.009219 ± 0.000126295 (W 2.955e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0132 ± 7.02163e-05 (W 4.40148e-05) | 0.01037 ± 9.58662e-05 (W 5.60384e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.066988 ± 0.000374477 (W 0.000333918) | 0.055778 ± 2.3094e-05 (W 0.000849629) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.078018 ± 0.000409186 (W 0.000509686) | 0.060288 ± 7.57188e-05 (W 0.000185122) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.167264 ± 0.00138609 (W 0.00298074) | 0.173084 ± 0.000562501 (W 0.00106368) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.225903 ± 0.00061408 (W 0.00135747) | 0.175685 ± 0.000491884 (W 0.00138349) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.283131 ± 0.00276026 (W 0.00169001) | 0.526554 ± 0.000626262 (W 0.00376416) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.388987 ± 0.00221896 (W 0.00247776) | 0.513343 ± 0.00351826 (W 0.00535993) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.990389 ± 0.00320407 (W 0.00206691) | 4.28818 ± 0.0232271 (W 0.00419355) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.41482 ± 0.00676492 (W 0.00443169) | 4.34591 ± 0.119429 (W 0.009109) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 4.3462 ± 0.0166439 (W 0.00764839) | 17.2294 ± 0.13569 (W 0.0223384) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.93576 ± 0.0151496 (W 0.00652153) | 17.8254 ± 0.192734 (W 0.307094) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.481345 ± 0.000990353 (W 0.00131881) | 1.77975 ± 0.0219393 (W 0.0169352) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.522355 ± 0.00117105 (W 0.00299144) | 1.19833 ± 0.0160794 (W 0.00217491) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.638 ± 0.0451552 (W 0.0217084) | 46.5871 ± 0.0542088 (W 0.145144) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.0824 ± 0.0948007 (W 0.0233949) | 25.6432 ± 1.03651 (W 0.0437062) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 10.2221 ± 0.0675472 (W 0.0175128) | 13.916 ± 4.25653 (W 0.0194066) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 14.6418 ± 0.210735 (W 0.0634393) | 75.6656 ± 57.3412 (W 0.378537) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.352949 ± 0.00444581 (W 0.00229259) | 1.1087 ± 0.0122542 (W 0.00244736) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.520155 ± 0.00798633 (W 0.00185518) | 1.60211 ± 0.176785 (W 0.0114198) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00402 ± 4.93288e-05 (W 1.6947e-05) | 0.00684 ± 2.08167e-05 (W 1.73205e-05) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00344 ± 5.55908e-05 (W 4.08656e-05) | 0.00348 ± 5.85947e-05 (W 3.34664e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018679 ± 0.00022745 (W 9.32432e-05) | 0.050238 ± 0.000109697 (W 0.000138562) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018189 ± 6.97878e-05 (W 9.15112e-05) | 0.020399 ± 0.0001321 (W 7.8634e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044569 ± 0.000217332 (W 0.000196889) | 0.084017 ± 0.000119304 (W 0.000679551) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044919 ± 0.00044797 (W 0.000206643) | 0.050799 ± 0.000152895 (W 0.000931824) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077487 ± 0.000463789 (W 0.000627233) | 0.169194 ± 0.0019547 (W 0.0939779) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.084707 ± 0.000272416 (W 0.0002862) | 0.098667 ± 0.000111355 (W 0.000841461) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.241123 ± 0.000809864 (W 0.00176796) | 0.731407 ± 0.0798301 (W 0.128507) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.283431 ± 0.00157119 (W 0.00166752) | 0.504635 ± 0.00684496 (W 0.0188214) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.764006 ± 0.00374155 (W 0.00223037) | 2.08904 ± 0.092887 (W 0.146255) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.19222 ± 0.00547209 (W 0.0215302) | 1.88892 ± 0.148099 (W 0.0269499) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00085 ± 1e-05 (W 2.28035e-05) | 0.00069 ± 1.1547e-05 (W 1.64317e-05) | 0.00087 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.23× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00201 ± 1.52753e-05 (W 3.08221e-05) | 0.00172 ± 5.7735e-06 (W 1.24579e-05) | 0.00181 ± 1e-05 (W 1.90578e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00362 ± 3.21455e-05 (W 3.36155e-05) | 0.00317 ± 6.80686e-05 (W 2.60768e-05) | 0.00292 ± 5.7735e-06 (W 1.88733e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00535 ± 2e-05 (W 4.09878e-05) | 0.00476 ± 5.80259e-05 (W 3.92709e-05) | 0.00422 ± 1.95021e-05 (W 2.29608e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01383 ± 0.000115327 (W 8.45772e-05) | 0.01513 ± 9.07028e-05 (W 8.90915e-05) | 0.011569 ± 0.000215686 (W 6.59644e-05) | 🔵 colmat 1.09× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035299 ± 0.00250053 (W 0.000379579) | 0.038678 ± 0.00184788 (W 0.000524708) | 0.043389 ± 0.000333816 (W 0.000346399) | · | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00981 ± 3.23574e-05 (W 4.65102e-05) | 0.007609 ± 8.53834e-05 (W 3.91689e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.012279 ± 6.32218e-05 (W 5.95256e-05) | 0.00835 ± 9.45533e-05 (W 5.38906e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033769 ± 0.00017673 (W 0.000323836) | 0.032709 ± 0.000233024 (W 0.000214779) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040789 ± 0.000196554 (W 0.000129909) | 0.032259 ± 0.000106927 (W 0.000226182) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.067598 ± 0.0001249 (W 0.000516933) | 0.081507 ± 0.000248898 (W 0.000664213) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079678 ± 6.98594e-05 (W 0.000316369) | 0.079557 ± 0.000496689 (W 0.000479349) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108556 ± 0.000750647 (W 0.000727364) | 0.243332 ± 0.000919783 (W 0.00154184) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.135306 ± 0.000300117 (W 0.00135887) | 0.164715 ± 0.000424013 (W 0.00113314) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.413417 ± 0.000920699 (W 0.00396716) | 2.09057 ± 0.0105429 (W 0.0135745) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.502344 ± 0.0036605 (W 0.00176485) | 0.957492 ± 0.0262965 (W 0.00524823) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.48018 ± 0.00371137 (W 0.00350648) | 7.56217 ± 0.0367683 (W 0.0793394) | - | 🔵 colmat 5.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.3307 ± 0.023718 (W 0.00894984) | 4.32117 ± 0.0614861 (W 0.0206448) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02492 ± 0.000117347 (W 0.000218701) | 0.045399 ± 0.000668775 (W 0.00140105) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.059198 ± 0.000695294 (W 0.000156151) | 0.209094 ± 0.002476 (W 0.00301009) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.176334 ± 0.000580201 (W 0.00138111) | 0.410936 ± 0.00648091 (W 0.00381552) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.273581 ± 0.00157836 (W 0.000909841) | 0.706607 ± 0.0040557 (W 0.00620033) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.876472 ± 0.000920601 (W 0.00303355) | 3.25804 ± 0.0935267 (W 0.0158822) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 2.59601 ± 0.00448531 (W 0.00835907) | 13.5699 ± 0.174804 (W 0.0624889) | - | 🔵 colmat 5.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.588181 ± 0.00180237 (W 0.00181793) | 2.3895 ± 0.0452297 (W 0.0406042) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 10.3929 ± 0.0287991 (W 0.0252029) | 80.2259 ± 1.32955 (W 0.613773) | - | 🔵 colmat 7.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.81363 ± 0.375733 (W 0.0184203) | 11.2 ± 1.90015 (W 0.281366) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.427126 ± 0.00440095 (W 0.00263159) | 0.61497 ± 0.0660318 (W 0.00921544) | - | 🔵 colmat 1.44× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.046508 ± 0.00023094 (W 0.00026246) | 0.066378 ± 0.000174529 (W 0.000463702) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024459 ± 9.29157e-05 (W 7.98949e-05) | 0.060158 ± 0.000644903 (W 0.000637479) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.106247 ± 0.000183394 (W 0.0003734) | 0.272111 ± 0.00168479 (W 0.00276354) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.123707 ± 0.000242838 (W 0.00208225) | 0.241932 ± 0.00049 (W 0.00153002) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.255422 ± 0.00111357 (W 0.00130599) | 0.516084 ± 0.00289392 (W 0.00244221) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.329049 ± 0.000775397 (W 0.00119493) | 0.493015 ± 0.00548815 (W 0.00283168) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.400257 ± 0.00276408 (W 0.0012662) | 0.900641 ± 0.00631999 (W 0.00474436) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.534555 ± 0.00240516 (W 0.00281064) | 0.808577 ± 0.00715128 (W 0.00191784) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.24413 ± 0.00730546 (W 0.00280361) | 3.91142 ± 0.0865826 (W 0.0163822) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.88896 ± 0.0059865 (W 0.00438285) | 2.93293 ± 0.306422 (W 0.191076) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.13519 ± 0.254121 (W 0.00890622) | 16.4583 ± 0.249908 (W 0.0727513) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.21079 ± 0.0127954 (W 0.00688268) | 12.6751 ± 1.27271 (W 0.0604379) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.777335 ± 0.00373808 (W 0.00294458) | 2.70007 ± 0.0221262 (W 0.0592325) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.18098 ± 0.002197 (W 0.0065126) | 1.36157 ± 0.0359172 (W 0.0647541) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 22.1458 ± 0.291301 (W 0.133847) | 91.5412 ± 1.05431 (W 1.08538) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 27.701 ± 0.212845 (W 0.21768) | 42.0497 ± 0.57564 (W 0.598031) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 8.53752 ± 0.617614 (W 0.0450087) | 15.6393 ± 3.78208 (W 0.227624) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.39274 ± 0.0632141 (W 0.113919) | 90.1631 ± 57.5337 (W 1.07043) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.449536 ± 0.00131497 (W 0.00298307) | 0.633009 ± 0.00490999 (W 0.00664676) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.351359 ± 0.00458566 (W 0.00132376) | 0.576283 ± 0.00427973 (W 0.0107485) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050368 ± 0.0001117 (W 6.1362e-05) | 0.107497 ± 0.000129988 (W 0.000891825) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049868 ± 7.72679e-05 (W 8.65754e-05) | 0.106747 ± 0.000164794 (W 7.09528e-05) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.219484 ± 0.000876045 (W 0.000885508) | 0.428546 ± 0.000779295 (W 0.00130889) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.219583 ± 0.00161717 (W 0.000874217) | 0.428516 ± 0.00193789 (W 0.00124836) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.540263 ± 0.00237532 (W 0.00184094) | 0.989119 ± 0.0022787 (W 0.00123128) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.538433 ± 0.00036074 (W 0.00108645) | 0.995218 ± 0.00143329 (W 0.00130138) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.04239 ± 0.00379394 (W 0.00609107) | 1.96151 ± 0.00301095 (W 0.00364343) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.05186 ± 0.00728284 (W 0.00745677) | 1.96683 ± 0.00970902 (W 0.00494441) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.03899 ± 0.0371262 (W 0.00865133) | 10.8991 ± 0.0273736 (W 0.0148501) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 5.0506 ± 0.156976 (W 0.00768629) | 10.8784 ± 0.0724473 (W 0.0167581) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 24.5208 ± 0.726545 (W 0.309168) | 35.344 ± 2.08499 (W 0.0369189) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 23.4868 ± 0.763556 (W 0.0551221) | 35.3562 ± 1.25129 (W 0.0455862) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.91334 ± 0.00414439 (W 0.0020732) | 1.49966 ± 0.00498788 (W 0.00504616) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.913721 ± 0.00139156 (W 0.00733486) | 1.49725 ± 0.0111004 (W 0.00581256) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 24.4322 ± 0.419639 (W 0.0470798) | 39.6825 ± 0.230393 (W 0.0755806) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 24.6518 ± 0.0510252 (W 0.0359471) | 39.9491 ± 0.246682 (W 0.108116) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 16.1161 ± 0.126676 (W 0.0193101) | 30.6743 ± 0.12225 (W 0.135168) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 16.0073 ± 0.0109808 (W 0.0370647) | 30.6944 ± 0.540837 (W 0.135047) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.855463 ± 0.00185568 (W 0.00245728) | 1.43742 ± 0.00989609 (W 0.0049259) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.866483 ± 0.00132109 (W 0.00274673) | 1.44125 ± 0.00897962 (W 0.0034682) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.126476 ± 0.00661932 (W 0.000231344) | 0.155475 ± 0.00048 (W 0.00111477) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126726 ± 0.000245764 (W 0.000213975) | 0.155065 ± 0.000266646 (W 0.000231895) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.440416 ± 0.000863348 (W 0.00206856) | 0.739486 ± 0.000144535 (W 0.00156011) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.443006 ± 0.00122157 (W 0.00156965) | 0.740546 ± 0.000832046 (W 0.00339251) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.914051 ± 0.00288569 (W 0.00325291) | 1.79917 ± 0.00295814 (W 0.0046684) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.919931 ± 0.00493217 (W 0.00206998) | 1.80401 ± 0.000152717 (W 0.00288583) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.63912 ± 0.00239388 (W 0.00449541) | 2.56524 ± 0.00115077 (W 0.00568712) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.65497 ± 0.012888 (W 0.00392071) | 2.57086 ± 0.000834357 (W 0.00513688) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.87986 ± 0.203236 (W 0.0174282) | 13.3154 ± 0.0401534 (W 0.020197) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 6.91792 ± 0.00782345 (W 0.0117425) | 13.4773 ± 0.0326779 (W 0.0526201) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 33.0026 ± 1.04009 (W 0.0632563) | 46.0637 ± 0.632298 (W 0.103094) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 32.7452 ± 0.595146 (W 0.311106) | 48.1136 ± 1.03082 (W 0.524104) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.27185 ± 0.0159687 (W 0.00336448) | 2.11153 ± 0.0104627 (W 0.00807871) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.27215 ± 0.0070341 (W 0.00338256) | 2.14229 ± 0.00964872 (W 0.20395) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 34.5599 ± 0.123572 (W 0.0378366) | 55.4049 ± 0.624543 (W 0.3556) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 34.8948 ± 0.107945 (W 0.0746462) | 55.5668 ± 2.34935 (W 4.20378) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 26.7014 ± 0.710853 (W 0.029785) | 46.9131 ± 1.23988 (W 0.292023) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 26.5683 ± 0.00744228 (W 0.049816) | 47.3202 ± 1.87488 (W 3.87229) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.22628 ± 0.012712 (W 0.00230366) | 2.08557 ± 0.0145636 (W 0.0106292) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.24368 ± 0.0011688 (W 0.00259642) | 2.09968 ± 0.00690144 (W 0.00947917) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052018 ± 0.000271073 (W 0.00011866) | 0.093277 ± 0.000168791 (W 0.000619489) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052279 ± 0.000145935 (W 0.000129878) | 0.093887 ± 0.000127307 (W 0.000740393) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.167395 ± 0.000346458 (W 0.000771957) | 0.396787 ± 0.000924464 (W 0.00157509) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.168074 ± 0.000482421 (W 0.000368594) | 0.397947 ± 0.00136525 (W 0.00141566) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.33007 ± 0.00513642 (W 0.00216703) | 0.932331 ± 0.0022348 (W 0.00123314) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.333919 ± 0.00191421 (W 0.00125961) | 0.935221 ± 0.00207133 (W 0.00265344) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.554221 ± 0.00226119 (W 0.00156792) | 1.82407 ± 0.00165737 (W 0.00244279) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.560572 ± 0.00288091 (W 0.00195126) | 1.82491 ± 0.00499215 (W 0.00213581) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.92886 ± 0.00693361 (W 0.00222629) | 6.99291 ± 0.0545224 (W 0.0135619) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.94428 ± 0.00432047 (W 0.00481138) | 7.04852 ± 0.0164506 (W 0.0143714) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.60521 ± 0.0291072 (W 0.0201312) | 24.009 ± 0.413836 (W 0.0514665) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.60701 ± 0.0314459 (W 0.0128005) | 24.2117 ± 0.28262 (W 0.267957) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.408987 ± 0.000553363 (W 0.00141096) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.20001 ± 0.00262322 (W 0.00348276) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.76679 ± 0.00578733 (W 0.00573533) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3342 ± 0.00665737 (W 0.00571095) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 45.3871 ± 0.0478114 (W 0.0362046) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 182.355 ± 1.65049 (W 0.252554) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00942 ± 5.45924e-05 (W 9.695e-05) | 0.013819 ± 6.02246e-05 (W 0.00084417) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009489 ± 3.72872e-05 (W 0.000133065) | 0.013809 ± 4.90951e-05 (W 9.15003e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.02349 ± 5.17397e-05 (W 0.000303602) | 0.036409 ± 0.000191398 (W 0.000373323) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022579 ± 0.00015885 (W 0.000258399) | 0.036349 ± 0.000153461 (W 0.000180417) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.047818 ± 0.000207926 (W 0.000400023) | 0.078978 ± 0.000474426 (W 0.000638687) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.048329 ± 0.00047543 (W 0.000511273) | 0.078928 ± 0.000235139 (W 0.00052025) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.099047 ± 0.00123973 (W 0.00130614) | 0.127977 ± 0.000694294 (W 0.00178635) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.098087 ± 0.000274245 (W 0.000754156) | 0.126866 ± 0.000844595 (W 0.0025103) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.439576 ± 0.000724681 (W 0.00286088) | 0.527763 ± 0.025279 (W 0.018654) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.436337 ± 0.000942897 (W 0.00221285) | 0.529841 ± 0.0232287 (W 0.0256097) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.7886 ± 0.0056268 (W 0.00488338) | 2.89607 ± 0.389395 (W 0.382112) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.79611 ± 0.0223483 (W 0.00614386) | 2.88735 ± 0.410259 (W 0.442693) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.122086 ± 0.000425323 (W 0.000726464) | 0.190644 ± 0.0122592 (W 0.0100156) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.122916 ± 0.000312623 (W 0.000643312) | 0.166685 ± 0.0137009 (W 0.0130981) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 8.74168 ± 0.119065 (W 0.201151) | 9.18464 ± 0.0640633 (W 0.0643539) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 8.65852 ± 0.144844 (W 0.0963402) | 9.11887 ± 1.22342 (W 1.16305) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008449 ± 4.59384e-05 (W 6.78543e-05) | 0.00637 ± 1.1547e-05 (W 0.000663523) | 0.004619 ± 4.3589e-05 (W 3.2912e-05) | 🔴 colmat 1.33× slower than `faer` | 🔴 colmat 1.83× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0098 ± 3.66106e-05 (W 6.26434e-05) | 0.00757 ± 1.73205e-05 (W 4.75416e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030269 ± 5.2915e-05 (W 0.000161152) | 0.026409 ± 0.000147309 (W 5.26897e-05) | 0.023759 ± 0.000732714 (W 0.000382272) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.035068 ± 0.000367628 (W 0.00011619) | 0.029779 ± 0.000845541 (W 8.0282e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060708 ± 0.00052259 (W 0.000351966) | 0.068858 ± 0.000305517 (W 0.000400065) | 0.088968 ± 0.000656499 (W 0.00212136) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108046 ± 0.00111413 (W 0.000715564) | 0.076188 ± 0.000217792 (W 0.00136739) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104417 ± 0.000196723 (W 0.000534165) | 0.138106 ± 0.000992804 (W 0.00134261) | 0.070077 ± 0.000715984 (W 0.000659355) | 🔵 colmat 1.32× faster than `faer` | 🔴 colmat 1.49× slower than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.195854 ± 0.000715407 (W 0.0017195) | 0.148486 ± 0.000453649 (W 0.00178826) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.378977 ± 0.000660452 (W 0.00174769) | 0.692687 ± 0.00683798 (W 0.00521211) | 0.419477 ± 0.00106569 (W 0.0039459) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.794064 ± 0.00469496 (W 0.00191431) | 0.745485 ± 0.00358776 (W 0.00805995) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.43062 ± 0.00526909 (W 0.00180064) | 2.45382 ± 0.00633981 (W 0.0140888) | 1.68196 ± 0.00818858 (W 0.00599208) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.96855 ± 0.00453315 (W 0.00389349) | 2.62689 ± 0.0229033 (W 0.0285391) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.271911 ± 0.000274646 (W 0.00124183) | 0.350509 ± 0.000833547 (W 0.0016852) | 0.350009 ± 0.00198034 (W 0.00151008) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.311001 ± 0.000415632 (W 0.00113804) | 0.386609 ± 0.00295366 (W 0.00127333) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.18454 ± 0.197201 (W 0.0222048) | 7.19928 ± 0.789143 (W 0.0173597) | 5.3457 ± 0.0753867 (W 0.024583) | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.78 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.17928 ± 0.0164759 (W 0.0108365) | 7.2285 ± 0.589181 (W 0.0202039) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.42558 ± 0.00609436 (W 0.00689742) | 4.29258 ± 0.0388321 (W 0.148124) | 5.37706 ± 0.0105531 (W 0.0111423) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 2.98822 ± 0.00280119 (W 0.00706049) | 4.78121 ± 0.0721992 (W 0.0840079) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.087077 ± 0.00303067 (W 0.000331554) | 0.125026 ± 0.000608556 (W 0.00280171) | 0.126416 ± 0.000346858 (W 0.000612487) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.121317 ± 0.000372962 (W 0.000573123) | 0.157315 ± 0.00205257 (W 0.0100173) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01058 ± 0.000128582 (W 5.59848e-05) | 0.009129 ± 4.67654e-05 (W 4.3014e-05) | 0.110156 ± 0.000904775 (W 6.67698e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 10.41× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011899 ± 6.05558e-05 (W 9.81998e-05) | 0.01031 ± 5.50757e-05 (W 4.64457e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.068108 ± 0.000708872 (W 0.000302275) | 0.055768 ± 0.000167154 (W 0.00114205) | 1.82174 ± 0.0027946 (W 0.00470602) | 🔴 colmat 1.22× slower than `faer` | 🔵 colmat 26.75× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071838 ± 0.000410731 (W 0.000306152) | 0.059378 ± 6.65833e-05 (W 0.000113557) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.172374 ± 0.00069888 (W 0.00056009) | 0.173405 ± 0.00055197 (W 0.000912935) | 6.25733 ± 0.0185019 (W 0.0116047) | · | 🔵 colmat 36.30× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.214804 ± 0.000381838 (W 0.00169396) | 0.173884 ± 0.000485695 (W 0.000884261) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.29094 ± 0.00124484 (W 0.00158779) | 0.493674 ± 0.0031114 (W 0.00479542) | 14.9245 ± 0.0753894 (W 0.0113997) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 51.30× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.369518 ± 0.00229003 (W 0.00142334) | 0.491593 ± 0.0065088 (W 0.003023) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.990407 ± 0.0111613 (W 0.00290447) | 3.91122 ± 0.0215123 (W 0.00654482) | 117.663 ± 0.544444 (W 0.0666654) | 🔵 colmat 3.95× faster than `faer` | 🔵 colmat 118.80× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.34782 ± 0.00551811 (W 0.00193673) | 3.83485 ± 0.0111926 (W 0.00978122) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.2845 ± 0.0098888 (W 0.00598449) | 15.5864 ± 0.308325 (W 0.0204486) | 976.416 ± 15.9244 (W 2.68374) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 227.90× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.66355 ± 0.0116179 (W 0.00823492) | 14.6777 ± 0.198258 (W 0.0185157) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.426946 ± 0.00422097 (W 0.00270927) | 1.13412 ± 0.00304619 (W 0.00149225) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.468014 ± 0.00160509 (W 0.00137291) | 1.12148 ± 0.00188194 (W 0.00293781) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.1245 ± 0.119361 (W 0.0137252) | 14.3133 ± 3.60629 (W 0.0425676) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3766 ± 0.0472805 (W 0.0286818) | 13.6051 ± 6.42011 (W 0.050816) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 12.4071 ± 0.165875 (W 0.0189109) | 31.9014 ± 0.145516 (W 0.0710728) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 11.0827 ± 0.0336744 (W 0.0238436) | 31.257 ± 0.366065 (W 0.0534279) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.455986 ± 0.00664677 (W 0.00413278) | 1.53751 ± 0.0456926 (W 0.00656721) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.456115 ± 0.000649385 (W 0.00169017) | 1.49835 ± 0.0067896 (W 0.00551797) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002949 ± 2.85832e-05 (W 1.51658e-05) | 0.003 ± 2.08167e-05 (W 1.3274e-05) | 0.029169 ± 9.50438e-05 (W 5.12835e-05) | · | 🔵 colmat 9.89× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00351 ± 8.96289e-05 (W 3.79763e-05) | 0.00348 ± 2.51661e-05 (W 4.5607e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01562 ± 0.000191312 (W 8.32004e-05) | 0.018459 ± 3.78594e-05 (W 2.60058e-05) | 0.067668 ± 0.000263502 (W 0.00196673) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 4.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01769 ± 0.000245561 (W 0.000127107) | 0.020069 ± 0.000148436 (W 7.86397e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038969 ± 0.000332005 (W 9.01127e-05) | 0.045679 ± 7.72679e-05 (W 0.000362428) | 0.107306 ± 0.00189054 (W 0.00256213) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044359 ± 0.000394969 (W 0.000196039) | 0.050148 ± 0.000133167 (W 0.000589991) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067428 ± 0.000410163 (W 8.45943e-05) | 0.083198 ± 0.000105263 (W 0.000224761) | 0.153724 ± 0.0013816 (W 0.00306179) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.076727 ± 0.000144222 (W 0.000231738) | 0.090268 ± 0.000269679 (W 0.000653908) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.221063 ± 0.00157553 (W 0.00098198) | 0.367018 ± 0.0053173 (W 0.0149814) | 0.396227 ± 0.00297069 (W 0.00291399) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.256641 ± 0.00393379 (W 0.0013624) | 0.394697 ± 0.015179 (W 0.016539) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.737196 ± 0.0172028 (W 0.0020083) | 1.07069 ± 0.020406 (W 0.0112193) | 1.08739 ± 0.0100994 (W 0.0110591) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.998758 ± 0.0021561 (W 0.00250388) | 1.17817 ± 0.00214107 (W 0.00624089) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00089 ± 1.52753e-05 (W 2.88305e-05) | 0.0008 ± 5.7735e-06 (W 1.87083e-05) | 0.00079 ± 5.7735e-06 (W 1.78885e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0021 ± 1e-05 (W 3.49285e-05) | 0.00189 ± 1.52753e-05 (W 2.10998e-05) | 0.00171 ± 2.36714e-05 (W 1.73205e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00373 ± 5.1316e-05 (W 3.34664e-05) | 0.00337 ± 7.23418e-05 (W 2.52428e-05) | 0.002809 ± 2.28108e-05 (W 1.67332e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00586 ± 1.1547e-05 (W 4.34994e-05) | 0.0056 ± 7.91854e-05 (W 3.23141e-05) | 0.00421 ± 2.13776e-05 (W 2.48998e-05) | · | 🔴 colmat 1.39× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.017369 ± 0.000786914 (W 0.000445298) | 0.01559 ± 0.00029506 (W 7.00521e-05) | 0.012609 ± 0.000111505 (W 4.98819e-05) | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.88 of the difference) | 🔴 colmat 1.38× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.056509 ± 0.0020745 (W 0.00158313) | 0.043449 ± 0.000111132 (W 0.000368176) | 0.045548 ± 0.00101033 (W 0.000277354) | 🔴 colmat 1.30× slower than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009199 ± 2.00083e-05 (W 3.88484e-05) | 0.00693 ± 1.95021e-05 (W 5.44445e-05) | 0.00509 ± 3.51188e-05 (W 2.58689e-05) | 🔴 colmat 1.33× slower than `faer` | 🔴 colmat 1.81× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01067 ± 0.000102144 (W 6.27399e-05) | 0.008309 ± 4.14769e-05 (W 2.87785e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032039 ± 8.14453e-05 (W 0.000222868) | 0.028439 ± 8e-05 (W 8.53229e-05) | 0.02266 ± 0.000744021 (W 0.000204647) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.41× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.036119 ± 0.000172434 (W 0.00017782) | 0.030979 ± 8.18535e-05 (W 0.000120786) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061828 ± 0.000321921 (W 0.000265707) | 0.072037 ± 0.000237228 (W 0.000844466) | 0.083018 ± 0.000568463 (W 0.00104373) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.108946 ± 0.000167124 (W 0.00193081) | 0.078168 ± 0.000346367 (W 0.000261649) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.103147 ± 0.000469805 (W 0.000418724) | 0.130546 ± 0.00028688 (W 0.0010283) | 0.069848 ± 0.000236925 (W 0.00057148) | 🔵 colmat 1.27× faster than `faer` | 🔴 colmat 1.48× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.196465 ± 0.00214651 (W 0.0016792) | 0.144026 ± 0.000465464 (W 0.000746459) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.371258 ± 0.00191759 (W 0.00166106) | 0.609623 ± 0.00408028 (W 0.00655305) | 0.32904 ± 0.00199504 (W 0.00287404) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.779705 ± 0.00449906 (W 0.0037638) | 0.65056 ± 0.00607903 (W 0.00921734) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.34953 ± 0.00596989 (W 0.00285653) | 2.15552 ± 0.00998132 (W 0.0135218) | 1.31468 ± 0.0028688 (W 0.0056285) | 🔵 colmat 1.60× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.90604 ± 0.0237575 (W 0.00648728) | 2.49386 ± 0.0135957 (W 0.012502) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01016 ± 0.00020502 (W 4.2417e-05) | 0.036669 ± 0.000231805 (W 0.000449672) | 0.01284 ± 2.88675e-05 (W 4.40034e-05) | 🔵 colmat 3.61× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.053638 ± 0.00111425 (W 7.23754e-05) | 0.163175 ± 0.00207503 (W 0.00199729) | 0.059938 ± 0.00110591 (W 0.000822344) | 🔵 colmat 3.04× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.165285 ± 0.00015019 (W 0.00105812) | 0.317009 ± 0.0026923 (W 0.00284856) | 0.172535 ± 0.000586046 (W 0.000751226) | 🔵 colmat 1.92× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.256302 ± 0.000952234 (W 0.00126256) | 0.482475 ± 0.0065809 (W 0.00360651) | 0.380539 ± 0.00280853 (W 0.00123028) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.830076 ± 0.00138069 (W 0.00251744) | 1.57185 ± 0.007569 (W 0.0074016) | 1.93282 ± 0.0235297 (W 0.0168739) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 2.47133 ± 0.0121751 (W 0.00620622) | 5.08443 ± 0.0112512 (W 0.0317086) | 7.88055 ± 0.169952 (W 0.029422) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.538134 ± 0.00266578 (W 0.00179527) | 0.944942 ± 0.00586979 (W 0.00280582) | 0.851054 ± 0.0140834 (W 0.0025346) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 9.28622 ± 0.225722 (W 0.0179721) | 22.9762 ± 4.00063 (W 0.0821841) | 32.6134 ± 0.143934 (W 0.18177) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.47782 ± 0.0305692 (W 0.00995225) | 7.29064 ± 0.171243 (W 0.28293) | 44.2406 ± 0.113928 (W 0.193774) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 8.08× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.224523 ± 0.000508931 (W 0.00118277) | 0.372 ± 0.00453068 (W 0.0083852) | 1.23166 ± 0.0204584 (W 0.00451427) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 5.49× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02099 ± 0.000148314 (W 4.86035e-05) | 0.057798 ± 0.000199199 (W 0.000649099) | 0.024159 ± 0.000144639 (W 5.62868e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023199 ± 0.000142397 (W 7.1121e-05) | 0.059478 ± 0.000378594 (W 0.000633388) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.094717 ± 0.000453468 (W 0.000404042) | 0.216423 ± 0.000981088 (W 0.00127855) | 0.163815 ± 0.00356974 (W 0.00367179) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.118756 ± 0.00126674 (W 0.000915319) | 0.241362 ± 0.000363882 (W 0.00158259) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.236412 ± 0.000379685 (W 0.00113983) | 0.408136 ± 0.00481022 (W 0.00305033) | 0.335319 ± 0.00110454 (W 0.00386215) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.316939 ± 0.00200393 (W 0.00221762) | 0.486254 ± 0.00300405 (W 0.00472748) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.368728 ± 0.000491549 (W 0.00143829) | 0.636649 ± 0.00175213 (W 0.00481728) | 0.629372 ± 0.00345762 (W 0.00383117) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.517785 ± 0.0041638 (W 0.0025878) | 0.778177 ± 0.000895902 (W 0.00361773) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.16315 ± 0.00332199 (W 0.00247186) | 2.19933 ± 0.00813846 (W 0.00798243) | 2.81841 ± 0.00507864 (W 0.0155724) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.82194 ± 0.0100707 (W 0.00335895) | 2.26965 ± 0.0124917 (W 0.0110499) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.548 ± 0.0145888 (W 0.00830399) | 8.14822 ± 0.123972 (W 0.0809732) | 11.9905 ± 0.061047 (W 0.0303019) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 6.90215 ± 0.0285694 (W 0.0135416) | 8.48659 ± 0.976423 (W 0.073237) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.696229 ± 0.00631731 (W 0.00239687) | 1.19343 ± 0.0116391 (W 0.00857633) | 1.35081 ± 0.0380775 (W 0.0092795) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.10919 ± 0.00403998 (W 0.00127051) | 1.33919 ± 0.180555 (W 0.15345) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 17.3407 ± 0.895311 (W 0.0336301) | 31.375 ± 3.30136 (W 0.249643) | 49.1953 ± 14.708 (W 0.139657) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-aocl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 25.5662 ± 0.335424 (W 0.380303) | 40.1289 ± 2.63983 (W 3.3845) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.74491 ± 0.0559731 (W 0.00826282) | 7.66647 ± 0.265614 (W 0.247554) | 43.3468 ± 0.628948 (W 0.173327) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 7.55× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.25579 ± 0.015388 (W 0.0107617) | 8.8152 ± 0.0445463 (W 1.96301) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.247662 ± 0.000962098 (W 0.000964043) | 0.417316 ± 0.00559296 (W 0.010552) | 1.33164 ± 0.0136356 (W 0.00367376) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 5.38× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.287841 ± 0.00115935 (W 0.00112689) | 0.463966 ± 0.00395082 (W 0.00640424) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050969 ± 0.00018166 (W 5.61534e-05) | 0.106287 ± 0.000226805 (W 0.000844316) | 0.063888 ± 0.000202073 (W 0.00107111) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050389 ± 4.57202e-05 (W 9.88145e-05) | 0.105347 ± 0.000195192 (W 8.69385e-05) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.217633 ± 0.000757914 (W 0.000906497) | 0.411007 ± 0.000712334 (W 0.00125264) | 0.226933 ± 0.00169286 (W 0.000984114) | 🔵 colmat 1.89× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.218273 ± 0.000545924 (W 0.000744591) | 0.410597 ± 0.00109223 (W 0.00147354) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.537962 ± 0.00318277 (W 0.00159479) | 0.970978 ± 0.00142483 (W 0.00140222) | 0.554603 ± 0.00292553 (W 0.00157073) | 🔵 colmat 1.80× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.538753 ± 0.00228444 (W 0.00139109) | 0.976279 ± 0.000227737 (W 0.000704474) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.03058 ± 0.00125212 (W 0.00586549) | 1.93934 ± 0.00455758 (W 0.00559852) | 1.16935 ± 0.0166381 (W 0.00174761) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.03002 ± 0.00176055 (W 0.00652912) | 1.94591 ± 0.00399362 (W 0.00388037) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.79856 ± 0.00718085 (W 0.01224) | 10.3957 ± 0.0853232 (W 0.0158416) | 6.84396 ± 0.0133505 (W 0.0101467) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 4.8004 ± 0.0121491 (W 0.0114085) | 10.5658 ± 0.100504 (W 0.0139186) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 21.3639 ± 0.136926 (W 0.0259664) | 33.3491 ± 0.127463 (W 0.0219216) | 33.4271 ± 0.478354 (W 0.0488319) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 21.4181 ± 0.0410655 (W 0.0436504) | 33.5057 ± 0.0308876 (W 0.146411) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.865384 ± 0.00199438 (W 0.00132213) | 1.44143 ± 0.00351294 (W 0.00459579) | 1.15747 ± 0.00610231 (W 0.00563034) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.873722 ± 0.00226363 (W 0.0019106) | 1.44529 ± 0.00554649 (W 0.00763306) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.9208 ± 0.0325459 (W 0.0245823) | 30.6704 ± 0.123671 (W 0.104201) | 41.5272 ± 5.55358 (W 0.104448) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.9849 ± 0.0238656 (W 0.0421008) | 30.7585 ± 0.224215 (W 0.1309) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 24.5419 ± 0.0714454 (W 0.0651097) | 39.5316 ± 0.117372 (W 0.115451) | 112.53 ± 0.759025 (W 0.286707) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 4.59× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 24.7067 ± 0.0283209 (W 0.0749094) | 39.5288 ± 2.60073 (W 0.153167) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.9237 ± 0.013708 (W 0.00172419) | 1.49842 ± 0.00984336 (W 0.00361493) | 2.30841 ± 0.0389855 (W 0.00621574) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.919531 ± 0.0017675 (W 0.00226106) | 1.49737 ± 0.00976039 (W 0.00703945) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.126146 ± 0.00143524 (W 0.000214895) | 0.153915 ± 0.000155027 (W 0.000834404) | 0.139175 ± 0.000576472 (W 0.000708767) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.125596 ± 0.000442267 (W 0.00103982) | 0.153435 ± 0.000155242 (W 0.000896417) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.437596 ± 0.00332553 (W 0.00218399) | 0.759735 ± 0.00214689 (W 0.00213192) | 0.556333 ± 0.000572049 (W 0.00169404) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.438176 ± 0.00210832 (W 0.00134222) | 0.762656 ± 0.00191733 (W 0.00232589) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.90966 ± 0.00249557 (W 0.00247888) | 1.77348 ± 0.00356821 (W 0.00306926) | 1.33462 ± 0.0126246 (W 0.015676) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.917339 ± 0.0036761 (W 0.00377452) | 1.77645 ± 0.00334718 (W 0.00297035) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.62164 ± 0.00367709 (W 0.00596402) | 2.55404 ± 0.00234819 (W 0.00382058) | 2.32773 ± 0.013865 (W 0.00618164) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.63209 ± 0.00533192 (W 0.0063833) | 2.56421 ± 0.00125553 (W 0.00545178) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.63857 ± 0.0100928 (W 0.0114039) | 13.0601 ± 0.0775644 (W 0.0230812) | 11.3477 ± 0.0129716 (W 0.0155211) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 6.64256 ± 0.0148842 (W 0.0158614) | 13.2049 ± 0.0858707 (W 0.0377042) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 29.8265 ± 0.0787486 (W 0.0404475) | 46.7071 ± 1.20664 (W 0.125628) | 58.2486 ± 0.460023 (W 0.0661355) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 29.9779 ± 0.0251979 (W 0.0350597) | 44.7142 ± 0.757275 (W 0.504163) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.20856 ± 0.00688103 (W 0.00302401) | 2.05426 ± 0.00991375 (W 0.00817673) | 2.394 ± 0.0238428 (W 0.00877698) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.22341 ± 0.00209728 (W 0.00436622) | 2.08154 ± 0.0124793 (W 0.0192973) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 26.3026 ± 0.319124 (W 0.028058) | 46.6082 ± 0.369586 (W 0.247999) | 79.811 ± 0.55089 (W 0.4157) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 26.2262 ± 0.0424952 (W 0.0479219) | 46.6534 ± 0.399832 (W 2.07169) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 34.9557 ± 1.03038 (W 0.0621847) | 55.3869 ± 0.735353 (W 0.268198) | 225.606 ± 5.06455 (W 3.79323) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 6.45× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 35.0364 ± 0.0398771 (W 0.0652598) | 55.8638 ± 0.0579965 (W 1.30129) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.28236 ± 0.00980897 (W 0.00308813) | 2.14562 ± 0.0103377 (W 0.00711887) | 4.86436 ± 0.0803702 (W 0.00502198) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 3.79× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.28935 ± 0.0196738 (W 0.00300418) | 2.18579 ± 0.027397 (W 0.00771833) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052049 ± 6.20511e-05 (W 0.00013102) | 0.093497 ± 0.000242693 (W 0.00101299) | 0.098647 ± 0.000205264 (W 0.000966995) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.052528 ± 0.000219978 (W 9.03504e-05) | 0.094068 ± 0.000230478 (W 0.000838868) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166144 ± 0.000289563 (W 0.00045783) | 0.396727 ± 0.000776834 (W 0.00114755) | 0.429697 ± 0.00259743 (W 0.00184864) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.168334 ± 0.00040862 (W 0.000356577) | 0.398607 ± 0.00153135 (W 0.0025201) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.33134 ± 0.000441622 (W 0.00175138) | 0.930219 ± 0.000411651 (W 0.0015277) | 1.03407 ± 0.0027862 (W 0.00380289) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.333039 ± 0.000589435 (W 0.00177727) | 0.934791 ± 0.000279555 (W 0.00129631) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.544903 ± 0.00355089 (W 0.00253972) | 1.82037 ± 0.00158631 (W 0.00269554) | 1.98144 ± 0.00706302 (W 0.0107621) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 3.64× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.548252 ± 0.00234689 (W 0.00195532) | 1.81577 ± 0.00242537 (W 0.00247077) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.89208 ± 0.00471071 (W 0.00419332) | 6.87405 ± 0.0103937 (W 0.0185476) | 10.6194 ± 0.0484427 (W 0.022999) | 🔵 colmat 3.63× faster than `faer` | 🔵 colmat 5.61× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.90998 ± 0.0021519 (W 0.00185686) | 6.91169 ± 0.00967937 (W 0.0127123) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.42967 ± 0.038151 (W 0.018677) | 22.9852 ± 0.173567 (W 0.0433545) | 70.128 ± 0.684439 (W 0.0990907) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 8.32× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 8.48728 ± 0.00234595 (W 0.026003) | 23.0082 ± 0.0936701 (W 0.085044) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.409667 ± 0.00156543 (W 0.00174173) | - | 1.10512 ± 0.0173607 (W 0.00383104) | - | 🔵 colmat 2.70× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.18875 ± 0.0029941 (W 0.00294178) | - | 5.85778 ± 0.138828 (W 0.00474387) | - | 🔵 colmat 2.68× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.92454 ± 0.0126257 (W 0.00774058) | - | 11.4497 ± 0.0403006 (W 0.0210172) | - | 🔵 colmat 1.93× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3562 ± 0.0170633 (W 0.0198184) | - | 21.3715 ± 0.126272 (W 0.0145984) | - | 🔵 colmat 2.06× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 44.8408 ± 0.0969449 (W 0.0592527) | - | 71.1941 ± 0.286559 (W 0.166907) | - | 🔵 colmat 1.59× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 176.092 ± 0.525787 (W 0.174402) | - | 417.844 ± 1.14893 (W 2.39347) | - | 🔵 colmat 2.37× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00937 ± 2.3094e-05 (W 6.88353e-05) | 0.013729 ± 6.06658e-05 (W 5.70903e-05) | 0.068078 ± 0.000664931 (W 0.000650961) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 7.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00929 ± 9.81495e-05 (W 6.47711e-05) | 0.013769 ± 7.02163e-05 (W 3.63896e-05) | 0.01101 ± 9.25041e-05 (W 4.44781e-05) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.02353 ± 0.000303447 (W 0.000328283) | 0.036828 ± 6.45006e-05 (W 0.000221933) | 0.101576 ± 0.000967688 (W 0.0016696) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 4.32× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.02357 ± 7.508e-05 (W 0.000155326) | 0.036798 ± 0.000161742 (W 0.00014962) | 0.096957 ± 0.00174677 (W 0.00487676) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 4.11× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.046279 ± 0.000390154 (W 0.000305564) | 0.077248 ± 0.000371964 (W 0.000618025) | 0.129485 ± 0.00142446 (W 0.001746) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.046389 ± 0.000675219 (W 0.00040185) | 0.077468 ± 0.000221886 (W 0.000212175) | 0.159634 ± 0.00253502 (W 0.00637119) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.096717 ± 0.000316819 (W 0.000821393) | 0.123967 ± 0.000650723 (W 0.00159654) | 0.352559 ± 0.00356515 (W 0.00213152) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.097727 ± 0.00053799 (W 0.000472431) | 0.123816 ± 0.000155725 (W 0.0011077) | 0.253112 ± 0.00161653 (W 0.00849644) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.431579 ± 0.000689885 (W 0.00296921) | 0.566652 ± 0.0122481 (W 0.0271573) | 2.1221 ± 0.0119245 (W 0.00615544) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 4.92× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.431326 ± 0.000471818 (W 0.00229642) | 0.527071 ± 0.0241848 (W 0.021502) | 0.911027 ± 0.00656987 (W 0.00610704) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.78803 ± 0.0156814 (W 0.0111085) | 2.79197 ± 0.526136 (W 0.508098) | 9.9408 ± 0.0546208 (W 0.0177958) | · | 🔵 colmat 3.57× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.78835 ± 0.00202025 (W 0.0101484) | 3.7057 ± 0.0169697 (W 0.409249) | 4.18299 ± 0.0118909 (W 0.0167162) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.129106 ± 0.00202517 (W 0.0012978) | 0.223653 ± 0.000695054 (W 0.012536) | 0.376618 ± 0.012734 (W 0.0044333) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.133005 ± 0.000850812 (W 0.0010205) | 0.228893 ± 0.0286967 (W 0.0140563) | 0.479145 ± 0.00650103 (W 0.00955991) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 3.60× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 7.73303 ± 0.253397 (W 0.0645422) | 11.3022 ± 2.10399 (W 1.14164) | 13.1749 ± 18.6963 (W 0.069927) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 8.67661 ± 0.463531 (W 0.163432) | 13.6437 ± 2.78452 (W 1.40568) | 42.2132 ± 18.4919 (W 0.728465) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.004209 ± 2.09841e-05 (W 3.42228e-05) | 0.0051 ± 3e-05 (W 3.67859e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00549 ± 2.25167e-05 (W 3.045e-05) | 0.00472 ± 7.71168e-05 (W 9.59333e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01302 ± 4.6188e-05 (W 5.7239e-05) | 0.023529 ± 6.02522e-05 (W 0.000214758) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01731 ± 1.52753e-05 (W 0.000119442) | 0.0172 ± 0.00015885 (W 0.000354473) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.030189 ± 0.000434856 (W 0.000425876) | 0.059168 ± 0.000205994 (W 0.000310656) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036699 ± 0.000153948 (W 0.000313895) | 0.041369 ± 0.000270555 (W 0.000376975) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.047589 ± 0.000803762 (W 0.000336159) | 0.114416 ± 0.000630006 (W 0.00114733) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059948 ± 0.000257747 (W 0.000569315) | 0.075527 ± 0.000259577 (W 0.000668019) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.153335 ± 0.00090372 (W 0.00086927) | 0.984879 ± 0.0101218 (W 0.0162114) | - | 🔵 colmat 6.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.291502 ± 0.00248424 (W 0.00178747) | 0.38068 ± 0.00276377 (W 0.00549895) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.528936 ± 0.0115093 (W 0.00336078) | 4.82944 ± 0.0981284 (W 0.0738608) | - | 🔵 colmat 9.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.1352 ± 0.00664636 (W 0.00393449) | 2.35427 ± 0.21351 (W 0.0781307) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.127596 ± 0.000586353 (W 0.000847617) | 0.549422 ± 0.00288881 (W 0.0071642) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.159815 ± 0.00018735 (W 0.000584748) | 0.199093 ± 0.00084505 (W 0.00373669) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.4712 ± 0.00604596 (W 0.00776092) | 15.9126 ± 0.0715385 (W 0.0335478) | - | 🔵 colmat 10.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.55034 ± 0.0333557 (W 0.02991) | 4.72418 ± 0.0309528 (W 0.0133244) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.669259 ± 0.0248485 (W 0.00629655) | 12.8535 ± 0.6619 (W 2.01902) | - | 🔵 colmat 19.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.9852 ± 0.0508199 (W 0.107727) | 6.72868 ± 0.598822 (W 0.0873121) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.044139 ± 0.000170402 (W 0.000866943) | 0.630579 ± 0.00467406 (W 0.00699017) | - | 🔵 colmat 14.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110996 ± 9.02238e-05 (W 0.0010373) | 0.207733 ± 0.00383983 (W 0.0030256) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00686 ± 5.50757e-05 (W 1.54984e-05) | 0.00549 ± 8.93141e-05 (W 3.01364e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00837 ± 3.59212e-05 (W 5.56085e-05) | 0.00658 ± 0.000166233 (W 9.38254e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.02538 ± 0.000608068 (W 7.77123e-05) | 0.023279 ± 0.000806943 (W 3.09887e-05) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030529 ± 0.000169214 (W 8.12404e-05) | 0.02539 ± 0.000441962 (W 0.00089245) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061768 ± 0.000277128 (W 0.000653858) | 0.055918 ± 0.000657888 (W 3.81471e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071197 ± 0.00056955 (W 0.000375616) | 0.060378 ± 0.000575587 (W 0.0010114) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134477 ± 0.000771797 (W 0.00106945) | 0.122697 ± 0.000239166 (W 0.00075683) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.161415 ± 0.00152388 (W 0.000600848) | 0.132485 ± 0.000128339 (W 0.000236825) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.549393 ± 0.00430806 (W 0.00168228) | 0.876432 ± 0.00109662 (W 0.00998461) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.687598 ± 0.00126665 (W 0.002641) | 0.846073 ± 0.00338154 (W 0.00605493) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.97037 ± 0.00576369 (W 0.00702977) | 6.47222 ± 0.0056292 (W 0.0110503) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.44816 ± 0.00902214 (W 0.0102845) | 6.06087 ± 0.0167008 (W 0.0120253) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.254512 ± 0.000940762 (W 0.00151553) | 0.600811 ± 0.0083559 (W 0.00205085) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.289751 ± 0.00116052 (W 0.00112327) | 0.338199 ± 0.00275752 (W 0.00606511) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.54856 ± 0.0430087 (W 0.0273904) | 16.6704 ± 0.040932 (W 0.0287319) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.60604 ± 0.0275415 (W 0.0526224) | 6.87397 ± 0.0488317 (W 0.0330487) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 2.95977 ± 0.0218865 (W 0.00947968) | 4.70347 ± 0.0444612 (W 0.00992537) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.26349 ± 0.0942605 (W 0.277632) | 15.1353 ± 49.8969 (W 0.0698507) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.185554 ± 0.000661211 (W 0.00160486) | 0.304509 ± 0.000671156 (W 0.00118461) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.372709 ± 0.000994194 (W 0.00163656) | 0.688218 ± 0.00885256 (W 0.00252477) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002349 ± 2.00083e-05 (W 2.30911e-05) | 0.00268 ± 5.50757e-05 (W 1.66193e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00194 ± 2e-05 (W 3.21123e-05) | 0.00172 ± 5.19615e-06 (W 2.97187e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00999 ± 0.000480927 (W 2.59654e-05) | 0.01933 ± 5.07642e-05 (W 1.70382e-05) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00764 ± 0.000558957 (W 4.9962e-05) | 0.00684 ± 3.04467e-05 (W 4.73096e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01785 ± 0.000612569 (W 2.57546e-05) | 0.030539 ± 0.000151438 (W 0.000208974) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014289 ± 0.000647019 (W 5.94584e-05) | 0.017589 ± 0.000454914 (W 0.000338476) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.030719 ± 0.000965971 (W 0.000173781) | 0.057529 ± 0.0014445 (W 0.0282153) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.02604 ± 0.000967965 (W 0.000101446) | 0.031179 ± 0.000224456 (W 0.000465328) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.093227 ± 0.00095268 (W 0.000612968) | 0.217313 ± 0.0244781 (W 0.0311677) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.109157 ± 0.001119 (W 0.00208684) | 0.178824 ± 0.00527862 (W 0.00701032) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.338119 ± 0.0118022 (W 0.00101159) | 0.880382 ± 0.0454295 (W 0.0432763) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.364208 ± 0.0108215 (W 0.00689414) | 0.754296 ± 0.0618941 (W 0.0354782) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00055 ± 1e-05 (W 1.94936e-05) | 0.00046 ± 0 (W 1.78885e-05) | 0.00057 ± 5.7735e-06 (W 2.19089e-05) | 🔴 colmat 1.20× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00107 ± 1.73205e-05 (W 2.34521e-05) | 0.00098 ± 1.52753e-05 (W 2.16795e-05) | 0.00109 ± 5.7735e-06 (W 2.34521e-05) | 🔴 colmat 1.09× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00179 ± 3.4641e-05 (W 2.12132e-05) | 0.00167 ± 2.08167e-05 (W 2.48998e-05) | 0.00161 ± 1.73205e-05 (W 2.62145e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00238 ± 2.08167e-05 (W 2.90551e-05) | 0.0022 ± 1.52753e-05 (W 2.29608e-05) | 0.00218 ± 1.1547e-05 (W 1.94936e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00604 ± 3.21455e-05 (W 4.89306e-05) | 0.00579 ± 5.68624e-05 (W 2.3795e-05) | 0.00467 ± 1.1547e-05 (W 1.30384e-05) | · | 🔴 colmat 1.29× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.015719 ± 5.22526e-05 (W 0.000110106) | 0.01436 ± 0.000123423 (W 0.000173186) | 0.01154 ± 0.000120611 (W 6.18248e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00484 ± 6.02771e-05 (W 3.30333e-05) | 0.00556 ± 2.64575e-05 (W 3.75127e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00657 ± 3.51188e-05 (W 3.80552e-05) | 0.005399 ± 6.50922e-05 (W 8.91471e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01279 ± 0.000112281 (W 4.33278e-05) | 0.023509 ± 0.000230723 (W 0.000219491) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01836 ± 0.000116863 (W 9.47539e-05) | 0.017719 ± 3.84318e-05 (W 0.000126172) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029679 ± 0.000530189 (W 0.000410207) | 0.057298 ± 0.000738214 (W 0.000767509) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037699 ± 0.000182831 (W 8.0201e-05) | 0.039449 ± 0.000175756 (W 0.000342792) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046219 ± 0.000149778 (W 0.000773393) | 0.107417 ± 0.00180793 (W 0.00126242) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062768 ± 0.000217332 (W 0.000371795) | 0.073178 ± 0.000526182 (W 0.000634076) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.154265 ± 2.64575e-05 (W 0.000993357) | 0.705968 ± 0.0116235 (W 0.0105071) | - | 🔵 colmat 4.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.209994 ± 0.000830927 (W 0.00102218) | 0.363878 ± 0.00100027 (W 0.0079587) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.517943 ± 0.00161884 (W 0.00222213) | 3.97244 ± 0.0242456 (W 0.0921821) | - | 🔵 colmat 7.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.781614 ± 0.00724745 (W 0.011915) | 1.97116 ± 0.0624672 (W 0.0770316) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01273 ± 6.5041e-05 (W 7.56128e-05) | 0.031889 ± 0.000421426 (W 0.0013521) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.024019 ± 0.000134946 (W 0.000134727) | 0.159195 ± 0.00874122 (W 0.00293637) | - | 🔵 colmat 6.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.049369 ± 0.000199249 (W 0.000351084) | 0.318489 ± 0.0020461 (W 0.00342385) | - | 🔵 colmat 6.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.088907 ± 0.000401568 (W 0.000350828) | 0.509044 ± 0.00203074 (W 0.0046188) | - | 🔵 colmat 5.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.355109 ± 0.00130251 (W 0.00151554) | 1.75653 ± 0.0169747 (W 0.0112821) | - | 🔵 colmat 4.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.03047 ± 0.0012437 (W 0.00196148) | 7.88104 ± 0.112926 (W 0.0507924) | - | 🔵 colmat 7.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.278041 ± 0.000271048 (W 0.00168501) | 1.45484 ± 0.00865547 (W 0.0313794) | - | 🔵 colmat 5.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.11032 ± 0.0206332 (W 0.00671637) | 33.348 ± 0.0656116 (W 0.14747) | - | 🔵 colmat 10.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.28842 ± 0.242667 (W 0.0142577) | 4.46562 ± 0.151986 (W 0.0447908) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.354258 ± 0.00101002 (W 0.00214289) | 0.468585 ± 0.00180774 (W 0.00308548) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0198 ± 0.000224025 (W 6.31292e-05) | 0.037359 ± 8.62168e-05 (W 0.000337156) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01367 ± 5.95007e-05 (W 0.000106355) | 0.033409 ± 0.000515978 (W 0.000535817) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.048348 ± 0.000232681 (W 0.000926717) | 0.183415 ± 0.00259846 (W 0.00360682) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.047338 ± 0.000226959 (W 0.000181001) | 0.149856 ± 0.0024717 (W 0.00202735) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.102817 ± 0.00057492 (W 0.00116432) | 0.381329 ± 0.00490659 (W 0.00316954) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.100407 ± 0.000500833 (W 0.00095261) | 0.300331 ± 0.00442613 (W 0.00428813) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.183254 ± 0.00168502 (W 0.00197587) | 0.646899 ± 0.00693004 (W 0.00740075) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.189054 ± 0.000302379 (W 0.00100634) | 0.515994 ± 0.0102683 (W 0.00705784) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.460025 ± 0.00162083 (W 0.00205411) | 1.97326 ± 0.00964599 (W 0.00976485) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.640529 ± 0.00238651 (W 0.00250388) | 1.30885 ± 0.0117953 (W 0.00679941) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.47948 ± 0.00752809 (W 0.00323012) | 8.74289 ± 0.105525 (W 0.028554) | - | 🔵 colmat 5.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.27242 ± 0.0104547 (W 0.0057277) | 4.39238 ± 0.21435 (W 0.155975) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.420137 ± 0.00151677 (W 0.0123089) | 1.55111 ± 0.00242384 (W 0.0234825) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.442214 ± 0.0020515 (W 0.00120037) | 0.694199 ± 0.0163951 (W 0.0182952) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.75648 ± 0.00105001 (W 0.00882342) | 35.5234 ± 0.0285484 (W 0.143918) | - | 🔵 colmat 6.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.0095 ± 0.0178388 (W 0.00591832) | 12.2521 ± 0.18028 (W 0.305505) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.36673 ± 1.17925 (W 0.104068) | 4.53178 ± 0.701492 (W 0.0301627) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 3.70409 ± 0.0160971 (W 0.0485707) | 7.94318 ± 1.5963 (W 0.0455599) | - | 🔵 colmat 2.14× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.368879 ± 0.0005995 (W 0.0040894) | 0.497684 ± 0.00369036 (W 0.00557124) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.212933 ± 0.00158576 (W 0.00391987) | 0.363969 ± 0.000822837 (W 0.00383692) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.031559 ± 0.000205264 (W 9.08295e-05) | 0.073287 ± 6.05007e-05 (W 0.000586624) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032159 ± 0.000170978 (W 0.000177178) | 0.073557 ± 0.000450467 (W 0.000163778) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.113896 ± 0.000323353 (W 0.000273674) | 0.266382 ± 0.000873463 (W 0.00112851) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114306 ± 1.76163e-05 (W 0.000422384) | 0.267832 ± 0.000419262 (W 0.00109033) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.255312 ± 0.000529755 (W 0.00163715) | 0.589822 ± 0.000406597 (W 0.00145819) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.255511 ± 0.00126503 (W 0.00100014) | 0.589862 ± 0.00033804 (W 0.00118289) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.474365 ± 0.00108307 (W 0.00163714) | 0.9583 ± 0.00620439 (W 0.00253065) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.476195 ± 0.00117784 (W 0.00118648) | 0.956339 ± 0.00211502 (W 0.00212875) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.0467 ± 0.00675328 (W 0.00716103) | 4.40236 ± 0.00757786 (W 0.00750499) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.04587 ± 0.0100591 (W 0.00598121) | 4.41068 ± 0.0272264 (W 0.00836024) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.11427 ± 0.0127887 (W 0.0114523) | 18.2613 ± 0.0119298 (W 0.00958908) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.19777 ± 0.0355439 (W 0.0146345) | 18.6056 ± 0.158285 (W 0.0138622) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.448276 ± 0.00465313 (W 0.00290931) | 0.892247 ± 0.00505418 (W 0.009793) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.450856 ± 0.00191166 (W 0.00617511) | 0.892043 ± 0.00597253 (W 0.0053132) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.17383 ± 0.0297963 (W 0.025657) | 14.3552 ± 0.0442193 (W 0.0267313) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.15332 ± 0.0247351 (W 0.0110393) | 14.3326 ± 0.0583502 (W 0.118451) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.081 ± 0.0106981 (W 0.0142203) | 12.0741 ± 0.0415723 (W 0.0618309) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.07265 ± 0.0154951 (W 0.00614791) | 12.0942 ± 0.0791315 (W 0.0446299) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.418857 ± 0.00161215 (W 0.00140194) | 0.872871 ± 0.00875755 (W 0.00124612) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.418767 ± 0.0012554 (W 0.00128353) | 0.869932 ± 0.0056878 (W 0.00436427) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.081617 ± 0.000145029 (W 0.000307391) | 0.090777 ± 0.000104403 (W 0.000150161) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082888 ± 0.000510549 (W 0.000350313) | 0.091367 ± 3.51188e-05 (W 0.00132397) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.243331 ± 0.00187441 (W 0.00124326) | 0.364208 ± 0.00697679 (W 0.0020086) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.253132 ± 0.00286289 (W 0.00284405) | 0.365738 ± 0.00487947 (W 0.00173904) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.465764 ± 0.000653433 (W 0.00286928) | 1.03622 ± 0.00145272 (W 0.00288255) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.464834 ± 0.00167874 (W 0.00199065) | 1.03926 ± 0.00200381 (W 0.00214578) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.801425 ± 0.0041281 (W 0.0038153) | 1.30664 ± 0.00347176 (W 0.010825) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.802654 ± 0.0022105 (W 0.00114446) | 1.30874 ± 0.00212543 (W 0.00940196) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.71788 ± 0.0029051 (W 0.00310684) | 5.58955 ± 0.00482653 (W 0.0096112) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.73282 ± 0.00384374 (W 0.00730576) | 5.61902 ± 0.00437903 (W 0.00921717) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 10.4841 ± 0.067632 (W 0.0168538) | 22.4291 ± 0.108652 (W 0.028558) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 10.5662 ± 0.0122591 (W 0.0131409) | 22.5785 ± 0.366163 (W 0.0781686) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.591111 ± 0.000979894 (W 0.00397114) | 1.05794 ± 0.00986711 (W 0.00229776) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.595498 ± 0.00181447 (W 0.00326437) | 1.06066 ± 0.00295067 (W 0.00480445) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.38553 ± 0.0193453 (W 0.0215979) | 17.7054 ± 0.0172538 (W 0.0912734) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.56974 ± 0.0137174 (W 0.0244631) | 17.6823 ± 0.270272 (W 0.0585661) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.34782 ± 0.0188954 (W 0.0120825) | 15.9544 ± 0.0409177 (W 0.0545595) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 7.50199 ± 0.0066087 (W 0.0262079) | 15.952 ± 0.0691446 (W 0.0431214) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.559523 ± 0.00146311 (W 0.00181052) | 1.05219 ± 0.00678771 (W 0.00960369) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.563293 ± 0.00484601 (W 0.00157392) | 1.059 ± 0.00613183 (W 0.0139197) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.038149 ± 0.00023516 (W 0.000124142) | 0.057988 ± 0.000110151 (W 0.000116885) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038779 ± 0.00020576 (W 0.000212568) | 0.058558 ± 0.000204696 (W 0.000175881) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103407 ± 0.00053963 (W 0.000257508) | 0.218002 ± 0.00100924 (W 0.000964069) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103817 ± 0.000501687 (W 0.000672007) | 0.220182 ± 0.00028034 (W 0.00095395) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.212343 ± 0.000865043 (W 0.00115185) | 0.513444 ± 0.00271789 (W 0.00268577) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.213363 ± 0.000448692 (W 0.000959093) | 0.512821 ± 0.00125269 (W 0.00176383) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.3353 ± 0.00263067 (W 0.0011614) | 1.01242 ± 0.00321039 (W 0.00259692) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.335799 ± 0.000944705 (W 0.00136991) | 1.01613 ± 0.00464558 (W 0.00320617) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.07831 ± 0.00271041 (W 0.0039388) | 2.78089 ± 0.00955536 (W 0.0153147) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.08076 ± 0.0010222 (W 0.00197742) | 2.78758 ± 0.00830667 (W 0.0130397) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.72561 ± 0.00495186 (W 0.00793241) | 9.26916 ± 0.0938943 (W 0.032554) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.69247 ± 0.00700644 (W 0.010024) | 9.27637 ± 0.0477431 (W 0.0291767) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00434 ± 3.78594e-05 (W 0.000154984) | 0.004 ± 1.73205e-05 (W 4.74342e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00425 ± 8.45399e-05 (W 0.000210986) | 0.00399 ± 1.1547e-05 (W 3.70135e-05) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01011 ± 0.000150932 (W 0.000366292) | 0.018359 ± 0.000297081 (W 0.000838099) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.010749 ± 0.000384275 (W 0.000505547) | 0.01751 ± 0.000398221 (W 0.000734603) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01676 ± 0.000199575 (W 0.000551011) | 0.028889 ± 0.000476235 (W 0.000654889) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01684 ± 0.000146289 (W 0.000421749) | 0.028179 ± 0.000468935 (W 0.000534107) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.025969 ± 0.000175024 (W 0.000562932) | 0.043019 ± 0.00032078 (W 0.00120338) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.023789 ± 0.0004918 (W 0.000664319) | 0.042829 ± 0.00066252 (W 0.00129309) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.088068 ± 0.00157016 (W 0.00137977) | 0.175425 ± 0.00306357 (W 0.00602303) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.090817 ± 0.00079782 (W 0.000890915) | 0.169325 ± 0.00314325 (W 0.00849174) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.479434 ± 0.00485613 (W 0.00316154) | 0.65329 ± 0.0444808 (W 0.0697347) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.481365 ± 0.00209654 (W 0.00343423) | 0.701968 ± 0.0136213 (W 0.0567737) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.047439 ± 0.000470553 (W 0.00112788) | 0.052648 ± 0.000249433 (W 0.00156052) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048208 ± 0.00136586 (W 0.0018304) | 0.052328 ± 0.000367351 (W 0.00177934) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 0.946131 ± 0.00115367 (W 0.002258) | 1.32532 ± 0.0957468 (W 0.0906317) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.94292 ± 0.00962439 (W 0.00198858) | 1.33546 ± 0.00748238 (W 0.0958006) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.003299 ± 3.5171e-05 (W 3.89127e-05) | 0.00362 ± 3.51188e-05 (W 1.30384e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004219 ± 4.3589e-05 (W 5.18479e-05) | 0.00452 ± 5.50757e-05 (W 4.39795e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011479 ± 9.46942e-05 (W 9.90167e-05) | 0.014179 ± 0.000162194 (W 0.000221394) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013039 ± 4.38216e-05 (W 0.000145624) | 0.016499 ± 0.00024 (W 0.000217475) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023569 ± 3.84318e-05 (W 0.000207938) | 0.035229 ± 0.000352326 (W 0.000559446) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026779 ± 0.00018037 (W 0.000271901) | 0.038758 ± 0.000435006 (W 0.000446277) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039299 ± 0.00101246 (W 0.000438315) | 0.064038 ± 0.000378065 (W 0.000814184) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043889 ± 0.000332916 (W 0.000342998) | 0.071038 ± 0.000756829 (W 0.000685602) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.125957 ± 0.00116961 (W 0.00101806) | 0.291402 ± 0.00478212 (W 0.00938975) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.221234 ± 0.00086513 (W 0.00208395) | 0.31201 ± 0.00160275 (W 0.00682235) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.455005 ± 0.00110997 (W 0.00262858) | 1.1996 ± 0.0108739 (W 0.0185623) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.849667 ± 0.00473217 (W 0.0032286) | 1.28682 ± 0.0106151 (W 0.0674339) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086747 ± 0.000370405 (W 0.000587393) | 0.157235 ± 0.00107126 (W 0.00163396) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094667 ± 0.000111505 (W 0.000918188) | 0.166525 ± 0.000186602 (W 0.00127976) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.12955 ± 0.00576878 (W 0.00170989) | 2.38756 ± 0.00279975 (W 0.0190258) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28162 ± 0.00324189 (W 0.00211002) | 2.53268 ± 0.0127992 (W 0.00931147) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.58253 ± 0.000992589 (W 0.00129045) | 1.09357 ± 0.0107394 (W 0.0302179) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.686017 ± 0.00778166 (W 0.0018269) | 1.28602 ± 0.0412193 (W 0.0407819) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.034618 ± 4.50592e-05 (W 0.000217104) | 0.062048 ± 0.00177835 (W 0.00405568) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043728 ± 0.000529859 (W 0.000801799) | 0.071068 ± 0.00041772 (W 0.00618601) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0064 ± 5.7735e-06 (W 3.09386e-05) | 0.00542 ± 9.53939e-05 (W 3.92454e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007219 ± 3.50761e-05 (W 4.97614e-05) | 0.006469 ± 0.000242693 (W 5.83541e-05) | - | 🔴 colmat 1.12× slower than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.024359 ± 0.000191364 (W 4.01285e-05) | 0.022389 ± 0.000381182 (W 5.38451e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025929 ± 7e-05 (W 5.41295e-05) | 0.024169 ± 0.000391195 (W 5.82941e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059938 ± 0.000654243 (W 0.000767743) | 0.055758 ± 0.000140119 (W 5.31037e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.062008 ± 8.0829e-05 (W 0.000194389) | 0.058508 ± 0.000482753 (W 0.00105942) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137776 ± 0.00178961 (W 0.00077855) | 0.122227 ± 0.000410147 (W 0.00122152) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.142126 ± 0.000973396 (W 0.00117912) | 0.127717 ± 0.000495651 (W 0.00100276) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.556235 ± 0.00277205 (W 0.00224477) | 0.823803 ± 0.00655648 (W 0.00324109) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.62132 ± 0.0127509 (W 0.00155219) | 0.776295 ± 0.00067414 (W 0.00329024) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.88207 ± 0.0057558 (W 0.00411705) | 5.52859 ± 0.0275933 (W 0.0117316) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.14815 ± 0.00265852 (W 0.00627528) | 5.4045 ± 0.0140114 (W 0.0142905) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.216842 ± 0.000983872 (W 0.00148656) | 0.31775 ± 0.00153483 (W 0.001775) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.221513 ± 0.000773714 (W 0.00148574) | 0.30291 ± 0.000329136 (W 0.00128659) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.40602 ± 0.0133623 (W 0.023796) | 4.7031 ± 0.0622282 (W 0.00697106) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.36006 ± 0.00300718 (W 0.00472929) | 4.61109 ± 0.198036 (W 0.00830572) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.20723 ± 0.00542864 (W 0.00461799) | 9.92168 ± 0.0335993 (W 0.0218863) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.9705 ± 0.11346 (W 0.00356152) | 9.80619 ± 0.0238807 (W 0.031117) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.31362 ± 0.0449218 (W 0.00131989) | 0.549101 ± 0.00304032 (W 0.00253809) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30496 ± 0.00250123 (W 0.00136452) | 0.547533 ± 0.00346742 (W 0.00379533) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00149 ± 0.000103923 (W 1.30384e-05) | 0.0013 ± 2.08167e-05 (W 1.80056e-05) | - | 🔴 colmat 1.15× slower than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.001919 ± 8.69502e-05 (W 2.95669e-05) | 0.00166 ± 0 (W 3.43511e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00649 ± 0.000546717 (W 8.61394e-06) | 0.00573 ± 1.52753e-05 (W 2.1312e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007699 ± 0.000516175 (W 2.96513e-05) | 0.00665 ± 0.000159478 (W 4.54445e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.012049 ± 0.00060985 (W 3.56413e-05) | 0.014899 ± 0.0002655 (W 0.000240146) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014719 ± 0.000646429 (W 5.78126e-05) | 0.01729 ± 7.93725e-05 (W 0.000297779) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019709 ± 0.00118065 (W 7.26519e-05) | 0.02575 ± 0.000217279 (W 0.000397792) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.024869 ± 0.00107578 (W 9.37561e-05) | 0.029889 ± 0.000467047 (W 0.000833954) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.066488 ± 0.00020306 (W 0.000540602) | 0.143615 ± 0.00222091 (W 0.00478886) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.084618 ± 0.000351962 (W 0.000244629) | 0.157395 ± 0.000826458 (W 0.00287127) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.204424 ± 0.00178952 (W 0.00135011) | 0.466906 ± 0.048512 (W 0.0482964) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.270232 ± 0.00521405 (W 0.000874346) | 0.538213 ± 0.0414449 (W 0.0349953) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 6.08276e-06 (W 2.44949e-05) | 0.0005 ± 5.7735e-06 (W 1.92354e-05) | 0.00051 ± 1e-05 (W 2.34521e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00122 ± 5.7735e-06 (W 2.38747e-05) | 0.00112 ± 5.7735e-06 (W 1.67332e-05) | 0.00091 ± 5.7735e-06 (W 2.77489e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.34× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00199 ± 1.52753e-05 (W 2.29608e-05) | 0.00181 ± 1.52753e-05 (W 2.04939e-05) | 0.00133 ± 0 (W 2.79285e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.50× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00275 ± 2.08167e-05 (W 3.10838e-05) | 0.002569 ± 1.12694e-05 (W 2.28035e-05) | 0.00184 ± 0 (W 1.92354e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.49× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00688 ± 2.3094e-05 (W 2.75536e-05) | 0.00656 ± 2.08167e-05 (W 3.61552e-05) | 0.00386 ± 1.52753e-05 (W 2.35627e-05) | · | 🔴 colmat 1.78× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01911 ± 0.000220659 (W 0.00012405) | 0.01882 ± 0.000220334 (W 0.000240492) | 0.01019 ± 0.000186815 (W 6.13694e-05) | · | 🔴 colmat 1.88× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00411 ± 1.1547e-05 (W 3.22211e-05) | 0.00399 ± 1e-05 (W 2.86356e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00522 ± 2.46374e-05 (W 3.36184e-05) | 0.005 ± 1.1547e-05 (W 3.74166e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01218 ± 0.000107858 (W 5.83635e-05) | 0.014769 ± 1.78979e-05 (W 0.000348161) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01377 ± 5.7735e-06 (W 6.78181e-05) | 0.01691 ± 7.62911e-05 (W 0.000233714) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024889 ± 0.00011 (W 0.000185152) | 0.033939 ± 8.1304e-05 (W 0.000619944) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027659 ± 0.000285365 (W 0.000232283) | 0.037668 ± 0.000248154 (W 0.00039076) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040179 ± 0.000981528 (W 0.000224649) | 0.061278 ± 0.000177858 (W 0.000587324) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044568 ± 0.000576541 (W 0.000294497) | 0.067108 ± 0.00080206 (W 0.0010489) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.127786 ± 0.000937412 (W 0.000814085) | 0.273752 ± 0.00168784 (W 0.00652356) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.220433 ± 0.00136782 (W 0.00808572) | 0.297801 ± 0.00600359 (W 0.0085735) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.422937 ± 0.00169255 (W 0.00272915) | 1.11423 ± 0.0100692 (W 0.0604034) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.848373 ± 0.00205007 (W 0.00250209) | 1.31761 ± 0.0570316 (W 0.0633321) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00575 ± 4.04145e-05 (W 5.29547e-05) | 0.025599 ± 0.000474798 (W 0.000413971) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01898 ± 3.99625e-05 (W 0.00032346) | 0.125146 ± 0.00194856 (W 0.00156168) | - | 🔵 colmat 6.59× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042568 ± 9.50281e-05 (W 0.000413373) | 0.237302 ± 0.000250919 (W 0.00203489) | - | 🔵 colmat 5.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.079738 ± 0.000740959 (W 0.000379044) | 0.365589 ± 0.000804691 (W 0.00242742) | - | 🔵 colmat 4.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.32622 ± 0.000773046 (W 0.00165829) | 0.968909 ± 0.0186619 (W 0.0055477) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 0.93215 ± 0.00199407 (W 0.00190767) | 2.63388 ± 0.00920747 (W 0.00893014) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.235623 ± 0.000811335 (W 0.00120696) | 0.546402 ± 0.00288223 (W 0.00399089) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 2.82337 ± 0.00420429 (W 0.00681003) | 7.50995 ± 0.010285 (W 0.0258899) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.19302 ± 0.00329756 (W 0.00310681) | 2.1819 ± 0.0227661 (W 0.0334255) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.082427 ± 0.000135746 (W 0.000951677) | 0.182734 ± 0.00289572 (W 0.00210878) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01112 ± 0.000136137 (W 0.000138254) | 0.031489 ± 0.000590254 (W 0.00054601) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01289 ± 0.000189297 (W 0.00015724) | 0.033409 ± 0.000793221 (W 0.000275962) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.040069 ± 7.54983e-05 (W 0.000419019) | 0.143175 ± 0.00270988 (W 0.00190543) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.043089 ± 0.000205994 (W 0.000169966) | 0.147515 ± 0.0020807 (W 0.00150568) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.085957 ± 0.000287112 (W 0.000602229) | 0.291311 ± 0.000461422 (W 0.00280354) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.090537 ± 0.000511123 (W 0.000384065) | 0.297811 ± 0.00182654 (W 0.00139752) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.148126 ± 0.000871021 (W 0.000694296) | 0.488034 ± 0.00374995 (W 0.0093962) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.172605 ± 0.00106814 (W 0.00164355) | 0.495094 ± 0.00834806 (W 0.0031879) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.420786 ± 0.00152289 (W 0.00137431) | 1.21412 ± 0.0191318 (W 0.00838112) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.573232 ± 0.00416773 (W 0.00263245) | 1.24578 ± 0.0165304 (W 0.0048658) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.33728 ± 0.00679887 (W 0.00238914) | 3.48766 ± 0.0156713 (W 0.0113623) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 1.97948 ± 0.00238723 (W 0.00344185) | 3.6259 ± 0.0192309 (W 0.0860804) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.278991 ± 0.00097854 (W 0.00148972) | 0.617097 ± 0.00528347 (W 0.00332999) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.375728 ± 0.00162883 (W 0.00221568) | 0.63335 ± 0.0066725 (W 0.0142694) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.29165 ± 0.0493886 (W 0.0146029) | 9.68593 ± 0.0338432 (W 0.0203815) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 5.90756 ± 0.017909 (W 0.0141768) | 9.87514 ± 0.246372 (W 0.247058) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.28043 ± 0.00447933 (W 0.00159006) | 2.37347 ± 0.0302412 (W 0.0681498) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.43578 ± 0.00750097 (W 0.00656801) | 2.59048 ± 0.00659215 (W 0.044423) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.094397 ± 0.00020108 (W 0.0003247) | 0.203883 ± 0.00117643 (W 0.00176058) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.145685 ± 0.00106127 (W 0.00360431) | 0.219103 ± 0.00258093 (W 0.00364954) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032559 ± 0.000188237 (W 5.89915e-05) | 0.072958 ± 8.97051e-05 (W 8.06058e-05) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032919 ± 0.000105357 (W 0.000116404) | 0.073048 ± 0.000210792 (W 0.000627326) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115796 ± 0.000119304 (W 0.000461499) | 0.268051 ± 0.00118522 (W 0.000861083) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115017 ± 0.00105861 (W 0.000356197) | 0.267192 ± 0.000859649 (W 0.00106566) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.259191 ± 0.000822658 (W 0.00067006) | 0.57793 ± 0.000570264 (W 0.00158494) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.259061 ± 0.000831252 (W 0.000832612) | 0.57838 ± 0.00039694 (W 0.00144957) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.471265 ± 0.000300888 (W 0.00157758) | 0.934461 ± 0.00268597 (W 0.00377371) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.470915 ± 0.000715705 (W 0.00167337) | 0.93433 ± 0.00728062 (W 0.00108605) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.96933 ± 0.00379611 (W 0.006688) | 4.29165 ± 0.00101411 (W 0.00529924) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.96939 ± 0.00516668 (W 0.0071674) | 4.29909 ± 0.00649853 (W 0.0069696) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.54358 ± 0.0186563 (W 0.00760576) | 17.6812 ± 0.0490715 (W 0.0182961) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.52961 ± 0.0215841 (W 0.00728364) | 17.7181 ± 0.0398295 (W 0.0299953) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.420194 ± 0.00162929 (W 0.00160194) | 0.862688 ± 0.00732451 (W 0.00652402) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.421957 ± 0.000378897 (W 0.00131318) | 0.868284 ± 0.0103487 (W 0.00766402) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.01313 ± 0.0111927 (W 0.00542408) | 12.1403 ± 0.0593718 (W 0.0465364) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.01736 ± 0.00935469 (W 0.00571413) | 12.1169 ± 0.0393809 (W 0.0327452) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.07934 ± 0.0199222 (W 0.0193733) | 14.3504 ± 0.0112754 (W 0.0546283) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.55615 ± 0.269271 (W 0.429253) | 14.4119 ± 0.0528215 (W 0.0221041) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.449215 ± 0.00209003 (W 0.00240659) | 0.899411 ± 0.00489245 (W 0.00428638) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.447795 ± 0.0033943 (W 0.00355373) | 0.895353 ± 0.00180174 (W 0.00370065) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085567 ± 0.000906789 (W 0.000800957) | 0.097177 ± 0.00116715 (W 0.000185785) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.087827 ± 0.00174589 (W 0.000288665) | 0.097487 ± 0.000145029 (W 0.000204402) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.240653 ± 0.000942147 (W 0.00114035) | 0.364879 ± 0.00103976 (W 0.00164116) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.253532 ± 0.00279072 (W 0.00143206) | 0.363179 ± 0.000731963 (W 0.00263736) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.467925 ± 0.00225086 (W 0.00124682) | 1.03596 ± 0.00513439 (W 0.00380754) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.471125 ± 0.000817193 (W 0.00219652) | 1.03832 ± 0.00219014 (W 0.00484332) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.798884 ± 0.00432871 (W 0.00178692) | 1.30352 ± 0.00562965 (W 0.0108876) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.801314 ± 0.000973259 (W 0.00170187) | 1.31304 ± 0.00412504 (W 0.0065424) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.67022 ± 0.000850859 (W 0.00602704) | 5.59677 ± 0.0104315 (W 0.0204485) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.67089 ± 0.00171751 (W 0.00635134) | 5.62727 ± 0.0033866 (W 0.00612355) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 9.86387 ± 0.0411028 (W 0.0112438) | 21.853 ± 0.0186595 (W 0.0271091) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 9.90897 ± 0.0412089 (W 0.0177842) | 21.9164 ± 0.106189 (W 0.0593624) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.564819 ± 0.00267288 (W 0.00220962) | 1.06747 ± 0.00346296 (W 0.0107495) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.568602 ± 0.000955995 (W 0.0018775) | 1.0702 ± 0.00830563 (W 0.0150819) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 7.3635 ± 0.00532454 (W 0.00772672) | 15.964 ± 0.0971271 (W 0.0698852) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 7.53638 ± 0.035889 (W 0.0100373) | 15.998 ± 0.123341 (W 0.0464667) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.36099 ± 0.0226685 (W 0.00964026) | 17.6691 ± 0.038372 (W 0.0310972) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.54864 ± 0.00868115 (W 0.0143239) | 17.7339 ± 0.188202 (W 0.0419155) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.589691 ± 0.0030422 (W 0.00423343) | 1.04771 ± 0.00858104 (W 0.00416497) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.598301 ± 0.0038005 (W 0.00305481) | 1.05359 ± 0.00771348 (W 0.00690664) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.038099 ± 0.000425277 (W 9.80525e-05) | 0.057709 ± 6.32218e-05 (W 0.000107331) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038499 ± 0.000188237 (W 0.000293125) | 0.058278 ± 0.000166103 (W 0.000162469) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102376 ± 5.67186e-05 (W 0.000222956) | 0.217912 ± 0.000272012 (W 0.00107676) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.102496 ± 0.00050326 (W 0.000187281) | 0.220583 ± 0.000305511 (W 0.000878749) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.212622 ± 0.000830767 (W 0.00131454) | 0.512173 ± 0.00118104 (W 0.00302343) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.213253 ± 0.000675747 (W 0.00162864) | 0.512464 ± 0.000602226 (W 0.00315231) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.33782 ± 0.000892185 (W 0.000898579) | 1.01112 ± 0.00239194 (W 0.00315056) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.34032 ± 0.00139028 (W 0.00154549) | 1.01747 ± 0.0055803 (W 0.007507) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.05789 ± 0.000729908 (W 0.0032644) | 2.76526 ± 0.0027373 (W 0.0120579) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.0656 ± 0.00541655 (W 0.00188699) | 2.76018 ± 0.0176438 (W 0.00847275) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.60378 ± 0.0293054 (W 0.00657645) | 9.02866 ± 0.0153587 (W 0.0295053) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.57857 ± 0.0203679 (W 0.00856511) | 9.05707 ± 0.0521335 (W 0.0308387) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00429 ± 3.05505e-05 (W 7.33975e-05) | 0.00443 ± 6.08276e-06 (W 2.91548e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0042 ± 3.60555e-05 (W 5.30396e-05) | 0.00447 ± 1.76163e-05 (W 4.85201e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.008829 ± 1.57162e-05 (W 0.000109088) | 0.017179 ± 0.000350172 (W 0.00116882) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00905 ± 0.000103184 (W 0.000239498) | 0.016759 ± 0.00042004 (W 0.000724371) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01388 ± 0.000118196 (W 0.000216199) | 0.02599 ± 0.000170001 (W 0.000758703) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.014049 ± 3.25115e-05 (W 0.000168536) | 0.025529 ± 0.000381576 (W 0.00144068) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.02272 ± 0.000195577 (W 0.000347401) | 0.043908 ± 0.000543001 (W 0.000904117) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.022159 ± 0.000220878 (W 0.000585535) | 0.044299 ± 0.000480902 (W 0.000722083) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.091317 ± 0.00142923 (W 0.00107405) | 0.188615 ± 0.00259006 (W 0.00748341) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.092687 ± 0.000582323 (W 0.00050067) | 0.182514 ± 0.0100663 (W 0.00822357) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.502154 ± 0.00212043 (W 0.00265962) | 0.690261 ± 0.038152 (W 0.060542) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.502194 ± 0.000877566 (W 0.00287886) | 0.691508 ± 0.0518289 (W 0.0529092) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.040618 ± 0.000335515 (W 0.000343996) | 0.061509 ± 0.00124817 (W 0.00162132) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.040398 ± 0.000566645 (W 0.000544395) | 0.062318 ± 0.00137827 (W 0.00111751) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 0.94011 ± 0.0213824 (W 0.00184355) | 1.59966 ± 0.157134 (W 0.146808) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.940312 ± 0.00729188 (W 0.00363521) | 1.93552 ± 0.0517566 (W 0.141066) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00719 ± 6.08276e-05 (W 3.2912e-05) | 0.00673 ± 1.52753e-05 (W 1.81466e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008589 ± 4.53909e-05 (W 7.34997e-05) | 0.00645 ± 4.20357e-05 (W 3.08577e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029039 ± 0.00042501 (W 0.000653752) | 0.030249 ± 0.000345987 (W 0.000185957) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028949 ± 3.60555e-05 (W 0.000163615) | 0.025739 ± 6.9282e-05 (W 0.000743203) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061698 ± 0.000832503 (W 0.000918753) | 0.073188 ± 0.000202978 (W 0.00062253) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.066427 ± 0.000191068 (W 0.000183657) | 0.063228 ± 0.00011 (W 0.000758103) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.101688 ± 0.000442505 (W 0.000761042) | 0.196864 ± 0.00378422 (W 0.00267358) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.128396 ± 0.000251595 (W 0.00171087) | 0.116647 ± 0.000623915 (W 0.00152069) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.31617 ± 0.00115563 (W 0.00165495) | 1.52464 ± 0.0159526 (W 0.0187903) | - | 🔵 colmat 4.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.541952 ± 0.00195645 (W 0.00334974) | 0.567742 ± 0.0128384 (W 0.0139437) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.16089 ± 0.00182676 (W 0.00340762) | 8.46051 ± 0.0437525 (W 0.148389) | - | 🔵 colmat 7.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.17088 ± 0.00455854 (W 0.00387665) | 3.89528 ± 0.0184863 (W 0.0363432) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.283421 ± 0.000645058 (W 0.00125464) | 0.63737 ± 0.00511862 (W 0.00502739) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31755 ± 0.00160388 (W 0.00127343) | 0.31424 ± 0.00421157 (W 0.00252692) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.10125 ± 0.0109379 (W 0.00498158) | 21.1211 ± 0.025489 (W 0.061926) | - | 🔵 colmat 5.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.71243 ± 0.0302935 (W 0.0161318) | 8.31538 ± 0.00924667 (W 0.0279312) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.59938 ± 0.00372552 (W 0.00283593) | 21.2281 ± 0.805716 (W 3.23698) | - | 🔵 colmat 13.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.37522 ± 0.0209495 (W 0.0237681) | 8.41055 ± 16.9558 (W 0.163412) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.087527 ± 0.000790759 (W 0.00130389) | 0.701308 ± 0.00640458 (W 0.00758387) | - | 🔵 colmat 8.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.148576 ± 0.000791846 (W 0.000684752) | 0.270251 ± 0.011149 (W 0.00349885) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00824 ± 4.50925e-05 (W 3.32896e-05) | 0.00716 ± 5.25389e-05 (W 3.26849e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010779 ± 0.000110123 (W 5.65712e-05) | 0.00815 ± 2.08167e-05 (W 2.98195e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037189 ± 0.000160416 (W 0.000772655) | 0.034748 ± 5.00033e-05 (W 0.000825338) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044929 ± 0.000294347 (W 8.73974e-05) | 0.037909 ± 7.37111e-05 (W 6.68596e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.114947 ± 0.000451392 (W 0.00094983) | 0.099807 ± 0.000146186 (W 0.000209552) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.140486 ± 0.000379566 (W 0.000470818) | 0.108617 ± 0.0001249 (W 0.0015103) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.211294 ± 0.00237476 (W 0.000925582) | 0.234183 ± 0.00110729 (W 0.00165536) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.240383 ± 0.0013683 (W 0.00159868) | 0.252713 ± 0.000690367 (W 0.00150974) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.795675 ± 0.00278908 (W 0.00178336) | 2.26409 ± 0.00796382 (W 0.0124329) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.02678 ± 0.00501024 (W 0.00204303) | 2.17384 ± 0.0200156 (W 0.00757818) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.87667 ± 0.010044 (W 0.00451417) | 12.0998 ± 0.0421394 (W 0.00850508) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.8145 ± 0.0116195 (W 0.0058917) | 12.2597 ± 0.0179258 (W 0.00871731) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.389228 ± 0.000254775 (W 0.00160708) | 0.887053 ± 0.00149894 (W 0.00321063) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.431016 ± 0.00457587 (W 0.00168825) | 0.670019 ± 0.00198913 (W 0.00259359) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.98719 ± 0.0100076 (W 0.0096886) | 27.6859 ± 0.0286968 (W 0.0363583) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.50449 ± 0.0259855 (W 0.025606) | 11.8906 ± 0.0485778 (W 0.0135406) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.32148 ± 0.0313109 (W 0.0196612) | 7.68426 ± 0.0626626 (W 0.0125435) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.52828 ± 0.0173461 (W 0.0346132) | 35.45 ± 19.33 (W 0.681282) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.253022 ± 0.00198913 (W 0.00149091) | 0.573632 ± 0.000669595 (W 0.00172877) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.464344 ± 0.00202011 (W 0.00213077) | 0.960369 ± 0.0121569 (W 0.00269324) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00854 ± 1.57162e-05 (W 3.70297e-05) | 0.00599 ± 2.02567e-05 (W 1.747e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00809 ± 2.08167e-05 (W 3.43511e-05) | 0.008049 ± 2.51064e-05 (W 2.87785e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047109 ± 0.000135242 (W 0.000163314) | 0.046209 ± 2.85832e-05 (W 3.3752e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044658 ± 9.09414e-05 (W 0.00073243) | 0.044539 ± 5.83124e-05 (W 0.000122614) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070928 ± 0.000119876 (W 0.000145173) | 0.072187 ± 0.000257896 (W 0.000276504) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068338 ± 4.3589e-05 (W 0.000141411) | 0.072387 ± 0.000248308 (W 0.000249821) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122157 ± 0.000315167 (W 0.000166344) | 0.131766 ± 0.00413723 (W 0.108437) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.121086 ± 8.83195e-05 (W 0.00130305) | 0.128066 ± 0.000219933 (W 0.00109889) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.356768 ± 0.00155142 (W 0.00151409) | 0.798025 ± 0.0961002 (W 0.112062) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.3412 ± 0.000762962 (W 0.00132163) | 0.422086 ± 0.00250791 (W 0.00265146) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.964779 ± 0.00243346 (W 0.00163824) | 1.82221 ± 0.109257 (W 0.0830385) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.993759 ± 0.00126048 (W 0.00172985) | 1.86653 ± 0.00304116 (W 0.0272632) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00076 ± 1.52753e-05 (W 2.16795e-05) | 0.00062 ± 1.1547e-05 (W 2.38747e-05) | 0.00094 ± 0 (W 1.92354e-05) | 🔴 colmat 1.23× slower than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0017 ± 1.52753e-05 (W 1.73205e-05) | 0.00144 ± 1.1547e-05 (W 2.16795e-05) | 0.00187 ± 1.52753e-05 (W 2.23607e-05) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00293 ± 1.52753e-05 (W 2.60768e-05) | 0.00254 ± 5.7735e-06 (W 2.07364e-05) | 0.00287 ± 5.7735e-06 (W 1.78885e-05) | 🔴 colmat 1.15× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0042 ± 2.64575e-05 (W 2.70185e-05) | 0.00366 ± 3.21455e-05 (W 3.04828e-05) | 0.00403 ± 5.7735e-06 (W 1.54337e-05) | 🔴 colmat 1.15× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010689 ± 7.59408e-05 (W 6.92337e-05) | 0.01019 ± 0.000161658 (W 5.26327e-05) | 0.00959 ± 3.05014e-05 (W 3.50614e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02634 ± 0.000214795 (W 0.000140178) | 0.024279 ± 0.000305341 (W 0.000110359) | 0.028949 ± 0.000177371 (W 0.000238181) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00774 ± 5.1316e-05 (W 7.03292e-05) | 0.0074 ± 0.000124808 (W 6.60924e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00962 ± 9.66971e-05 (W 5.11488e-05) | 0.007439 ± 9.49228e-05 (W 5.66233e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02768 ± 0.000233103 (W 0.000201187) | 0.031759 ± 0.000390171 (W 0.000657761) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030569 ± 5.7735e-06 (W 0.000121573) | 0.026449 ± 0.000165227 (W 0.000106395) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.055228 ± 0.000544426 (W 0.000313438) | 0.071917 ± 0.000553561 (W 0.000146442) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068328 ± 0.00137268 (W 0.00165722) | 0.062378 ± 0.000354448 (W 0.000934131) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.087597 ± 0.000528555 (W 0.00121178) | 0.159045 ± 0.0014885 (W 0.00070489) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.101987 ± 0.000298161 (W 0.000424347) | 0.116276 ± 0.000549288 (W 0.0019642) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.30635 ± 0.00167399 (W 0.00120323) | 1.18051 ± 0.0160755 (W 0.0204415) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.369458 ± 0.000805129 (W 0.00125335) | 0.535733 ± 0.0189059 (W 0.0145165) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.08769 ± 0.000443959 (W 0.00195876) | 6.52075 ± 0.0249113 (W 0.047635) | - | 🔵 colmat 6.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.42248 ± 0.00995313 (W 0.00278935) | 3.67654 ± 0.029897 (W 0.0350726) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019919 ± 0.000152644 (W 6.32242e-05) | 0.038449 ± 0.000649831 (W 0.000657517) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.045999 ± 0.000886798 (W 0.000136906) | 0.186364 ± 0.000768922 (W 0.00278742) | - | 🔵 colmat 4.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.132236 ± 0.000285715 (W 0.000365199) | 0.364468 ± 0.00562775 (W 0.00628918) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.199254 ± 0.000551305 (W 0.00131263) | 0.577071 ± 0.00600729 (W 0.0156086) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.593541 ± 0.00135304 (W 0.00154263) | 2.23619 ± 0.0139583 (W 0.00785793) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.79571 ± 0.000164612 (W 0.00436754) | 12.5724 ± 0.632678 (W 0.0667079) | - | 🔵 colmat 7.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.448607 ± 0.00178753 (W 0.00180799) | 1.8948 ± 0.070337 (W 0.0843473) | - | 🔵 colmat 4.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 6.59863 ± 0.0141158 (W 0.00755175) | 46.8807 ± 0.769525 (W 0.210502) | - | 🔵 colmat 7.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.82283 ± 0.954007 (W 0.0259015) | 6.61314 ± 1.07979 (W 0.13886) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.368858 ± 0.00170343 (W 0.00245428) | 0.479915 ± 0.00854025 (W 0.0108893) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034149 ± 0.000117758 (W 0.000142447) | 0.051838 ± 0.000355945 (W 0.000391142) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024339 ± 0.000301993 (W 9.60635e-05) | 0.047259 ± 0.000271165 (W 0.000520464) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.083748 ± 0.00105393 (W 0.000677281) | 0.226633 ± 0.00215945 (W 0.00218687) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.082008 ± 0.000740595 (W 0.000276789) | 0.181394 ± 0.00413394 (W 0.00200412) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.199804 ± 0.000427329 (W 0.00175737) | 0.439235 ± 0.0108311 (W 0.00430624) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.223703 ± 0.000771129 (W 0.0012543) | 0.381507 ± 0.00589063 (W 0.00321051) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.30972 ± 0.000957862 (W 0.00105302) | 0.705787 ± 0.00318005 (W 0.00777664) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.369539 ± 0.000864417 (W 0.00220692) | 0.594341 ± 0.00458997 (W 0.00282099) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.790355 ± 0.001411 (W 0.00153643) | 2.58263 ± 0.0153438 (W 0.013762) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.1667 ± 0.00694162 (W 0.00381827) | 1.74047 ± 0.014467 (W 0.00619947) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.1057 ± 0.0144176 (W 0.00436897) | 13.7137 ± 0.609821 (W 0.0464351) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 4.37606 ± 0.0191199 (W 0.00828384) | 7.7742 ± 0.0571845 (W 0.023433) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.582532 ± 0.00199753 (W 0.00228479) | 2.0818 ± 0.0517622 (W 0.0467029) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.780855 ± 0.00289278 (W 0.0038371) | 1.04243 ± 0.0268271 (W 0.0280441) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 11.8067 ± 0.0686398 (W 0.0144961) | 52.0832 ± 0.783588 (W 0.308034) | - | 🔵 colmat 4.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 15.7407 ± 0.180559 (W 0.0280605) | 26.8106 ± 1.1024 (W 1.44543) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.84682 ± 0.813842 (W 0.013075) | 6.97126 ± 0.635312 (W 0.13715) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.27137 ± 0.0298289 (W 0.0163016) | 10.7399 ± 8.24547 (W 0.20654) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.387998 ± 0.00312533 (W 0.00270581) | 0.506235 ± 0.00129298 (W 0.00509615) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.267901 ± 0.00117771 (W 0.00113201) | 0.481245 ± 0.00474753 (W 0.00504797) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038659 ± 0.000165025 (W 4.59913e-05) | 0.078468 ± 0.000259679 (W 0.000592726) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.038959 ± 0.000259679 (W 6.74403e-05) | 0.079037 ± 0.000170471 (W 0.000126417) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.152075 ± 0.000190526 (W 0.000633361) | 0.305581 ± 0.000382945 (W 0.00110711) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.146215 ± 0.000469862 (W 0.000335382) | 0.30149 ± 0.000765005 (W 0.00120835) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.356768 ± 0.00165259 (W 0.00137423) | 0.688157 ± 0.000638843 (W 0.00111956) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.361197 ± 0.00159674 (W 0.00108674) | 0.688139 ± 0.00246182 (W 0.000829241) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.693288 ± 0.00205018 (W 0.0018358) | 1.21103 ± 0.00329606 (W 0.00209985) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.696978 ± 0.00160207 (W 0.00205941) | 1.21221 ± 0.0050593 (W 0.00443674) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.83213 ± 0.013031 (W 0.00944482) | 6.42754 ± 0.0395393 (W 0.0294817) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.85508 ± 0.023141 (W 0.00851495) | 6.43838 ± 0.011088 (W 0.0371519) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.5567 ± 0.0752031 (W 0.0394554) | 27.7947 ± 0.746915 (W 0.044775) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 14.1642 ± 0.345324 (W 0.0391733) | 28.955 ± 0.71791 (W 0.531205) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.66662 ± 0.00301651 (W 0.0077176) | 1.21184 ± 0.000457282 (W 0.00467542) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.669319 ± 0.0012845 (W 0.00386768) | 1.22567 ± 0.00723171 (W 0.0119279) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.1964 ± 0.0384984 (W 0.0204586) | 24.8575 ± 0.0851317 (W 0.0691619) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.546 ± 0.224135 (W 0.0774759) | 24.9184 ± 0.436453 (W 0.0654627) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.2646 ± 0.0074421 (W 0.00619503) | 20.7448 ± 0.0748026 (W 0.0646984) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.2684 ± 0.0226942 (W 0.0145506) | 20.7954 ± 0.0593889 (W 0.0449772) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.625331 ± 0.000792074 (W 0.00195114) | 1.15672 ± 0.00579601 (W 0.0057289) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.627271 ± 0.00131329 (W 0.00215482) | 1.15784 ± 0.00583407 (W 0.00324615) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100177 ± 1.73205e-05 (W 0.000150307) | 0.113256 ± 0.000138601 (W 0.000639772) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100847 ± 5.08626e-05 (W 0.000154357) | 0.113706 ± 0.000592003 (W 0.000164324) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.30342 ± 0.00117907 (W 0.001651) | 0.424877 ± 0.00130323 (W 0.00149426) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.3059 ± 0.00105259 (W 0.00154692) | 0.425276 ± 0.00162231 (W 0.0014777) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.62332 ± 0.0013044 (W 0.00230436) | 1.20484 ± 0.00266545 (W 0.00309174) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.62768 ± 0.00208779 (W 0.00234515) | 1.21092 ± 0.0075843 (W 0.00279506) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.10382 ± 0.00144464 (W 0.00292775) | 1.61564 ± 0.00736481 (W 0.00632996) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.11365 ± 0.0046734 (W 0.00334143) | 1.6222 ± 0.00640027 (W 0.00737708) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.86105 ± 0.00739381 (W 0.00637954) | 8.10359 ± 0.0148473 (W 0.0314407) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.89437 ± 0.00952197 (W 0.00527893) | 8.14686 ± 0.0216306 (W 0.0211882) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.83 ± 0.626819 (W 0.0315853) | 34.3884 ± 0.115198 (W 0.0704403) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 17.8075 ± 0.0631757 (W 0.0378928) | 34.5348 ± 0.770817 (W 0.625713) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.887902 ± 0.00651641 (W 0.00276726) | 1.47755 ± 0.00845902 (W 0.0074922) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.895921 ± 0.000781981 (W 0.00364088) | 1.47345 ± 0.0061268 (W 0.00766636) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 18.8977 ± 0.0198288 (W 0.0216785) | 32.8917 ± 0.556602 (W 0.164627) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.0206 ± 0.0224084 (W 0.0205559) | 33.0849 ± 0.880597 (W 0.732133) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.153 ± 0.0183077 (W 0.10143) | 29.007 ± 0.187982 (W 0.0921773) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.2747 ± 0.02315 (W 0.0403434) | 29.0708 ± 0.153389 (W 0.11304) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.860622 ± 0.0016525 (W 0.00282273) | 1.47459 ± 0.00233027 (W 0.0058157) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.867591 ± 0.00120758 (W 0.00201755) | 1.47616 ± 0.00510741 (W 0.00463234) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047718 ± 0.000212768 (W 0.000130856) | 0.069068 ± 3.46458e-05 (W 0.000101036) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.048159 ± 0.000536942 (W 0.000174446) | 0.069578 ± 4.16333e-05 (W 0.000812554) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.135696 ± 0.000782809 (W 0.00014881) | 0.256991 ± 0.00936823 (W 0.00112734) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1 [api-inclusive]` | 0.136835 ± 0.00041134 (W 0.00111848) | 0.258052 ± 0.0016396 (W 0.00144826) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.290821 ± 0.000942198 (W 0.00128963) | 0.579121 ± 0.000776552 (W 0.000972309) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.28984 ± 0.000992578 (W 0.00163385) | 0.582492 ± 0.00204415 (W 0.00159362) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.475707 ± 0.000782849 (W 0.00142583) | 1.16988 ± 0.00191138 (W 0.00297218) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.479057 ± 0.00172752 (W 0.00191291) | 1.17394 ± 0.00101911 (W 0.00269586) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.57062 ± 0.00473736 (W 0.00303309) | 4.11431 ± 0.00712237 (W 0.00857588) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.57804 ± 0.00474399 (W 0.00330492) | 4.13047 ± 0.00993419 (W 0.018601) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.0462 ± 0.0174896 (W 0.024026) | 14.5866 ± 0.289062 (W 0.0489278) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.01615 ± 0.0202132 (W 0.0169936) | 14.6544 ± 0.0382312 (W 0.0601463) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00693 ± 0.000110259 (W 0.000207141) | 0.00925 ± 6.02246e-05 (W 4.98126e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00702 ± 4.09919e-05 (W 0.000160116) | 0.009309 ± 3.01164e-05 (W 7.57846e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01533 ± 0.000174261 (W 0.000240644) | 0.022339 ± 0.000199174 (W 0.000344077) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.015259 ± 0.000135277 (W 0.000179703) | 0.022439 ± 0.000278747 (W 0.000316353) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.031879 ± 0.000115326 (W 0.000269017) | 0.053798 ± 0.000550446 (W 0.0007728) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.032109 ± 0.000421466 (W 0.000401172) | 0.054099 ± 0.000277237 (W 0.000259843) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.057788 ± 0.000375899 (W 0.00046059) | 0.085127 ± 0.00063572 (W 0.00112192) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.058338 ± 0.000399541 (W 0.000406928) | 0.085527 ± 0.000254336 (W 0.00106651) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.227453 ± 0.00200895 (W 0.00146569) | 0.33019 ± 0.00859555 (W 0.0116073) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.229673 ± 0.00183293 (W 0.00192377) | 0.337939 ± 0.00576824 (W 0.0104462) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.49727 ± 0.00417854 (W 0.0046243) | 1.93102 ± 0.214688 (W 0.223864) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.49528 ± 0.00120029 (W 0.00500911) | 1.97499 ± 0.257482 (W 0.264508) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.099317 ± 0.00108214 (W 0.00176361) | 0.117796 ± 0.00593614 (W 0.00563882) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.096767 ± 0.000983428 (W 0.00216437) | 0.110536 ± 0.00468662 (W 0.00484774) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.44642 ± 0.0141808 (W 0.0115245) | 4.44265 ± 0.0133359 (W 0.485474) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.44093 ± 0.0114577 (W 0.0136592) | 3.45446 ± 0.576144 (W 0.554811) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006249 ± 6.5041e-05 (W 5.94155e-05) | 0.00531 ± 7.23418e-05 (W 4.05364e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00729 ± 1.73205e-05 (W 6.88491e-05) | 0.00629 ± 8.1304e-05 (W 5.02315e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021649 ± 0.000110092 (W 0.000145575) | 0.022339 ± 0.000125831 (W 0.000264991) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.024109 ± 8.5049e-05 (W 0.000145555) | 0.024919 ± 0.00023381 (W 0.000195904) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044699 ± 0.000264216 (W 0.000164813) | 0.050078 ± 0.000308058 (W 0.00141605) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.055888 ± 0.000329292 (W 0.00152515) | 0.061528 ± 0.000214399 (W 0.00146285) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075667 ± 0.00040939 (W 0.000679086) | 0.093777 ± 0.00111164 (W 0.000877229) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.111286 ± 0.00066072 (W 0.000752425) | 0.104107 ± 0.000737211 (W 0.000491269) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.278192 ± 0.000113931 (W 0.00135311) | 0.419858 ± 0.0116932 (W 0.0155335) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.472745 ± 0.00324323 (W 0.00273729) | 0.480785 ± 0.0133702 (W 0.013179) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.04231 ± 0.00276783 (W 0.00271651) | 1.81606 ± 0.0375645 (W 0.0442344) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.83773 ± 0.00563758 (W 0.00347642) | 1.85061 ± 0.0208961 (W 0.0262552) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.233862 ± 0.00158045 (W 0.0011617) | 0.242193 ± 0.000587538 (W 0.00116873) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.251022 ± 0.00107126 (W 0.0013934) | 0.260422 ± 0.00183873 (W 0.00368513) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.63615 ± 0.0389484 (W 0.0083661) | 4.02585 ± 0.234567 (W 0.0182793) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 3.90817 ± 0.0121517 (W 0.0157688) | 4.27504 ± 0.032847 (W 0.00713) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.46409 ± 0.00308168 (W 0.00260315) | 1.98394 ± 0.0171361 (W 0.045394) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.73616 ± 0.00548004 (W 0.00254985) | 2.26512 ± 0.0509726 (W 0.0530092) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.061348 ± 0.000405093 (W 0.000330257) | 0.098107 ± 0.000948878 (W 0.0074685) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.078408 ± 0.00056701 (W 0.000898755) | 0.113987 ± 0.00288552 (W 0.0069148) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00839 ± 4.04145e-05 (W 2.5225e-05) | 0.007159 ± 6e-05 (W 3.99912e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009429 ± 5.02693e-05 (W 5.74996e-05) | 0.008029 ± 5.55908e-05 (W 3.54993e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037899 ± 0.000274427 (W 5.20692e-05) | 0.034699 ± 2.64575e-05 (W 4.219e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040389 ± 7.57188e-05 (W 6.29389e-05) | 0.037049 ± 5.19615e-06 (W 9.10835e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.119426 ± 0.00113905 (W 0.00115662) | 0.099537 ± 0.000138337 (W 0.000799639) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.129435 ± 0.000200525 (W 0.000954864) | 0.107876 ± 0.000468957 (W 0.00144161) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.220273 ± 0.00123951 (W 0.00155547) | 0.234032 ± 0.00122173 (W 0.00145671) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.224004 ± 0.00138596 (W 0.0013319) | 0.236853 ± 5.97523e-05 (W 0.000884594) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.791465 ± 0.00643164 (W 0.00243768) | 2.07442 ± 0.00773568 (W 0.00819859) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.959409 ± 0.00488747 (W 0.00264748) | 2.07523 ± 0.0183526 (W 0.00611556) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.86882 ± 0.014782 (W 0.00585642) | 10.4613 ± 0.00865279 (W 0.00655734) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.48271 ± 0.00501256 (W 0.0030814) | 10.3742 ± 0.00622243 (W 0.0371959) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.338499 ± 0.00102355 (W 0.000893925) | 0.607631 ± 0.00114758 (W 0.00114552) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.360159 ± 0.000796731 (W 0.00195817) | 0.612791 ± 0.000313209 (W 0.00222358) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.70437 ± 0.00642387 (W 0.0127749) | 7.83116 ± 0.0563802 (W 0.0117705) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.86022 ± 0.00627587 (W 0.0104296) | 8.2205 ± 0.202568 (W 0.0203821) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 6.4522 ± 0.00666497 (W 0.0134374) | 18.8505 ± 0.0299155 (W 0.0960483) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.88863 ± 0.038149 (W 0.00393729) | 18.1763 ± 0.0282986 (W 0.0175877) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.409467 ± 0.00263648 (W 0.0015206) | 0.811794 ± 0.00271711 (W 0.00415772) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.394097 ± 0.00114275 (W 0.00171297) | 0.801175 ± 0.00257459 (W 0.00331703) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 6.35085e-06 (W 2.69852e-05) | 0.007589 ± 2.51064e-05 (W 4.49355e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00807 ± 3.21455e-05 (W 5.35556e-05) | 0.008059 ± 4.51331e-05 (W 3.59472e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043269 ± 7.44782e-05 (W 0.000159494) | 0.043308 ± 6.05558e-05 (W 0.000151153) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044519 ± 4.62637e-05 (W 0.000133159) | 0.044558 ± 5.72742e-05 (W 0.00011983) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064827 ± 0.000301442 (W 9.40702e-05) | 0.068688 ± 0.000211803 (W 0.000355107) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067958 ± 9.86577e-05 (W 0.000206725) | 0.072178 ± 0.000408085 (W 0.000282833) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112797 ± 0.000169873 (W 0.000259461) | 0.118756 ± 0.000323574 (W 0.00105989) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117186 ± 0.000187538 (W 0.000301686) | 0.123987 ± 0.000407893 (W 0.000811773) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.28888 ± 0.00070065 (W 0.00117071) | 0.356549 ± 0.00277361 (W 0.0130031) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.30982 ± 0.000418848 (W 0.00134736) | 0.382458 ± 0.0145994 (W 0.00969573) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.785385 ± 0.00864333 (W 0.00088551) | 0.96092 ± 0.0180347 (W 0.0187824) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.851143 ± 0.00131297 (W 0.00394673) | 1.078 ± 0.0217881 (W 0.0230686) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 5.7735e-06 (W 1.92925e-05) | 0.00076 ± 1e-05 (W 1.47377e-05) | 0.00073 ± 5.7735e-06 (W 1.67332e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00173 ± 0 (W 2.04939e-05) | 0.00166 ± 5.7735e-06 (W 2.45194e-05) | 0.00149 ± 1.73205e-05 (W 2.54951e-05) | · | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00279 ± 1e-05 (W 2.68328e-05) | 0.002669 ± 5.50757e-06 (W 1.80056e-05) | 0.00238 ± 1e-05 (W 2.41081e-05) | · | 🔴 colmat 1.17× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00419 ± 2.82902e-05 (W 4.20737e-05) | 0.00407 ± 3.21455e-05 (W 2.31128e-05) | 0.00349 ± 3e-05 (W 2.64802e-05) | · | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01174 ± 0.000118323 (W 0.000140279) | 0.011649 ± 8.63153e-05 (W 6.17195e-05) | 0.00962 ± 4.63717e-05 (W 1.49733e-05) | · | 🔴 colmat 1.22× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030399 ± 0.00106209 (W 0.00114242) | 0.027979 ± 8.3865e-05 (W 0.000143283) | 0.031739 ± 0.000240901 (W 0.000217876) | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.79 of the difference) | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00696 ± 3.4641e-05 (W 3.66633e-05) | 0.006029 ± 5.23482e-05 (W 4.3014e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0082 ± 3.51188e-05 (W 3.89513e-05) | 0.00715 ± 5.7735e-06 (W 3.09225e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.023019 ± 0.000118462 (W 8.62682e-05) | 0.022829 ± 0.000187351 (W 0.000199563) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025739 ± 0.000121985 (W 0.000135186) | 0.025509 ± 0.000181475 (W 0.000291958) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045988 ± 0.000425594 (W 0.000289845) | 0.049958 ± 0.000150444 (W 0.000255745) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.058228 ± 0.00118384 (W 0.00182397) | 0.061318 ± 0.00017088 (W 0.00112698) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.077107 ± 0.00048007 (W 0.000520512) | 0.092117 ± 0.000489643 (W 0.000832358) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.084058 ± 0.000417349 (W 0.000490157) | 0.101157 ± 0.000545008 (W 0.000501432) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.263641 ± 0.00190032 (W 0.0013031) | 0.384008 ± 0.00657244 (W 0.0140274) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30372 ± 0.0975231 (W 0.00171421) | 0.443556 ± 0.0169733 (W 0.0151748) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.973759 ± 0.00259744 (W 0.00204697) | 1.51677 ± 0.021628 (W 0.0387061) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.79302 ± 0.392421 (W 0.00334152) | 1.68776 ± 0.0150882 (W 0.0344694) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009149 ± 0.000453332 (W 3.93345e-05) | 0.030969 ± 0.000839424 (W 0.000461443) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.039858 ± 0.000101195 (W 4.63163e-05) | 0.138756 ± 0.00134329 (W 0.00156287) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.124446 ± 0.000642617 (W 0.000310004) | 0.269761 ± 0.00147635 (W 0.00249697) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.189444 ± 0.000845833 (W 0.00131553) | 0.396307 ± 0.00275337 (W 0.00178147) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.556012 ± 0.000677348 (W 0.00187188) | 1.24199 ± 0.0146044 (W 0.00607463) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.6647 ± 0.0105036 (W 0.00626575) | 3.74085 ± 0.0112627 (W 0.0246315) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.403198 ± 0.000853819 (W 0.0017178) | 0.818494 ± 0.00332314 (W 0.00412338) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.21655 ± 0.0507309 (W 0.0058059) | 14.125 ± 0.0542099 (W 0.0426843) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.13694 ± 0.0242408 (W 0.00180949) | 4.33844 ± 0.10003 (W 0.156849) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.159415 ± 0.000525484 (W 0.00116208) | 0.283371 ± 0.00334748 (W 0.00703371) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021159 ± 0.00086087 (W 2.48254e-05) | 0.045838 ± 0.000581925 (W 0.000832321) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.022799 ± 0.000145717 (W 5.78291e-05) | 0.047589 ± 0.00100313 (W 0.000411348) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.072707 ± 0.000410764 (W 0.000255087) | 0.174425 ± 0.00347742 (W 0.00127315) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.076918 ± 0.000320364 (W 0.000336479) | 0.181534 ± 0.000690529 (W 0.00127756) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.181195 ± 0.000323874 (W 0.00107326) | 0.337809 ± 0.00127996 (W 0.00248289) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.212793 ± 0.000418151 (W 0.00179387) | 0.370058 ± 0.00153449 (W 0.00238118) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.278391 ± 1.0504e-05 (W 0.0011287) | 0.513534 ± 0.00220849 (W 0.002001) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.352348 ± 0.00363556 (W 0.00256364) | 0.579852 ± 0.00235693 (W 0.003892) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.754275 ± 0.00187052 (W 0.00218652) | 1.57234 ± 0.0153296 (W 0.00781826) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.09066 ± 0.00336914 (W 0.0026957) | 1.64681 ± 0.00657841 (W 0.0100939) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.81461 ± 0.00550609 (W 0.00487687) | 5.60476 ± 0.0225785 (W 0.039505) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.04662 ± 0.0169311 (W 0.00841238) | 5.73081 ± 0.0303994 (W 0.217761) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.492454 ± 0.00120022 (W 0.00197373) | 0.964139 ± 0.00301174 (W 0.00488213) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.705158 ± 0.00110364 (W 0.00247741) | 0.983679 ± 0.00127723 (W 0.0269919) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.2661 ± 0.00306712 (W 0.0134598) | 19.9145 ± 8.44359 (W 0.081412) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 13.7322 ± 0.0288845 (W 0.0499052) | 21.2129 ± 2.56546 (W 1.62518) | - | 🔵 colmat 1.54× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.34351 ± 0.00480453 (W 0.00559719) | 4.78762 ± 0.0549715 (W 0.0826766) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.61174 ± 0.0136163 (W 0.00501376) | 5.0317 ± 0.0888632 (W 0.154735) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.177594 ± 0.000340984 (W 0.000980612) | 0.31534 ± 0.00446905 (W 0.00462273) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.195734 ± 0.00053 (W 0.00101032) | 0.335039 ± 0.0068603 (W 0.00461581) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039069 ± 0.000155779 (W 7.89892e-05) | 0.078488 ± 0.00021557 (W 0.00017281) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039278 ± 0.000102357 (W 6.02013e-05) | 0.078708 ± 0.000204206 (W 9.42513e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.151185 ± 0.000126623 (W 0.000185915) | 0.30127 ± 0.000313422 (W 0.00103928) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.145755 ± 0.00058046 (W 0.000751226) | 0.298781 ± 0.00266072 (W 0.00115765) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.360258 ± 0.000819836 (W 0.00113802) | 0.687048 ± 0.00109742 (W 0.000763223) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.364258 ± 0.000161658 (W 0.00106407) | 0.691868 ± 0.000768438 (W 0.0020508) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.679149 ± 0.00230531 (W 0.00193199) | 1.20986 ± 0.00498132 (W 0.00208674) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.683258 ± 0.0011834 (W 0.00222627) | 1.2029 ± 0.00287698 (W 0.00238729) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.74478 ± 0.0132238 (W 0.00940658) | 6.35667 ± 0.00328087 (W 0.0309929) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.74997 ± 0.0737652 (W 0.0127722) | 6.35349 ± 0.00474819 (W 0.0181431) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.676 ± 0.0971585 (W 0.176502) | 26.3913 ± 0.21412 (W 0.03851) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 11.7667 ± 0.292302 (W 0.0511382) | 25.8062 ± 0.0913139 (W 0.0237179) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.62867 ± 0.000787245 (W 0.00147434) | 1.1539 ± 0.00539312 (W 0.00388634) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.628411 ± 0.00109815 (W 0.00176026) | 1.15888 ± 0.00691628 (W 0.00215914) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.2397 ± 0.00693336 (W 0.0142086) | 20.7121 ± 0.114636 (W 0.0397518) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.2363 ± 0.0564029 (W 0.0101617) | 21.0399 ± 0.509504 (W 0.0517549) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.1918 ± 0.0150786 (W 0.0136194) | 24.8095 ± 0.102942 (W 0.0790852) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.2605 ± 0.129191 (W 0.231856) | 24.8944 ± 0.0917714 (W 0.060655) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.671459 ± 0.0104535 (W 0.00506637) | 1.20904 ± 0.00923187 (W 0.00471185) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.671579 ± 0.00874659 (W 0.0035142) | 1.2073 ± 0.00380143 (W 0.00440985) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100237 ± 0.000540287 (W 0.00013738) | 0.114997 ± 0.0014717 (W 0.00015494) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.099917 ± 0.000484517 (W 0.000157224) | 0.114897 ± 0.000398083 (W 0.000174434) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.303041 ± 0.00186608 (W 0.00164379) | 0.429097 ± 0.00193542 (W 0.00152409) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.30382 ± 0.000577264 (W 0.00151662) | 0.432935 ± 0.0117959 (W 0.00137925) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.62524 ± 0.000880595 (W 0.00207905) | 1.21272 ± 0.00380059 (W 0.00304987) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.62589 ± 0.000243477 (W 0.00208899) | 1.21797 ± 0.00217225 (W 0.00246067) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.08947 ± 0.00304119 (W 0.00217978) | 1.5987 ± 0.00724739 (W 0.00497392) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.09632 ± 0.00297151 (W 0.00252003) | 1.60609 ± 0.00628689 (W 0.00955282) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.8224 ± 0.0470458 (W 0.0112445) | 8.01061 ± 0.0371536 (W 0.0377692) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.79779 ± 0.00504482 (W 0.018303) | 8.11028 ± 0.00398507 (W 0.0262034) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 15.7897 ± 0.0738936 (W 0.0742853) | 32.4625 ± 0.0507521 (W 0.063958) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 15.8199 ± 0.018472 (W 0.0638218) | 32.6779 ± 0.360258 (W 0.209097) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.843744 ± 0.000781025 (W 0.00257396) | 1.45898 ± 0.00702712 (W 0.00429799) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.856542 ± 0.00173627 (W 0.00424739) | 1.45894 ± 0.00437882 (W 0.00717877) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 14.9277 ± 0.0407729 (W 0.0737838) | 28.7794 ± 0.0473572 (W 0.110375) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.0338 ± 0.0540637 (W 0.0254149) | 28.8733 ± 3.17081 (W 2.21101) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.168 ± 0.0391944 (W 0.0256754) | 32.9597 ± 0.614382 (W 0.151698) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.3331 ± 0.0673776 (W 0.0736194) | 33.359 ± 0.514474 (W 0.109271) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.908742 ± 0.00298367 (W 0.00391368) | 1.4954 ± 0.00286693 (W 0.00470704) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.91759 ± 0.00607783 (W 0.00241585) | 1.50494 ± 0.00264645 (W 0.00560673) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047969 ± 0.000441079 (W 6.34768e-05) | 0.069057 ± 0.000185572 (W 8.73499e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.048409 ± 0.000128791 (W 0.000111908) | 0.069607 ± 0.000338935 (W 0.000816897) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.135715 ± 0.000333467 (W 0.000232123) | 0.256462 ± 0.00109618 (W 0.000998483) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.136006 ± 0.000545802 (W 0.000422525) | 0.257351 ± 0.00106369 (W 0.000883893) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.29117 ± 0.00104622 (W 0.00220912) | 0.579242 ± 0.00190413 (W 0.00106991) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.29195 ± 0.00103619 (W 0.00100381) | 0.582401 ± 0.00190861 (W 0.00163505) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.472885 ± 0.000890865 (W 0.00200758) | 1.16865 ± 0.00256634 (W 0.00317156) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.477305 ± 0.000841333 (W 0.00195505) | 1.17356 ± 0.00148102 (W 0.00120635) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.53616 ± 0.00420196 (W 0.00255137) | 4.08695 ± 0.00384863 (W 0.0813649) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.53783 ± 0.00131966 (W 0.00209568) | 4.09575 ± 0.0132676 (W 0.00786472) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.87438 ± 0.0198593 (W 0.0103876) | 13.7422 ± 0.0299796 (W 0.018975) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.86016 ± 0.0117544 (W 0.00879448) | 13.875 ± 0.0306629 (W 0.022271) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00679 ± 4.72582e-05 (W 0.000194351) | 0.00932 ± 8e-05 (W 6.76018e-05) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00692 ± 9.90471e-05 (W 0.00015843) | 0.00941 ± 2.64575e-05 (W 6.46398e-05) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.015229 ± 0.000204287 (W 0.00016294) | 0.021699 ± 0.00026674 (W 0.000165497) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0154 ± 0.000133167 (W 0.000254537) | 0.02185 ± 8.34286e-05 (W 0.000310638) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.029589 ± 0.000448877 (W 0.000506981) | 0.053158 ± 0.000514461 (W 0.000857205) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.029489 ± 0.000253574 (W 0.000299583) | 0.053138 ± 0.000230723 (W 0.00103156) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.055908 ± 0.00038025 (W 0.000742997) | 0.086977 ± 0.000353034 (W 0.00169401) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.056678 ± 0.00042336 (W 0.0012611) | 0.086657 ± 0.000613132 (W 0.00091796) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.231632 ± 0.000693859 (W 0.00153475) | 0.33171 ± 0.00511523 (W 0.0149264) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.233472 ± 0.00110722 (W 0.0017262) | 0.3353 ± 0.00805405 (W 0.0134982) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.52392 ± 0.00491291 (W 0.00651159) | 2.00922 ± 0.0080312 (W 0.262916) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.5239 ± 0.00390307 (W 0.00348915) | 1.97212 ± 0.0599675 (W 0.231336) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.096867 ± 0.00134098 (W 0.000825633) | 0.141316 ± 0.0014505 (W 0.00402217) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.097617 ± 0.00349036 (W 0.000646708) | 0.144106 ± 0.00340967 (W 0.00291428) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.41314 ± 0.0476729 (W 0.00572872) | 5.02029 ± 0.0382409 (W 0.441803) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.42401 ± 0.271194 (W 0.0120672) | 7.6895 ± 0.334686 (W 0.790974) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- measured binary SHA-256: `f9a859dae3a721f36678883e04c5c59c4d143731cea328d1382a92b33dd02229`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms aocl --threads 8 --label p177.6-small-aocl-t8`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261230T042447Z-p177.6-small-aocl-t8/`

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
  - 8T: min 2000000 kHz, mean 2947733.838 kHz, median 2970041.0 kHz; max 56.25 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 13273 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (584 sample(s) across 20 cell(s); recorded; run kept).**
</details>

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T02:57:55.415887Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.95%, worst 41.05% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 35 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00121 ± 1e-05 (W 1.51658e-05) | 0.00219 ± 5.1316e-05 (W 0.000127554) | 0.00078 ± 1.73205e-05 (W 2.91548e-05) | 🔵 colmat 1.81× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00256 ± 8.3865e-05 (W 6e-05) | 0.010879 ± 0.000487299 (W 0.000779265) | 0.00575 ± 6.08276e-06 (W 2.35627e-05) | 🔵 colmat 4.25× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00612 ± 5.7735e-06 (W 4.27224e-05) | 0.036349 ± 0.00816767 (W 0.00871189) | 0.01927 ± 0.000291027 (W 4.00037e-05) | 🔵 colmat 5.94× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.014149 ± 4.0501e-05 (W 8.80131e-05) | 0.049499 ± 0.00107074 (W 0.0100062) | 0.020959 ± 0.000395517 (W 0.000170796) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042318 ± 0.00012329 (W 9.32003e-05) | 0.077317 ± 0.00219262 (W 0.00255249) | 0.058758 ± 0.000368963 (W 0.000488794) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.098107 ± 0.000265769 (W 0.00019946) | 0.112596 ± 0.00738375 (W 0.00980014) | 0.132126 ± 0.00102187 (W 0.00159008) | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.95 of the difference) | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32206 ± 0.00128881 (W 0.00113603) | 0.329079 ± 0.00249986 (W 0.00329357) | 0.407877 ± 0.000863269 (W 0.00330922) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.783465 ± 0.00152943 (W 0.00408293) | 0.784596 ± 0.00120303 (W 0.00191012) | 0.9379 ± 0.00205239 (W 0.00274049) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.61768 ± 0.0081496 (W 0.00671669) | 2.61948 ± 0.00636231 (W 0.00644056) | 3.07704 ± 0.0175408 (W 0.00615917) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133866 ± 0.000472476 (W 0.000504324) | 0.186494 ± 0.000108167 (W 0.00120659) | 0.205114 ± 0.00332888 (W 0.00112937) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.162795 ± 0.01017 (W 0.00480421) | 0.208873 ± 0.000950589 (W 0.0147776) | 0.207643 ± 0.000183004 (W 0.00147476) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100067 ± 0.000576888 (W 0.000382911) | 0.121927 ± 0.00161374 (W 0.000489357) | 0.138936 ± 0.000760548 (W 0.0013763) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106056 ± 0.000490561 (W 0.000316719) | 0.118866 ± 0.00125676 (W 0.000808746) | 0.144776 ± 0.000756472 (W 0.000690719) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00123 ± 1.52753e-05 (W 1.78885e-05) | 0.002119 ± 6.60328e-05 (W 0.000180386) | 0.00078 ± 5.7735e-06 (W 2.91548e-05) | 🔵 colmat 1.72× faster than `faer` | 🔴 colmat 1.58× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002579 ± 6.56531e-05 (W 0.000638321) | 0.01092 ± 0.000270568 (W 0.000672502) | 0.00573 ± 1.52753e-05 (W 3.22986e-05) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00608 ± 3.60555e-05 (W 4.88999e-05) | 0.038368 ± 0.000125048 (W 0.000749149) | 0.019399 ± 5.67186e-05 (W 3.9627e-05) | 🔵 colmat 6.31× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01421 ± 7.05006e-05 (W 5.02723e-05) | 0.048528 ± 0.00548098 (W 0.0107353) | 0.020559 ± 0.000552051 (W 0.000605613) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042369 ± 0.000204042 (W 0.000139339) | 0.077738 ± 0.00155914 (W 0.00297105) | 0.058048 ± 0.00118755 (W 0.00103753) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.098147 ± 0.000876717 (W 0.000162414) | 0.128136 ± 0.0045842 (W 0.0141242) | 0.132725 ± 0.000754593 (W 0.00105068) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32367 ± 0.00432875 (W 0.00124593) | 0.327029 ± 0.00264063 (W 0.00353351) | 0.409067 ± 0.00112882 (W 0.00305776) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.786965 ± 0.00291001 (W 0.00374712) | 0.782585 ± 0.000530434 (W 0.00291115) | 0.937311 ± 0.0014609 (W 0.00240685) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.61223 ± 0.00802197 (W 0.00771625) | 2.6149 ± 0.00738927 (W 0.00717551) | 3.07129 ± 0.0167781 (W 0.00478218) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095597 ± 0.000181475 (W 0.00025014) | 0.402127 ± 0.00411157 (W 0.00389524) | 0.171575 ± 0.000188237 (W 0.000316266) | 🔵 colmat 4.21× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.164665 ± 0.000588586 (W 0.00284286) | 0.185184 ± 0.00205505 (W 0.00108379) | 0.271211 ± 0.000647217 (W 0.0270524) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.110397 ± 0.00283327 (W 0.000674648) | 0.118796 ± 0.00107076 (W 0.00135717) | 0.145066 ± 0.000591343 (W 0.000841453) | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100637 ± 0.000106927 (W 0.000221314) | 0.122926 ± 0.00105513 (W 0.000728883) | 0.140106 ± 0.00040085 (W 0.000826325) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0018 ± 2.08167e-05 (W 0.000376582) | 0.0033 ± 5.7735e-06 (W 2.94958e-05) | 0.00449 ± 1.76163e-05 (W 1.67332e-05) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00718 ± 4.16333e-05 (W 3.3826e-05) | 0.019169 ± 0.00174448 (W 0.0016706) | 0.01074 ± 0.000199767 (W 0.000248198) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02084 ± 7.53459e-05 (W 4.68113e-05) | 0.039709 ± 0.000568243 (W 0.00547976) | 0.031429 ± 0.000363639 (W 0.000237108) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047529 ± 1.73205e-05 (W 8.08288e-05) | 0.065958 ± 0.000220681 (W 0.00211435) | 0.068808 ± 0.000543544 (W 0.000382322) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.156045 ± 0.000202567 (W 0.000281283) | 0.159845 ± 0.000483356 (W 0.00120005) | 0.208933 ± 0.000562637 (W 0.00129993) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.372088 ± 0.00361907 (W 0.00122623) | 0.382708 ± 0.000693974 (W 0.00177734) | 0.495475 ± 0.00113922 (W 0.00186499) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23353 ± 0.00197486 (W 0.0034333) | 1.23555 ± 0.000655416 (W 0.00259306) | 1.60102 ± 0.00203099 (W 0.00293357) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.92547 ± 0.00358744 (W 0.00498275) | 2.92278 ± 0.00800476 (W 0.00565833) | 3.77215 ± 0.0127943 (W 0.0074719) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.96499 ± 0.0207907 (W 0.00943297) | 9.95285 ± 0.0258965 (W 0.0100757) | 12.6307 ± 0.00845113 (W 0.0114209) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.389268 ± 0.00362726 (W 0.00199573) | 0.554963 ± 0.00136167 (W 0.00166753) | 0.656579 ± 0.00186819 (W 0.0019906) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.410877 ± 0.00206966 (W 0.00217572) | 0.489444 ± 0.00151467 (W 0.00271155) | 0.714457 ± 0.0369318 (W 0.00308336) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.375329 ± 0.000935302 (W 0.00123763) | 0.407537 ± 0.00140278 (W 0.00308994) | 0.500044 ± 0.000649538 (W 0.00160972) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.383497 ± 0.00163943 (W 0.00119283) | 0.397487 ± 0.00107013 (W 0.0015696) | 0.556293 ± 0.0028365 (W 0.00228419) | · | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00172 ± 1.52753e-05 (W 5.98331e-05) | 0.00331 ± 0 (W 2.96648e-05) | 0.00452 ± 1.0504e-05 (W 2.68328e-05) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.007059 ± 1.21244e-05 (W 4.20619e-05) | 0.02055 ± 0.000397325 (W 0.00188659) | 0.01101 ± 7.25282e-05 (W 0.00019098) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020879 ± 6.37992e-05 (W 4.58716e-05) | 0.042548 ± 0.00146345 (W 0.00298895) | 0.031429 ± 0.000151767 (W 0.000299416) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047439 ± 0.00017003 (W 6.90818e-05) | 0.066177 ± 0.000879597 (W 0.00220869) | 0.069217 ± 0.000681188 (W 0.000403754) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.156775 ± 0.00115725 (W 0.000300621) | 0.159235 ± 0.000564269 (W 0.00132627) | 0.208353 ± 0.000255343 (W 0.00107015) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.373139 ± 0.00112835 (W 0.00144704) | 0.381658 ± 0.00102797 (W 0.00114661) | 0.495394 ± 0.00122363 (W 0.00176467) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23578 ± 0.0021132 (W 0.0013382) | 1.23102 ± 0.00168215 (W 0.00273423) | 1.60032 ± 0.00140772 (W 0.00227056) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.92921 ± 0.00493651 (W 0.0037594) | 2.91663 ± 0.00233222 (W 0.00479569) | 3.76653 ± 0.0308256 (W 0.00544354) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.99091 ± 0.0182031 (W 0.00983832) | 9.94961 ± 0.0154852 (W 0.00833539) | 12.6444 ± 0.0120915 (W 0.010865) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345459 ± 0.000463609 (W 0.0013797) | 0.982419 ± 0.00262855 (W 0.005993) | 0.546353 ± 0.00175103 (W 0.00200507) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.407987 ± 0.000550999 (W 0.00262871) | 0.465225 ± 0.00237254 (W 0.00307977) | 0.824104 ± 0.00115217 (W 0.00284517) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.384678 ± 0.00107909 (W 0.00134412) | 0.398327 ± 0.00142771 (W 0.00158545) | 0.551843 ± 0.000899954 (W 0.00390783) | · | 🔵 colmat 1.43× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376538 ± 0.00240639 (W 0.00169739) | 0.408227 ± 0.00101975 (W 0.0063794) | 0.499024 ± 0.00134457 (W 0.00126) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 2e-05 (W 2.94958e-05) | 0.00178 ± 6.02771e-05 (W 0.000269017) | 0.00046 ± 2.08167e-05 (W 1.41421e-05) | 🔵 colmat 2.74× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002 ± 4.93288e-05 (W 0.000145362) | 0.005809 ± 0.000238761 (W 0.000783047) | 0.00288 ± 5.7735e-06 (W 3.1132e-05) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00341 ± 2.08167e-05 (W 4.1415e-05) | 0.01923 ± 0.00049685 (W 0.00071821) | 0.00957 ± 2.3094e-05 (W 2.90207e-05) | 🔵 colmat 5.64× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006829 ± 0.00010602 (W 3.28634e-05) | 0.044798 ± 0.00129593 (W 0.00335242) | 0.01054 ± 0.000168395 (W 0.000500147) | 🔵 colmat 6.56× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021339 ± 0.000106397 (W 9.31628e-05) | 0.115167 ± 0.0244147 (W 0.0239726) | 0.028829 ± 4.6188e-05 (W 0.000254057) | 🔵 colmat 5.40× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050958 ± 9.72471e-05 (W 0.000228443) | 0.121616 ± 0.0059419 (W 0.0145044) | 0.062098 ± 0.000414287 (W 0.00101355) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.159245 ± 0.000779487 (W 0.000318072) | 0.231053 ± 0.0013798 (W 0.00355618) | 0.185774 ± 0.000628198 (W 0.00160787) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.373758 ± 0.00149474 (W 0.00149944) | 0.444506 ± 0.00270041 (W 0.010021) | 0.430637 ± 0.00200823 (W 0.00469539) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.29605 ± 0.00368106 (W 0.00749432) | 1.29781 ± 0.00557516 (W 0.00449242) | 1.31124 ± 0.0082212 (W 0.00733981) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063838 ± 0.00019218 (W 0.000268198) | 0.178205 ± 0.000456231 (W 0.000558203) | 0.106977 ± 0.000543078 (W 0.000651027) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.049298 ± 0.000794884 (W 0.000198427) | 0.084707 ± 0.000837807 (W 0.000383836) | 0.074398 ± 0.00167144 (W 0.00015272) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.048289 ± 0.000109409 (W 9.98499e-05) | 0.061328 ± 0.000920018 (W 0.000825548) | 0.061948 ± 0.000142244 (W 0.000121161) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052368 ± 0.000852887 (W 0.000128335) | 0.066228 ± 0.000741822 (W 0.00105186) | 0.081867 ± 0.000946261 (W 0.000822704) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1.52753e-05 (W 2.58844e-05) | 0.0017 ± 4.50925e-05 (W 0.000219157) | 0.00045 ± 2.08167e-05 (W 1.6947e-05) | 🔵 colmat 2.70× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00197 ± 2e-05 (W 6.8775e-05) | 0.00557 ± 0.000219317 (W 0.000560598) | 0.00287 ± 5.19615e-06 (W 2.30217e-05) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0034 ± 2.64575e-05 (W 4.47214e-05) | 0.019829 ± 0.000578187 (W 0.000712424) | 0.00955 ± 5.7735e-06 (W 2.31366e-05) | 🔵 colmat 5.83× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006799 ± 2.66521e-05 (W 3.71645e-05) | 0.044748 ± 0.0012998 (W 0.00345469) | 0.01066 ± 0.000190788 (W 0.000441267) | 🔵 colmat 6.58× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02135 ± 7.3328e-05 (W 0.000570149) | 0.114266 ± 0.00138091 (W 0.0241059) | 0.02853 ± 0.000262565 (W 0.000435695) | 🔵 colmat 5.35× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051128 ± 2.5697e-05 (W 0.000248868) | 0.120786 ± 0.00640868 (W 0.00915753) | 0.062708 ± 0.000668905 (W 0.000968891) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158405 ± 0.000448367 (W 0.000275372) | 0.229672 ± 0.00212925 (W 0.00516702) | 0.187274 ± 0.00126041 (W 0.00133443) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.372639 ± 0.000850078 (W 0.00115982) | 0.449746 ± 0.0124532 (W 0.0141927) | 0.427077 ± 0.00341258 (W 0.00640549) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.29834 ± 0.0037855 (W 0.00503841) | 1.29025 ± 0.00430138 (W 0.00794055) | 1.31669 ± 0.00609771 (W 0.00849067) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085118 ± 0.000400075 (W 0.000230801) | 0.242252 ± 0.0027485 (W 0.00558409) | 0.086747 ± 0.000291411 (W 0.000205295) | 🔵 colmat 2.85× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.057258 ± 0.000162583 (W 0.000110839) | 0.066798 ± 0.000576108 (W 0.00061198) | 0.088138 ± 0.00440099 (W 0.00149984) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.055008 ± 0.000463717 (W 0.000325085) | 0.066088 ± 0.000591523 (W 0.00124976) | 0.082407 ± 0.00142786 (W 0.000644321) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048379 ± 0.000106927 (W 7.60263e-05) | 0.061638 ± 0.00153115 (W 0.000866706) | 0.061818 ± 0.0012079 (W 0.000238908) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00172 ± 4.04145e-05 (W 6.22896e-05) | 0.00279 ± 4.93288e-05 (W 0.000128919) | 0.00225 ± 1.1547e-05 (W 2.24989e-05) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00396 ± 6.9282e-05 (W 5.48015e-05) | 0.013749 ± 0.000466241 (W 0.00096069) | 0.00501 ± 3e-05 (W 5.19442e-05) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01085 ± 7.9689e-05 (W 7.93108e-05) | 0.043179 ± 0.000274646 (W 0.00841116) | 0.01459 ± 0.000272012 (W 0.000195694) | 🔵 colmat 3.98× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02544 ± 8.17333e-05 (W 5.83198e-05) | 0.054149 ± 0.00594194 (W 0.0078615) | 0.030649 ± 0.000575847 (W 0.000654729) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078267 ± 0.000121533 (W 0.000135964) | 0.109957 ± 0.000852045 (W 0.00135633) | 0.089017 ± 0.000446132 (W 0.00116565) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.184464 ± 0.000893678 (W 0.00119932) | 0.213493 ± 0.00126551 (W 0.00215253) | 0.208924 ± 0.00105567 (W 0.00170384) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.616041 ± 0.00651404 (W 0.00159379) | 0.62061 ± 0.000825086 (W 0.00176405) | 0.661289 ± 0.00102632 (W 0.00306998) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47822 ± 0.000129988 (W 0.00338453) | 1.48081 ± 0.00153207 (W 0.00371108) | 1.69617 ± 0.0174887 (W 0.00862107) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.94809 ± 0.00869469 (W 0.00574448) | 4.94941 ± 0.00865004 (W 0.00635339) | 5.23239 ± 0.0370826 (W 0.00735845) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209023 ± 0.000617719 (W 0.00149678) | 0.281531 ± 0.000918477 (W 0.00095123) | 0.272801 ± 0.00253997 (W 0.0017303) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.206553 ± 0.000396779 (W 0.00168502) | 0.260321 ± 0.00139999 (W 0.0076978) | 0.347759 ± 0.00741073 (W 0.00939294) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.197624 ± 0.00187191 (W 0.00107983) | 0.216823 ± 0.000855005 (W 0.0018358) | 0.223963 ± 0.000422004 (W 0.00104928) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194454 ± 0.00181153 (W 0.00106538) | 0.204224 ± 0.000537643 (W 0.00166917) | 0.243242 ± 0.00799065 (W 0.00151204) | · | 🔵 colmat 1.25× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00144 ± 4.04145e-05 (W 2.38747e-05) | 0.00284 ± 5.74195e-05 (W 8.26632e-05) | 0.00226 ± 1.1547e-05 (W 2.16795e-05) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00395 ± 7.23418e-05 (W 6.84105e-05) | 0.013599 ± 0.000475219 (W 0.000624009) | 0.004939 ± 4.17971e-05 (W 8.47774e-05) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01082 ± 5.48361e-05 (W 2.88149e-05) | 0.042899 ± 0.00956442 (W 0.000776958) | 0.01484 ± 7.02377e-05 (W 0.000136881) | 🔵 colmat 3.96× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025509 ± 4.07063e-05 (W 5.41036e-05) | 0.047428 ± 0.00472502 (W 0.00637526) | 0.031379 ± 0.00042548 (W 0.000585295) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077938 ± 0.000185257 (W 0.000117487) | 0.110297 ± 0.00158316 (W 0.0025058) | 0.089027 ± 0.000629076 (W 0.000770727) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.184634 ± 0.000728034 (W 0.00112902) | 0.211153 ± 0.000234458 (W 0.00171157) | 0.206954 ± 0.000545112 (W 0.00105906) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.61549 ± 0.00508647 (W 0.00218369) | 0.617851 ± 0.00123767 (W 0.00268178) | 0.660459 ± 0.00202339 (W 0.00122618) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47825 ± 0.000964101 (W 0.00351551) | 1.48028 ± 0.00348541 (W 0.00606921) | 1.61594 ± 0.00291741 (W 0.00413275) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.94964 ± 0.00230555 (W 0.0100033) | 4.94664 ± 0.00470808 (W 0.00423078) | 5.19882 ± 0.0176689 (W 0.00968554) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.203204 ± 0.000651887 (W 0.00106344) | 0.517024 ± 0.00263916 (W 0.00293554) | 0.243932 ± 0.00135783 (W 0.00112548) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.205323 ± 0.000403692 (W 0.00180946) | 0.233873 ± 0.00114262 (W 0.00170177) | 0.34045 ± 0.0278354 (W 0.0274243) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.196284 ± 0.00110429 (W 0.00123346) | 0.203983 ± 0.00139834 (W 0.00131934) | 0.242162 ± 0.000754599 (W 0.00155139) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.197744 ± 0.000655973 (W 0.000843433) | 0.216183 ± 0.00139102 (W 0.00165954) | 0.225133 ± 0.000640338 (W 0.000836134) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |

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
- measured binary SHA-256: `0d18e608948629055c717d52be3aa967871fe6513222a93888212cab416f772f`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-openblas-4t --job-id 10951 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T025131Z-p281.6-after-colmat-kernels-openblas-4t/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2936854.667 kHz, median 2968399.5 kHz; max 46.25 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1214 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (62 sample(s) across 7 cell(s); recorded; run kept).**
</details>

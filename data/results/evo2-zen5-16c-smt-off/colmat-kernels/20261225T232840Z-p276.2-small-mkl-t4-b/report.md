# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T00:00:54.498945Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.86%, worst 171.17% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 82 of 2136 engine cells exceed 5% and carry `!`; median within-process relative SD 0.48%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00452 ± 5.1316e-05 (W 4.69276e-05) | 0.00515 ± 7.56329e-05 (W 2.34521e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005749 ± 0.000166694 (W 0.000103886) | 0.00486 ± 1e-05 (W 5.55896e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0184 ± 0.000127071 (W 0.000266048) | 0.023489 ± 0.00037099 (W 0.000498257) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.019719 ± 5.61278e-05 (W 0.000156305) | 0.019889 ± 0.000141892 (W 0.000900866) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042818 ± 0.000893883 (W 0.000520305) | 0.056448 ± 0.00157179 (W 0.000853119) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.045949 ± 0.000516843 (W 0.00132549) | 0.047329 ± 0.000769701 (W 0.00110929) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.076018 ± 0.00162263 (W 0.00146402) | 0.178854 ± 0.000693715 (W 0.00159167) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.094797 ± 0.000835165 (W 0.000931518) | 0.094997 ± 0.000729817 (W 0.00233697) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.214994 ± 0.000215098 (W 0.00120758) | 1.50611 ± 0.011854 (W 0.0320388) | - | 🔵 colmat 7.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.429667 ± 0.00221524 (W 0.00368258) | 0.496234 ± 0.00734998 (W 0.00627948) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.95637 ± 0.00215741 (W 0.00222708) | 9.89105 ± 0.198991 (W 0.406558) | - | 🔵 colmat 10.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.79529 ± 0.0335241 (W 0.00296363) | 3.90856 ± 0.0402074 (W 0.0568481) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00827 ± 0.000234628 (W 5.03607e-05) | 0.00608 ± 3.78594e-05 (W 4.62731e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010909 ± 6.78994e-05 (W 6.17187e-05) | 0.007159 ± 4.14769e-05 (W 4.2145e-05) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.034159 ± 0.000500833 (W 0.000110227) | 0.028539 ± 0.000531633 (W 0.000109407) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040618 ± 0.000306904 (W 0.000122655) | 0.030919 ± 0.000248797 (W 0.000813959) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.087617 ± 0.000649254 (W 0.000854457) | 0.079478 ± 7.02875e-05 (W 9.93846e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.107576 ± 0.0007781 (W 0.000744488) | 0.088767 ± 0.00062426 (W 0.00142896) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.168965 ± 0.000820906 (W 0.000784297) | 0.203053 ± 0.000262222 (W 0.00118791) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.202664 ± 0.00301554 (W 0.00165836) | 0.208033 ± 0.000939273 (W 0.00158241) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.677548 ± 0.00384661 (W 0.00208162) | 2.03616 ± 0.00210063 (W 0.00771574) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.884241 ± 0.00406096 (W 0.00585507) | 1.84189 ± 0.0170617 (W 0.00635591) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.15319 ± 0.0147691 (W 0.00355749) | 12.1874 ± 0.0511392 (W 0.0180943) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.00988 ± 0.0391088 (W 0.0192026) | 11.9597 ± 0.613824 (W 0.0180317) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00216 ± 3.21455e-05 (W 1.41421e-05) | 0.00268 ± 1.52753e-05 (W 2.04939e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00215 ± 5.7735e-06 (W 4.20262e-05) | 0.00227 ± 2.08167e-05 (W 2.60768e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0076 ± 6.09945e-05 (W 5.07957e-05) | 0.01906 ± 2.25167e-05 (W 3.66374e-05) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00762 ± 2.88675e-05 (W 7.32816e-05) | 0.01106 ± 3.751e-05 (W 3.39146e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01721 ± 0.000358097 (W 0.000104963) | 0.095968 ± 0.0369298 (W 0.0322668) | - | 🔵 colmat 5.58× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017769 ± 0.000115529 (W 0.000116401) | 0.024179 ± 4.12351e-05 (W 0.000345822) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.027819 ± 0.000474377 (W 0.00016025) | 0.125627 ± 0.0025583 (W 0.0339287) | - | 🔵 colmat 4.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.033989 ± 0.000240069 (W 0.00038754) | 0.050838 ± 0.000475507 (W 0.00197354) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.116837 ± 0.000527162 (W 0.00132828) | 0.389888 ± 0.0275921 (W 0.0439987) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.127386 ± 0.000787041 (W 0.000436039) | 0.240662 ± 0.00147927 (W 0.0158408) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.607202 ± 0.00134362 (W 0.00290528) | 1.35607 ± 0.0775513 (W 0.0695778) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.522683 ± 0.0111117 (W 0.00200152) | 1.4509 ± 0.0163012 (W 0.0128592) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00068 ± 4.58258e-05 (W 1.78885e-05) | 0.00045 ± 5.7735e-06 (W 1.67332e-05) | 0.00035 ± 0 (W 2.34521e-05) | 🔴 colmat 1.51× slower than `faer` | 🔴 colmat 1.94× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0015 ± 1.1547e-05 (W 2.16795e-05) | 0.00098 ± 1e-05 (W 1.67332e-05) | 0.00073 ± 0 (W 2.38747e-05) | 🔴 colmat 1.53× slower than `faer` | 🔴 colmat 2.05× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00241 ± 3.05505e-05 (W 4.38178e-05) | 0.00171 ± 1.73205e-05 (W 2.16795e-05) | 0.00122 ± 1.1547e-05 (W 1.43248e-05) | 🔴 colmat 1.41× slower than `faer` | 🔴 colmat 1.98× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0038 ± 8.96289e-05 (W 5.56776e-05) | 0.00284 ± 5.03322e-05 (W 3.33647e-05) | 0.00181 ± 1.1547e-05 (W 2.07364e-05) | 🔴 colmat 1.34× slower than `faer` | 🔴 colmat 2.10× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0091 ± 0.000213378 (W 8.26087e-05) | 0.00762 ± 3.78594e-05 (W 4.52681e-05) | 0.00523 ± 2.08167e-05 (W 1.90578e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.021119 ± 0.00017 (W 0.00018032) | 0.020229 ± 0.00022723 (W 0.00019732) | 0.020489 ± 0.00105719 (W 0.000129164) | · | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00498 ± 3.01164e-05 (W 3.34395e-05) | 0.00562 ± 1.57162e-05 (W 4.33843e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00652 ± 2.12211e-05 (W 4.84376e-05) | 0.005729 ± 3.76431e-05 (W 0.000100221) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.017599 ± 0.000191808 (W 0.000294075) | 0.024289 ± 0.000436876 (W 0.000443331) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021169 ± 5.2915e-05 (W 0.000237498) | 0.01995 ± 4.57202e-05 (W 0.000630028) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.033689 ± 0.000553745 (W 0.000290293) | 0.055458 ± 0.00123813 (W 0.000394757) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048379 ± 0.000236982 (W 0.00158395) | 0.045579 ± 0.000391195 (W 0.00156935) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.057828 ± 0.000164418 (W 0.000578855) | 0.138866 ± 0.00125079 (W 0.0021043) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.068528 ± 0.000382143 (W 0.000247245) | 0.091998 ± 0.00259835 (W 0.00339315) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.228322 ± 0.000197662 (W 0.00128992) | 1.09431 ± 0.0124699 (W 0.0253987) | - | 🔵 colmat 4.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.259912 ± 0.00117421 (W 0.000790082) | 0.458266 ± 0.00493955 (W 0.00469986) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.89804 ± 0.00041167 (W 0.00252516) | 7.6634 ± 0.0231871 (W 0.167741) | - | 🔵 colmat 8.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.08154 ± 0.000916921 (W 0.00318688) | 3.63994 ± 0.0260961 (W 0.0490595) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.012619 ± 2.08167e-05 (W 6.85434e-05) | 0.028119 ± 1.52753e-05 (W 0.000345554) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026269 ± 0.000107858 (W 0.000147241) | 0.135456 ± 0.00152007 (W 0.00108346) | - | 🔵 colmat 5.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.063828 ± 0.0003005 (W 0.000120748) | 0.282031 ± 0.00158951 (W 0.00274486) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.122406 ± 0.000644386 (W 0.000866484) | 0.478465 ± 0.00224291 (W 0.00343978) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.425687 ± 0.00261338 (W 0.00190867) | 2.03302 ± 0.0127984 (W 0.00900455) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.78269 ± 0.00334506 (W 0.00465421) | 12.4007 ± 0.0224891 (W 0.0445738) | - | 🔵 colmat 6.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.020619 ± 4.16333e-05 (W 6.15565e-05) | 0.035649 ± 0.000381969 (W 0.000393256) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.013849 ± 8.02932e-05 (W 4.79927e-05) | 0.030529 ± 0.000138564 (W 0.000244806) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.046808 ± 0.000648773 (W 0.000266371) | 0.160165 ± 0.00108408 (W 0.00119845) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046479 ± 0.000255794 (W 0.000241009) | 0.119386 ± 0.00103002 (W 0.000948189) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.098827 ± 0.000494551 (W 0.000483618) | 0.323 ± 0.00047085 (W 0.00135964) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.121996 ± 0.000329136 (W 0.000989035) | 0.255172 ± 0.0013958 (W 0.00261385) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.197793 ± 0.00158553 (W 0.0013179) | 0.558023 ± 0.00440963 (W 0.00289383) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.251682 ± 0.0017872 (W 0.00134137) | 0.420428 ± 0.00478128 (W 0.00248668) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.613161 ± 0.00420202 (W 0.00206299) | 2.20297 ± 0.0148068 (W 0.0122845) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.941031 ± 0.0033205 (W 0.00546353) | 1.40876 ± 0.00292759 (W 0.0154296) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.41554 ± 0.0482292 (W 0.00568765) | 14.163 ± 0.0675635 (W 0.0233229) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.17161 ± 0.00252827 (W 0.00815861) | 6.56355 ± 0.0333253 (W 0.0207108) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040269 ± 0.000246408 (W 0.000108532) | 0.093107 ± 4.50925e-05 (W 0.000105451) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040429 ± 0.00016204 (W 0.000115643) | 0.093417 ± 0.000252389 (W 0.000817699) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.143595 ± 0.00103273 (W 0.000197783) | 0.341719 ± 0.000202164 (W 0.00140609) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.145326 ± 0.000759408 (W 0.000321449) | 0.342079 ± 0.000387501 (W 0.00129494) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.344339 ± 0.00224769 (W 0.000700693) | 0.787625 ± 0.00117577 (W 0.00096936) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.347799 ± 0.00213672 (W 0.00071877) | 0.785355 ± 0.00474444 (W 0.000991066) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.64355 ± 0.00287571 (W 0.00156934) | 1.44089 ± 0.000691392 (W 0.0032979) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.649031 ± 0.00371142 (W 0.00188303) | 1.43858 ± 0.00357641 (W 0.00307782) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.71562 ± 0.0029929 (W 0.0122176) | 6.89834 ± 0.00730573 (W 0.00410769) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.7186 ± 0.0112235 (W 0.00241873) | 6.91583 ± 0.0244433 (W 0.00342591) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.4486 ± 0.0417523 (W 0.0115913) | 30.4399 ± 0.154705 (W 0.0407508) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.4269 ± 0.00513398 (W 0.0124504) | 30.4642 ± 0.757174 (W 0.0592231) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104057 ± 0.000376931 (W 0.00012442) | 0.120597 ± 9.15442e-05 (W 0.000929539) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104167 ± 8.17945e-05 (W 0.000165561) | 0.121827 ± 0.000483464 (W 0.000176011) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.354219 ± 0.00132548 (W 0.00151721) | 0.597531 ± 0.000868735 (W 0.00094487) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.356409 ± 0.00173877 (W 0.000932877) | 0.599331 ± 0.000786405 (W 0.00176716) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.729477 ± 0.00178966 (W 0.000805237) | 1.38412 ± 0.00273531 (W 0.00147526) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.730437 ± 0.00179641 (W 0.00192614) | 1.38732 ± 0.00184975 (W 0.00101827) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.27945 ± 0.00241294 (W 0.00322753) | 1.81818 ± 0.00555354 (W 0.00839468) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.29277 ± 0.0040784 (W 0.00205711) | 1.81944 ± 0.00868455 (W 0.0049385) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.99272 ± 0.0079154 (W 0.00513908) | 8.44522 ± 0.0112826 (W 0.0146806) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 5.036 ± 0.00802709 (W 0.01231) | 8.46132 ± 0.0606739 (W 0.0162126) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.9355 ± 0.736185 (W 0.0172297) | 37.1301 ± 0.0547868 (W 0.0463244) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 22.9582 ± 0.0400078 (W 0.0184808) | 37.2079 ± 0.0256281 (W 0.137845) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.040399 ± 0.000127307 (W 0.000121083) | 0.074048 ± 0.000155349 (W 0.000148261) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.040708 ± 0.000187662 (W 0.000101377) | 0.074668 ± 3.27159e-05 (W 0.00116449) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.107256 ± 0.000387776 (W 0.000372054) | 0.31677 ± 0.00032909 (W 0.000715345) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.115446 ± 0.0013159 (W 0.000438126) | 0.31788 ± 0.000480812 (W 0.0018368) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.218313 ± 0.00107342 (W 0.00141935) | 0.745346 ± 0.00134211 (W 0.00168167) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.218673 ± 0.000347755 (W 0.000651857) | 0.746606 ± 0.00142 (W 0.00157559) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.367749 ± 0.00130798 (W 0.00139682) | 1.42916 ± 0.00188499 (W 0.00243204) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.370908 ± 0.00323416 (W 0.0018843) | 1.43144 ± 0.00169554 (W 0.00179517) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.36597 ± 0.00198083 (W 0.00364028) | 4.38946 ± 0.014767 (W 0.0114217) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.34744 ± 0.00559283 (W 0.00306449) | 4.3689 ± 0.0240203 (W 0.00966526) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.25741 ± 0.0234546 (W 0.0122154) | 16.474 ± 0.366112 (W 0.0129719) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.05455 ± 0.0254958 (W 0.0103324) | 15.9514 ± 0.0532808 (W 0.0230702) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.276802 ± 0.000369089 (W 0.00141867) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 1.5074 ± 0.0211746 (W 0.00212351) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.32293 ± 0.0104696 (W 0.00738148) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.51259 ± 0.0188603 (W 0.0134504) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 23.0367 ± 0.0135591 (W 0.0383844) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 153.703 ± 0.204857 (W 0.0614416) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0038 ± 0.000134536 (W 9.60729e-05) | 0.00447 ± 1.1547e-05 (W 3.91152e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00374 ± 3.60555e-05 (W 8.53229e-05) | 0.00452 ± 4.50925e-05 (W 5.41295e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01148 ± 7.53459e-05 (W 0.000166476) | 0.011429 ± 4.2194e-05 (W 0.000154855) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.012499 ± 0.000120168 (W 0.000385574) | 0.01169 ± 0.000118154 (W 0.000199424) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.024509 ± 9.50438e-05 (W 0.000179666) | 0.02436 ± 0.000221518 (W 0.000148423) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.025979 ± 0.000475195 (W 0.000288912) | 0.024349 ± 0.000277549 (W 0.000162149) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.043338 ± 0.000566657 (W 0.000546784) | 0.041519 ± 6.80686e-05 (W 0.000561845) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.043418 ± 0.000357911 (W 0.000291164) | 0.041298 ± 0.000264765 (W 0.000347763) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.236092 ± 0.00103161 (W 0.00172315) | 0.242202 ± 0.00380688 (W 0.00174017) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.238182 ± 0.000515859 (W 0.00205722) | 0.238832 ± 0.00079573 (W 0.00157842) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.8443 ± 0.0413966 (W 0.00691916) | 1.855 ± 0.00808769 (W 0.00434347) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.90334 ± 0.0402426 (W 0.00424781) | 1.85891 ± 0.03845 (W 0.00509391) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00359 ± 2.08167e-05 (W 4.94975e-05) | 0.00391 ± 6.08276e-05 (W 3.03315e-05) | 0.0069 ± 3.55949e-05 (W 4.27224e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004619 ± 5.87963e-05 (W 7.10085e-05) | 0.00481 ± 7.63763e-05 (W 3.15151e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01413 ± 4.0501e-05 (W 0.000133362) | 0.01631 ± 0.000164135 (W 0.000627439) | 0.022749 ± 0.0001861 (W 8.58848e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016019 ± 0.000122202 (W 8.91981e-05) | 0.018809 ± 0.0001395 (W 0.000707106) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.0264 ± 1.70392e-05 (W 0.000202463) | 0.035599 ± 0.000524309 (W 0.000980112) | 0.050529 ± 0.000310215 (W 0.000160478) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037899 ± 0.000112694 (W 0.00143876) | 0.045579 ± 0.000506212 (W 0.000498662) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.047679 ± 0.000282902 (W 0.000455605) | 0.072218 ± 0.00230934 (W 0.00355777) | 0.092457 ± 0.000112694 (W 0.000777316) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.080927 ± 0.000115326 (W 0.000519237) | 0.080807 ± 0.000398569 (W 0.00247775) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.184654 ± 0.0013796 (W 0.00139485) | 0.391587 ± 0.00395081 (W 0.0061258) | 0.190994 ± 0.00184987 (W 0.00105094) | 🔵 colmat 2.12× faster than `faer` | · |  |
| `lu/n256/b1 [api-inclusive]` | 0.372289 ± 0.00082836 (W 0.00162956) | 0.404417 ± 0.0022772 (W 0.008872) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.794404 ± 0.00441066 (W 0.00168483) | 1.8126 ± 0.0416842 (W 0.0554411) | 0.976139 ± 0.00997622 (W 0.00393042) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.57361 ± 0.0172024 (W 0.00510994) | 1.88488 ± 0.0131685 (W 0.0486822) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00865 ± 0.000537153 (W 3.93484e-05) | 0.00607 ± 5.7735e-07 (W 4.01522e-05) | 0.016659 ± 4.33628e-05 (W 7.42718e-05) | 🔴 colmat 1.43× slower than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0096 ± 7.50555e-05 (W 5.62334e-05) | 0.007059 ± 3.59212e-05 (W 4.52681e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.034169 ± 0.000179258 (W 9.26402e-05) | 0.028189 ± 0.000219317 (W 7.42967e-05) | 0.128036 ± 0.000259423 (W 0.000690992) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 3.75× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036739 ± 0.000121244 (W 9.6152e-05) | 0.030529 ± 0.000498029 (W 0.000157575) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.088927 ± 0.000584123 (W 0.000539602) | 0.079308 ± 7.03586e-05 (W 0.000104548) | 0.432656 ± 0.001165 (W 0.00111052) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 4.87× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.099537 ± 0.000376404 (W 0.00113485) | 0.087737 ± 0.000166433 (W 0.000229696) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.160335 ± 0.000943981 (W 0.00133621) | 0.198864 ± 0.0013647 (W 0.00110365) | 1.03689 ± 0.00184705 (W 0.00239665) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 6.47× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.186415 ± 0.00056221 (W 0.0020014) | 0.192154 ± 0.000785048 (W 0.000761446) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.671598 ± 0.00368074 (W 0.00127458) | 1.8433 ± 0.00330626 (W 0.00504622) | 8.79988 ± 0.0113212 (W 0.012643) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 13.10× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.821134 ± 0.0047766 (W 0.00163715) | 1.73409 ± 0.00524983 (W 0.008859) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.34292 ± 0.00454959 (W 0.00734432) | 10.378 ± 0.0208315 (W 0.0159179) | 70.442 ± 0.153514 (W 0.0454746) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 21.07× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.77121 ± 0.0100372 (W 0.00903174) | 9.80048 ± 0.0360074 (W 0.0200722) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00168 ± 2.64575e-05 (W 1.30384e-05) | 0.00184 ± 1e-05 (W 1.14018e-05) | 0.002 ± 3.51188e-05 (W 4.04252e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00214 ± 2.08167e-05 (W 3.63318e-05) | 0.002199 ± 1.00167e-05 (W 2.19089e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00621 ± 5.34821e-05 (W 3.05483e-05) | 0.00982 ± 3.25115e-05 (W 3.3709e-05) | 0.00801 ± 0.000233432 (W 6.21707e-05) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00752 ± 2.51661e-05 (W 8.42099e-05) | 0.010849 ± 3e-05 (W 4.58726e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01479 ± 0.000272116 (W 7.78608e-05) | 0.0206 ± 0.000252171 (W 0.00025868) | 0.02202 ± 0.000516759 (W 7.55725e-05) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017529 ± 0.000145258 (W 0.000194338) | 0.023799 ± 0.00035512 (W 0.000283348) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.024829 ± 0.000194679 (W 0.000194551) | 0.040208 ± 0.00111779 (W 0.0023228) | 0.056948 ± 0.000382797 (W 0.000209638) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.02986 ± 0.000304073 (W 0.000122597) | 0.045649 ± 0.000777052 (W 0.000929168) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.086098 ± 0.000612158 (W 0.000334622) | 0.173644 ± 0.00299871 (W 0.00595627) | 0.140195 ± 0.000722558 (W 0.0017092) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.103527 ± 0.00118199 (W 0.000407995) | 0.192554 ± 0.00106197 (W 0.00513818) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.375048 ± 0.00245398 (W 0.00174952) | 0.592551 ± 0.00560098 (W 0.0278704) | 0.849432 ± 0.00671665 (W 0.00742711) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.438396 ± 0.00291079 (W 0.00208117) | 0.634601 ± 0.018098 (W 0.0156643) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00062 ± 1.73205e-05 (W 2.07364e-05) | 0.00051 ± 0 (W 1.51658e-05) | 0.00033 ± 0 (W 2.16795e-05) | 🔴 colmat 1.22× slower than `faer` | 🔴 colmat 1.88× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00129 ± 1e-05 (W 4.06202e-05) | 0.00113 ± 5.7735e-06 (W 1.09545e-05) | 0.00069 ± 0 (W 2.34521e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00211 ± 4.3589e-05 (W 4.02492e-05) | 0.00192 ± 1.1547e-05 (W 1.81659e-05) | 0.00114 ± 5.7735e-06 (W 1.14018e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.85× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00356 ± 1.52753e-05 (W 3.31662e-05) | 0.00329 ± 3.05505e-05 (W 2.94958e-05) | 0.00171 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 2.08× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00926 ± 0.0001245 (W 0.000237205) | 0.00847 ± 5e-05 (W 2.58496e-05) | 0.00501 ± 5.7735e-06 (W 2.13588e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.85× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.023799 ± 0.000114282 (W 0.000167473) | 0.023959 ± 0.000363456 (W 0.000207116) | 0.020549 ± 0.000440719 (W 0.000220335) | · | 🔴 colmat 1.16× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004249 ± 3.23574e-05 (W 2.91548e-05) | 0.00426 ± 3.52184e-05 (W 3.04959e-05) | 0.00693 ± 3.05505e-05 (W 6.68745e-05) | · | 🔵 colmat 1.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00533 ± 1e-05 (W 3.24684e-05) | 0.00518 ± 4.58258e-05 (W 3.67859e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01499 ± 7.22519e-05 (W 9.78279e-05) | 0.016709 ± 5.9808e-05 (W 0.000388701) | 0.02226 ± 8.28674e-05 (W 9.54584e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017149 ± 4.96689e-05 (W 0.000158333) | 0.018969 ± 0.000365103 (W 0.000667969) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028039 ± 0.000133167 (W 0.000201559) | 0.035249 ± 0.000304517 (W 0.00032196) | 0.049619 ± 0.00020502 (W 0.000180578) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040298 ± 0.0003061 (W 0.000310495) | 0.044939 ± 0.000307799 (W 0.00200569) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.048788 ± 0.00021362 (W 0.000307619) | 0.065658 ± 0.00154593 (W 0.00205308) | 0.091187 ± 9.20887e-05 (W 0.00024224) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.054419 ± 0.000270001 (W 0.000188741) | 0.078988 ± 0.00049914 (W 0.00248217) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.173845 ± 0.00138619 (W 0.00143189) | 0.34615 ± 0.00241827 (W 0.00565393) | 0.183434 ± 0.00182155 (W 0.00115539) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.203784 ± 0.000462313 (W 0.00139849) | 0.36667 ± 0.00341814 (W 0.00453666) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.721448 ± 0.00181481 (W 0.00256162) | 1.56482 ± 0.0402454 (W 0.0619474) | 0.98558 ± 0.00497995 (W 0.00273312) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.55464 ± 0.00830974 (W 0.00723705) | 1.63954 ± 0.028884 (W 0.0520289) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00571 ± 6.02771e-05 (W 2.90207e-05) | 0.02093 ± 0.000286636 (W 0.000310329) | 0.00704 ± 4.6188e-05 (W 6.07799e-05) | 🔵 colmat 3.67× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020609 ± 0.000110604 (W 2.54028e-05) | 0.094717 ± 0.000762955 (W 0.000694572) | 0.035599 ± 0.000180093 (W 9.90414e-05) | 🔵 colmat 4.60× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.052419 ± 0.000101129 (W 7.33505e-05) | 0.187144 ± 0.000797392 (W 0.00168226) | 0.111286 ± 0.00050056 (W 0.000313245) | 🔵 colmat 3.57× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107196 ± 0.00104201 (W 0.000243426) | 0.273721 ± 0.00203595 (W 0.00253983) | 0.120747 ± 0.000947643 (W 0.00142888) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.376688 ± 0.0035036 (W 0.00113227) | 0.821653 ± 0.0071829 (W 0.00304482) | 0.389448 ± 0.00196707 (W 0.00169483) | 🔵 colmat 2.18× faster than `faer` | · |  |
| `qr_factor/n512/b1` | 1.60421 ± 0.00536442 (W 0.00279457) | 2.53523 ± 0.0160996 (W 0.0116446) | 2.26463 ± 0.00646799 (W 0.00666603) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011199 ± 8.07279e-05 (W 2.92797e-05) | 0.028639 ± 0.000357957 (W 0.000324623) | 0.01419 ± 0.000167432 (W 0.000105087) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01269 ± 0.00022974 (W 4.695e-05) | 0.029899 ± 0.000488092 (W 0.00038713) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.038659 ± 0.000142945 (W 0.000125786) | 0.112227 ± 0.000660508 (W 0.000824979) | 0.061258 ± 7.97517e-05 (W 0.000245764) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.042589 ± 0.000178551 (W 0.000165258) | 0.115916 ± 0.00067785 (W 0.000662274) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.084997 ± 0.00072298 (W 0.000277705) | 0.227263 ± 0.00216116 (W 0.00165304) | 0.159705 ± 0.00134101 (W 0.000788121) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.113846 ± 0.000579511 (W 0.0010881) | 0.254762 ± 0.00209039 (W 0.00168132) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.170544 ± 0.000285196 (W 0.0010398) | 0.34714 ± 0.00302541 (W 0.00178518) | 0.214114 ± 0.000979332 (W 0.00187617) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.236073 ± 0.00048902 (W 0.00130482) | 0.405068 ± 0.00266659 (W 0.00211127) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.558162 ± 0.000380667 (W 0.0017877) | 1.00656 ± 0.00370135 (W 0.00366704) | 1.01913 ± 0.00338916 (W 0.00262891) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.867534 ± 0.00352189 (W 0.00366902) | 1.30771 ± 0.00321626 (W 0.00632483) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.75466 ± 0.00661215 (W 0.00444031) | 3.6978 ± 0.0264106 (W 0.0162265) | 6.16575 ± 0.0352064 (W 0.0185482) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.93394 ± 0.0104929 (W 0.0112107) | 4.58203 ± 0.0188421 (W 0.0130469) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039808 ± 0.000222299 (W 0.000141319) | 0.094247 ± 0.00036756 (W 7.94984e-05) | 0.037349 ± 0.000471017 (W 4.36486e-05) | 🔵 colmat 2.37× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040098 ± 0.000305582 (W 0.000114526) | 0.094517 ± 0.000150111 (W 0.000888358) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144746 ± 0.000531269 (W 0.000305731) | 0.355509 ± 0.000588473 (W 0.00100374) | 0.162745 ± 0.000216842 (W 0.00092302) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146415 ± 0.000454379 (W 0.000183096) | 0.355579 ± 0.000575144 (W 0.00168943) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.352089 ± 0.00171823 (W 0.00126216) | 0.790874 ± 0.000393993 (W 0.00142989) | 0.381068 ± 0.0015012 (W 0.00136283) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.351829 ± 0.00194392 (W 0.0011402) | 0.794555 ± 0.000668012 (W 0.001275) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.63329 ± 0.00232159 (W 0.00160873) | 1.40157 ± 0.00386841 (W 0.00423817) | 0.715118 ± 0.00149764 (W 0.00878187) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.636171 ± 0.0026026 (W 0.00239671) | 1.39482 ± 0.00362578 (W 0.00407723) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.63524 ± 0.00655643 (W 0.00855628) | 6.77867 ± 0.00396448 (W 0.00906324) | 3.95982 ± 0.00588796 (W 0.00746598) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.64921 ± 0.00271724 (W 0.00641794) | 6.79676 ± 0.00494874 (W 0.00640986) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.3842 ± 0.0252103 (W 0.0173194) | 28.7181 ± 0.369434 (W 0.032181) | 18.5507 ± 0.184694 (W 0.242292) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 11.3959 ± 0.00195019 (W 0.00903402) | 28.4687 ± 0.0519082 (W 0.0314865) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.105577 ± 0.000287066 (W 0.000143336) | 0.121576 ± 0.000177858 (W 0.000250599) | 0.116136 ± 0.000324603 (W 0.000879353) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.105816 ± 0.000259095 (W 0.000169851) | 0.122687 ± 0.000455496 (W 0.00021269) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.356558 ± 0.000444882 (W 0.000524918) | 0.62523 ± 0.000992287 (W 0.000942441) | 0.421386 ± 0.000735697 (W 0.00121589) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.357768 ± 0.00075814 (W 0.000897306) | 0.63046 ± 0.00236057 (W 0.00128167) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.737816 ± 0.00242933 (W 0.00158354) | 1.38153 ± 0.00171418 (W 0.00170753) | 0.888782 ± 0.00194228 (W 0.00183807) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.741046 ± 0.00371046 (W 0.00107112) | 1.38437 ± 0.000811831 (W 0.00125866) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.26708 ± 0.000824243 (W 0.00185089) | 1.79862 ± 0.00484265 (W 0.00656804) | 1.67433 ± 0.00329589 (W 0.00469264) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.2732 ± 0.00197072 (W 0.00241139) | 1.81187 ± 0.00195096 (W 0.00504227) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.91164 ± 0.0138122 (W 0.00843515) | 8.37177 ± 0.0108364 (W 0.0163639) | 8.15878 ± 0.0289769 (W 0.0128182) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.92346 ± 0.0180902 (W 0.00791141) | 8.39832 ± 0.0111534 (W 0.0187629) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 20.8382 ± 0.00783263 (W 0.0207749) | 35.2104 ± 0.112531 (W 0.0308584) | 44.9083 ± 0.334323 (W 0.212367) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 20.9409 ± 0.0127297 (W 0.0287005) | 35.2267 ± 0.128459 (W 0.144471) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.040348 ± 6.82422e-05 (W 0.000104619) | 0.074117 ± 0.000112385 (W 0.000123484) | 0.067258 ± 0.000380832 (W 0.000802452) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.040748 ± 9.66282e-05 (W 0.000203171) | 0.074828 ± 0.000279762 (W 0.00066906) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.106967 ± 0.00106794 (W 0.000398696) | 0.31687 ± 0.000289885 (W 0.00112128) | 0.175775 ± 0.000200816 (W 0.000892952) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.108277 ± 0.00340857 (W 0.000354341) | 0.31777 ± 0.000455009 (W 0.00108838) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 0.215833 ± 0.00161051 (W 0.0013935) | 0.744406 ± 0.00289663 (W 0.00154937) | 0.385357 ± 0.000156387 (W 0.00165566) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.218493 ± 0.00132616 (W 0.0014559) | 0.746436 ± 0.000815847 (W 0.00151141) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.367999 ± 0.00151057 (W 0.0015355) | 1.42582 ± 0.0019387 (W 0.00133244) | 0.699528 ± 0.00213217 (W 0.00198421) | 🔵 colmat 3.87× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.366709 ± 0.00151056 (W 0.00213593) | 1.42792 ± 0.000446147 (W 0.000953198) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.33154 ± 0.00245355 (W 0.001837) | 4.35645 ± 0.011241 (W 0.00756148) | 3.10142 ± 0.0103203 (W 0.0058698) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.31107 ± 0.00432127 (W 0.00223976) | 4.29051 ± 0.00462433 (W 0.00952743) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.11721 ± 0.0218904 (W 0.00714611) | 15.21 ± 0.0842182 (W 0.0103747) | 13.7249 ± 0.0785307 (W 0.0178175) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 5.94204 ± 0.0450159 (W 0.019192) | 15.1307 ± 0.0366539 (W 0.0141229) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.3024 ± 0.000187705 (W 0.00103093) | - | 0.206784 ± 0.000178429 (W 0.00206914) | - | 🔴 colmat 1.46× slower than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 1.48293 ± 0.00357388 (W 0.00262078) | - | 1.19972 ± 0.000810329 (W 0.00163907) | - | 🔴 colmat 1.24× slower than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.14206 ± 0.00437354 (W 0.00377505) | - | 3.61373 ± 0.00698469 (W 0.00386872) | - | 🔵 colmat 1.15× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.38738 ± 0.00687114 (W 0.00873454) | - | 6.74575 ± 0.031041 (W 0.00535829) | - | 🔵 colmat 1.25× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 23.0554 ± 0.0493338 (W 0.0232284) | - | 26.8038 ± 0.0519916 (W 0.0197941) | - | 🔵 colmat 1.16× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 155.424 ± 0.127325 (W 0.0669255) | - | 319.576 ± 1.46646 (W 0.225165) | - | 🔵 colmat 2.06× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00408 ± 7.37111e-05 (W 0.000103053) | 0.00444 ± 1e-05 (W 4.1919e-05) | 0.02611 ± 0.000376325 (W 0.000891261) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 6.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00411 ± 2.64575e-05 (W 0.000155306) | 0.00448 ± 1.1547e-05 (W 4.18234e-05) | 0.00771 ± 6.55744e-05 (W 1.15412e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.011879 ± 0.000143841 (W 0.000189801) | 0.01186 ± 0.000107503 (W 0.000245887) | 0.062078 ± 0.000586032 (W 0.00407939) | · | 🔵 colmat 5.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01147 ± 5.50757e-05 (W 0.000108841) | 0.01176 ± 7e-05 (W 0.000151721) | 0.025409 ± 5.56776e-05 (W 0.000156624) | · | 🔵 colmat 2.22× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.024269 ± 8.73689e-05 (W 0.000119642) | 0.02381 ± 0.000177371 (W 0.00032775) | 0.083638 ± 0.00103646 (W 0.00367167) | · | 🔵 colmat 3.45× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.024079 ± 0.000275155 (W 0.000282577) | 0.02402 ± 0.000333977 (W 0.000884392) | 0.048758 ± 0.00023381 (W 0.000263251) | · | 🔵 colmat 2.02× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.042678 ± 0.000291216 (W 0.00023009) | 0.041968 ± 9.59184e-05 (W 0.000302043) | 0.271341 ± 0.00417098 (W 0.00429015) | · | 🔵 colmat 6.36× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.042538 ± 0.000417373 (W 0.000272366) | 0.042088 ± 9.66454e-05 (W 0.000258554) | 0.092747 ± 0.000301209 (W 0.000798793) | · | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.236023 ± 0.00145411 (W 0.00127885) | 0.237493 ± 0.000816639 (W 0.00201233) | 1.33543 ± 0.0199058 (W 0.00441167) | · | 🔵 colmat 5.66× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.238172 ± 0.00153684 (W 0.00144158) | 0.239303 ± 0.00244513 (W 0.00138161) | 0.63575 ± 0.00307622 (W 0.00279259) | · | 🔵 colmat 2.67× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.89999 ± 0.0119101 (W 0.00321549) | 1.86428 ± 0.0273338 (W 0.00868351) | 10.7403 ± 0.0237417 (W 0.0215945) | · | 🔵 colmat 5.65× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.86909 ± 0.0252198 (W 0.00664663) | 1.85344 ± 0.0444122 (W 0.0042228) | 3.89619 ± 0.0157702 (W 0.0152274) | · | 🔵 colmat 2.08× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008579 ± 6.20511e-05 (W 8.63782e-05) | 0.00714 ± 2.82902e-05 (W 2.19591e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010379 ± 4.57202e-05 (W 4.14524e-05) | 0.00779 ± 2.3094e-05 (W 7.19458e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.035428 ± 0.000110002 (W 0.000293002) | 0.032209 ± 0.000255343 (W 0.000149499) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.037379 ± 0.000167482 (W 0.000221899) | 0.031949 ± 7.23418e-05 (W 0.000274317) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.077677 ± 0.000596294 (W 0.000776188) | 0.081387 ± 0.000286182 (W 0.000866135) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.116046 ± 0.000781593 (W 0.00139187) | 0.078968 ± 0.00165168 (W 0.00179098) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.126806 ± 0.000250599 (W 0.000927145) | 0.371938 ± 0.000776396 (W 0.00428763) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.214034 ± 0.0013845 (W 0.00126503) | 0.187105 ± 0.00039975 (W 0.00200909) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.487845 ± 0.000982904 (W 0.00213459) | 2.87247 ± 0.00926109 (W 0.0657104) | - | 🔵 colmat 5.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.895252 ± 0.00109175 (W 0.00274061) | 1.26489 ± 0.0445336 (W 0.0121319) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.15577 ± 0.00334647 (W 0.00249772) | 11.0078 ± 0.228625 (W 0.57646) | - | 🔵 colmat 5.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.83544 ± 0.00822571 (W 0.00608919) | 5.07327 ± 0.0363676 (W 0.0623262) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0119 ± 0.000118462 (W 4.28171e-05) | 0.00906 ± 2.64575e-05 (W 2.71698e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.015209 ± 0.000365582 (W 9.12595e-05) | 0.01033 ± 1.52753e-05 (W 6.94068e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.057368 ± 0.00083553 (W 0.000503306) | 0.055598 ± 4.04145e-05 (W 0.000256675) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.067508 ± 0.000424111 (W 0.000386104) | 0.060578 ± 0.000378946 (W 0.00033611) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.128986 ± 0.000674117 (W 0.000690824) | 0.170765 ± 0.000148325 (W 0.000701762) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.190544 ± 0.00166368 (W 0.00124696) | 0.175125 ± 0.000183303 (W 0.000861812) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.261392 ± 0.00174473 (W 0.00229412) | 0.522704 ± 0.0025777 (W 0.00354239) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.34653 ± 0.00159831 (W 0.00129607) | 0.511744 ± 0.00255846 (W 0.00330442) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.1449 ± 0.000662563 (W 0.00178837) | 4.23181 ± 0.0233147 (W 0.00811354) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.56862 ± 0.00664992 (W 0.00395157) | 4.25752 ± 0.148461 (W 0.00746529) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 6.55893 ± 0.0401987 (W 0.014533) | 18.8045 ± 0.0690827 (W 0.0279625) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.28786 ± 0.0598713 (W 0.0117339) | 19.3543 ± 0.66075 (W 0.0291159) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00338 ± 9.07377e-05 (W 4.72229e-05) | 0.008489 ± 2.51064e-05 (W 1.89789e-05) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00351 ± 8.3865e-05 (W 3.4831e-05) | 0.00348 ± 5.7735e-06 (W 3.14356e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01709 ± 8.0829e-05 (W 0.000103375) | 0.067128 ± 0.000192959 (W 0.000181114) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017989 ± 9.88956e-05 (W 0.000146087) | 0.020149 ± 5.08626e-05 (W 0.000830678) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.041249 ± 0.000465489 (W 0.000189151) | 0.102777 ± 0.0104384 (W 0.0662843) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.043538 ± 0.000282153 (W 0.00016563) | 0.050409 ± 0.000295162 (W 0.000721781) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.070888 ± 0.000259679 (W 0.000393861) | 0.489574 ± 0.00102208 (W 0.0659865) | - | 🔵 colmat 6.91× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.082697 ± 0.000314977 (W 0.000103847) | 0.107197 ± 0.000592818 (W 0.000971001) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.258482 ± 0.000420159 (W 0.000933933) | 1.18048 ± 0.00167026 (W 0.0613427) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.304241 ± 0.00178874 (W 0.000990102) | 0.570172 ± 0.0461048 (W 0.0052855) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.01739 ± 0.00476272 (W 0.00231202) | 2.87759 ± 0.0617198 (W 0.0495047) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.40356 ± 0.00376476 (W 0.0376362) | 2.12908 ± 0.00992178 (W 0.0617661) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00084 ± 1.52753e-05 (W 3.27109e-05) | 0.0007 ± 5.7735e-06 (W 1.64317e-05) | 0.00064 ± 0 (W 1.34164e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002 ± 3.4641e-05 (W 2.38747e-05) | 0.00173 ± 0 (W 1.51658e-05) | 0.00166 ± 1e-05 (W 1.49064e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00354 ± 4.0501e-05 (W 5.89915e-05) | 0.003189 ± 7.64875e-05 (W 2.60231e-05) | 0.00314 ± 1.73205e-05 (W 1.51658e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00529 ± 3.51188e-05 (W 5.60999e-05) | 0.00477 ± 1.95021e-05 (W 1.61307e-05) | 0.00505 ± 1.1547e-05 (W 2.30217e-05) | 🔴 colmat 1.11× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01289 ± 7.50555e-05 (W 0.000116457) | 0.0151 ± 0.000128791 (W 0.000794416) | 0.017369 ± 0.000134525 (W 4.06116e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035369 ± 0.000110151 (W 0.000189793) | 0.041148 ± 0.0001555 (W 0.000272432) | 0.064838 ± 0.000328684 (W 0.000115239) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0088 ± 3.10966e-05 (W 4.14886e-05) | 0.007889 ± 3.19427e-05 (W 4.76886e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011379 ± 4.72582e-05 (W 6.60856e-05) | 0.00868 ± 7.3146e-05 (W 6.13213e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031519 ± 0.000144338 (W 0.000364321) | 0.034069 ± 0.000443772 (W 0.000186145) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.038488 ± 0.000273825 (W 0.000207577) | 0.033499 ± 8.0829e-05 (W 8.92749e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.064638 ± 0.000783518 (W 0.000639781) | 0.083237 ± 0.000636632 (W 0.00113393) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.076748 ± 0.000307198 (W 0.000544482) | 0.083087 ± 0.0014151 (W 0.00119379) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.107536 ± 0.000301209 (W 0.000596248) | 0.255912 ± 0.000959236 (W 0.00240124) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.135316 ± 0.000507593 (W 0.000414528) | 0.183284 ± 0.0010625 (W 0.00209793) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.477095 ± 0.00162032 (W 0.00154013) | 2.10995 ± 0.0246809 (W 0.0340911) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.550162 ± 0.000531442 (W 0.00235283) | 0.963161 ± 0.0141068 (W 0.00769305) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.10151 ± 0.0211905 (W 0.00287894) | 8.67995 ± 0.166706 (W 0.171912) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.76063 ± 0.00932029 (W 0.0281914) | 4.96765 ± 0.0367316 (W 0.0409108) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02369 ± 0.000161711 (W 0.000316486) | 0.039559 ± 0.000100664 (W 0.000241845) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.059598 ± 0.000320208 (W 0.000119917) | 0.185424 ± 0.000870019 (W 0.00145771) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.174454 ± 0.000459054 (W 0.000793356) | 0.361229 ± 0.00435771 (W 0.00222878) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.280711 ± 0.000260577 (W 0.00132438) | 0.64732 ± 0.00233172 (W 0.00266453) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.889412 ± 0.00361772 (W 0.00180406) | 3.19887 ± 0.0654755 (W 0.00862194) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.1991 ± 0.0157754 (W 0.00963443) | 13.4735 ± 0.199616 (W 0.0385662) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.040909 ± 7.80833e-05 (W 0.000441956) | 0.059978 ± 6.4291e-05 (W 0.000382361) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024839 ± 0.000361985 (W 6.03506e-05) | 0.054278 ± 0.0001555 (W 0.000420046) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.096257 ± 0.000616117 (W 0.000277164) | 0.247992 ± 0.00133011 (W 0.000965638) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.115426 ± 0.000714652 (W 0.00120728) | 0.210823 ± 0.00301647 (W 0.00231284) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.250752 ± 0.000871799 (W 0.000526374) | 0.467036 ± 0.00192243 (W 0.00246505) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.32361 ± 0.000426873 (W 0.00180296) | 0.428216 ± 0.00161415 (W 0.00282406) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.432127 ± 0.00199023 (W 0.00195344) | 0.833095 ± 0.00335511 (W 0.00304367) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.557433 ± 0.000650554 (W 0.00225565) | 0.730177 ± 0.00259081 (W 0.00326069) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.48718 ± 0.0076123 (W 0.00474246) | 3.88966 ± 0.0237772 (W 0.0135214) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.11271 ± 0.00800276 (W 0.00487034) | 3.195 ± 0.13736 (W 0.0155028) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 8.88563 ± 0.354896 (W 0.00748508) | 18.4175 ± 1.02351 (W 0.0715686) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.5471 ± 0.0428398 (W 0.021642) | 13.5073 ± 0.0219946 (W 0.0151289) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049788 ± 0.000249781 (W 0.000240261) | 0.105927 ± 5.56776e-05 (W 6.52097e-05) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.050109 ± 0.000165227 (W 0.000122394) | 0.106267 ± 0.000117475 (W 0.000780382) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.208054 ± 0.00179606 (W 0.00135998) | 0.425326 ± 0.000381615 (W 0.000881418) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.207694 ± 0.00210214 (W 0.000761245) | 0.425866 ± 0.000957873 (W 0.00197978) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.474785 ± 0.00111727 (W 0.00168462) | 0.981909 ± 0.000324546 (W 0.000638647) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.472275 ± 0.00367685 (W 0.00244762) | 0.984199 ± 0.00114734 (W 0.000849306) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.835194 ± 0.00536929 (W 0.00344923) | 1.94264 ± 0.00245175 (W 0.00118353) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.840593 ± 0.0052124 (W 0.00458835) | 1.94689 ± 0.000858644 (W 0.00278115) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.11585 ± 0.0550324 (W 0.0296711) | 10.7298 ± 0.0544708 (W 0.0173177) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 4.14271 ± 0.0321482 (W 0.0314398) | 10.806 ± 0.147503 (W 0.0124527) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 23.3385 ± 0.0352629 (W 0.0594828) | 40.7532 ± 1.02447 (W 0.101201) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 23.4119 ± 0.104397 (W 0.0848936) | 39.9068 ± 0.282178 (W 0.635467) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.132015 ± 0.000120956 (W 0.000673462) | 0.154206 ± 0.000756252 (W 0.00165773) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.131306 ± 0.000411866 (W 0.000339741) | 0.154925 ± 0.00100779 (W 0.0011014) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.468116 ± 0.00280596 (W 0.00131127) | 0.731747 ± 0.000529748 (W 0.00141735) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.470315 ± 0.00189052 (W 0.00245017) | 0.735057 ± 0.000678882 (W 0.00136755) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.96586 ± 0.00157203 (W 0.00277231) | 1.7723 ± 0.000780406 (W 0.00161864) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.973309 ± 0.00326696 (W 0.00234293) | 1.78391 ± 0.000791309 (W 0.00145024) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.69078 ± 0.0145961 (W 0.0112368) | 2.53862 ± 0.00412416 (W 0.00721214) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.68741 ± 0.00387413 (W 0.00365118) | 2.54572 ± 0.00459544 (W 0.006655) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.35955 ± 0.00567935 (W 0.0167704) | 13.2999 ± 0.0875791 (W 0.0134418) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.48474 ± 0.102241 (W 0.0118968) | 13.4585 ± 0.0877823 (W 0.0199228) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 39.4424 ± 0.0625939 (W 0.0858589) | 52.3914 ± 0.67084 (W 0.0473876) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 39.5714 ± 0.359096 (W 0.0905946) | 53.8166 ± 0.908908 (W 0.312648) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051118 ± 0.000413957 (W 7.82962e-05) | 0.093237 ± 0.000425793 (W 0.000152971) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.051508 ± 0.000143643 (W 0.000105751) | 0.094027 ± 0.000245425 (W 0.00108724) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.155355 ± 0.000409878 (W 0.000414023) | 0.394348 ± 0.000619102 (W 0.00141687) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.155226 ± 0.0001205 (W 0.000547604) | 0.395347 ± 0.00049017 (W 0.00115597) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31156 ± 0.000619058 (W 0.00145641) | 0.92398 ± 0.000461866 (W 0.000774751) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31487 ± 0.000402036 (W 0.00146536) | 0.926501 ± 0.000542301 (W 0.00129163) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.566433 ± 0.00321133 (W 0.00228716) | 1.80916 ± 0.00255097 (W 0.00128801) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.565123 ± 0.00173634 (W 0.00147909) | 1.80945 ± 0.00163749 (W 0.0010423) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.41013 ± 0.00514932 (W 0.0112418) | 7.09977 ± 0.0306916 (W 0.00828088) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.4125 ± 0.00811337 (W 0.00361488) | 7.10752 ± 0.0239258 (W 0.0128414) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.3178 ± 0.0371011 (W 0.00796749) | 27.0023 ± 0.353489 (W 0.0296105) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 13.3719 ± 0.0459789 (W 0.0226636) | 27.1922 ± 0.410763 (W 0.253602) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.404288 ± 0.000404883 (W 0.000987359) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19739 ± 0.00436856 (W 0.00236423) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.6388 ± 0.0187245 (W 0.00757081) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1175 ± 0.0151034 (W 0.012049) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 46.05 ± 0.133789 (W 0.0589409) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 187.949 ± 0.729486 (W 0.244884) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00907 ± 1.73205e-05 (W 0.000173118) | 0.013759 ± 9.59705e-05 (W 8.0581e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009059 ± 9.92321e-05 (W 0.000127759) | 0.013769 ± 2.47049e-05 (W 5.89262e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.035918 ± 0.000203077 (W 0.000230499) | 0.036019 ± 0.000314325 (W 0.000242343) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.035759 ± 0.00022301 (W 0.000338231) | 0.036338 ± 0.000195722 (W 0.000227111) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.076267 ± 0.000376325 (W 0.000371847) | 0.078868 ± 0.000387986 (W 0.00047517) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.076758 ± 0.000195056 (W 0.000433401) | 0.078787 ± 2.58908e-05 (W 0.000185607) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.122846 ± 0.000216333 (W 0.000963052) | 0.124366 ± 0.000951562 (W 0.000547817) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.122877 ± 0.000395993 (W 0.000693433) | 0.125126 ± 0.00071143 (W 0.00098052) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.764905 ± 0.00307374 (W 0.00190655) | 0.774775 ± 0.0087774 (W 0.00180235) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.771826 ± 0.0108996 (W 0.0032677) | 0.775184 ± 0.0113121 (W 0.00232548) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.25498 ± 0.00888199 (W 0.00620389) | 5.28121 ± 0.00902406 (W 0.00643127) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.26316 ± 0.0114766 (W 0.00693308) | 5.28787 ± 0.158233 (W 0.00834494) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007859 ± 8.02517e-05 (W 3.56819e-05) | 0.00662 ± 2.64575e-05 (W 1.83902e-05) | 0.01072 ± 3.21455e-05 (W 5.10911e-05) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009169 ± 5.2915e-05 (W 5.82349e-05) | 0.00781 ± 6.87047e-05 (W 5.52377e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029 ± 7.19745e-05 (W 0.000306056) | 0.027499 ± 9.29157e-05 (W 7.19027e-05) | 0.052759 ± 7.60285e-05 (W 0.000114435) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.032419 ± 0.000166154 (W 0.000283954) | 0.030899 ± 7.23418e-05 (W 0.000762181) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.057978 ± 0.000130512 (W 0.00030343) | 0.070817 ± 0.000894248 (W 0.000920705) | 0.133367 ± 0.000120226 (W 0.00032263) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.103627 ± 0.00140222 (W 0.000937668) | 0.079138 ± 0.00164953 (W 0.00162403) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104707 ± 0.000561278 (W 0.000466508) | 0.152775 ± 0.00127715 (W 0.0028276) | 0.283841 ± 0.000125033 (W 0.00117487) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.194864 ± 0.000315013 (W 0.00144801) | 0.162945 ± 0.00126005 (W 0.00212983) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.423477 ± 0.00153657 (W 0.00202986) | 0.737067 ± 0.00486398 (W 0.0129591) | 0.579753 ± 0.00147021 (W 0.00209696) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.821135 ± 0.00622957 (W 0.00190709) | 0.799706 ± 0.00140554 (W 0.0107106) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.94189 ± 0.00802196 (W 0.00573872) | 3.08917 ± 0.0313205 (W 0.0514436) | 3.68615 ± 0.0185087 (W 0.00842557) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 3.51616 ± 0.0104152 (W 0.00708744) | 3.27075 ± 0.0414839 (W 0.0676614) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01191 ± 0.000127017 (W 2.68942e-05) | 0.009029 ± 0.000187981 (W 4.71625e-05) | 0.01474 ± 6.80686e-05 (W 2.9399e-05) | 🔴 colmat 1.32× slower than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01343 ± 0.000113006 (W 4.88498e-05) | 0.010409 ± 5.22526e-05 (W 9.16799e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.059408 ± 0.00137747 (W 0.000574432) | 0.055358 ± 0.00011576 (W 0.000169538) | 0.098787 ± 0.000204206 (W 0.000131952) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.66 of the difference) | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.063788 ± 0.000747195 (W 0.000255832) | 0.058839 ± 0.000170735 (W 0.000184581) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.135226 ± 0.00083716 (W 0.00145925) | 0.170474 ± 0.000241448 (W 0.000949089) | 0.312561 ± 0.000939851 (W 0.00254009) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.177924 ± 0.00215313 (W 0.00189564) | 0.173255 ± 0.000163239 (W 0.00096284) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.246082 ± 0.00163199 (W 0.00189817) | 0.492565 ± 0.00295315 (W 0.00211346) | 0.814564 ± 0.00473312 (W 0.00346759) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.330019 ± 0.00184566 (W 0.00160092) | 0.489915 ± 0.00406596 (W 0.00262767) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.13449 ± 0.01052 (W 0.00254366) | 3.86914 ± 0.0181663 (W 0.00701238) | 6.58505 ± 0.036461 (W 0.0108893) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 5.80× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.48037 ± 0.00387229 (W 0.00304886) | 3.82769 ± 0.00330735 (W 0.00494545) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 6.70147 ± 0.0180817 (W 0.0051886) | 17.1146 ± 0.0112699 (W 0.0157085) | 49.1829 ± 0.0314404 (W 0.0355524) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 7.34× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.98182 ± 0.017458 (W 0.0211881) | 16.2757 ± 0.0144291 (W 0.0132668) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00287 ± 8.14453e-05 (W 2.07364e-05) | 0.00299 ± 1.73205e-05 (W 1.51658e-05) | 0.00462 ± 6.55744e-05 (W 4.38885e-05) | · | 🔵 colmat 1.61× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0035 ± 5.85947e-05 (W 5.39926e-05) | 0.00348 ± 4e-05 (W 2.68738e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015709 ± 7.50555e-05 (W 9.76949e-05) | 0.01826 ± 0.000246408 (W 2.20068e-05) | 0.027329 ± 0.00013653 (W 0.000107238) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017759 ± 9.50438e-05 (W 9.43679e-05) | 0.01996 ± 2.66521e-05 (W 0.000870291) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038689 ± 0.000295258 (W 0.000242098) | 0.045438 ± 0.000383536 (W 0.000894632) | 0.078687 ± 1.1547e-05 (W 0.000908007) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043509 ± 0.000187262 (W 0.000225445) | 0.049719 ± 5.1449e-05 (W 0.000324183) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.066927 ± 0.000418462 (W 0.000155168) | 0.091767 ± 0.00049521 (W 0.00261551) | 0.264391 ± 0.00187145 (W 0.00134935) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 3.95× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.075038 ± 0.000330051 (W 0.000340763) | 0.097967 ± 0.000430155 (W 0.00167071) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.240493 ± 0.000281846 (W 0.00116154) | 0.365758 ± 0.00220599 (W 0.00454014) | 0.33615 ± 0.00444274 (W 0.00585344) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.271802 ± 0.00421313 (W 0.00132103) | 0.408237 ± 0.00325202 (W 0.0035267) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.971371 ± 0.00147065 (W 0.00259262) | 1.34214 ± 0.0345935 (W 0.036779) | 1.91706 ± 0.00283081 (W 0.00371508) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.25731 ± 0.00596693 (W 0.00574072) | 1.41392 ± 0.00927271 (W 0.0651865) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00084 ± 1.52753e-05 (W 1.92354e-05) | 0.0008 ± 1e-05 (W 1.22474e-05) | 0.00064 ± 0 (W 2.38747e-05) | · | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00207 ± 1.52753e-05 (W 2.54951e-05) | 0.00202 ± 1.1547e-05 (W 1.84445e-05) | 0.00165 ± 5.7735e-06 (W 2.24767e-05) | · | 🔴 colmat 1.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00341 ± 0.0001249 (W 4.52769e-05) | 0.00333 ± 1.52753e-05 (W 1.92146e-05) | 0.00313 ± 5.7735e-06 (W 1.09545e-05) | · | 🔴 colmat 1.09× slower than `lapack-mkl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00521 ± 0.000228846 (W 4.28742e-05) | 0.00516 ± 1e-05 (W 2.58844e-05) | 0.00508 ± 0 (W 1.66193e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0132 ± 0.000190088 (W 6.79434e-05) | 0.01551 ± 6.65833e-05 (W 5.93321e-05) | 0.01769 ± 8.2282e-05 (W 3.85396e-05) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.037589 ± 0.000255799 (W 0.000212697) | 0.042899 ± 0.000235521 (W 0.000159525) | 0.066738 ± 2.3094e-05 (W 0.00110147) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00866 ± 4.16333e-05 (W 6.76262e-05) | 0.007299 ± 4.95681e-05 (W 2.94958e-05) | 0.01061 ± 1.78979e-05 (W 5.97762e-05) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009969 ± 3.59212e-05 (W 5.14898e-05) | 0.00854 ± 7.53459e-05 (W 7.95688e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.029639 ± 0.000180093 (W 0.000284025) | 0.029369 ± 3.51188e-05 (W 8.04984e-05) | 0.051488 ± 5.02693e-05 (W 0.000161951) | · | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.033479 ± 0.000196044 (W 0.00021613) | 0.032309 ± 8.62168e-05 (W 9.63701e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.058348 ± 0.00028589 (W 0.000252052) | 0.073108 ± 0.000706187 (W 0.00100841) | 0.129716 ± 0.000347707 (W 0.000752594) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.103367 ± 0.000291947 (W 0.0016598) | 0.081558 ± 0.000516508 (W 0.00135441) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.106117 ± 0.000259679 (W 0.000278841) | 0.145045 ± 0.000956405 (W 0.00197926) | 0.274731 ± 0.000903687 (W 0.00139507) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.195593 ± 0.00147611 (W 0.00173134) | 0.160135 ± 0.000433167 (W 0.00269772) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.411177 ± 0.00116762 (W 0.00230135) | 0.677028 ± 0.00100105 (W 0.0103853) | 0.493795 ± 0.00184177 (W 0.00205806) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.473346 ± 0.00339982 (W 0.00216764) | 0.715887 ± 0.00608265 (W 0.0114499) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.9284 ± 0.0109982 (W 0.00535465) | 2.97583 ± 0.0458898 (W 0.0874866) | 3.33132 ± 0.00644418 (W 0.00830403) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 3.37701 ± 0.0168844 (W 0.00739893) | 3.10874 ± 0.0132594 (W 0.0727175) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01013 ± 0.00017512 (W 4.28171e-05) | 0.031469 ± 0.000219317 (W 0.000345789) | 0.01755 ± 0.000126295 (W 3.81615e-05) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052449 ± 0.000188813 (W 5.82254e-05) | 0.132846 ± 0.00180033 (W 0.000974607) | 0.101047 ± 0.000115529 (W 0.000961299) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.159435 ± 0.000134288 (W 0.000846729) | 0.267022 ± 0.00321651 (W 0.0019872) | 0.31186 ± 0.000411866 (W 0.00122356) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.259302 ± 0.00166064 (W 0.000926569) | 0.409697 ± 0.00166909 (W 0.00187007) | 0.272211 ± 0.00146452 (W 0.00175946) | 🔵 colmat 1.58× faster than `faer` | · |  |
| `qr_factor/n256/b1` | 0.828274 ± 0.000473044 (W 0.00262112) | 1.44215 ± 0.00389344 (W 0.00406164) | 1.03368 ± 0.00116711 (W 0.00305428) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 3.98391 ± 0.00159172 (W 0.00428768) | 5.20325 ± 0.0106274 (W 0.0071432) | 7.33922 ± 0.0182747 (W 0.0114289) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02126 ± 0.000246516 (W 4.24405e-05) | 0.052208 ± 0.000285272 (W 0.000234517) | 0.035409 ± 0.0003 (W 0.000727133) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.02331 ± 0.000155275 (W 7.47208e-05) | 0.053798 ± 0.000196876 (W 0.000635437) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.088017 ± 0.000530773 (W 0.000272201) | 0.190064 ± 0.00147347 (W 0.000937523) | 0.174695 ± 0.000926841 (W 0.000600721) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.110357 ± 0.000571868 (W 0.00147037) | 0.209344 ± 0.00186761 (W 0.00238941) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.229863 ± 0.00113642 (W 0.00125278) | 0.360918 ± 0.00199028 (W 0.00161885) | 0.473975 ± 0.000420634 (W 0.00111615) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.31239 ± 0.000676387 (W 0.00308142) | 0.431577 ± 0.00118874 (W 0.0028104) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.395948 ± 0.000595727 (W 0.00164804) | 0.572962 ± 0.00381807 (W 0.0024281) | 0.582222 ± 0.00111053 (W 0.00140932) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.539644 ± 0.000155275 (W 0.00141807) | 0.703879 ± 0.00461976 (W 0.0025656) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.41004 ± 0.00382123 (W 0.00410395) | 2.05467 ± 0.00326987 (W 0.00564994) | 2.84669 ± 0.00638475 (W 0.00890056) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.0343 ± 0.00789099 (W 0.0040438) | 2.71524 ± 0.0116216 (W 0.00665884) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.83718 ± 0.0376705 (W 0.00359924) | 9.12511 ± 0.00884291 (W 0.0127025) | 17.675 ± 0.00680094 (W 0.0282734) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 10.1889 ± 0.0137706 (W 0.0148014) | 11.6662 ± 0.0291593 (W 0.0169279) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050518 ± 0.000162194 (W 0.000161522) | 0.104657 ± 5.82266e-05 (W 8.03691e-05) | 0.064118 ± 0.000135031 (W 0.000838021) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050838 ± 0.000210713 (W 7.24452e-05) | 0.104867 ± 0.000193745 (W 0.000766468) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.208434 ± 0.00184176 (W 0.001283) | 0.408977 ± 0.0016464 (W 0.00114534) | 0.30558 ± 0.0010513 (W 0.00112296) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.207623 ± 0.00144363 (W 0.0016494) | 0.409467 ± 0.00242145 (W 0.00126379) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.474845 ± 0.0010434 (W 0.00180427) | 0.965769 ± 0.00246461 (W 0.000946953) | 0.856992 ± 0.00308007 (W 0.00066646) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.473285 ± 0.00172387 (W 0.00128018) | 0.96623 ± 0.0033998 (W 0.00118815) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.828074 ± 0.00515878 (W 0.00392892) | 1.92253 ± 0.00150213 (W 0.00917281) | 1.28363 ± 0.011031 (W 0.00205102) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.829805 ± 0.00119463 (W 0.00300756) | 1.92042 ± 0.0021898 (W 0.00410962) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.89172 ± 0.0245345 (W 0.0297769) | 10.4596 ± 0.0704304 (W 0.00817461) | 8.02841 ± 0.0213012 (W 0.0250647) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.91467 ± 0.00668787 (W 0.0281245) | 10.5223 ± 0.0349275 (W 0.00751924) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 20.2773 ± 0.0290575 (W 0.0701358) | 38.1531 ± 0.118235 (W 0.0610404) | 44.8799 ± 0.0687796 (W 0.122352) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 20.3255 ± 0.0675548 (W 0.0461444) | 38.0471 ± 0.041627 (W 0.119093) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.130826 ± 0.000420278 (W 0.000287597) | 0.152295 ± 0.00143774 (W 0.00091557) | 0.169805 ± 0.000349429 (W 0.000898725) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.130066 ± 0.000453248 (W 0.000417221) | 0.155175 ± 0.00186022 (W 0.000716833) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.461476 ± 0.00176786 (W 0.00168331) | 0.752006 ± 0.000710789 (W 0.00125614) | 0.65358 ± 0.000762889 (W 0.0024704) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.464895 ± 0.00339548 (W 0.00198329) | 0.755776 ± 0.000768462 (W 0.00163958) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.970649 ± 0.000506113 (W 0.00156811) | 1.74611 ± 0.0020215 (W 0.00230392) | 1.61602 ± 0.000991302 (W 0.00253673) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.978639 ± 0.00359533 (W 0.0030005) | 1.75328 ± 0.00379053 (W 0.00101285) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.65967 ± 0.00502804 (W 0.00601602) | 2.52754 ± 0.00996761 (W 0.00696122) | 2.64455 ± 0.000955 (W 0.00527596) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.67235 ± 0.00566877 (W 0.00305329) | 2.53865 ± 0.00634292 (W 0.00748381) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.13668 ± 0.0326704 (W 0.0291017) | 13.0237 ± 0.0407211 (W 0.0169785) | 14.8837 ± 0.0423415 (W 0.0229064) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 7.19965 ± 0.0206904 (W 0.024738) | 13.0807 ± 0.0422653 (W 0.0377672) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 36.2426 ± 0.0604398 (W 0.0394406) | 51.1114 ± 0.0990757 (W 0.0276428) | 87.7597 ± 0.0431431 (W 0.130917) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 36.4123 ± 0.109084 (W 0.0534202) | 50.6005 ± 0.117754 (W 0.290812) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.050788 ± 0.000224916 (W 7.18839e-05) | 0.093367 ± 0.000207445 (W 0.000822113) | 0.098257 ± 0.000508636 (W 0.00020118) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.051128 ± 0.00023089 (W 0.000134229) | 0.093787 ± 7e-05 (W 0.000851148) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.154875 ± 0.000280416 (W 0.000957415) | 0.395068 ± 0.000688448 (W 0.00106178) | 0.351259 ± 0.000815046 (W 0.000532701) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.155885 ± 0.000389744 (W 0.00036175) | 0.395447 ± 0.000931146 (W 0.00139869) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31149 ± 0.00127236 (W 0.00116958) | 0.924491 ± 0.000501099 (W 0.00148012) | 0.723637 ± 0.000413562 (W 0.00141876) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.31505 ± 0.000865236 (W 0.00180968) | 0.925611 ± 0.000580526 (W 0.00160913) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.553973 ± 0.0029317 (W 0.00201794) | 1.80458 ± 0.00218784 (W 0.00178297) | 1.26412 ± 0.00172559 (W 0.00484766) | 🔵 colmat 3.26× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.555783 ± 0.000622102 (W 0.0023765) | 1.80348 ± 0.00211747 (W 0.00183614) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.3615 ± 0.0029857 (W 0.00636736) | 6.93804 ± 0.00988246 (W 0.0104091) | 6.20074 ± 0.00748853 (W 0.014153) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.37046 ± 0.00245637 (W 0.00394258) | 6.97334 ± 0.0138138 (W 0.00666309) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.2078 ± 0.0121172 (W 0.0151084) | 25.684 ± 0.0290472 (W 0.0193328) | 31.8864 ± 0.0489533 (W 0.0310649) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 13.2397 ± 0.0156039 (W 0.0108119) | 25.8562 ± 0.0586996 (W 0.187109) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.404907 ± 0.000499967 (W 0.00138346) | - | 0.637 ± 0.0349758 (W 0.00143951) | - | 🔵 colmat 1.57× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `eig/n64/b1` | 2.18278 ± 0.00414817 (W 0.00200278) | - | 3.52628 ± 0.0481774 (W 0.00504359) | - | 🔵 colmat 1.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.77678 ± 0.0276094 (W 0.00885724) | - | 8.837 ± 0.0136534 (W 0.00467009) | - | 🔵 colmat 1.53× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1157 ± 0.0197269 (W 0.0165619) | - | 17.0553 ± 0.0425124 (W 0.0226302) | - | 🔵 colmat 1.69× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 45.5637 ± 0.0518662 (W 0.0589635) | - | 70.1897 ± 0.22251 (W 0.0376789) | - | 🔵 colmat 1.54× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 184.608 ± 0.201607 (W 0.185983) | - | 455.058 ± 2.67925 (W 0.529829) | - | 🔵 colmat 2.46× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00941 ± 4.50925e-05 (W 9.11384e-05) | 0.01367 ± 2.12211e-05 (W 0.000851202) | 0.01169 ± 3.45977e-05 (W 5.82263e-05) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00927 ± 0.000119304 (W 7.35609e-05) | 0.013609 ± 3.00056e-05 (W 6.32005e-05) | 0.021369 ± 8.5049e-05 (W 2.92797e-05) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.035889 ± 0.000361709 (W 0.000374206) | 0.036189 ± 9.50438e-05 (W 0.000201544) | 0.061048 ± 0.000270555 (W 0.000584443) | · | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.035739 ± 0.000428525 (W 0.00014639) | 0.036599 ± 0.00023029 (W 0.00079237) | 0.067778 ± 8.45399e-05 (W 0.000591543) | · | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.074888 ± 0.000591805 (W 0.000301861) | 0.076848 ± 0.000234045 (W 0.000700176) | 0.140046 ± 0.000410366 (W 0.00112875) | · | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.074447 ± 0.000497675 (W 0.000343264) | 0.077007 ± 0.000191068 (W 0.000352452) | 0.157306 ± 0.000609221 (W 0.00082277) | · | 🔵 colmat 2.11× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.120756 ± 0.000903622 (W 0.000679941) | 0.122026 ± 0.000870192 (W 0.00120184) | 0.467695 ± 0.0032183 (W 0.00254984) | · | 🔵 colmat 3.87× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.120476 ± 0.00042004 (W 0.00125633) | 0.122666 ± 0.000590282 (W 0.000502215) | 0.29506 ± 0.00301167 (W 0.00239695) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.756936 ± 0.00260529 (W 0.00201929) | 0.775246 ± 0.00873853 (W 0.00207644) | 3.52235 ± 0.0119569 (W 0.0111847) | · | 🔵 colmat 4.65× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.759036 ± 0.00283713 (W 0.00249867) | 0.773746 ± 0.00215019 (W 0.00215214) | 1.85544 ± 0.00543274 (W 0.0040242) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.20068 ± 0.00147507 (W 0.00711844) | 5.26282 ± 0.00701127 (W 0.00554548) | 19.9245 ± 0.0517741 (W 0.0365042) | · | 🔵 colmat 3.83× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.20174 ± 0.00159873 (W 0.00373096) | 5.26259 ± 0.00856553 (W 0.00664502) | 10.5358 ± 0.0203206 (W 0.0123669) | · | 🔵 colmat 2.03× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00422 ± 4.16333e-05 (W 3.03315e-05) | 0.00506 ± 0 (W 4.09414e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005439 ± 3.52184e-05 (W 6.98155e-05) | 0.00469 ± 0.000205468 (W 9.60583e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01313 ± 5.50485e-05 (W 5.31253e-05) | 0.02314 ± 0.000348311 (W 0.000371691) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017399 ± 0.000122639 (W 9.91126e-05) | 0.01689 ± 0.000208951 (W 0.000189083) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035849 ± 0.000370203 (W 0.000551422) | 0.058268 ± 0.000597135 (W 0.000543608) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036369 ± 9.29157e-05 (W 0.000177961) | 0.038869 ± 0.00077436 (W 0.000716567) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.063068 ± 0.000585178 (W 0.000897903) | 0.116297 ± 0.000523132 (W 0.00159779) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059228 ± 0.000635715 (W 0.000416473) | 0.075707 ± 0.0013061 (W 0.00130292) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.175714 ± 0.000487887 (W 0.000963821) | 0.958198 ± 0.019079 (W 0.0262845) | - | 🔵 colmat 5.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.287381 ± 0.000709873 (W 0.00117612) | 0.373878 ± 0.00261774 (W 0.00403988) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.703958 ± 0.00397588 (W 0.00400716) | 5.13281 ± 0.0677063 (W 0.0839964) | - | 🔵 colmat 7.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.20578 ± 0.00697669 (W 0.0041028) | 1.84736 ± 0.0283037 (W 0.0321997) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00851 ± 0.000141539 (W 3.4135e-05) | 0.0056 ± 3.51188e-05 (W 4.20737e-05) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01102 ± 2.64575e-05 (W 5.31536e-05) | 0.00683 ± 2.64575e-05 (W 6.47704e-05) | - | 🔴 colmat 1.61× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029679 ± 0.000117189 (W 0.000125817) | 0.02309 ± 6.6335e-05 (W 6.32234e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.037349 ± 0.00195742 (W 0.000118322) | 0.025929 ± 0.000466083 (W 4.37858e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n96/b1` | 0.067728 ± 0.00109055 (W 0.000142566) | 0.056918 ± 0.000379781 (W 7.52343e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.081247 ± 0.0164244 (W 0.000171978) | 0.060918 ± 0.000389744 (W 0.00108346) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.138596 ± 0.000919168 (W 0.00126704) | 0.124766 ± 0.000210571 (W 9.2358e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.146935 ± 0.00126059 (W 0.000591673) | 0.134106 ± 0.00139019 (W 0.00152301) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.529724 ± 0.0012164 (W 0.00319769) | 0.868133 ± 0.00160451 (W 0.00757839) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.62731 ± 0.00305005 (W 0.00357742) | 0.840143 ± 0.00582225 (W 0.0048363) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.1508 ± 0.0157175 (W 0.00669851) | 6.89995 ± 0.0408654 (W 0.0136121) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.63793 ± 0.0121148 (W 0.00484597) | 6.28682 ± 0.180239 (W 0.00835575) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00178 ± 5.50757e-05 (W 1.92354e-05) | 0.00266 ± 2.3094e-05 (W 1.94936e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.001769 ± 5.50757e-06 (W 3.35589e-05) | 0.00168 ± 5.7735e-06 (W 5.26707e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00637 ± 0.000733644 (W 2.51237e-05) | 0.019189 ± 5.55908e-05 (W 1.83112e-05) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00671 ± 0.00072753 (W 4.73624e-05) | 0.006659 ± 1.51767e-05 (W 5.21076e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.014679 ± 5.34821e-05 (W 4.32238e-05) | 0.038428 ± 0.00514581 (W 0.0278915) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013399 ± 4.57202e-05 (W 6.87554e-05) | 0.016409 ± 0.000286287 (W 0.000221917) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025499 ± 0.00145349 (W 0.000155016) | 0.120396 ± 0.0373621 (W 0.0359094) | - | 🔵 colmat 4.72× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024689 ± 0.000104083 (W 0.000223741) | 0.032119 ± 0.00150722 (W 0.000643539) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.082197 ± 0.00255537 (W 0.000494439) | 0.392698 ± 0.0402808 (W 0.0335705) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.105377 ± 0.0039097 (W 0.00105782) | 0.170204 ± 0.00029896 (W 0.00637019) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.375517 ± 0.00248023 (W 0.00149358) | 0.95526 ± 0.053855 (W 0.066834) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.386538 ± 0.000754807 (W 0.00178567) | 0.699007 ± 0.0403433 (W 0.0279344) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 5.7735e-06 (W 2.70185e-05) | 0.00047 ± 5.7735e-06 (W 1.26965e-05) | 0.00031 ± 0 (W 2.68328e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.81× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00112 ± 5.7735e-06 (W 2.28035e-05) | 0.00099 ± 5.7735e-06 (W 1.30384e-05) | 0.0006 ± 5.7735e-06 (W 2.94958e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00187 ± 1.52753e-05 (W 1.48324e-05) | 0.00165 ± 3.05505e-05 (W 1.64317e-05) | 0.00093 ± 0 (W 2.23607e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 2.01× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.002509 ± 3.04467e-05 (W 4.35109e-05) | 0.00217 ± 5.7735e-06 (W 1.48324e-05) | 0.00132 ± 1e-05 (W 2.38747e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.90× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00661 ± 2.46374e-05 (W 5.33404e-05) | 0.00592 ± 2.88675e-05 (W 3.80552e-05) | 0.00338 ± 1e-05 (W 2.62145e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.96× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01499 ± 0.000167413 (W 9.02402e-05) | 0.013819 ± 0.00012766 (W 0.00073995) | 0.010549 ± 0.000155039 (W 7.10795e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.63 of the difference) | 🔴 colmat 1.42× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004749 ± 3.61985e-05 (W 4.17397e-05) | 0.00559 ± 0.000112398 (W 3.09225e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00642 ± 3.80832e-05 (W 3.02357e-05) | 0.00546 ± 4.58258e-05 (W 0.000110232) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012909 ± 6.55744e-05 (W 7.28649e-05) | 0.023549 ± 0.000616144 (W 0.000352815) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01835 ± 7.26659e-05 (W 7.18283e-05) | 0.01757 ± 0.000230717 (W 0.000571138) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028799 ± 0.000640807 (W 0.00041414) | 0.056188 ± 0.00065748 (W 0.000406331) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037959 ± 0.000176163 (W 0.000193309) | 0.037509 ± 0.000190875 (W 0.000417325) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047339 ± 0.000694853 (W 0.00100949) | 0.109776 ± 0.000387918 (W 0.000775764) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.061838 ± 0.00024 (W 0.000211825) | 0.074298 ± 0.0014678 (W 0.00122476) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.182454 ± 0.000974902 (W 0.00156333) | 0.665979 ± 0.00318176 (W 0.0114046) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.207533 ± 0.000829839 (W 0.00117883) | 0.357189 ± 0.00240685 (W 0.0064656) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.668789 ± 0.00571544 (W 0.00260622) | 4.14082 ± 0.0783739 (W 0.115095) | - | 🔵 colmat 6.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.847694 ± 0.00520848 (W 0.00346412) | 1.82152 ± 0.0153206 (W 0.0392264) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.011839 ± 0.00015201 (W 6.89514e-05) | 0.025469 ± 0.000395095 (W 0.000225881) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.023999 ± 0.000395517 (W 0.000204397) | 0.130606 ± 0.00154209 (W 0.0010165) | - | 🔵 colmat 5.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.054258 ± 0.000416522 (W 0.00034009) | 0.270171 ± 0.00305465 (W 0.00322621) | - | 🔵 colmat 4.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.094967 ± 0.000726125 (W 0.000293462) | 0.430937 ± 0.00508946 (W 0.00230463) | - | 🔵 colmat 4.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.357889 ± 0.000817455 (W 0.00121094) | 1.53464 ± 0.0035931 (W 0.00720936) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.3292 ± 0.00265241 (W 0.00228091) | 7.53394 ± 0.0941784 (W 0.0310466) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.018609 ± 0.000214166 (W 4.47917e-05) | 0.031719 ± 0.000101489 (W 0.00019532) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01365 ± 9.05373e-05 (W 8.0643e-05) | 0.02821 ± 0.000110666 (W 0.000243454) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.043208 ± 0.000189421 (W 0.000356666) | 0.156585 ± 0.00104242 (W 0.00107244) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.043618 ± 0.000291274 (W 0.000240932) | 0.118646 ± 0.000941595 (W 0.00191647) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.095477 ± 0.000495177 (W 0.00154379) | 0.32039 ± 0.00257997 (W 0.00217035) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.091437 ± 0.00042 (W 0.000179374) | 0.231893 ± 0.00305127 (W 0.00150428) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.149395 ± 0.0011462 (W 0.000865578) | 0.512585 ± 0.00420221 (W 0.00295358) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.173274 ± 0.000907241 (W 0.00138001) | 0.363219 ± 0.00545102 (W 0.00288815) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.482364 ± 0.000546599 (W 0.00093861) | 1.63256 ± 0.00499082 (W 0.0078481) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.64452 ± 0.00211596 (W 0.00227547) | 1.10522 ± 0.0197801 (W 0.00361713) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.05915 ± 0.0044365 (W 0.00339177) | 8.25388 ± 0.0353422 (W 0.0292246) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.71891 ± 0.00117381 (W 0.00727427) | 4.10861 ± 0.141693 (W 0.0273451) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032679 ± 0.000209841 (W 0.000144465) | 0.073338 ± 0.00020232 (W 0.000115097) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033119 ± 0.000286235 (W 7.55592e-05) | 0.073858 ± 4.53909e-05 (W 0.000515991) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.116087 ± 0.000295224 (W 0.00034921) | 0.266391 ± 0.000820073 (W 0.000979535) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116406 ± 0.000647549 (W 0.000391944) | 0.266712 ± 0.00107536 (W 0.000843026) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.256482 ± 0.00117317 (W 0.000993293) | 0.588242 ± 0.00119143 (W 0.00122555) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.256481 ± 0.00100033 (W 0.000771213) | 0.588292 ± 0.000651713 (W 0.00149201) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.466875 ± 0.00187619 (W 0.0017658) | 0.95253 ± 0.00196153 (W 0.00104717) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.484454 ± 0.00183268 (W 0.00170609) | 0.95041 ± 0.00233072 (W 0.00143069) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.96238 ± 0.000750938 (W 0.00602497) | 4.36824 ± 0.00873852 (W 0.00703457) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.96948 ± 0.0090344 (W 0.00480599) | 4.36931 ± 0.00717552 (W 0.00395964) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.1828 ± 0.0164604 (W 0.00831969) | 18.7285 ± 0.282359 (W 0.030164) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.20181 ± 0.0267089 (W 0.00969222) | 18.7698 ± 0.158367 (W 0.0184131) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.083438 ± 0.000303969 (W 0.000259895) | 0.090577 ± 0.000177502 (W 0.000156362) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.083737 ± 0.000266271 (W 0.000395585) | 0.091577 ± 0.000628835 (W 0.000578408) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.281982 ± 0.0012405 (W 0.000736264) | 0.358589 ± 0.00148448 (W 0.000706545) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.292651 ± 0.00189913 (W 0.00209069) | 0.362139 ± 0.000966247 (W 0.00322336) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.564262 ± 0.00155063 (W 0.00238941) | 1.01445 ± 0.00206984 (W 0.00162204) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.570501 ± 0.00345421 (W 0.00170645) | 1.01446 ± 0.00141517 (W 0.000968481) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.96022 ± 0.00286883 (W 0.00125796) | 1.19185 ± 0.00508999 (W 0.0025834) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.96275 ± 0.00170148 (W 0.00167166) | 1.19207 ± 0.000895308 (W 0.00477527) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.59649 ± 0.00108559 (W 0.00693509) | 5.36423 ± 0.0161027 (W 0.0230485) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.61054 ± 0.00881493 (W 0.00725937) | 5.41517 ± 0.0331016 (W 0.0213633) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 14.9491 ± 0.0464637 (W 0.0186688) | 22.7174 ± 0.0179458 (W 0.0199943) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 15.2439 ± 0.213167 (W 0.0169406) | 22.7778 ± 0.0472895 (W 0.110189) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.036339 ± 0.000104403 (W 8.16713e-05) | 0.057928 ± 3.21455e-05 (W 0.000106227) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.036749 ± 0.000121657 (W 0.000184123) | 0.058268 ± 0.000110151 (W 0.00015626) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.097077 ± 0.00015308 (W 0.000283549) | 0.217053 ± 0.000427162 (W 0.000858761) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.097797 ± 0.000259808 (W 0.000372827) | 0.216803 ± 0.000457857 (W 0.00087262) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.198804 ± 0.00114006 (W 0.0012656) | 0.495214 ± 0.00221644 (W 0.00120966) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.199263 ± 0.00513332 (W 0.00187366) | 0.497914 ± 0.00142332 (W 0.000893167) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.32392 ± 0.00121109 (W 0.00169861) | 0.95409 ± 0.0028321 (W 0.00148149) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.325188 ± 0.00188209 (W 0.00108455) | 0.957136 ± 0.00245001 (W 0.00161302) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.07154 ± 0.00474419 (W 0.00403912) | 2.65067 ± 0.0052025 (W 0.0139579) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.07231 ± 0.00447567 (W 0.00315362) | 2.66307 ± 0.0227723 (W 0.0144311) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.36729 ± 0.00461811 (W 0.00999847) | 9.35297 ± 0.060653 (W 0.00513276) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.29144 ± 0.00611901 (W 0.00930066) | 9.26985 ± 0.099326 (W 0.0136707) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00334 ± 5.25389e-05 (W 9.50011e-05) | 0.004 ± 1e-05 (W 4.1833e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00332 ± 3.60555e-05 (W 8.61974e-05) | 0.004 ± 1.52753e-05 (W 4.65833e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00907 ± 0.000296704 (W 0.000242837) | 0.00882 ± 0.000134288 (W 0.000254681) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00877 ± 0.000128582 (W 0.000323697) | 0.00865 ± 1.48436e-05 (W 0.000250659) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.019999 ± 0.000140358 (W 0.000544445) | 0.019549 ± 0.000254775 (W 0.000223039) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.020529 ± 0.000291033 (W 0.000443144) | 0.019839 ± 0.000382335 (W 0.000790562) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.028979 ± 0.000173205 (W 0.000200125) | 0.027129 ± 0.000325935 (W 0.000238338) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030239 ± 8.18535e-05 (W 0.000400837) | 0.027309 ± 0.000120554 (W 0.000187505) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.134036 ± 0.000600655 (W 0.0010753) | 0.135676 ± 0.000680882 (W 0.000928573) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.134296 ± 0.001275 (W 0.000823571) | 0.135886 ± 0.000867681 (W 0.000736994) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.84892 ± 0.00182585 (W 0.00429121) | 0.836533 ± 0.0095277 (W 0.00234447) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.84829 ± 0.000268336 (W 0.00406151) | 0.844541 ± 0.00501452 (W 0.00345698) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00327 ± 4.64794e-05 (W 4.20714e-05) | 0.003589 ± 4.14769e-05 (W 3.33497e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00411 ± 4.08697e-05 (W 6.24195e-05) | 0.00442 ± 4.58258e-05 (W 5.04599e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01148 ± 8.66622e-05 (W 0.000144421) | 0.014039 ± 0.000251615 (W 0.000381231) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01302 ± 6.71342e-05 (W 0.000153565) | 0.016199 ± 0.000387737 (W 0.000199453) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023729 ± 0.00025865 (W 0.000299565) | 0.033129 ± 2.08167e-05 (W 0.000367804) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026379 ± 0.00024964 (W 0.000168598) | 0.036909 ± 0.000196977 (W 0.000520788) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039079 ± 0.000435546 (W 0.000323033) | 0.063228 ± 0.00103347 (W 0.0016968) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.042938 ± 0.000259519 (W 0.000324412) | 0.070698 ± 0.00125803 (W 0.00126323) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.126096 ± 0.000168028 (W 0.0011121) | 0.283571 ± 0.0022791 (W 0.0046082) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.218133 ± 0.000618304 (W 0.00170396) | 0.30767 ± 0.00483619 (W 0.00415838) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.531813 ± 0.000434051 (W 0.00345555) | 1.16459 ± 0.0118383 (W 0.0370845) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.925809 ± 0.0087951 (W 0.0021559) | 1.28132 ± 0.0250627 (W 0.0390858) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00867 ± 0.00018 (W 3.41804e-05) | 0.00566 ± 4.62637e-05 (W 3.41057e-05) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00945 ± 0.000159478 (W 8.12853e-05) | 0.00649 ± 0.00012108 (W 4.9982e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030679 ± 0.00023482 (W 5.48024e-05) | 0.023119 ± 0.000116762 (W 4.10512e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031889 ± 7e-05 (W 6.54217e-05) | 0.024899 ± 9.53939e-05 (W 9.91221e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.068707 ± 0.000634051 (W 0.00015826) | 0.056528 ± 0.00103821 (W 0.000151107) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071507 ± 0.000245011 (W 0.00024625) | 0.059618 ± 0.000466047 (W 0.00037494) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.125006 ± 0.000894781 (W 0.000616137) | 0.122626 ± 0.000357646 (W 0.000203217) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.129276 ± 0.00152399 (W 0.000271087) | 0.128156 ± 0.00051873 (W 0.0006736) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.496205 ± 0.0025212 (W 0.00233539) | 0.822524 ± 0.00405441 (W 0.00307694) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.561242 ± 0.00344362 (W 0.0029944) | 0.775165 ± 0.00325171 (W 0.00514592) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.20577 ± 0.0320596 (W 0.013189) | 5.95764 ± 0.0176807 (W 0.00906133) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.36515 ± 0.0206558 (W 0.0094199) | 5.69174 ± 0.00190386 (W 0.0186993) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00129 ± 0.00010116 (W 1.73205e-05) | 0.00126 ± 5.7735e-06 (W 3.04959e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00173 ± 1.1547e-05 (W 3.71484e-05) | 0.0016 ± 1.52753e-05 (W 5.65685e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00566 ± 2.0502e-05 (W 1.14978e-05) | 0.00545 ± 0.000703633 (W 8.43801e-06) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00679 ± 6.80686e-05 (W 3.04828e-05) | 0.00647 ± 2.08167e-05 (W 4.66283e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01108 ± 3.99625e-05 (W 5.16749e-05) | 0.01369 ± 0.000556328 (W 0.000430297) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013129 ± 8.90524e-05 (W 5.20125e-05) | 0.016089 ± 0.000272342 (W 0.000336003) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.020189 ± 6.245e-05 (W 0.000123912) | 0.027359 ± 0.000325562 (W 0.000531605) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024259 ± 0.000137961 (W 0.000172387) | 0.030859 ± 0.000505074 (W 0.00092384) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.067228 ± 0.000585263 (W 0.000721582) | 0.134625 ± 0.00167263 (W 0.00516927) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.079927 ± 0.00201115 (W 0.000316182) | 0.148756 ± 0.00270011 (W 0.00441911) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.232283 ± 0.000941929 (W 0.00101809) | 0.412687 ± 0.0163512 (W 0.0208881) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.280351 ± 0.000824864 (W 0.00106264) | 0.484175 ± 0.00646555 (W 0.0170674) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00059 ± 3.21455e-05 (W 3.39116e-05) | 0.00051 ± 0 (W 1.49399e-05) | 0.00029 ± 5.7735e-06 (W 3.03315e-05) | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.75 of the difference) | 🔴 colmat 2.03× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00126 ± 2.3094e-05 (W 2.17071e-05) | 0.00111 ± 0 (W 1.78885e-05) | 0.00057 ± 1.0504e-05 (W 1.87083e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 2.21× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.001979 ± 5.50757e-06 (W 2.73861e-05) | 0.00175 ± 5.7735e-06 (W 2.07364e-05) | 0.00087 ± 0 (W 2.39625e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 2.27× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00283 ± 3.60555e-05 (W 2.77489e-05) | 0.002579 ± 3.00056e-05 (W 2.38998e-05) | 0.00123 ± 0 (W 2.19089e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.007649 ± 3.50761e-05 (W 6.34839e-05) | 0.00715 ± 5.1316e-05 (W 3.28816e-05) | 0.0032 ± 1e-05 (W 2.16795e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 2.39× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01874 ± 0.000331512 (W 0.000280131) | 0.017859 ± 9.02053e-05 (W 0.000350852) | 0.00992 ± 0.000219682 (W 6.86972e-05) | · | 🔴 colmat 1.89× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00408 ± 5.7735e-07 (W 4.28626e-05) | 0.00397 ± 2.51661e-05 (W 3.11641e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00516 ± 2.64575e-05 (W 6.93123e-05) | 0.00495 ± 6.61589e-05 (W 0.000100116) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0122 ± 0.000180906 (W 7.17795e-05) | 0.014389 ± 8.88819e-05 (W 0.000304245) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.014029 ± 0.000208167 (W 8.17331e-05) | 0.016499 ± 0.000162318 (W 0.000390605) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02524 ± 0.000146323 (W 0.000283332) | 0.032579 ± 0.000302875 (W 0.000320203) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027969 ± 9.53939e-05 (W 0.000249994) | 0.035729 ± 8.62168e-05 (W 0.000448798) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040659 ± 0.000203634 (W 0.000332595) | 0.063138 ± 0.000927434 (W 0.000893935) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044528 ± 0.000164925 (W 0.000265724) | 0.067678 ± 0.000181751 (W 0.00116776) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.128956 ± 0.000301386 (W 0.000739547) | 0.269661 ± 0.00183596 (W 0.00270455) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.140465 ± 0.000411886 (W 0.00116814) | 0.293901 ± 0.00059769 (W 0.00460867) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.498454 ± 0.00157513 (W 0.00230881) | 1.09847 ± 0.0336675 (W 0.0370156) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.908551 ± 0.00422281 (W 0.00479606) | 1.20923 ± 0.0363697 (W 0.0317143) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00575 ± 2.51661e-05 (W 4.28392e-05) | 0.019619 ± 0.000221886 (W 0.000270069) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.018689 ± 0.000422532 (W 0.000308835) | 0.091067 ± 0.00224227 (W 0.00105213) | - | 🔵 colmat 4.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042859 ± 0.000505206 (W 0.000220566) | 0.185095 ± 0.00251832 (W 0.00133602) | - | 🔵 colmat 4.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.080227 ± 0.000436986 (W 0.000435672) | 0.268632 ± 0.00213156 (W 0.00155482) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.30265 ± 0.000455379 (W 0.00110245) | 0.754386 ± 0.00303306 (W 0.00342008) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.1592 ± 0.001495 (W 0.00268936) | 2.18786 ± 0.0145173 (W 0.00577348) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.010969 ± 0.000170647 (W 7.02232e-05) | 0.026059 ± 0.000210792 (W 0.000232599) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01281 ± 0.000222442 (W 0.000136581) | 0.027789 ± 0.000158219 (W 0.000321372) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.036398 ± 0.00012741 (W 0.000414621) | 0.112766 ± 0.00128035 (W 0.000902108) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.039378 ± 0.000378414 (W 0.000299824) | 0.115356 ± 0.00125541 (W 0.000735925) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.076178 ± 0.00015102 (W 0.000256479) | 0.222542 ± 0.00166734 (W 0.00171406) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.080998 ± 0.0003955 (W 0.000381492) | 0.230883 ± 0.00312348 (W 0.00224385) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.131526 ± 0.000418271 (W 0.00100778) | 0.333549 ± 0.000746204 (W 0.00198074) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.155156 ± 0.000882247 (W 0.00144798) | 0.355519 ± 0.00279377 (W 0.00227745) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.428676 ± 0.00105518 (W 0.00147344) | 0.882082 ± 0.00392245 (W 0.00338951) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.579193 ± 0.000626881 (W 0.00252059) | 1.03662 ± 0.0180283 (W 0.00357871) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.80411 ± 0.00189117 (W 0.00419335) | 2.80624 ± 0.0212587 (W 0.00538676) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.44187 ± 0.00697572 (W 0.0039594) | 3.47499 ± 0.0154791 (W 0.0103895) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033469 ± 0.000569561 (W 7.4364e-05) | 0.072628 ± 0.00013 (W 0.000778392) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033449 ± 0.000104403 (W 0.000110454) | 0.072918 ± 0.000304138 (W 8.95394e-05) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.117866 ± 0.000449704 (W 0.000279024) | 0.266692 ± 0.000548118 (W 0.00100043) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.118107 ± 0.000128376 (W 0.000235224) | 0.267071 ± 0.00108121 (W 0.000952032) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.258421 ± 0.000594567 (W 0.00108409) | 0.574612 ± 0.000341516 (W 0.00134747) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.259132 ± 0.000275923 (W 0.0010435) | 0.575512 ± 0.00109436 (W 0.00113411) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.462625 ± 0.00124984 (W 0.00142589) | 0.92908 ± 0.000840163 (W 0.000738697) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.478525 ± 0.0341423 (W 0.00131732) | 0.928332 ± 0.00124449 (W 0.003018) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 1.89777 ± 0.00163625 (W 0.002908) | 4.25139 ± 0.000987419 (W 0.00339385) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.90207 ± 0.00461985 (W 0.00361209) | 4.25534 ± 0.00897717 (W 0.00634769) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.58404 ± 0.0275506 (W 0.0136206) | 18.1943 ± 0.00952174 (W 0.0284161) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.59839 ± 0.00504715 (W 0.0166492) | 18.1438 ± 0.0394947 (W 0.0147037) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.088677 ± 0.000435928 (W 0.000391619) | 0.096757 ± 0.000849653 (W 0.000141845) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.089237 ± 0.000372138 (W 0.00027795) | 0.097017 ± 0.000669104 (W 0.000903946) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.279361 ± 0.0010499 (W 0.000988509) | 0.359989 ± 0.000834286 (W 0.00122218) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.289001 ± 0.00160502 (W 0.00205823) | 0.388658 ± 0.0159697 (W 0.00998451) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.565702 ± 0.00107286 (W 0.00134089) | 1.01147 ± 0.0016306 (W 0.00150571) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.569562 ± 0.00126808 (W 0.00193483) | 1.01047 ± 0.00205705 (W 0.000794447) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.960939 ± 0.00989442 (W 0.0017281) | 1.19387 ± 0.00201065 (W 0.00340637) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.958 ± 0.00143516 (W 0.0014857) | 1.19489 ± 0.00182025 (W 0.014365) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.53113 ± 0.00338713 (W 0.0081965) | 5.36604 ± 0.0315621 (W 0.0167304) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.54386 ± 0.00235869 (W 0.00533774) | 5.38899 ± 0.0441543 (W 0.0213757) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 14.2518 ± 0.0301544 (W 0.0170524) | 22.129 ± 0.0344975 (W 0.0162212) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 14.3209 ± 0.0307306 (W 0.0149194) | 22.1961 ± 0.0711171 (W 0.0753741) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.036309 ± 0.000156174 (W 0.000164028) | 0.058048 ± 0.000261598 (W 0.000156934) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.036959 ± 0.00028006 (W 0.000202221) | 0.058668 ± 0.000170098 (W 0.00011764) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.096787 ± 0.000639088 (W 0.000441984) | 0.216013 ± 0.000314701 (W 0.000709274) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.097257 ± 0.000771577 (W 0.000433555) | 0.217094 ± 0.000300899 (W 0.000541977) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.200124 ± 0.000800681 (W 0.00111151) | 0.492874 ± 0.00145447 (W 0.00107181) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.202274 ± 0.00570689 (W 0.00109325) | 0.494164 ± 0.00138424 (W 0.00174286) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.323809 ± 0.00203163 (W 0.00170061) | 0.95555 ± 0.00216378 (W 0.00100498) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.32496 ± 0.00139463 (W 0.00138865) | 0.95858 ± 0.002612 (W 0.00136862) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.04754 ± 0.00162662 (W 0.0038863) | 2.63611 ± 0.0054914 (W 0.0132593) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.05317 ± 0.00764279 (W 0.00247389) | 2.65195 ± 0.0138719 (W 0.0154933) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.26435 ± 0.0209804 (W 0.00680365) | 9.14966 ± 0.0176142 (W 0.011458) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.21176 ± 0.00599527 (W 0.00521035) | 9.06661 ± 0.0235627 (W 0.00938766) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00329 ± 0.000134649 (W 0.000187163) | 0.0044 ± 2.88675e-05 (W 4.71614e-05) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.003229 ± 7.86787e-05 (W 7.69883e-05) | 0.0044 ± 1e-05 (W 5.4765e-05) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00878 ± 6.9282e-05 (W 0.00030032) | 0.00885 ± 8.96289e-05 (W 0.000186851) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00879 ± 0.000123654 (W 0.000211211) | 0.0088 ± 0.00015659 (W 0.000242446) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.017689 ± 0.000178326 (W 0.00020471) | 0.017519 ± 8.1304e-05 (W 0.000227102) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01784 ± 0.000314246 (W 0.000256554) | 0.01743 ± 0.000104644 (W 0.000233136) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.030469 ± 0.000365103 (W 0.000264349) | 0.029289 ± 0.000183576 (W 0.000211589) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030219 ± 0.000297153 (W 0.000208255) | 0.029459 ± 8.32666e-05 (W 0.000334395) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.141245 ± 0.00063517 (W 0.00109747) | 0.140576 ± 0.000304517 (W 0.000328555) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.141326 ± 0.000828837 (W 0.00172113) | 0.140685 ± 0.000566428 (W 0.000701769) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.856813 ± 0.00779042 (W 0.00349649) | 0.852293 ± 0.00499824 (W 0.00336725) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.854823 ± 0.0052598 (W 0.00317884) | 0.856223 ± 0.00930687 (W 0.00310983) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00675 ± 1.18462e-05 (W 6.33735e-05) | 0.006469 ± 2.3388e-05 (W 2.04499e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00817 ± 5.74195e-05 (W 8.18731e-05) | 0.00624 ± 2e-05 (W 5.66586e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.026629 ± 0.000268887 (W 0.00039947) | 0.02928 ± 0.00016547 (W 0.000571708) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02719 ± 6.60076e-05 (W 0.000132966) | 0.025339 ± 0.000103684 (W 0.000226283) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.059758 ± 0.00029023 (W 0.00179354) | 0.071637 ± 3.17857e-05 (W 0.000794885) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.063768 ± 0.000136504 (W 0.00153502) | 0.060968 ± 0.000519275 (W 0.00206348) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.097857 ± 0.000207846 (W 0.00118478) | 0.197644 ± 0.00125744 (W 0.00251853) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.093987 ± 0.000510033 (W 0.000394471) | 0.118976 ± 0.0017556 (W 0.00196159) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.32244 ± 0.000584421 (W 0.00181549) | 1.57525 ± 0.00390487 (W 0.0345798) | - | 🔵 colmat 4.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.537841 ± 0.00377424 (W 0.00148186) | 0.553552 ± 0.000997477 (W 0.0080518) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.49374 ± 0.00135334 (W 0.00370485) | 9.38101 ± 0.339737 (W 0.338277) | - | 🔵 colmat 6.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.41925 ± 0.00477748 (W 0.00717535) | 4.02855 ± 0.0303413 (W 0.0500746) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01015 ± 0.000102715 (W 8.66556e-05) | 0.0071 ± 3.05505e-05 (W 3.30333e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.012899 ± 3.60555e-05 (W 8.48428e-05) | 0.0083 ± 9.07377e-05 (W 0.000125289) | - | 🔴 colmat 1.55× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.043058 ± 0.000301331 (W 0.000215639) | 0.034759 ± 7.37111e-05 (W 5.99183e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.050789 ± 0.000455741 (W 0.000203549) | 0.038018 ± 0.000108029 (W 9.12425e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.098087 ± 0.000196299 (W 0.000580403) | 0.099467 ± 0.000183394 (W 0.000718735) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.124596 ± 0.00108214 (W 0.000988534) | 0.108576 ± 0.000205986 (W 0.00147108) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.191953 ± 0.002013 (W 0.0013442) | 0.234753 ± 0.000192632 (W 0.000958197) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.228823 ± 0.00774489 (W 0.00249266) | 0.253172 ± 0.000876888 (W 0.00235925) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.783605 ± 0.00913414 (W 0.00362666) | 2.25292 ± 0.000614519 (W 0.00587811) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.985479 ± 0.00670502 (W 0.00255423) | 2.17464 ± 0.00216778 (W 0.00528224) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.81326 ± 0.0224414 (W 0.00659642) | 12.9014 ± 0.0793039 (W 0.0175976) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.74452 ± 0.00861269 (W 0.00901128) | 13.017 ± 0.710009 (W 0.0202133) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008049 ± 4.59021e-05 (W 5.06971e-05) | 0.00745 ± 1.1547e-05 (W 1.89288e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008079 ± 1.00167e-05 (W 4.03633e-05) | 0.00806 ± 5.7735e-06 (W 5.38349e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.045109 ± 0.000130424 (W 0.000147049) | 0.058838 ± 7.76745e-05 (W 3.1305e-05) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044619 ± 3.27159e-05 (W 0.000143403) | 0.044529 ± 4.12351e-05 (W 8.0723e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.068028 ± 2.08167e-05 (W 9.14779e-05) | 0.108867 ± 0.101924 (W 0.105164) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.067438 ± 6.50641e-05 (W 0.000241806) | 0.071418 ± 0.000171582 (W 0.000898044) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.119396 ± 0.000335609 (W 0.000362705) | 0.342909 ± 0.00131123 (W 0.0839163) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120156 ± 0.000159478 (W 0.0002544) | 0.132086 ± 0.0014649 (W 0.0011355) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.352229 ± 0.000742341 (W 0.00133649) | 0.991229 ± 0.10237 (W 0.153121) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.347439 ± 0.00086539 (W 0.00114023) | 0.433826 ± 0.00476219 (W 0.0107669) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.12821 ± 0.000518344 (W 0.00391711) | 2.37382 ± 0.147069 (W 0.126497) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.1018 ± 0.0141819 (W 0.00266525) | 1.97883 ± 0.0118584 (W 0.0309565) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00077 ± 5.7735e-06 (W 2.88097e-05) | 0.00063 ± 1e-05 (W 1.51658e-05) | 0.00068 ± 5.7735e-07 (W 2.16795e-05) | 🔴 colmat 1.22× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0017 ± 5.7735e-06 (W 2.73861e-05) | 0.00144 ± 1.52753e-05 (W 1.51658e-05) | 0.0015 ± 5.7735e-06 (W 2.70185e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00294 ± 2.3094e-05 (W 3.34664e-05) | 0.00253 ± 5.7735e-07 (W 1.48054e-05) | 0.00254 ± 5.7735e-06 (W 2.96648e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00418 ± 8.66025e-05 (W 3.1372e-05) | 0.003699 ± 1.00167e-05 (W 2.07894e-05) | 0.00382 ± 5.7735e-06 (W 3.28512e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01007 ± 8.14064e-05 (W 7.16045e-05) | 0.00992 ± 8.0829e-05 (W 4.60456e-05) | 0.01119 ± 2e-05 (W 3.11801e-05) | · | 🔵 colmat 1.11× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02422 ± 0.000185976 (W 0.000127123) | 0.025079 ± 0.000213854 (W 0.000252607) | 0.037539 ± 8.96289e-05 (W 0.000155104) | · | 🔵 colmat 1.55× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00737 ± 2e-05 (W 6.05904e-05) | 0.00712 ± 1.0504e-05 (W 4.51575e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00905 ± 0.000134649 (W 8.06238e-05) | 0.00736 ± 8.63153e-05 (W 0.000109787) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.024139 ± 0.000170608 (W 0.000286798) | 0.030759 ± 0.000236679 (W 0.000436211) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.028449 ± 0.000106927 (W 0.000110214) | 0.026009 ± 0.000753414 (W 0.000560833) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.050388 ± 0.000371672 (W 0.00055669) | 0.071038 ± 0.000419464 (W 0.000309471) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.065048 ± 7e-05 (W 0.00166782) | 0.060948 ± 0.000299595 (W 0.00159949) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.080407 ± 0.000698164 (W 0.000585074) | 0.159444 ± 0.00276945 (W 0.00242189) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.094417 ± 0.000159478 (W 0.000287315) | 0.119406 ± 0.000439811 (W 0.00189303) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.32212 ± 0.00200734 (W 0.00194404) | 1.14744 ± 0.00733038 (W 0.0221701) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.363628 ± 0.000994086 (W 0.00160359) | 0.522184 ± 0.00123725 (W 0.00335723) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.38728 ± 0.00301548 (W 0.00267272) | 7.39052 ± 0.33218 (W 0.0999239) | - | 🔵 colmat 5.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.64802 ± 0.00302359 (W 0.00307924) | 3.79999 ± 0.0261866 (W 0.0404048) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.020059 ± 0.000166154 (W 3.19578e-05) | 0.032629 ± 0.000156205 (W 0.000298537) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.045899 ± 0.0001253 (W 9.59286e-05) | 0.159306 ± 0.0014855 (W 0.000578645) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.128956 ± 0.000788184 (W 0.000270037) | 0.318091 ± 0.00243565 (W 0.00189521) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.202363 ± 0.00243241 (W 0.000827356) | 0.523973 ± 0.00134141 (W 0.00230294) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.608711 ± 0.00118331 (W 0.00159866) | 2.0563 ± 0.00149292 (W 0.0102553) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.65062 ± 0.00534368 (W 0.00274921) | 11.7281 ± 0.0955181 (W 0.0287173) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033769 ± 0.000183394 (W 0.000162111) | 0.046018 ± 0.000115803 (W 0.000345846) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024369 ± 0.000881454 (W 5.5138e-05) | 0.041849 ± 0.000304779 (W 0.000135467) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.074318 ± 0.000424312 (W 0.000266995) | 0.202104 ± 0.000251913 (W 0.00114404) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.075958 ± 0.00131766 (W 0.000341184) | 0.149375 ± 0.000236925 (W 0.000686317) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.181324 ± 0.000187705 (W 0.00091484) | 0.388328 ± 0.00258052 (W 0.00166026) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.207554 ± 0.000453321 (W 0.00171532) | 0.30642 ± 0.00604623 (W 0.00230098) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.30459 ± 0.00237169 (W 0.00156168) | 0.656428 ± 0.00217682 (W 0.00233979) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.30654 ± 0.00195848 (W 0.00128654) | 0.514494 ± 0.00101905 (W 0.00170003) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.94034 ± 0.00382619 (W 0.00209884) | 2.38762 ± 0.00257101 (W 0.00812959) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.26411 ± 0.00740271 (W 0.00750117) | 1.78579 ± 0.0157344 (W 0.0081742) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.96925 ± 0.0257228 (W 0.0154726) | 14.0917 ± 0.0277223 (W 0.0216031) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 6.002 ± 0.0216847 (W 0.00689168) | 8.91168 ± 0.235043 (W 0.00978125) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039769 ± 0.000330465 (W 0.000117517) | 0.078567 ± 0.000260462 (W 0.00013166) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039889 ± 0.000256028 (W 0.000137714) | 0.078578 ± 0.000123843 (W 0.000809136) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148045 ± 0.000210792 (W 0.000245486) | 0.301 ± 0.000993885 (W 0.000947856) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148026 ± 0.000477232 (W 0.000348131) | 0.30088 ± 0.000144084 (W 0.000966615) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.346409 ± 0.00139507 (W 0.000917181) | 0.689358 ± 0.000395374 (W 0.00135774) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.347339 ± 0.00128702 (W 0.00112671) | 0.684528 ± 0.000305593 (W 0.00128103) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.63155 ± 0.00299043 (W 0.00351261) | 1.20835 ± 0.00178652 (W 0.00189671) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.62886 ± 0.00144375 (W 0.00322492) | 1.20614 ± 0.00323122 (W 0.00141381) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.62693 ± 0.0114484 (W 0.00771365) | 6.41963 ± 0.0164543 (W 0.0334783) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.63243 ± 0.0136944 (W 0.0084826) | 6.48925 ± 0.0113245 (W 0.0402379) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.3953 ± 0.0324272 (W 0.0239052) | 29.213 ± 0.812278 (W 0.161945) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 13.4768 ± 0.0176062 (W 0.0465248) | 29.2942 ± 0.0594481 (W 0.120878) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104797 ± 0.00143272 (W 0.000152808) | 0.112517 ± 0.0003154 (W 0.00106046) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.103787 ± 0.000143643 (W 0.000107164) | 0.112937 ± 8.71799e-05 (W 0.000133392) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.338909 ± 0.000727056 (W 0.00130005) | 0.418557 ± 0.000225906 (W 0.00112895) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.341529 ± 0.00586377 (W 0.00113065) | 0.418257 ± 0.00258049 (W 0.00101537) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.707788 ± 0.00334319 (W 0.00244081) | 1.18505 ± 0.00198553 (W 0.00140347) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.710238 ± 0.00164344 (W 0.00373715) | 1.18852 ± 0.00388796 (W 0.00102043) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.25723 ± 0.00440006 (W 0.00535755) | 1.58707 ± 0.00113079 (W 0.00295491) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.25963 ± 0.00144212 (W 0.0046903) | 1.58484 ± 0.0022053 (W 0.00542727) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.84979 ± 0.012214 (W 0.00617257) | 8.05504 ± 0.0229691 (W 0.0607275) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.87965 ± 0.00310168 (W 0.00769116) | 8.11326 ± 0.00914511 (W 0.0319031) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.4427 ± 0.0594536 (W 0.021406) | 36.5998 ± 1.23234 (W 0.134716) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 23.503 ± 0.0749878 (W 0.0181102) | 36.6935 ± 0.108572 (W 0.135511) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046378 ± 0.000119626 (W 9.01626e-05) | 0.068318 ± 8.544e-05 (W 0.000109681) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.046889 ± 0.000205994 (W 9.43043e-05) | 0.068688 ± 4.62637e-05 (W 0.000144493) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.129266 ± 0.000237551 (W 0.000243071) | 0.254123 ± 0.000287293 (W 0.000943521) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.129766 ± 0.000580526 (W 0.000321332) | 0.255443 ± 0.00162386 (W 0.000818151) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.267182 ± 0.00119693 (W 0.00142307) | 0.572182 ± 0.000349677 (W 0.00154608) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.268932 ± 0.0017623 (W 0.000919814) | 0.573632 ± 0.000902686 (W 0.00145562) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.449916 ± 0.000739797 (W 0.00178188) | 1.15886 ± 0.00159375 (W 0.00192193) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.450336 ± 0.00273907 (W 0.00167883) | 1.1601 ± 0.000632293 (W 0.00179934) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.71827 ± 0.00790779 (W 0.00293144) | 4.09252 ± 0.0790502 (W 0.0705421) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.71995 ± 0.00451165 (W 0.00333598) | 4.08661 ± 0.0124564 (W 0.0769752) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.38062 ± 0.0104442 (W 0.0192342) | 15.888 ± 0.239865 (W 0.0267212) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.36058 ± 0.0108365 (W 0.0095252) | 15.8809 ± 0.00511605 (W 0.0244947) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00606 ± 1.52753e-05 (W 8.33667e-05) | 0.00922 ± 4.3589e-05 (W 5.56615e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00614 ± 3.4641e-05 (W 7.46994e-05) | 0.009169 ± 3.51188e-05 (W 4.90133e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.021719 ± 0.000223339 (W 0.000256344) | 0.02135 ± 0.000104484 (W 0.000287342) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.021989 ± 0.000144938 (W 0.000219156) | 0.021389 ± 0.000296328 (W 0.00018123) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.044748 ± 0.000346079 (W 0.000284572) | 0.045289 ± 0.000451572 (W 0.0002771) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.045569 ± 0.000235443 (W 0.000133833) | 0.045028 ± 0.000500886 (W 0.000384317) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072817 ± 0.000152808 (W 0.000684891) | 0.072847 ± 0.000435634 (W 0.000300653) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072648 ± 0.000510979 (W 0.000292237) | 0.073188 ± 0.000192873 (W 0.000650976) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.405947 ± 0.00222289 (W 0.002645) | 0.415847 ± 0.000835125 (W 0.00219259) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.407327 ± 0.000976337 (W 0.00178498) | 0.419037 ± 0.000948174 (W 0.00186501) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.77039 ± 0.00379666 (W 0.00584517) | 2.7835 ± 0.00687159 (W 0.00235337) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.76681 ± 0.00281581 (W 0.00469872) | 2.78549 ± 0.0667612 (W 0.00470791) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.005749 ± 4.30155e-05 (W 5.22322e-05) | 0.00518 ± 2.08167e-05 (W 1.91364e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00685 ± 0.000101392 (W 4.59489e-05) | 0.00611 ± 3.21455e-05 (W 3.61276e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.020359 ± 5.56776e-05 (W 0.000167709) | 0.0215 ± 0.000720213 (W 0.000552776) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.02235 ± 0.000129642 (W 0.000199284) | 0.023229 ± 0.000670398 (W 0.000738857) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.042699 ± 0.000155027 (W 0.000281301) | 0.048748 ± 0.000941595 (W 0.00117327) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.053508 ± 0.000646011 (W 0.000185141) | 0.059179 ± 0.0004032 (W 0.0011556) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.069098 ± 0.000342199 (W 0.000397847) | 0.095916 ± 0.0019763 (W 0.00170751) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.104366 ± 0.000988118 (W 0.000735251) | 0.107756 ± 0.00077144 (W 0.00135985) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.27416 ± 0.000802011 (W 0.00168291) | 0.425926 ± 0.0033524 (W 0.00810583) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.463256 ± 0.000724266 (W 0.00262404) | 0.459213 ± 0.0079696 (W 0.00312039) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.30158 ± 0.00363163 (W 0.00415554) | 1.89989 ± 0.0216428 (W 0.05911) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.09829 ± 0.00707349 (W 0.00606291) | 2.02317 ± 0.0292966 (W 0.0384843) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01032 ± 3.78594e-05 (W 0.000152333) | 0.00712 ± 2.51661e-05 (W 2.93292e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011749 ± 6.6335e-05 (W 3.84604e-05) | 0.00813 ± 3.05505e-05 (W 5.95668e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.043788 ± 0.000280886 (W 9.18711e-05) | 0.034769 ± 0.000118462 (W 7.07121e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.046398 ± 0.000448104 (W 9.31467e-05) | 0.037248 ± 0.000111312 (W 3.17049e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.102147 ± 0.000675505 (W 0.000459458) | 0.099277 ± 9.60902e-05 (W 0.000115136) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.113806 ± 0.00026184 (W 0.00151144) | 0.107767 ± 0.000192692 (W 0.00156614) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.182585 ± 0.00146187 (W 0.00113132) | 0.232783 ± 0.00031559 (W 0.00145693) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.211673 ± 0.00189185 (W 0.00141128) | 0.237233 ± 0.000315875 (W 0.0015436) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.748646 ± 0.00367038 (W 0.00168108) | 2.06722 ± 0.00183445 (W 0.00940412) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.904892 ± 0.00930821 (W 0.00508619) | 2.06561 ± 0.00200042 (W 0.00497619) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.79598 ± 0.00785566 (W 0.0121107) | 11.2483 ± 0.0420538 (W 0.0148951) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.43574 ± 0.00655366 (W 0.00915343) | 11.0308 ± 0.0135502 (W 0.00914162) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.007619 ± 1.12694e-05 (W 3.06806e-05) | 0.0076 ± 1.09697e-05 (W 3.26527e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0082 ± 8.46778e-05 (W 8.58563e-05) | 0.008029 ± 5.19615e-06 (W 3.59486e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043329 ± 1.1547e-05 (W 0.000146039) | 0.043388 ± 6.32218e-05 (W 0.000831489) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044479 ± 0.000109911 (W 9.29527e-05) | 0.044518 ± 4.50592e-05 (W 0.000281123) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064488 ± 2.51661e-05 (W 4.84768e-05) | 0.068118 ± 0.0001505 (W 0.000175123) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067108 ± 2.51661e-05 (W 0.000242302) | 0.071228 ± 0.000431393 (W 0.000259147) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111967 ± 0.000110151 (W 0.000332536) | 0.123516 ± 0.000155349 (W 0.00191984) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116156 ± 0.000310967 (W 0.000230745) | 0.129676 ± 0.000197569 (W 0.00155397) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.29744 ± 0.000805171 (W 0.00166929) | 0.362279 ± 0.00664653 (W 0.00765082) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31661 ± 0.000513907 (W 0.000860172) | 0.386028 ± 0.00178838 (W 0.00721982) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.887221 ± 0.00195431 (W 0.00252459) | 1.01718 ± 0.0332467 (W 0.0412059) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.96597 ± 0.0101664 (W 0.00279799) | 1.13793 ± 0.0335706 (W 0.0106417) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 1.52753e-05 (W 2.91548e-05) | 0.00073 ± 5.7735e-06 (W 1.30384e-05) | 0.00063 ± 0 (W 2.68328e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00173 ± 1e-05 (W 3.49285e-05) | 0.00166 ± 0 (W 1.09545e-05) | 0.00141 ± 0 (W 3.39116e-05) | · | 🔴 colmat 1.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00277 ± 3.05505e-05 (W 4.82701e-05) | 0.00271 ± 1.52753e-05 (W 1.92354e-05) | 0.00242 ± 5.7735e-06 (W 1.94936e-05) | · | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00441 ± 9.50438e-06 (W 4.05241e-05) | 0.004339 ± 2.28108e-05 (W 2.2676e-05) | 0.00365 ± 5.7735e-06 (W 2.09093e-05) | · | 🔴 colmat 1.21× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01045 ± 0.00031225 (W 0.000162131) | 0.01109 ± 0.000341223 (W 3.02539e-05) | 0.01093 ± 5.50757e-06 (W 2.31582e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02558 ± 0.000142339 (W 0.000296941) | 0.028459 ± 0.000436616 (W 0.000251595) | 0.037739 ± 0.000199249 (W 0.000204774) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.006559 ± 7.59627e-05 (W 2.4499e-05) | 0.00585 ± 5.19615e-06 (W 2.60806e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00769 ± 3.60555e-05 (W 7.00514e-05) | 0.006859 ± 3.59212e-05 (W 8.97619e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.021349 ± 0.000137477 (W 0.00016273) | 0.02268 ± 4.7085e-05 (W 0.000343164) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.023539 ± 9.02053e-05 (W 0.000181599) | 0.025269 ± 0.000101786 (W 0.000176301) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.042719 ± 0.000340206 (W 0.000197755) | 0.049798 ± 0.000176154 (W 0.000317961) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.054868 ± 0.000224796 (W 0.00171441) | 0.059678 ± 3.60555e-05 (W 0.00156481) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.070278 ± 0.000280416 (W 0.000413924) | 0.094817 ± 0.00106463 (W 0.000844376) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.076708 ± 0.000171222 (W 0.000352513) | 0.105247 ± 0.000431432 (W 0.00164549) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.262282 ± 0.00124065 (W 0.000921885) | 0.391028 ± 0.00203552 (W 0.00429377) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.29325 ± 0.00114397 (W 0.00145021) | 0.429607 ± 0.00197656 (W 0.00913518) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.18628 ± 0.00453564 (W 0.00300309) | 1.6825 ± 0.0370072 (W 0.0320428) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.02812 ± 0.00756257 (W 0.00583626) | 1.80447 ± 0.0289662 (W 0.0301613) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009059 ± 0.00018221 (W 2.97691e-05) | 0.025599 ± 0.000324747 (W 0.000209571) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.039959 ± 0.000111505 (W 0.000115794) | 0.110467 ± 0.000154522 (W 0.00114318) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.116747 ± 0.000243414 (W 0.000322444) | 0.219433 ± 0.00275017 (W 0.00102768) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.184234 ± 0.00104753 (W 0.000595013) | 0.327729 ± 0.00240101 (W 0.00134891) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.550973 ± 0.00254537 (W 0.00147621) | 1.06192 ± 0.00743833 (W 0.00393101) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.45583 ± 0.0038494 (W 0.00504706) | 3.5594 ± 0.0172349 (W 0.0111762) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02123 ± 0.000108583 (W 4.9973e-05) | 0.039469 ± 9.81495e-05 (W 0.000250879) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.023149 ± 0.000198578 (W 7.1661e-05) | 0.041479 ± 0.000282985 (W 0.000273581) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.067578 ± 0.00107387 (W 0.000250839) | 0.144736 ± 0.00152618 (W 0.00067709) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.071898 ± 0.000565506 (W 0.000283523) | 0.148576 ± 0.00217059 (W 0.000517373) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.166644 ± 0.000384279 (W 0.000676601) | 0.283292 ± 0.00362131 (W 0.00159781) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.198954 ± 0.00102202 (W 0.00148775) | 0.308961 ± 0.00328327 (W 0.00178319) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.278471 ± 0.00167045 (W 0.00156924) | 0.442955 ± 0.00350807 (W 0.00153175) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.290591 ± 0.000478783 (W 0.00148465) | 0.500045 ± 0.00302759 (W 0.00239444) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.873422 ± 0.000274804 (W 0.000883854) | 1.37642 ± 0.00489095 (W 0.00393998) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.1896 ± 0.00377524 (W 0.00354669) | 1.69132 ± 0.00463465 (W 0.00640578) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.48551 ± 0.00947885 (W 0.00770482) | 5.62856 ± 0.00536352 (W 0.00835516) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.6757 ± 0.00237116 (W 0.00934082) | 6.56859 ± 0.205023 (W 0.0118698) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040309 ± 0.000134946 (W 0.00014305) | 0.078418 ± 9.39521e-05 (W 9.47539e-05) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040649 ± 0.00018037 (W 7.8066e-05) | 0.078728 ± 0.0001506 (W 0.000721775) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148425 ± 0.000293995 (W 0.000246234) | 0.296151 ± 0.000418617 (W 0.000860506) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148776 ± 0.000760285 (W 0.000351597) | 0.296261 ± 0.000272213 (W 0.00116076) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.352009 ± 0.00189041 (W 0.000668724) | 0.687898 ± 0.000915145 (W 0.00155412) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.351629 ± 0.0016266 (W 0.000630042) | 0.690218 ± 0.00306332 (W 0.00113279) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.615061 ± 0.00354136 (W 0.00258055) | 1.19839 ± 0.00213698 (W 0.00159847) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.617581 ± 0.00512996 (W 0.0033467) | 1.19463 ± 0.00235108 (W 0.00195009) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.53729 ± 0.0074992 (W 0.0142662) | 6.32203 ± 0.00739764 (W 0.0137651) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.54913 ± 0.00351113 (W 0.00540639) | 6.37469 ± 0.012813 (W 0.0476956) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.4695 ± 0.0856249 (W 0.0800929) | 27.1852 ± 0.553605 (W 0.122574) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 11.4826 ± 0.0313993 (W 0.0299228) | 27.518 ± 0.208649 (W 0.163959) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.103797 ± 0.000603073 (W 0.000160998) | 0.113616 ± 0.000698663 (W 0.000619251) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104687 ± 0.00119135 (W 0.000156841) | 0.115437 ± 0.000816607 (W 0.000124005) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.339449 ± 0.00097632 (W 0.0012147) | 0.423396 ± 0.00696337 (W 0.00104878) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.340249 ± 0.00165412 (W 0.00118285) | 0.425506 ± 0.000879796 (W 0.00165201) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.711738 ± 0.000717577 (W 0.00195235) | 1.19602 ± 0.00345875 (W 0.00102317) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.713128 ± 0.00216959 (W 0.00171005) | 1.20092 ± 0.000902513 (W 0.00144118) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.24798 ± 0.00914674 (W 0.00345571) | 1.57453 ± 0.00365431 (W 0.00389963) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.25294 ± 0.00817145 (W 0.00521973) | 1.57591 ± 0.0014693 (W 0.0068579) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.77984 ± 0.0114136 (W 0.0056081) | 7.9325 ± 0.0332731 (W 0.0217841) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.79057 ± 0.0049439 (W 0.0114763) | 7.99871 ± 0.0256277 (W 0.0242537) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 21.4029 ± 0.0325978 (W 0.0299146) | 34.8432 ± 0.180179 (W 0.0521631) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 21.655 ± 0.112919 (W 0.0320629) | 34.7847 ± 0.185152 (W 0.12097) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046789 ± 0.00126688 (W 5.99191e-05) | 0.068428 ± 4e-05 (W 0.000119638) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n32/b1 [api-inclusive]` | 0.046659 ± 0.00157557 (W 0.000122079) | 0.068888 ± 0.000131036 (W 0.000997448) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1` | 0.128547 ± 0.000558406 (W 0.000271794) | 0.254523 ± 0.000309802 (W 0.00114045) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.129636 ± 0.000478853 (W 0.000257521) | 0.255153 ± 0.000290466 (W 0.000761935) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.265983 ± 0.00109065 (W 0.00134078) | 0.572322 ± 0.000914107 (W 0.0014126) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.266551 ± 0.00171453 (W 0.00163542) | 0.573275 ± 0.00104035 (W 0.00148191) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.445785 ± 0.00176925 (W 0.0018404) | 1.15536 ± 0.00165783 (W 0.000893122) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.447715 ± 0.00216833 (W 0.00368259) | 1.15862 ± 0.000897794 (W 0.00106422) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.68841 ± 0.00193172 (W 0.003388) | 4.1994 ± 0.0807158 (W 0.0656159) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.68537 ± 0.00532667 (W 0.00447997) | 4.19125 ± 0.0825293 (W 0.0785838) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.23062 ± 0.0124605 (W 0.0105861) | 15.0957 ± 0.0485607 (W 0.0094497) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.29094 ± 0.0627694 (W 0.0133991) | 15.1871 ± 0.104235 (W 0.0208418) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00633 ± 8.36082e-05 (W 0.000167515) | 0.00929 ± 2e-05 (W 3.99287e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0063 ± 6.95725e-05 (W 0.000139112) | 0.009309 ± 4.68722e-05 (W 4.11376e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.021659 ± 0.000113931 (W 0.000226899) | 0.021479 ± 0.000130347 (W 0.000140606) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.021339 ± 0.000104484 (W 0.000147653) | 0.021429 ± 0.000195533 (W 0.000220839) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.044438 ± 0.000260001 (W 0.000947266) | 0.045259 ± 0.000120652 (W 0.000227425) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044768 ± 0.000312143 (W 0.000204656) | 0.045398 ± 0.000108307 (W 0.000197439) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072737 ± 0.0005195 (W 0.00114194) | 0.073487 ± 0.000477588 (W 0.000908778) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072247 ± 0.000286112 (W 0.000300716) | 0.073318 ± 0.000171989 (W 0.000295131) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.408438 ± 0.00143429 (W 0.00170404) | 0.415627 ± 0.00117981 (W 0.00202379) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.408227 ± 0.000810377 (W 0.000990293) | 0.418267 ± 0.00161986 (W 0.00127466) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.80987 ± 0.00239198 (W 0.00449344) | 2.81931 ± 0.0355727 (W 0.00397978) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.80609 ± 0.00630135 (W 0.00631446) | 2.81433 ± 0.00559737 (W 0.00464706) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

linalg-small: Not applicable to this population's shapes and reported as skipped: `upgrade_factor/32`, `upgrade_factor/64`, `upgrade_factor/96`.

linalg-mid: Not applicable to this population's shapes and reported as skipped: `upgrade_factor/128`, `upgrade_factor/256`, `upgrade_factor/512`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `41a404dc419a8332a7adbce11c347efa7b348b0f7ab05300ca04e3c2a16a5007`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-small-mkl-t4-b --regimes linalg-small,linalg-mid`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261225T232840Z-p276.2-small-mkl-t4-b/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2842337.839 kHz, median 2967654.5 kHz; max 44 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 8306 sample(s))  **WARNING: run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (1537 sample(s) across 6 cell(s); recorded; run kept).**
</details>

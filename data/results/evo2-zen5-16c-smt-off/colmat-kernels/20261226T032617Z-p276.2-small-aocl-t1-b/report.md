# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T04:08:38.674329Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.73%, worst 52.96% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 71 of 2136 engine cells exceed 5% and carry `!`; median within-process relative SD 0.32%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.004499 ± 7.38941e-05 (W 2.1661e-05) | 0.00527 ± 3.78594e-05 (W 2.71514e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005629 ± 2.28108e-05 (W 5.82254e-05) | 0.0049 ± 3e-05 (W 6.00267e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01486 ± 2.51661e-05 (W 7.82189e-05) | 0.022049 ± 0.000218251 (W 0.000103215) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01889 ± 0.00010208 (W 8.055e-05) | 0.016829 ± 0.000210761 (W 0.00013983) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.032759 ± 0.000110726 (W 7.82943e-05) | 0.051858 ± 0.000155522 (W 0.000139926) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.046609 ± 0.000149366 (W 0.00048151) | 0.040889 ± 0.000499433 (W 0.00154458) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.059968 ± 8e-05 (W 0.00117518) | 0.164555 ± 0.00125001 (W 0.0014684) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.072758 ± 0.000265016 (W 0.000280072) | 0.079378 ± 0.000841915 (W 0.000807818) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.285861 ± 0.000376873 (W 0.00144666) | 1.63114 ± 0.00485409 (W 0.00565303) | - | 🔵 colmat 5.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.525283 ± 0.00278861 (W 0.00239378) | 0.62541 ± 0.00994659 (W 0.00396278) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.83236 ± 0.0390521 (W 0.00299313) | 13.693 ± 0.077001 (W 0.0340326) | - | 🔵 colmat 7.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.68535 ± 0.00543414 (W 0.00369106) | 5.33955 ± 0.0242881 (W 0.00835322) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00762 ± 5.1316e-05 (W 4.31764e-05) | 0.00588 ± 6e-05 (W 2.50839e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010049 ± 1.95021e-05 (W 4.97112e-05) | 0.00699 ± 7e-05 (W 0.000122773) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.033819 ± 0.000841249 (W 0.000121367) | 0.027739 ± 1.73205e-05 (W 3.87298e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.039059 ± 0.00019975 (W 0.000133185) | 0.030699 ± 0.000197315 (W 9.31128e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.091947 ± 0.000335609 (W 0.000745909) | 0.080008 ± 0.0153488 (W 0.000105959) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.104966 ± 0.00046258 (W 0.00147147) | 0.090217 ± 0.000164418 (W 0.00221246) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.233073 ± 0.00133158 (W 0.00117443) | 0.204343 ± 0.00323861 (W 0.00133586) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.205614 ± 0.00176918 (W 0.00100551) | 0.232522 ± 0.00146128 (W 0.00107086) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.35107 ± 0.00872018 (W 0.00209602) | 2.0343 ± 0.00331132 (W 0.00728232) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.45801 ± 0.00547597 (W 0.00218539) | 2.01252 ± 0.0335062 (W 0.0112041) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 10.4337 ± 0.414197 (W 0.0181336) | 16.9553 ± 0.0296087 (W 0.0140252) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.8926 ± 0.619054 (W 0.0373045) | 17.054 ± 0.812818 (W 0.592639) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002569 ± 5.19615e-06 (W 1.87136e-05) | 0.00414 ± 1e-05 (W 2.18906e-05) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00219 ± 1.1547e-05 (W 2.82843e-05) | 0.00217 ± 5.7735e-06 (W 3.96232e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00836 ± 5.19615e-05 (W 4.06719e-05) | 0.031779 ± 0.000520801 (W 3.63318e-05) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00749 ± 1.52753e-05 (W 3.1372e-05) | 0.009959 ± 2.70247e-05 (W 3.18638e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017779 ± 6.16468e-05 (W 0.000675957) | 0.101517 ± 2.08167e-05 (W 0.000123017) | - | 🔵 colmat 5.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01638 ± 7.26659e-05 (W 7.05854e-05) | 0.01877 ± 5.74485e-05 (W 3.62808e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031939 ± 0.0001249 (W 8.52643e-05) | 0.181374 ± 6.55769e-05 (W 0.0010441) | - | 🔵 colmat 5.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.033868 ± 0.000122094 (W 0.000529009) | 0.038779 ± 0.00021069 (W 0.000300728) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.167565 ± 0.000309317 (W 0.00132038) | 0.474115 ± 0.00136566 (W 0.00170255) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.170375 ± 0.00118415 (W 0.00144607) | 0.206853 ± 0.00406487 (W 0.00145383) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.52248 ± 0.0034267 (W 0.00441592) | 2.16304 ± 0.0123814 (W 0.00914093) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.01767 ± 0.00135072 (W 0.00200769) | 1.78707 ± 0.0189824 (W 0.00313917) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 1e-05 (W 1.51658e-05) | 0.00045 ± 1.1547e-05 (W 1.34164e-05) | 0.00063 ± 5.7735e-06 (W 1.64317e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00118 ± 6.08276e-06 (W 2.82843e-05) | 0.00103 ± 5.7735e-06 (W 1.48324e-05) | 0.00121 ± 5.7735e-06 (W 1.78885e-05) | 🔴 colmat 1.15× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00202 ± 4.3589e-05 (W 4.38178e-05) | 0.00184 ± 1.52753e-05 (W 3.27109e-05) | 0.00179 ± 5.7735e-06 (W 1.51658e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00312 ± 1.52753e-05 (W 4.19786e-05) | 0.00287 ± 2.3094e-05 (W 3.34664e-05) | 0.002399 ± 1.00167e-05 (W 1.64317e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00823 ± 1.73205e-05 (W 7.96505e-05) | 0.00766 ± 0.000146186 (W 5.25186e-05) | 0.00507 ± 5.50757e-05 (W 1.92146e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030689 ± 0.000173494 (W 0.000298714) | 0.02901 ± 0.000200151 (W 0.000235733) | 0.018579 ± 0.000646323 (W 0.000269294) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.65× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004529 ± 2.47049e-05 (W 3.90666e-05) | 0.0057 ± 3e-05 (W 3.1372e-05) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006389 ± 2.85832e-05 (W 5.5975e-05) | 0.005519 ± 9.72471e-05 (W 6.57586e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01402 ± 0.00011662 (W 5.05104e-05) | 0.022269 ± 0.000482096 (W 5.0002e-05) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.019959 ± 0.000350457 (W 7.20153e-05) | 0.017339 ± 6.61085e-05 (W 0.000150377) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029379 ± 9.45163e-05 (W 0.000130384) | 0.051949 ± 0.000179723 (W 7.84869e-05) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.046959 ± 0.000190351 (W 0.00322882) | 0.040909 ± 0.000164621 (W 0.00153609) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053418 ± 0.000325111 (W 0.000135651) | 0.121176 ± 0.000714633 (W 0.00275179) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.072987 ± 1.48436e-05 (W 0.00134859) | 0.105496 ± 0.000631475 (W 0.000728311) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.257242 ± 0.0014146 (W 0.00123022) | 1.16817 ± 0.00682794 (W 0.00441421) | - | 🔵 colmat 4.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.364578 ± 0.002419 (W 0.00188199) | 0.602021 ± 0.00208207 (W 0.00235092) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.80925 ± 0.017489 (W 0.00381979) | 9.16674 ± 0.0565927 (W 0.0260949) | - | 🔵 colmat 5.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.956 ± 0.045251 (W 0.00294256) | 5.16963 ± 0.0936003 (W 0.00564374) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01204 ± 4e-05 (W 9.87031e-05) | 0.01857 ± 9.45357e-05 (W 0.000721746) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.043619 ± 0.000274955 (W 0.00010405) | 0.083907 ± 0.000104165 (W 0.000104677) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.085478 ± 0.000589263 (W 0.000977153) | 0.180794 ± 0.00042 (W 0.00103828) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.148015 ± 0.000546242 (W 0.00079466) | 0.331409 ± 0.0013408 (W 0.00147353) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.785885 ± 0.00707581 (W 0.00242829) | 1.70991 ± 0.0138523 (W 0.00244341) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.12623 ± 0.016809 (W 0.00435705) | 12.4113 ± 0.119729 (W 0.00724985) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01965 ± 0.000104083 (W 0.000114531) | 0.026179 ± 6.0803e-05 (W 9.80877e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013729 ± 3.27159e-05 (W 4.76791e-05) | 0.02107 ± 6.84617e-05 (W 0.00016189) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.065988 ± 0.000231805 (W 0.000133679) | 0.108456 ± 0.000225019 (W 0.000910303) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.048309 ± 6.82422e-05 (W 0.000104472) | 0.073817 ± 0.000114136 (W 0.000895008) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.132786 ± 0.0006995 (W 0.000988262) | 0.231783 ± 0.000784942 (W 0.00113191) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.135505 ± 0.00135974 (W 0.00131981) | 0.179654 ± 0.000623859 (W 0.00149056) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.249342 ± 0.00220003 (W 0.000989015) | 0.434956 ± 0.00347879 (W 0.0017994) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.280071 ± 0.000731936 (W 0.00221525) | 0.339899 ± 0.00166947 (W 0.00219417) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.38223 ± 0.0282334 (W 0.0023565) | 2.27017 ± 0.0159278 (W 0.00324349) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.5418 ± 0.016793 (W 0.0023784) | 1.63827 ± 0.00815922 (W 0.00292912) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.81408 ± 0.0515532 (W 0.0191355) | 17.4494 ± 1.28071 (W 0.018907) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 8.90631 ± 0.0236269 (W 0.00926516) | 10.7001 ± 0.0137631 (W 0.0113441) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039169 ± 0.000177764 (W 7.93297e-05) | 0.093367 ± 0.000182483 (W 0.000111937) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039569 ± 0.00018577 (W 0.000100485) | 0.093607 ± 0.000237136 (W 0.000806982) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.140066 ± 0.000202609 (W 0.000799837) | 0.343999 ± 0.000445451 (W 0.00129791) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.140076 ± 0.000294551 (W 0.00019955) | 0.34398 ± 0.000596498 (W 0.00175836) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.3197 ± 0.00110014 (W 0.00101655) | 0.785156 ± 0.000657587 (W 0.0010859) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.32102 ± 0.00108688 (W 0.000971375) | 0.784975 ± 0.000533011 (W 0.00081071) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.61613 ± 0.00063191 (W 0.00211075) | 1.7797 ± 0.00406859 (W 0.00254509) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.61574 ± 0.00107974 (W 0.00194812) | 1.7748 ± 0.00768732 (W 0.00203536) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.49341 ± 0.0328786 (W 0.00508175) | 8.18688 ± 0.00530338 (W 0.00787669) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.47099 ± 0.0534393 (W 0.00507595) | 8.24221 ± 0.080021 (W 0.00869155) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 25.9509 ± 0.230788 (W 0.074186) | 48.6173 ± 0.14548 (W 0.0423711) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 26.1432 ± 0.291236 (W 0.0338672) | 48.6764 ± 0.205809 (W 0.021695) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.103227 ± 0.000340735 (W 0.000205368) | 0.121247 ± 0.00018014 (W 0.000410183) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104127 ± 0.00744178 (W 0.000708499) | 0.122076 ± 0.0018413 (W 0.000856008) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.422356 ± 0.00152861 (W 0.000996358) | 0.60169 ± 0.00300107 (W 0.00117119) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.422687 ± 0.000460858 (W 0.00101087) | 0.61795 ± 0.00130669 (W 0.00217839) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.963768 ± 0.00200017 (W 0.00112265) | 1.40599 ± 0.00416306 (W 0.00164816) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.964569 ± 0.000763682 (W 0.000526188) | 1.4577 ± 0.00262168 (W 0.00245037) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.74671 ± 0.00173214 (W 0.00341127) | 2.33986 ± 0.00606517 (W 0.00245129) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.75372 ± 0.00944482 (W 0.00246598) | 2.33923 ± 0.00181578 (W 0.00100519) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.19828 ± 0.0288474 (W 0.00879964) | 11.099 ± 0.0179385 (W 0.00745068) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 8.1992 ± 0.0230612 (W 0.0072452) | 11.1232 ± 0.00752123 (W 0.00932995) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 48.216 ± 0.846688 (W 0.543438) | 64.2091 ± 0.371418 (W 0.0939915) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 49.4178 ± 0.344535 (W 0.0294226) | 66.0223 ± 1.17596 (W 0.0739061) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.067788 ± 0.00023058 (W 5.95584e-05) | 0.075048 ± 0.000282501 (W 0.000604969) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.068239 ± 8.75043e-05 (W 0.000805453) | 0.075538 ± 0.000125301 (W 9.67745e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.281313 ± 0.000870553 (W 0.00236435) | 0.32084 ± 0.000606647 (W 0.00107899) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.282193 ± 0.000703045 (W 0.000870438) | 0.321619 ± 0.000118593 (W 0.00156222) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.682938 ± 0.000352253 (W 0.00107399) | 0.761936 ± 0.000999975 (W 0.000935736) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.692258 ± 0.00145009 (W 0.00241428) | 0.773199 ± 0.00115151 (W 0.00154811) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.34526 ± 0.00233516 (W 0.00141241) | 1.47047 ± 0.00852599 (W 0.00208292) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.34074 ± 0.00278417 (W 0.00224815) | 1.47099 ± 0.00600346 (W 0.00150366) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 4.37056 ± 0.0312231 (W 0.00329496) | 5.96406 ± 0.0178875 (W 0.00468014) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 4.38596 ± 0.0193283 (W 0.00694608) | 5.93192 ± 0.0301326 (W 0.00786227) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 19.5411 ± 0.0829662 (W 0.0121259) | 29.0067 ± 0.865149 (W 0.014638) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 20.0362 ± 0.117474 (W 0.0302823) | 28.6555 ± 0.0149682 (W 0.274976) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.275353 ± 0.000980174 (W 0.0011038) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 1.50175 ± 0.00184808 (W 0.00215574) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.13072 ± 0.00796934 (W 0.00290382) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.07116 ± 0.0163304 (W 0.00250907) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 26.2582 ± 0.0288967 (W 0.0419824) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 178.502 ± 0.317672 (W 0.0820721) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00449 ± 4.50925e-05 (W 4.77493e-05) | 0.00438 ± 1.52753e-05 (W 3.03315e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00455 ± 4.72582e-05 (W 4.32435e-05) | 0.004379 ± 5.7735e-06 (W 2.54008e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01942 ± 4.98029e-05 (W 0.000373004) | 0.018909 ± 3.00056e-05 (W 6.94982e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01945 ± 4.2194e-05 (W 7.61991e-05) | 0.018929 ± 2.64575e-05 (W 4e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054188 ± 0.000153948 (W 0.000100897) | 0.052709 ± 0.00033721 (W 0.000276274) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.054318 ± 7.76745e-05 (W 0.000158472) | 0.053179 ± 0.000330061 (W 0.000161152) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.111157 ± 0.000860504 (W 0.00036035) | 0.111276 ± 0.00033447 (W 0.000802038) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.111796 ± 0.000223227 (W 0.00036973) | 0.111356 ± 0.00016784 (W 0.000401954) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.792745 ± 0.00456003 (W 0.00255314) | 0.792385 ± 0.00164795 (W 0.00318611) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.808494 ± 0.0113452 (W 0.0031658) | 0.795215 ± 0.00149323 (W 0.00287684) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 7.64543 ± 0.0296055 (W 0.0146529) | 7.14943 ± 0.0290538 (W 0.00689717) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 7.64163 ± 0.264716 (W 0.0154494) | 7.14462 ± 0.0179441 (W 0.00698702) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00359 ± 4.56107e-05 (W 5.93296e-05) | 0.00388 ± 2.64575e-05 (W 3.06301e-05) | 0.00287 ± 4.16333e-05 (W 1.9804e-05) | 🔵 colmat 1.08× faster than `faer` | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00453 ± 6.245e-05 (W 4.37973e-05) | 0.00473 ± 3.51188e-05 (W 4.39795e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01309 ± 9.80833e-05 (W 0.000114636) | 0.013939 ± 8.66622e-05 (W 6.34216e-05) | 0.017979 ± 0.00031 (W 3.9323e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.015419 ± 0.000206083 (W 0.000233755) | 0.01619 ± 4.04145e-05 (W 0.000130339) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.029159 ± 0.000173877 (W 0.000115422) | 0.030849 ± 0.000225462 (W 0.000182948) | 0.048009 ± 0.000274287 (W 0.000209655) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037859 ± 0.000100664 (W 0.00138985) | 0.039578 ± 1.00167e-05 (W 0.000226414) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055128 ± 0.000291605 (W 0.00025775) | 0.059978 ± 0.000160728 (W 0.000190108) | 0.080147 ± 0.000194054 (W 0.000186465) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.060168 ± 0.000175214 (W 0.000337964) | 0.065108 ± 0.000268514 (W 0.00133515) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.280271 ± 0.000757254 (W 0.00133335) | 0.363059 ± 0.000556076 (W 0.00214498) | 0.557093 ± 0.00156519 (W 0.00433195) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.464295 ± 0.00433908 (W 0.00190403) | 0.525964 ± 0.00216358 (W 0.00358975) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.67112 ± 0.00266009 (W 0.00272696) | 2.55382 ± 0.00678658 (W 0.00493583) | 5.84354 ± 0.0414219 (W 0.0143405) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 3.50× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.46719 ± 0.0168305 (W 0.00306966) | 3.29762 ± 0.0064661 (W 0.00542257) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00798 ± 4.57202e-05 (W 6.99378e-05) | 0.00584 ± 8.20183e-05 (W 1.91364e-05) | 0.022929 ± 6.1101e-05 (W 7.68323e-05) | 🔴 colmat 1.37× slower than `faer` | 🔵 colmat 2.87× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00888 ± 8.0829e-05 (W 6.1158e-05) | 0.00682 ± 0.000133717 (W 4.69808e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.034649 ± 0.00735936 (W 9.31665e-05) | 0.027859 ± 0.00830925 (W 3.92709e-05) | 0.154865 ± 0.000170098 (W 0.000919918) | · | 🔵 colmat 4.47× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.034889 ± 0.000379474 (W 9.5551e-05) | 0.030099 ± 0.000297377 (W 5.81378e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.093567 ± 0.000718215 (W 0.000572844) | 0.079568 ± 0.00155487 (W 7.96637e-05) | 0.501814 ± 0.00126895 (W 0.00105303) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 5.36× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.098327 ± 0.000562815 (W 0.00150473) | 0.088247 ± 0.000113725 (W 0.0019763) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.197143 ± 0.00141468 (W 0.00127285) | 0.199823 ± 0.00126442 (W 0.00139351) | 1.18329 ± 0.00164096 (W 0.00128303) | · | 🔵 colmat 6.00× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.215613 ± 0.00154306 (W 0.00115546) | 0.217083 ± 0.00104963 (W 0.00143401) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.33701 ± 0.105867 (W 0.00317499) | 1.84202 ± 0.00561582 (W 0.0060303) | 10.1686 ± 0.0388944 (W 0.00788557) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 7.61× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.38252 ± 0.0067462 (W 0.00275764) | 1.89405 ± 0.0125721 (W 0.00525831) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 10.9696 ± 0.389761 (W 0.0308543) | 15.1621 ± 0.0384656 (W 0.0133373) | 268.78 ± 1.59893 (W 0.199813) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 24.50× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.5563 ± 0.0752375 (W 0.0603983) | 15.0673 ± 0.0555543 (W 0.0753744) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00167 ± 0.000150444 (W 1.51658e-05) | 0.00165 ± 5.7735e-06 (W 1.31985e-05) | 0.00168 ± 3.21455e-05 (W 2.88097e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00212 ± 5.7735e-06 (W 2.48998e-05) | 0.00226 ± 7.93725e-05 (W 9.54369e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00608 ± 2.64575e-05 (W 4.10999e-05) | 0.00869 ± 1.1547e-05 (W 1.76409e-05) | 0.00857 ± 0.00143916 (W 0.000171707) | 🔵 colmat 1.43× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00736 ± 0.000325167 (W 5.95164e-05) | 0.00978 ± 3.98372e-05 (W 2.11258e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.013719 ± 0.00013604 (W 2.95686e-05) | 0.016079 ± 0.00115846 (W 3.36199e-05) | 0.017259 ± 0.000180334 (W 0.000128376) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01605 ± 9.01684e-05 (W 6.7493e-05) | 0.0183 ± 0.00122746 (W 5.84491e-05) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02611 ± 0.000123249 (W 4.63595e-05) | 0.031309 ± 0.000180831 (W 9.44458e-05) | 0.031319 ± 0.000901499 (W 0.000156908) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.030009 ± 8.12835e-05 (W 0.000978044) | 0.034489 ± 0.000197315 (W 7.66812e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.136516 ± 0.00101977 (W 0.00102269) | 0.150835 ± 0.000758017 (W 0.00107221) | 0.146955 ± 0.000517755 (W 0.00151986) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.147035 ± 0.00221022 (W 0.000312884) | 0.159345 ± 0.00113461 (W 0.00121678) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.953089 ± 0.0012632 (W 0.00132586) | 0.972999 ± 0.00351284 (W 0.00176281) | 0.805404 ± 0.00989126 (W 0.00120937) | · | 🔴 colmat 1.18× slower than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.9389 ± 0.00720833 (W 0.000974467) | 0.96257 ± 0.00374457 (W 0.00136197) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 5.7735e-06 (W 1.94936e-05) | 0.00051 ± 5.7735e-06 (W 1.22474e-05) | 0.00053 ± 1.1547e-05 (W 2.16795e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00136 ± 5.7735e-06 (W 1.87083e-05) | 0.00123 ± 0 (W 1.61307e-05) | 0.00096 ± 1.48436e-05 (W 2.29826e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00268 ± 1.1547e-05 (W 1.87083e-05) | 0.0025 ± 1.52753e-05 (W 2.48837e-05) | 0.00144 ± 1.1547e-05 (W 2e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.86× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00374 ± 1.73205e-05 (W 2.05232e-05) | 0.00348 ± 1.0504e-05 (W 3.91152e-05) | 0.00197 ± 5.7735e-07 (W 2.07894e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.90× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00866 ± 5.1316e-05 (W 4.36028e-05) | 0.008159 ± 8.53834e-05 (W 4.38326e-05) | 0.00407 ± 8.0829e-05 (W 4.1833e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033399 ± 0.000609945 (W 0.000170009) | 0.033609 ± 0.000183303 (W 0.000253811) | 0.01745 ± 0.000260385 (W 0.000167372) | · | 🔴 colmat 1.91× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00407 ± 5.7735e-06 (W 4.93579e-05) | 0.00418 ± 9.53939e-05 (W 2.40666e-05) | 0.00318 ± 5.2915e-05 (W 3.03315e-05) | · | 🔴 colmat 1.28× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00519 ± 5.7735e-06 (W 3.73791e-05) | 0.0052 ± 5.50757e-05 (W 2.68328e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01331 ± 4.7648e-05 (W 5.57701e-05) | 0.014209 ± 9.60052e-05 (W 4.67365e-05) | 0.016979 ± 0.000522175 (W 3.06806e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.015679 ± 4.45758e-05 (W 3.85655e-05) | 0.016369 ± 0.000155211 (W 0.000139561) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029089 ± 3.51188e-05 (W 8.17313e-05) | 0.03094 ± 0.000231733 (W 9.93479e-05) | 0.042499 ± 0.0001155 (W 0.000112629) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.038559 ± 0.000108167 (W 0.00163909) | 0.039428 ± 0.000158273 (W 0.000180436) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053878 ± 0.000251536 (W 0.000961575) | 0.057738 ± 0.000324916 (W 0.00112634) | 0.070958 ± 0.000185527 (W 0.00018174) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.058568 ± 0.000326548 (W 0.000225176) | 0.089577 ± 0.000200333 (W 0.000175969) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.268151 ± 0.000762168 (W 0.00152163) | 0.31221 ± 0.001295 (W 0.0023299) | 0.267591 ± 0.000813286 (W 0.00140943) | 🔵 colmat 1.16× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.29671 ± 0.000360139 (W 0.00137459) | 0.504124 ± 0.00213494 (W 0.00368447) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.6555 ± 0.0200069 (W 0.00292926) | 2.40845 ± 0.00532383 (W 0.00333289) | 1.84602 ± 0.0135588 (W 0.00366169) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.73 ± 0.0264241 (W 0.00308442) | 3.13907 ± 0.00217889 (W 0.00928217) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00573 ± 8.02081e-05 (W 3.03315e-05) | 0.011879 ± 5.95007e-05 (W 9.06052e-05) | 0.00474 ± 4e-05 (W 3.05483e-05) | 🔵 colmat 2.07× faster than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02071 ± 4.62637e-05 (W 6.58119e-05) | 0.047788 ± 0.000245126 (W 0.000100141) | 0.025119 ± 0.000308275 (W 6.90159e-05) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.052018 ± 0.00109977 (W 0.000133889) | 0.101367 ± 0.000140475 (W 0.00107089) | 0.075778 ± 0.000491223 (W 0.000158048) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.108646 ± 0.000465446 (W 0.000785642) | 0.166825 ± 0.000281727 (W 0.000803778) | 0.414957 ± 0.00533858 (W 0.00122659) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 3.82× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.63502 ± 0.000516756 (W 0.00155493) | 0.691218 ± 0.00466108 (W 0.00158145) | 1.85722 ± 0.00603809 (W 0.00196067) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 3.43633 ± 0.0340718 (W 0.00564152) | 3.61082 ± 0.00989902 (W 0.00279301) | 9.49131 ± 0.0315165 (W 0.0100297) | · | 🔵 colmat 2.76× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01138 ± 5.08953e-05 (W 4.43757e-05) | 0.019239 ± 8.05419e-05 (W 0.000116697) | 0.01162 ± 7.2111e-05 (W 3.87853e-05) | 🔵 colmat 1.69× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01265 ± 3.10966e-05 (W 5.42614e-05) | 0.020799 ± 0.000105263 (W 7.9387e-05) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.041359 ± 0.00037072 (W 4.64134e-05) | 0.068788 ± 0.000320468 (W 0.000112802) | 0.079587 ± 0.000150467 (W 0.000148136) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.044299 ± 0.000255637 (W 7.45138e-05) | 0.071738 ± 0.000160469 (W 0.000204937) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.104277 ± 7.23418e-05 (W 0.000698054) | 0.151986 ± 0.000111447 (W 0.000884244) | 0.172585 ± 0.000286758 (W 0.0010985) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.127185 ± 0.000175586 (W 0.00115364) | 0.175535 ± 0.000123977 (W 0.000797324) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.211913 ± 0.00132455 (W 0.0010486) | 0.272061 ± 0.00307594 (W 0.00197217) | 0.680338 ± 0.00144613 (W 0.00254232) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.269112 ± 0.00397309 (W 0.00115951) | 0.325149 ± 0.00234265 (W 0.00135044) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.197 ± 0.00682748 (W 0.00198057) | 1.24527 ± 0.0026805 (W 0.0024104) | 3.27409 ± 0.0206599 (W 0.00552391) | · | 🔵 colmat 2.74× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.47113 ± 0.00524114 (W 0.00263555) | 1.53561 ± 0.00426502 (W 0.00383103) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.7725 ± 0.080867 (W 0.00655547) | 7.91034 ± 0.16145 (W 0.00418217) | 20.9769 ± 0.0478397 (W 0.0211644) | · | 🔵 colmat 2.70× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 8.6345 ± 0.0331514 (W 0.0265427) | 8.66835 ± 0.030893 (W 0.0107281) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039069 ± 9.25041e-05 (W 5.72905e-05) | 0.095027 ± 0.000121244 (W 0.000123004) | 0.079417 ± 0.00012897 (W 0.000662938) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039399 ± 0.000138684 (W 5.26327e-05) | 0.095077 ± 0.000336502 (W 0.000761328) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.141846 ± 0.000819085 (W 0.000945646) | 0.356449 ± 0.000545506 (W 0.000794185) | 0.142125 ± 0.000583961 (W 0.00069644) | 🔵 colmat 2.51× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.141936 ± 0.00035481 (W 0.000964624) | 0.356389 ± 0.00056611 (W 0.00219315) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.32663 ± 0.00165067 (W 0.00146279) | 0.791175 ± 0.00114817 (W 0.00139127) | 0.339839 ± 0.000835949 (W 0.00101132) | 🔵 colmat 2.42× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.326099 ± 0.000809129 (W 0.000780662) | 0.789125 ± 0.000653315 (W 0.00106866) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.603281 ± 0.00053 (W 0.00163165) | 1.72639 ± 0.00539556 (W 0.00175678) | 0.682919 ± 0.000814514 (W 0.00173281) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.600991 ± 0.00392179 (W 0.0015976) | 1.72817 ± 0.00634475 (W 0.00121846) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.37224 ± 0.00787259 (W 0.00645913) | 8.09388 ± 0.0202682 (W 0.00576366) | 3.99004 ± 0.0130208 (W 0.00508587) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.3727 ± 0.0114997 (W 0.00419758) | 8.09394 ± 0.0152853 (W 0.0155065) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.7043 ± 0.139112 (W 0.0108718) | 45.3251 ± 0.162669 (W 0.0253239) | 30.0832 ± 0.502201 (W 0.0327794) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 22.7537 ± 0.0582548 (W 0.016262) | 45.573 ± 0.193949 (W 0.0557836) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104837 ± 0.000422004 (W 0.000119951) | 0.122986 ± 0.000568976 (W 0.00101135) | 0.112646 ± 0.000548371 (W 0.000870919) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.105466 ± 0.000225079 (W 0.000830483) | 0.123546 ± 0.000248261 (W 0.000258708) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.429067 ± 0.00187154 (W 0.00108917) | 0.630181 ± 0.00202185 (W 0.00163057) | 0.412117 ± 0.000721997 (W 0.0013298) | 🔵 colmat 1.47× faster than `faer` | · |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.432297 ± 0.00407844 (W 0.000868577) | 0.64402 ± 0.00302397 (W 0.00196192) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.975188 ± 0.0232617 (W 0.00181465) | 1.40195 ± 0.00396343 (W 0.0076025) | 0.869953 ± 0.00479186 (W 0.0014756) | 🔵 colmat 1.44× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.976823 ± 0.000484826 (W 0.00188893) | 1.45516 ± 0.00392504 (W 0.00258817) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.73003 ± 0.000805606 (W 0.00173745) | 2.33344 ± 0.00329505 (W 0.00351755) | 1.73135 ± 0.00466811 (W 0.00414948) | 🔵 colmat 1.35× faster than `faer` | · |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.73063 ± 0.00252744 (W 0.00171129) | 2.3326 ± 0.0194323 (W 0.00431827) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.14631 ± 0.00473516 (W 0.00891971) | 11.0228 ± 0.027562 (W 0.00627378) | 8.98647 ± 0.00987166 (W 0.00825787) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 8.12808 ± 0.0077532 (W 0.0088106) | 11.0647 ± 0.0286125 (W 0.010836) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 46.0796 ± 0.233446 (W 0.100875) | 62.5091 ± 0.232792 (W 0.119591) | 67.5601 ± 0.436902 (W 0.0914667) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 46.3715 ± 0.368906 (W 0.0897184) | 62.569 ± 0.250903 (W 0.0899213) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.067778 ± 5.57704e-05 (W 4.93072e-05) | 0.075207 ± 0.000230515 (W 0.00015843) | 0.072067 ± 0.000127555 (W 0.000587302) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.068318 ± 0.000146401 (W 0.00012518) | 0.075768 ± 0.000133717 (W 0.000170059) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.281382 ± 0.000149547 (W 0.00109694) | 0.321389 ± 0.00089639 (W 0.00180491) | 0.480414 ± 0.00224988 (W 0.00107222) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.282671 ± 0.00219518 (W 0.000969559) | 0.32138 ± 0.001179 (W 0.00119152) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.682489 ± 0.00123817 (W 0.00138359) | 0.760926 ± 0.00204216 (W 0.00107339) | 0.569675 ± 0.00293912 (W 0.00123916) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.690351 ± 0.00172702 (W 0.0025905) | 0.772816 ± 0.00365551 (W 0.00113282) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.34226 ± 0.0019672 (W 0.00166938) | 1.47242 ± 0.00370003 (W 0.00288877) | 1.08513 ± 0.00139707 (W 0.00310636) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.34045 ± 0.00362624 (W 0.00153386) | 1.47197 ± 0.00309855 (W 0.00654784) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 4.3464 ± 0.0332986 (W 0.00284338) | 5.92928 ± 0.00868655 (W 0.0108929) | 4.92841 ± 0.00477553 (W 0.00581835) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 4.38002 ± 0.0476241 (W 0.00605555) | 5.96285 ± 0.0219489 (W 0.00766621) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 19.3907 ± 0.122019 (W 0.0118512) | 27.6434 ± 0.555697 (W 0.0172924) | 30.4243 ± 0.250239 (W 0.0335606) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 19.3957 ± 0.114304 (W 0.0119194) | 27.8697 ± 0.166461 (W 0.031871) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.30151 ± 0.000499 (W 0.000918932) | - | 0.201354 ± 0.000509941 (W 0.000989529) | - | 🔴 colmat 1.50× slower than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 1.48289 ± 0.00257675 (W 0.00242519) | - | 0.91934 ± 0.0022951 (W 0.00106342) | - | 🔴 colmat 1.61× slower than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 2.97268 ± 0.0019488 (W 0.00344919) | - | 4.06554 ± 0.0149255 (W 0.00286392) | - | 🔵 colmat 1.37× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 4.9345 ± 0.0239354 (W 0.00492868) | - | 7.64288 ± 0.0121667 (W 0.00501492) | - | 🔵 colmat 1.55× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 25.4838 ± 0.0554921 (W 0.0346061) | - | 26.3436 ± 0.07653 (W 0.017294) | - | · | `*` one row has no measurement here |
| `eig/n512/b1` | 181.574 ± 0.541882 (W 0.297496) | - | 332.646 ± 1.95905 (W 1.73059) | - | 🔵 colmat 1.83× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00448 ± 5.83124e-05 (W 3.12442e-05) | 0.00439 ± 1.73205e-05 (W 2.28035e-05) | 0.01435 ± 3.09892e-05 (W 5.55905e-05) | · | 🔵 colmat 3.20× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.005609 ± 5.74485e-05 (W 3.03315e-05) | 0.00434 ± 3.72872e-05 (W 4.35224e-05) | 0.006679 ± 5.25389e-05 (W 2.05718e-05) | 🔴 colmat 1.29× slower than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01929 ± 9.78621e-05 (W 6.34453e-05) | 0.01938 ± 0.000145741 (W 7.85831e-05) | 0.030869 ± 0.00010504 (W 7.06343e-05) | · | 🔵 colmat 1.60× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0193 ± 4.33628e-05 (W 4.80135e-05) | 0.01931 ± 6.28517e-05 (W 6.73595e-05) | 0.054618 ± 0.000184752 (W 0.000131929) | · | 🔵 colmat 2.83× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054958 ± 0.000101933 (W 0.000182965) | 0.054368 ± 0.000299032 (W 0.000116586) | 0.058089 ± 0.000284881 (W 0.000459206) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.055518 ± 0.00032201 (W 0.000766257) | 0.053979 ± 5.52298e-05 (W 9.81443e-05) | 0.096587 ± 0.000354594 (W 0.000915915) | · | 🔵 colmat 1.74× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.110596 ± 0.000420381 (W 0.00128732) | 0.111186 ± 0.000824882 (W 0.0016085) | 0.222923 ± 0.00263644 (W 0.00530304) | · | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.110777 ± 0.000565924 (W 0.000953878) | 0.110077 ± 0.000123654 (W 0.00128503) | 0.262052 ± 0.00312555 (W 0.00541448) | · | 🔵 colmat 2.37× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.810875 ± 0.00480081 (W 0.00310936) | 0.783656 ± 0.0217115 (W 0.00288761) | 1.38821 ± 0.00331475 (W 0.0035161) | · | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.807414 ± 0.00914828 (W 0.00218493) | 0.786035 ± 0.0192042 (W 0.00216337) | 1.43336 ± 0.0252332 (W 0.00676344) | · | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 7.06235 ± 0.0511355 (W 0.0129032) | 6.82557 ± 0.0129413 (W 0.00737701) | 11.5684 ± 0.0551978 (W 0.0166662) | · | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 7.05903 ± 0.0215421 (W 0.00488102) | 6.8541 ± 0.0186828 (W 0.00666712) | 11.5257 ± 0.0183074 (W 0.0180864) | · | 🔵 colmat 1.63× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0086 ± 5.03322e-05 (W 6.91831e-05) | 0.00689 ± 8.48548e-05 (W 6.54164e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010229 ± 3.25115e-05 (W 8.90966e-05) | 0.00742 ± 5.89661e-05 (W 6.46235e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.032039 ± 0.000106927 (W 8.7178e-05) | 0.031459 ± 0.000117189 (W 0.000669442) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.037629 ± 0.000343114 (W 0.000815034) | 0.030999 ± 0.000142945 (W 0.000208399) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.075368 ± 0.000113725 (W 0.000141475) | 0.077577 ± 0.000200799 (W 0.000325509) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.124425 ± 0.0013124 (W 0.00114277) | 0.105407 ± 0.000191956 (W 0.00115153) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.144066 ± 0.00048327 (W 0.000119332) | 0.360739 ± 0.00158531 (W 0.00255278) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.251972 ± 0.00163152 (W 0.00207822) | 0.242812 ± 0.00249031 (W 0.00191255) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.850633 ± 0.00133271 (W 0.00186725) | 3.27699 ± 0.0193864 (W 0.0155046) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.28391 ± 0.00302894 (W 0.00413172) | 1.55724 ± 0.0214846 (W 0.00687481) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.42699 ± 0.0132517 (W 0.00363995) | 17.3028 ± 0.115707 (W 0.0227506) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 6.97124 ± 0.0120681 (W 0.00667421) | 8.96785 ± 0.834471 (W 0.0191135) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.012279 ± 0.000540201 (W 0.000100863) | 0.00907 ± 1.18462e-05 (W 4.13437e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01442 ± 3.51188e-05 (W 5.40583e-05) | 0.010459 ± 0.000102211 (W 4.57843e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.060588 ± 0.000253574 (W 0.000112561) | 0.055589 ± 0.000281052 (W 0.000703916) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.068358 ± 0.000300056 (W 7.95613e-05) | 0.060258 ± 0.000247857 (W 0.000204132) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.177984 ± 0.00148665 (W 0.000936678) | 0.170705 ± 0.000195219 (W 0.00116311) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.230183 ± 0.000792654 (W 0.000997908) | 0.206504 ± 0.000858219 (W 0.00149627) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.438486 ± 0.00175728 (W 0.00143424) | 0.514433 ± 0.00365543 (W 0.00411383) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.417587 ± 0.000500687 (W 0.00136303) | 0.583441 ± 0.00475496 (W 0.00378294) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 3.02358 ± 0.0345732 (W 0.00542746) | 4.24851 ± 0.0533652 (W 0.00932304) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.31066 ± 0.0339418 (W 0.0219403) | 4.47651 ± 0.0464428 (W 0.00957289) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 23.6722 ± 0.183791 (W 0.109872) | 29.7877 ± 0.0500513 (W 0.0593518) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 24.3218 ± 0.17914 (W 0.207135) | 31.5511 ± 0.36761 (W 0.495128) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00397 ± 0.000240901 (W 3.80552e-05) | 0.0069 ± 5.7735e-06 (W 2.1822e-05) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00337 ± 2.91605e-05 (W 2.4499e-05) | 0.00346 ± 1.1547e-05 (W 2.24544e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01817 ± 0.000245832 (W 7.76035e-05) | 0.050248 ± 6.9282e-05 (W 0.000117611) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017239 ± 0.000127671 (W 7.74616e-05) | 0.02009 ± 8.937e-05 (W 4.83249e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.045018 ± 0.0001861 (W 0.00015058) | 0.267782 ± 8.14064e-05 (W 0.00135953) | - | 🔵 colmat 5.95× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.043569 ± 0.000246374 (W 0.00103578) | 0.047558 ± 2.5632e-05 (W 0.00011266) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.086067 ± 0.000405257 (W 0.000161633) | 0.487615 ± 0.00110481 (W 0.00163001) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.091387 ± 0.000334435 (W 0.000131176) | 0.100497 ± 0.000325935 (W 0.000614983) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.506324 ± 0.0026415 (W 0.00174458) | 1.32701 ± 0.00245032 (W 0.00263416) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.507554 ± 0.00337047 (W 0.00208136) | 0.61774 ± 0.0678121 (W 0.00204581) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 3.0687 ± 0.0287979 (W 0.00208227) | 4.7202 ± 0.0102159 (W 0.00503676) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 3.2879 ± 0.00306404 (W 0.0105814) | 3.75982 ± 0.0110232 (W 0.00300338) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000809 ± 5.50757e-06 (W 1.87136e-05) | 0.00071 ± 0 (W 1.78885e-05) | 0.00088 ± 0 (W 1.78885e-05) | 🔴 colmat 1.14× slower than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002 ± 5.7735e-06 (W 2.19818e-05) | 0.001769 ± 5.50757e-06 (W 2.15453e-05) | 0.0018 ± 1.0504e-05 (W 2.6612e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00353 ± 2.51661e-05 (W 4.20143e-05) | 0.00323 ± 4.50925e-05 (W 2.41909e-05) | 0.00292 ± 5.7735e-07 (W 2.5499e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00527 ± 3.60555e-05 (W 2.1822e-05) | 0.00478 ± 2.88675e-05 (W 4.86826e-05) | 0.00421 ± 5.7735e-07 (W 1.66793e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.016439 ± 0.000160459 (W 0.00013387) | 0.01533 ± 0.000182867 (W 7.07057e-05) | 0.011409 ± 5.08953e-05 (W 5.25005e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.060048 ± 0.00148075 (W 0.00129795) | 0.057348 ± 0.000470779 (W 0.000478272) | 0.042049 ± 0.00123175 (W 0.000178284) | · | 🔴 colmat 1.43× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00865 ± 4.72582e-05 (W 4.56749e-05) | 0.0076 ± 5.7735e-06 (W 3.26236e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01102 ± 6.97161e-05 (W 4.59815e-05) | 0.00842 ± 4.16333e-05 (W 6.23394e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030569 ± 0.000100167 (W 5.6745e-05) | 0.032639 ± 0.000212838 (W 0.000104881) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.039179 ± 9.11062e-05 (W 6.66206e-05) | 0.032189 ± 8.62168e-05 (W 0.00089886) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.071658 ± 0.000447363 (W 0.000142724) | 0.078838 ± 0.000441124 (W 0.000833801) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.092167 ± 0.000299555 (W 0.000925852) | 0.107086 ± 0.000773908 (W 0.00193924) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.137386 ± 0.000238607 (W 0.0014633) | 0.250093 ± 0.00063534 (W 0.00212391) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.179714 ± 0.000418366 (W 0.00112813) | 0.240732 ± 0.000663049 (W 0.00178977) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.854343 ± 0.0144514 (W 0.00230947) | 2.50951 ± 0.0738609 (W 0.00673496) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.980649 ± 0.0111468 (W 0.001435) | 1.52096 ± 0.136049 (W 0.00425763) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 5.20225 ± 0.0155191 (W 0.00957546) | 13.0817 ± 0.0120855 (W 0.0173497) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 6.18938 ± 0.0527238 (W 0.0126268) | 8.82803 ± 0.0118132 (W 0.0130332) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.022619 ± 0.000115889 (W 0.000218147) | 0.030499 ± 0.000174738 (W 0.000149566) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.084888 ± 0.000581791 (W 8.45713e-05) | 0.144996 ± 0.000459935 (W 0.000617851) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.182865 ± 0.00126194 (W 0.000867467) | 0.3101 ± 0.000271048 (W 0.000944399) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.334819 ± 0.00213313 (W 0.00129999) | 0.598651 ± 0.000873232 (W 0.00135293) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 2.13569 ± 0.00213616 (W 0.00338445) | 3.62034 ± 0.0378489 (W 0.0510777) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 12.2263 ± 0.0199566 (W 0.0209139) | 19.5596 ± 1.50854 (W 0.016556) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.043259 ± 0.000216072 (W 0.000129936) | 0.051699 ± 7.0946e-05 (W 0.000240876) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02433 ± 9.60052e-05 (W 0.000108606) | 0.045159 ± 0.000168395 (W 0.000167142) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.156216 ± 0.00125881 (W 0.000974946) | 0.226993 ± 0.00023418 (W 0.000720478) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.143285 ± 0.000785154 (W 0.00104451) | 0.192964 ± 0.000886888 (W 0.00146396) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.338919 ± 0.000588246 (W 0.00107649) | 0.484195 ± 0.00146729 (W 0.00123018) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.381988 ± 0.00138795 (W 0.0015599) | 0.456926 ± 0.00107918 (W 0.00181353) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.669249 ± 0.000703889 (W 0.00203679) | 0.95719 ± 0.00242211 (W 0.00114636) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.800975 ± 0.0287851 (W 0.0281218) | 0.894612 ± 0.00429099 (W 0.00243532) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 4.44005 ± 0.0362457 (W 0.00412153) | 5.88894 ± 0.101166 (W 0.00477653) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 4.78497 ± 0.00715327 (W 0.00728157) | 5.46288 ± 0.174425 (W 0.0086345) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 27.583 ± 0.0379996 (W 0.0345761) | 35.507 ± 2.51779 (W 0.0712038) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 28.2503 ± 0.0608705 (W 0.0151888) | 31.1714 ± 0.429823 (W 0.0312434) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.048958 ± 0.00012644 (W 8.12915e-05) | 0.106586 ± 6.69104e-05 (W 0.000742309) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049048 ± 6.08276e-05 (W 0.00013926) | 0.106827 ± 0.000164135 (W 0.000148974) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.206793 ± 0.000814191 (W 0.00100643) | 0.426397 ± 0.000473969 (W 0.00149163) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.207104 ± 0.000558561 (W 0.00078172) | 0.428487 ± 0.000990877 (W 0.000960727) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.533414 ± 0.00225247 (W 0.0013171) | 0.990549 ± 0.000971538 (W 0.000760605) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.532624 ± 0.00165715 (W 0.00133411) | 0.992681 ± 0.00252584 (W 0.000839201) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.10672 ± 0.000866488 (W 0.00261273) | 2.27108 ± 0.00706878 (W 0.00485252) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.10955 ± 0.000644552 (W 0.00186072) | 2.28071 ± 0.00925846 (W 0.00454169) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 7.53382 ± 0.0891629 (W 0.010135) | 12.9893 ± 0.214118 (W 0.00797671) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 7.63228 ± 0.182292 (W 0.01132) | 12.6508 ± 0.172933 (W 0.0141748) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 53.2447 ± 0.183349 (W 0.0859806) | 74.7642 ± 0.263123 (W 0.0610675) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 53.4065 ± 0.241259 (W 0.0365705) | 75.0612 ± 0.300453 (W 0.0614533) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.131456 ± 0.000633193 (W 0.000912851) | 0.155685 ± 0.000225906 (W 0.000145877) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.132006 ± 0.000667308 (W 0.000155773) | 0.156265 ± 0.00235818 (W 0.000257611) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.596272 ± 0.00231782 (W 0.00128011) | 0.768866 ± 0.0016718 (W 0.00073954) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.600981 ± 0.0013495 (W 0.00140655) | 0.769906 ± 0.001735 (W 0.000982054) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.41801 ± 0.00714208 (W 0.00226768) | 1.91554 ± 0.00266155 (W 0.000947266) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.42022 ± 0.00380735 (W 0.00311529) | 1.91459 ± 0.00556616 (W 0.00124769) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.73983 ± 0.00681086 (W 0.00320818) | 3.39042 ± 0.00983051 (W 0.00312159) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 2.74833 ± 0.0040816 (W 0.00138965) | 3.39738 ± 0.00865235 (W 0.00519262) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 15.5638 ± 0.25006 (W 0.0166131) | 19.4094 ± 0.0776318 (W 0.0924739) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 15.8695 ± 0.042115 (W 0.0115281) | 19.2157 ± 0.192191 (W 0.0178206) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 98.5155 ± 0.136405 (W 0.190727) | 113.183 ± 0.308379 (W 0.155266) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 98.4775 ± 0.52927 (W 0.109509) | 113.731 ± 0.46066 (W 0.304753) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.079627 ± 0.000173926 (W 0.000755802) | 0.094827 ± 8.7178e-05 (W 0.000768973) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.080127 ± 0.000342924 (W 0.000102271) | 0.095027 ± 0.000351568 (W 0.000251933) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.363458 ± 0.000670468 (W 0.00110461) | 0.410757 ± 0.000685952 (W 0.00136725) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.365099 ± 0.000854504 (W 0.00102375) | 0.425877 ± 0.00091532 (W 0.00226236) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.903612 ± 0.000726659 (W 0.000919598) | 0.996659 ± 0.00393222 (W 0.000661272) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.904582 ± 0.000434868 (W 0.000421094) | 0.997949 ± 0.000954079 (W 0.000415732) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.8435 ± 0.00562752 (W 0.0010716) | 1.99383 ± 0.00351208 (W 0.000860587) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.84285 ± 0.00187074 (W 0.00247938) | 1.99722 ± 0.001991 (W 0.00148201) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 8.02303 ± 0.0350313 (W 0.00774028) | 9.82533 ± 0.0365461 (W 0.00730094) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 7.97198 ± 0.0076879 (W 0.0115196) | 9.83898 ± 0.0291408 (W 0.020787) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 46.9615 ± 0.0927084 (W 0.14351) | 57.1913 ± 0.442663 (W 0.0902211) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 47.096 ± 0.120552 (W 0.0890396) | 56.7644 ± 0.151442 (W 0.079073) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.404627 ± 0.00105472 (W 0.00156007) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.21044 ± 0.00259176 (W 0.00202028) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.5002 ± 0.00162564 (W 0.00885667) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.0236 ± 0.0278956 (W 0.00335565) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 57.276 ± 0.256474 (W 0.0801063) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 281.279 ± 1.07348 (W 1.10286) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.012799 ± 9.25041e-05 (W 0.000112028) | 0.013649 ± 7.25971e-05 (W 5.83892e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.01275 ± 5.2915e-05 (W 4.38668e-05) | 0.01369 ± 5.61278e-05 (W 3.11978e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.065668 ± 0.000117205 (W 0.000164345) | 0.069778 ± 0.000193667 (W 0.000222329) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065678 ± 0.000195021 (W 0.00011149) | 0.069848 ± 4.46132e-05 (W 9.64946e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.186764 ± 0.000350856 (W 0.00134022) | 0.194714 ± 0.000334714 (W 0.00119586) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.186774 ± 0.000565803 (W 0.0011926) | 0.194874 ± 0.000617846 (W 0.00128846) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.409467 ± 0.00586477 (W 0.000983565) | 0.424187 ± 0.00111903 (W 0.00207812) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.405427 ± 0.00174173 (W 0.000604469) | 0.424336 ± 0.00229404 (W 0.00153645) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.84512 ± 0.0053103 (W 0.00240585) | 2.91523 ± 0.00642257 (W 0.00508867) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.84652 ± 0.00566934 (W 0.0194936) | 2.91666 ± 0.00883901 (W 0.00206851) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.4717 ± 0.0384604 (W 0.0210005) | 21.7087 ± 0.682397 (W 0.142482) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.588 ± 0.0833947 (W 0.0197664) | 21.7096 ± 1.0803 (W 0.0324703) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00772 ± 4.7648e-05 (W 7.22302e-05) | 0.006289 ± 2.88675e-05 (W 2.97187e-05) | 0.00454 ± 2e-05 (W 2.89862e-05) | 🔴 colmat 1.23× slower than `faer` | 🔴 colmat 1.70× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00906 ± 4.95008e-05 (W 6.8141e-05) | 0.00756 ± 2.52389e-05 (W 7.42644e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029129 ± 7.37111e-05 (W 0.000107653) | 0.026209 ± 0.00010724 (W 6.14101e-05) | 0.02145 ± 0.000128829 (W 8.42395e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.033029 ± 7.81025e-05 (W 0.000130115) | 0.02949 ± 0.000369062 (W 5.92385e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.072088 ± 0.00031042 (W 0.000827406) | 0.066538 ± 0.000207534 (W 0.000107155) | 0.051859 ± 0.00056618 (W 0.000149851) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.116307 ± 0.00103186 (W 0.000850219) | 0.103568 ± 0.00107081 (W 0.000872647) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.141285 ± 0.000187262 (W 0.000982894) | 0.138215 ± 0.00033721 (W 0.0012359) | 0.193514 ± 0.000369098 (W 0.0016518) | · | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.231343 ± 0.00177076 (W 0.00149172) | 0.219993 ± 0.0022466 (W 0.00166033) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.829714 ± 0.00781226 (W 0.00139634) | 0.891182 ± 0.00725328 (W 0.00432435) | 1.95623 ± 0.00424421 (W 0.00630527) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 1.21995 ± 0.0020769 (W 0.00199802) | 1.28373 ± 0.00224395 (W 0.00329304) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.22499 ± 0.00810755 (W 0.00300897) | 5.48335 ± 0.0120994 (W 0.00574865) | 9.8885 ± 0.0583454 (W 0.0173763) | · | 🔵 colmat 1.89× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 6.67291 ± 0.0126353 (W 0.00306161) | 7.0652 ± 0.0272133 (W 0.0170421) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01175 ± 0.000595111 (W 5.94416e-05) | 0.01169 ± 0.00156147 (W 2.54028e-05) | 0.105097 ± 0.00438549 (W 7.32339e-05) | · | 🔵 colmat 8.94× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01295 ± 4.58258e-05 (W 9.38845e-05) | 0.01043 ± 0.000130512 (W 7.80782e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.061698 ± 0.000295691 (W 0.000139821) | 0.055478 ± 0.00036969 (W 0.000150077) | 1.82476 ± 0.00316645 (W 0.00131657) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 29.58× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.064718 ± 0.00028006 (W 7.0214e-05) | 0.059018 ± 0.000121244 (W 0.000176833) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.180564 ± 0.00081892 (W 0.000792966) | 0.170704 ± 0.00028746 (W 0.000783667) | 6.26971 ± 0.0165945 (W 0.0132977) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 34.72× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.222013 ± 0.000480139 (W 0.00109992) | 0.204714 ± 0.000406325 (W 0.000967067) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.400158 ± 0.00200001 (W 0.00183561) | 0.486355 ± 0.0100532 (W 0.00327827) | 14.9139 ± 0.014878 (W 0.0122165) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 37.27× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.476315 ± 0.00167873 (W 0.00282316) | 0.561713 ± 0.00756459 (W 0.00267513) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.94443 ± 0.233862 (W 0.00342027) | 3.86061 ± 0.0021844 (W 0.00664223) | 117.502 ± 2.09459 (W 0.0488517) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 39.91× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.22648 ± 0.0131098 (W 0.0170499) | 4.19042 ± 0.0402313 (W 0.0106108) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 24.6428 ± 0.3739 (W 0.0349279) | 28.1524 ± 0.119886 (W 0.0226489) | 980.915 ± 17.6714 (W 1.67583) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 39.81× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 24.0269 ± 0.322256 (W 0.0967366) | 28.214 ± 0.512112 (W 0.130356) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00282 ± 1.73205e-05 (W 3.06137e-05) | 0.00293 ± 5.7735e-06 (W 1.88468e-05) | 0.026699 ± 7.50555e-05 (W 5.76194e-05) | · | 🔵 colmat 9.47× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00341 ± 1.52753e-05 (W 3.34664e-05) | 0.00348 ± 0 (W 2.28736e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.014719 ± 7.76745e-05 (W 6.08219e-05) | 0.018159 ± 9.70069e-05 (W 4.24417e-05) | 0.050849 ± 0.000241054 (W 0.000107982) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.016929 ± 3.23574e-05 (W 5.53471e-05) | 0.019949 ± 7.55006e-05 (W 5.71865e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038818 ± 0.000110274 (W 4.71402e-05) | 0.043729 ± 0.000200849 (W 5.31347e-05) | 0.087278 ± 0.000731423 (W 0.000264968) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043208 ± 5.19615e-05 (W 6.68229e-05) | 0.046918 ± 6.02522e-05 (W 0.00013431) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077438 ± 0.0004468 (W 0.00119103) | 0.088837 ± 0.000155027 (W 0.000122009) | 0.137096 ± 0.00033546 (W 0.00154144) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.084257 ± 0.000132578 (W 0.000715006) | 0.092777 ± 0.000190351 (W 0.00112021) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.460805 ± 0.0035814 (W 0.00161667) | 0.516824 ± 0.00694421 (W 0.00167306) | 0.570822 ± 0.00600168 (W 0.00183111) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.479525 ± 0.00307507 (W 0.00128869) | 0.523103 ± 0.0140897 (W 0.00125831) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.88038 ± 0.0134605 (W 0.00110091) | 3.02191 ± 0.0100964 (W 0.00170924) | 2.87245 ± 0.0109181 (W 0.00206405) | · | · |  |
| `cholesky/n512/b1 [api-inclusive]` | 2.98111 ± 0.00672804 (W 0.027604) | 3.07244 ± 0.00989394 (W 0.00270263) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00087 ± 1.73205e-05 (W 3.08221e-05) | 0.00084 ± 1e-05 (W 1.22474e-05) | 0.00078 ± 5.7735e-06 (W 2.73861e-05) | · | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00222 ± 8.5049e-05 (W 2.44949e-05) | 0.00218 ± 1e-05 (W 2.07364e-05) | 0.00164 ± 1.52753e-05 (W 2.43557e-05) | · | 🔴 colmat 1.35× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.003739 ± 2.09841e-05 (W 2.77489e-05) | 0.00367 ± 4.50925e-05 (W 2.07654e-05) | 0.00278 ± 1.1547e-05 (W 2.8376e-05) | · | 🔴 colmat 1.34× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00544 ± 2.08167e-05 (W 3.22676e-05) | 0.00498 ± 5.7735e-06 (W 2.74991e-05) | 0.00417 ± 1e-05 (W 2.70407e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.017139 ± 0.000148987 (W 6.62367e-05) | 0.01678 ± 0.000172309 (W 9.50226e-05) | 0.012409 ± 0.000144362 (W 7.23761e-05) | · | 🔴 colmat 1.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.061408 ± 0.000198578 (W 0.000457788) | 0.057948 ± 0.000602329 (W 0.000197513) | 0.044729 ± 0.00179314 (W 0.000421627) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00827 ± 5.85947e-05 (W 3.45586e-05) | 0.0069 ± 6.02771e-05 (W 5.18189e-05) | 0.00511 ± 5.51392e-05 (W 3.53553e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009819 ± 6.32218e-05 (W 9.79091e-05) | 0.00839 ± 6.02771e-05 (W 7.09591e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031879 ± 0.000217332 (W 0.000204939) | 0.027779 ± 0.000237691 (W 5.28413e-05) | 0.021909 ± 0.000343715 (W 9.1615e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.46× slower than `lapack-aocl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.034969 ± 0.000147422 (W 7.8613e-05) | 0.030989 ± 0.000121244 (W 0.000104307) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.075058 ± 0.000229079 (W 0.000178716) | 0.068758 ± 0.000320364 (W 6.53452e-05) | 0.050158 ± 0.000143643 (W 0.000764839) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.50× slower than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.117946 ± 0.000626376 (W 0.00172431) | 0.105467 ± 0.00163631 (W 0.00191075) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.149865 ± 0.000696865 (W 0.00161761) | 0.135506 ± 0.00105744 (W 0.00126516) | 0.131656 ± 0.00203073 (W 0.000565858) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.237843 ± 0.0006914 (W 0.00105515) | 0.217443 ± 0.00183222 (W 0.00187236) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.844833 ± 0.00375774 (W 0.000541729) | 0.851823 ± 0.0012923 (W 0.00294442) | 1.04576 ± 0.0378718 (W 0.0040231) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.923051 ± 0.0183541 (W 0.00147963) | 1.24844 ± 0.00272371 (W 0.00407166) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.25547 ± 0.0079828 (W 0.0084973) | 5.21891 ± 0.0228435 (W 0.00672492) | 6.15227 ± 0.0494967 (W 0.00610957) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 5.60275 ± 0.0100332 (W 0.00698915) | 7.04188 ± 0.0326148 (W 0.0167539) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01016 ± 0.000259422 (W 3.20936e-05) | 0.022449 ± 0.000156312 (W 0.00016171) | 0.01315 ± 0.000376267 (W 6.46862e-05) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.053098 ± 0.000747509 (W 7.06484e-05) | 0.097038 ± 0.0002643 (W 0.000223198) | 0.062428 ± 0.000251064 (W 0.000912862) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.149186 ± 0.00258904 (W 0.000817453) | 0.220983 ± 0.00078239 (W 0.00175939) | 0.172774 ± 0.00699087 (W 0.00148988) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.329999 ± 0.00108399 (W 0.000991365) | 0.396868 ± 0.00358949 (W 0.00134327) | 0.371958 ± 0.00239025 (W 0.00139466) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 1.9512 ± 0.0014198 (W 0.000607197) | 2.04604 ± 0.00738792 (W 0.00156283) | 2.46411 ± 0.0841738 (W 0.00324314) | · | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n512/b1` | 11.1818 ± 0.0276934 (W 0.00380691) | 11.5723 ± 0.0826414 (W 0.00630971) | 14.9702 ± 0.018605 (W 0.0149049) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02093 ± 0.000222532 (W 3.82518e-05) | 0.043379 ± 0.000188221 (W 0.000197368) | 0.024419 ± 0.000291216 (W 3.76869e-05) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023199 ± 0.000380832 (W 7.82707e-05) | 0.045098 ± 8.75043e-05 (W 0.000188585) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.121066 ± 0.000246374 (W 0.000785019) | 0.172925 ± 0.000196266 (W 0.00107275) | 0.201503 ± 0.00040492 (W 0.00100078) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.140045 ± 0.000153353 (W 0.00128191) | 0.191724 ± 0.000565361 (W 0.00159832) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.30964 ± 0.0037462 (W 0.00111877) | 0.386499 ± 0.00128536 (W 0.00110334) | 0.447616 ± 0.00251462 (W 0.00176826) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.373539 ± 0.0016383 (W 0.00142333) | 0.451696 ± 0.000930683 (W 0.00210911) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.663099 ± 0.00713765 (W 0.00141114) | 0.745155 ± 0.003504 (W 0.0015708) | 1.04309 ± 0.008737 (W 0.00421269) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.785866 ± 0.00314905 (W 0.00471281) | 0.868621 ± 0.00336411 (W 0.000987248) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.10856 ± 0.0174282 (W 0.001818) | 4.27143 ± 0.0210891 (W 0.00639854) | 6.73794 ± 0.0317314 (W 0.0116876) | · | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 4.70603 ± 0.01861 (W 0.00523314) | 4.83907 ± 0.0259333 (W 0.00395483) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 25.94 ± 0.0715409 (W 0.0243255) | 26.4705 ± 0.0503249 (W 0.010961) | 39.6865 ± 0.183815 (W 0.0493997) | · | 🔵 colmat 1.53× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 27.9945 ± 0.0338407 (W 0.0251435) | 28.7312 ± 0.0956353 (W 0.0233713) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049338 ± 0.000225167 (W 5.45921e-05) | 0.105737 ± 0.000274287 (W 0.000122651) | 0.064098 ± 0.000800816 (W 0.000183492) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.049608 ± 0.000406325 (W 9.71715e-05) | 0.105696 ± 0.000344486 (W 0.00098889) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.204094 ± 0.000868639 (W 0.000815457) | 0.410788 ± 0.000791699 (W 0.0015669) | 0.228293 ± 0.00224878 (W 0.0010111) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.204744 ± 0.000625486 (W 0.00107418) | 0.411848 ± 0.000841279 (W 0.00107321) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.529164 ± 0.00150571 (W 0.00122045) | 0.970519 ± 0.00176505 (W 0.00113221) | 0.554373 ± 0.00897813 (W 0.000883363) | 🔵 colmat 1.83× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.530863 ± 0.000634505 (W 0.00153459) | 0.97166 ± 0.001135 (W 0.000934692) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.08846 ± 0.00208884 (W 0.00446442) | 2.26408 ± 0.000991929 (W 0.00240561) | 1.1322 ± 0.00640758 (W 0.00193552) | 🔵 colmat 2.08× faster than `faer` | · |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.08868 ± 0.0017961 (W 0.00116493) | 2.26524 ± 0.00224986 (W 0.00428522) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 7.12718 ± 0.0187407 (W 0.0121827) | 12.373 ± 0.0443425 (W 0.015644) | 8.81894 ± 0.378769 (W 0.00693197) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 7.13649 ± 0.0207149 (W 0.0123097) | 12.2517 ± 0.0695407 (W 0.00723792) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 49.8319 ± 0.219079 (W 0.0510891) | 71.6748 ± 0.269075 (W 0.301425) | 51.4779 ± 0.119378 (W 0.028536) | 🔵 colmat 1.44× faster than `faer` | · |  |
| `svd_values/n512/b1 [api-inclusive]` | 49.8783 ± 0.0654207 (W 0.0307164) | 71.5995 ± 0.110142 (W 0.213216) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.129916 ± 0.000681567 (W 0.000194518) | 0.153965 ± 0.000212838 (W 0.000499581) | 0.139125 ± 0.000730635 (W 0.000564135) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.130016 ± 0.000202073 (W 0.000175071) | 0.153955 ± 0.000535288 (W 0.000222088) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.588911 ± 0.000916193 (W 0.000955955) | 0.787365 ± 0.00141987 (W 0.00108702) | 0.553832 ± 0.0014874 (W 0.00067043) | 🔵 colmat 1.34× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.592172 ± 0.00216163 (W 0.00225264) | 0.792225 ± 0.0011541 (W 0.00107307) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.41393 ± 0.00450897 (W 0.00252498) | 1.88264 ± 0.000901681 (W 0.00166962) | 1.47254 ± 0.00131895 (W 0.00149786) | 🔵 colmat 1.33× faster than `faer` | · |  |
| `svd_thin/n96/b1 [api-inclusive]` | 1.41731 ± 0.00285132 (W 0.00146809) | 1.88476 ± 0.00705178 (W 0.00199935) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.72674 ± 0.00527463 (W 0.00124859) | 3.36217 ± 0.00160764 (W 0.00323267) | 2.95297 ± 0.00723828 (W 0.00353114) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 2.72818 ± 0.00476704 (W 0.00143029) | 3.37316 ± 0.00859037 (W 0.00429617) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 15.344 ± 0.0753381 (W 0.0137217) | 18.8975 ± 0.534732 (W 0.035678) | 18.6716 ± 0.413395 (W 0.0311192) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 15.3381 ± 0.0629795 (W 0.0516168) | 18.7511 ± 0.122014 (W 0.0162501) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 96.5375 ± 0.184027 (W 0.0841193) | 111.06 ± 0.599429 (W 0.3114) | 114.478 ± 0.403848 (W 0.0785242) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 96.355 ± 0.139099 (W 0.0788134) | 112.121 ± 0.553545 (W 0.324576) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.079637 ± 0.000171572 (W 0.000113227) | 0.094797 ± 0.000341955 (W 0.000974037) | 0.098997 ± 0.000298027 (W 0.000967839) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.079998 ± 0.000181109 (W 0.0001927) | 0.095037 ± 0.000167432 (W 0.00132452) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.363729 ± 0.000860471 (W 0.000713415) | 0.412077 ± 0.000489932 (W 0.00113949) | 0.414937 ± 0.00231651 (W 0.00127162) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.364399 ± 0.000513939 (W 0.00665605) | 0.425606 ± 0.00114563 (W 0.00333378) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.903342 ± 0.00173636 (W 0.00112087) | 0.996119 ± 0.00127249 (W 0.00109067) | 1.0167 ± 0.00214512 (W 0.000505394) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.904132 ± 0.00129767 (W 0.00110179) | 0.997459 ± 0.00190582 (W 0.000940091) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.82986 ± 0.00221185 (W 0.00137697) | 1.98823 ± 0.00189432 (W 0.000825724) | 1.97122 ± 0.00263394 (W 0.00305361) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.83914 ± 0.00352556 (W 0.000656562) | 1.99196 ± 0.00559619 (W 0.00213626) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 7.99021 ± 0.0264814 (W 0.00571521) | 9.75733 ± 0.0231391 (W 0.00654949) | 11.3189 ± 0.150104 (W 0.0109368) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 7.99982 ± 0.057017 (W 0.00153583) | 9.76082 ± 0.0247923 (W 0.00864314) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 46.7464 ± 0.158142 (W 0.0503964) | 55.7916 ± 0.042184 (W 0.043818) | 74.2257 ± 0.30326 (W 0.216554) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 47.0847 ± 0.0817317 (W 0.0717459) | 55.9862 ± 0.259848 (W 0.0603104) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.405788 ± 0.00109182 (W 0.00142151) | - | 1.1244 ± 0.0211004 (W 0.0212586) | - | 🔵 colmat 2.77× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.20145 ± 0.00195653 (W 0.00215923) | - | 5.97345 ± 0.086453 (W 0.00417093) | - | 🔵 colmat 2.71× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.64329 ± 0.00744395 (W 0.00871925) | - | 11.1453 ± 0.157718 (W 0.0102388) | - | 🔵 colmat 1.97× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.0827 ± 0.0424044 (W 0.0106173) | - | 20.3547 ± 0.256933 (W 0.0105619) | - | 🔵 colmat 2.02× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 56.817 ± 0.180913 (W 0.0761941) | - | 84.3319 ± 0.865242 (W 0.144188) | - | 🔵 colmat 1.48× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 276.877 ± 0.171529 (W 1.24214) | - | 487.307 ± 5.99346 (W 0.958524) | - | 🔵 colmat 1.76× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.012699 ± 2.51064e-05 (W 4.74373e-05) | 0.01361 ± 1.52753e-05 (W 3.79645e-05) | 0.023129 ± 0.000203397 (W 0.000130347) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.011269 ± 0.000146868 (W 2.04768e-05) | 0.01369 ± 5.87963e-05 (W 3.63497e-05) | 0.011219 ± 0.000119654 (W 2.87958e-05) | 🔵 colmat 1.21× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.064918 ± 8.5049e-05 (W 8.49706e-05) | 0.069378 ± 1.52753e-05 (W 9.97056e-05) | 0.092697 ± 0.00049521 (W 0.000432121) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.064868 ± 4.3589e-05 (W 0.000100399) | 0.069528 ± 0.000262755 (W 8.3835e-05) | 0.139735 ± 0.000323033 (W 0.0013475) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.184885 ± 0.00199715 (W 0.00109328) | 0.193334 ± 0.000408697 (W 0.00128778) | 0.197244 ± 0.0018119 (W 0.000875471) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.184395 ± 0.000835626 (W 0.00126307) | 0.193554 ± 5.7735e-06 (W 0.000369121) | 0.275761 ± 0.00231949 (W 0.00117301) | · | 🔵 colmat 1.50× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.399927 ± 0.00118753 (W 0.00169927) | 0.418956 ± 0.000713195 (W 0.00123332) | 0.563672 ± 0.0042669 (W 0.00204869) | · | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.405217 ± 0.00347657 (W 0.00127923) | 0.418697 ± 0.0036889 (W 0.000979752) | 0.672049 ± 0.00247557 (W 0.00226965) | · | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.81758 ± 0.00607848 (W 0.00156056) | 2.88294 ± 0.00802431 (W 0.00175161) | 4.11329 ± 0.00467298 (W 0.00475195) | · | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.81763 ± 0.00527886 (W 0.00300352) | 2.88851 ± 0.00962065 (W 0.00201664) | 4.29686 ± 0.031697 (W 0.00729821) | · | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.0812 ± 0.0574723 (W 0.0281718) | 20.4073 ± 0.380162 (W 0.0228219) | 25.827 ± 0.0474253 (W 0.124964) | · | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.0922 ± 0.064813 (W 0.0226345) | 20.8274 ± 0.340328 (W 0.218483) | 24.6999 ± 0.341328 (W 0.0236487) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00421 ± 5.03322e-05 (W 3.71484e-05) | 0.005139 ± 7.55667e-05 (W 1.33116e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00535 ± 2.3094e-05 (W 4.80541e-05) | 0.0045 ± 1.52753e-05 (W 4.57296e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01302 ± 6.55769e-05 (W 7.10655e-05) | 0.02129 ± 3.4356e-05 (W 7.03221e-05) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017259 ± 6.55006e-05 (W 6.2276e-05) | 0.01445 ± 5.03322e-05 (W 6.39085e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027039 ± 0.000119304 (W 9.20326e-05) | 0.049868 ± 0.000585947 (W 0.000309497) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.037218 ± 0.00024364 (W 0.000194142) | 0.030719 ± 0.000195021 (W 0.000190184) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.045119 ± 0.000344108 (W 7.51685e-05) | 0.095597 ± 0.000783603 (W 0.000863406) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.062278 ± 0.000610246 (W 0.000245255) | 0.055648 ± 0.00042004 (W 9.54159e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.192264 ± 0.000376873 (W 0.000909379) | 0.941141 ± 0.00600051 (W 0.00539762) | - | 🔵 colmat 4.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.344809 ± 0.00127671 (W 0.00185618) | 0.363859 ± 0.00163051 (W 0.00249291) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.982249 ± 0.00211155 (W 0.00496351) | 6.94803 ± 0.0401342 (W 0.00983292) | - | 🔵 colmat 7.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.72168 ± 0.0103154 (W 0.00237303) | 2.35856 ± 0.0177733 (W 0.00456274) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00791 ± 7.3146e-05 (W 7.90588e-05) | 0.00547 ± 3.99625e-05 (W 2.0005e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01031 ± 0.000130128 (W 5.52748e-05) | 0.00645 ± 6.11583e-05 (W 4.2417e-05) | - | 🔴 colmat 1.60× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.028889 ± 0.000138924 (W 5.11097e-05) | 0.023199 ± 0.000249754 (W 4.49922e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035679 ± 0.0001861 (W 0.000128374) | 0.02537 ± 0.000192303 (W 4.7531e-05) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.068048 ± 0.000237557 (W 0.000651435) | 0.057138 ± 0.000866083 (W 9.58081e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.080817 ± 0.000686185 (W 0.000329415) | 0.060558 ± 0.000326037 (W 0.000984444) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.170935 ± 0.00121022 (W 0.0034463) | 0.130236 ± 0.000399625 (W 0.000838081) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.153566 ± 0.000884249 (W 0.000996915) | 0.133556 ± 0.032773 (W 0.000827169) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.874242 ± 0.00353622 (W 0.00180582) | 0.877092 ± 0.00953269 (W 0.00479407) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.891842 ± 0.00239149 (W 0.00137893) | 0.909972 ± 0.0029824 (W 0.00381348) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.51531 ± 0.0970916 (W 0.0266703) | 8.75661 ± 0.0202431 (W 0.0101014) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.59505 ± 0.0138605 (W 0.0216617) | 8.95039 ± 0.239115 (W 0.0410233) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00221 ± 5.85947e-05 (W 2e-05) | 0.00417 ± 7.23418e-05 (W 2.19089e-05) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00176 ± 5.7735e-06 (W 3.27109e-05) | 0.00177 ± 1.52753e-05 (W 3.43511e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00926 ± 0.000352629 (W 3.16259e-05) | 0.031419 ± 0.000121244 (W 2.70185e-05) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00675 ± 2.08167e-05 (W 3.94994e-05) | 0.00689 ± 1e-05 (W 3.96648e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01675 ± 8.38272e-05 (W 5.11889e-05) | 0.099696 ± 8.77895e-05 (W 0.000821286) | - | 🔵 colmat 5.95× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01322 ± 8.50706e-05 (W 8.18981e-05) | 0.01308 ± 5.91636e-05 (W 7.65722e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.028919 ± 0.000310966 (W 0.00018431) | 0.176205 ± 0.000156312 (W 0.00081479) | - | 🔵 colmat 6.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.023629 ± 0.000102144 (W 7.18763e-05) | 0.02355 ± 5.74485e-05 (W 6.33893e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.116867 ± 0.000460029 (W 0.00104907) | 0.410057 ± 0.00143336 (W 0.00118244) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.124967 ± 0.000404673 (W 0.00105631) | 0.125856 ± 0.000680686 (W 0.00102605) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.679579 ± 0.00737575 (W 0.002958) | 1.20761 ± 0.010619 (W 0.00361067) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.62683 ± 0.00541089 (W 0.0017377) | 0.756376 ± 0.0245945 (W 0.00126138) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 0 (W 1.58114e-05) | 0.00048 ± 1.1547e-05 (W 1.87083e-05) | 0.00058 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00111 ± 1.52753e-05 (W 1.34164e-05) | 0.00098 ± 5.7735e-06 (W 1.78885e-05) | 0.00108 ± 0 (W 2.23607e-05) | 🔴 colmat 1.13× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00182 ± 5.85947e-05 (W 2.30217e-05) | 0.00166 ± 1.73205e-05 (W 8.3666e-06) | 0.00162 ± 5.7735e-06 (W 1.78885e-05) | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.69 of the difference) | 🔴 colmat 1.12× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00256 ± 1.12694e-05 (W 6.88273e-05) | 0.0023 ± 1.52753e-05 (W 1.76409e-05) | 0.00218 ± 1.52753e-05 (W 1.90578e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00649 ± 3.56417e-05 (W 3.32596e-05) | 0.00591 ± 5.1316e-05 (W 2.2764e-05) | 0.00463 ± 1e-05 (W 2.12415e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.40× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01739 ± 9.13072e-05 (W 9.9158e-05) | 0.01623 ± 0.000326241 (W 0.000116569) | 0.01183 ± 0.000291033 (W 5.80284e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.47× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00481 ± 3.05505e-05 (W 2.60768e-05) | 0.00581 ± 0.000199124 (W 3.9474e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00638 ± 4.95008e-05 (W 1.54337e-05) | 0.00529 ± 4.12351e-05 (W 3.04335e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01294 ± 7e-05 (W 5.8252e-05) | 0.022169 ± 9.29157e-05 (W 8.89567e-05) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018509 ± 0.000143272 (W 8.45062e-05) | 0.01534 ± 0.000111505 (W 5.15878e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025089 ± 0.000215174 (W 0.000893931) | 0.050088 ± 0.000100683 (W 6.43374e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037008 ± 0.000264387 (W 0.000150566) | 0.030569 ± 2.64575e-05 (W 5.85662e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040209 ± 0.000236221 (W 0.000187337) | 0.091477 ± 0.000177764 (W 0.00091784) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063648 ± 0.000271515 (W 0.00032117) | 0.056298 ± 0.000298095 (W 0.000149081) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.170185 ± 0.000628615 (W 0.00104302) | 0.511964 ± 0.0112074 (W 0.00831204) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.269771 ± 0.00108836 (W 0.00172353) | 0.356159 ± 0.00226007 (W 0.00282243) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.886362 ± 0.00175792 (W 0.000832994) | 5.13023 ± 0.0264161 (W 0.0115432) | - | 🔵 colmat 5.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.35828 ± 0.00440842 (W 0.00276237) | 2.33868 ± 0.0178351 (W 0.00393105) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.011559 ± 3.50761e-05 (W 4.01036e-05) | 0.016279 ± 5.45008e-05 (W 6.49253e-05) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.039379 ± 0.000127738 (W 0.000741364) | 0.078528 ± 8.14453e-05 (W 0.000660156) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.071828 ± 0.000390547 (W 7.81678e-05) | 0.164765 ± 0.000108167 (W 0.000915161) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.114837 ± 0.000554347 (W 0.000124645) | 0.288421 ± 0.0017493 (W 0.000784175) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.611781 ± 0.00199482 (W 0.00182285) | 1.08772 ± 0.000840203 (W 0.00436093) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.77219 ± 0.0509005 (W 0.00404889) | 6.58599 ± 0.17578 (W 0.00927009) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.018169 ± 5.07642e-05 (W 8.84494e-05) | 0.022219 ± 3.19427e-05 (W 5.20019e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013749 ± 0.000135746 (W 9.24083e-05) | 0.018559 ± 6e-05 (W 0.000867857) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.058358 ± 0.000106522 (W 0.000179475) | 0.100197 ± 0.000119304 (W 0.00068065) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.044628 ± 0.000245358 (W 0.000197907) | 0.068368 ± 0.000402161 (W 0.00109909) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.118356 ± 0.000575674 (W 0.000662729) | 0.214423 ± 0.000739076 (W 0.00122579) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.109026 ± 0.000528003 (W 0.00084316) | 0.156815 ± 0.00125285 (W 0.00211212) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.214733 ± 0.000475009 (W 0.00123316) | 0.387507 ± 0.00197103 (W 0.00124121) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.221893 ± 0.0010874 (W 0.00107892) | 0.292661 ± 0.00202698 (W 0.0023565) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.962101 ± 0.00315489 (W 0.00176738) | 1.4346 ± 0.00585351 (W 0.00350627) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.04154 ± 0.00293686 (W 0.00162688) | 1.12001 ± 0.000870456 (W 0.00220176) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 5.26996 ± 0.0238952 (W 0.0108792) | 9.18714 ± 0.0908376 (W 0.012165) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.3855 ± 0.00283573 (W 0.00594167) | 6.45715 ± 0.0486722 (W 0.0168268) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.031149 ± 8.32666e-05 (W 4.43847e-05) | 0.073418 ± 0.000175784 (W 9.22345e-05) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.031499 ± 0.000509941 (W 9.26132e-05) | 0.073647 ± 0.000265726 (W 0.000233434) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.112837 ± 5.1316e-05 (W 0.000952598) | 0.266222 ± 7.10422e-05 (W 0.00101387) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.113117 ± 0.000616717 (W 0.00084122) | 0.266592 ± 0.000314325 (W 0.000857508) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.246922 ± 0.000311786 (W 0.00130704) | 0.588712 ± 0.000997514 (W 0.00219596) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.247432 ± 0.000383962 (W 0.00105938) | 0.599381 ± 0.000104245 (W 0.00105165) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.439456 ± 0.000996574 (W 0.00159786) | 1.13146 ± 0.00657866 (W 0.00109958) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.439246 ± 0.00196353 (W 0.00132612) | 1.13131 ± 0.00212621 (W 0.0013378) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.11783 ± 0.00448808 (W 0.00288219) | 5.16726 ± 0.0129981 (W 0.00415946) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.11868 ± 0.0156012 (W 0.00849741) | 5.16965 ± 0.00968339 (W 0.00517061) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.2443 ± 0.259938 (W 0.0138726) | 26.8932 ± 0.223088 (W 0.0195319) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.865 ± 0.0811488 (W 0.00909957) | 27.3526 ± 0.282656 (W 0.0106768) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082058 ± 0.00103722 (W 0.000161355) | 0.090787 ± 0.000134536 (W 0.000847772) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.081977 ± 0.000373551 (W 0.000890432) | 0.090828 ± 0.000201495 (W 0.00010288) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.33071 ± 0.00107356 (W 0.00126231) | 0.352119 ± 0.00142434 (W 0.00127948) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33527 ± 0.00104595 (W 0.00216049) | 0.3535 ± 0.00047536 (W 0.000845813) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.751157 ± 0.000360759 (W 0.00106126) | 1.0285 ± 0.00218311 (W 0.00254224) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.751818 ± 0.00100788 (W 0.00126868) | 1.04722 ± 0.00665993 (W 0.00211143) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.32855 ± 0.000936436 (W 0.00152071) | 1.48615 ± 0.00561869 (W 0.00311335) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.33036 ± 0.00182345 (W 0.0330833) | 1.4865 ± 0.00505153 (W 0.00309345) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 5.39465 ± 0.0116938 (W 0.00805856) | 6.89187 ± 0.0132981 (W 0.00580539) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 5.41291 ± 0.00181072 (W 0.00486616) | 6.9087 ± 0.019439 (W 0.00929501) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 28.5621 ± 0.431703 (W 0.0327245) | 37.4401 ± 0.351376 (W 0.0329138) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 28.5676 ± 0.176877 (W 0.0970483) | 37.3383 ± 0.115603 (W 0.0397494) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052188 ± 0.000210713 (W 0.000130063) | 0.057888 ± 0.000210317 (W 0.000770274) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052869 ± 0.000273094 (W 0.000866476) | 0.058219 ± 0.00026963 (W 0.000146124) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.201443 ± 0.0013041 (W 0.000936819) | 0.214524 ± 0.00062522 (W 0.00112593) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.201823 ± 0.000512793 (W 0.0010657) | 0.215063 ± 0.000348712 (W 0.00107935) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.479965 ± 0.00277502 (W 0.00555616) | 0.499684 ± 0.000906361 (W 0.00182786) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.480375 ± 0.00132493 (W 0.00122107) | 0.499885 ± 0.00105006 (W 0.00132074) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.901792 ± 0.00248301 (W 0.00129035) | 0.995838 ± 0.00211512 (W 0.000367435) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.901873 ± 0.00323241 (W 0.00150539) | 0.996638 ± 0.00483157 (W 0.0017393) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.85607 ± 0.00968837 (W 0.00284536) | 3.64014 ± 0.0180132 (W 0.00920616) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.82465 ± 0.000421263 (W 0.00415111) | 3.63728 ± 0.0223832 (W 0.0257551) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 11.8282 ± 0.0261838 (W 0.009492) | 16.1791 ± 0.0957421 (W 0.0288232) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 11.901 ± 0.0985088 (W 0.0122302) | 16.3801 ± 0.0231968 (W 0.0158904) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004079 ± 7.20902e-05 (W 3.1132e-05) | 0.00387 ± 2.88675e-05 (W 2.7408e-05) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00404 ± 1.52753e-05 (W 4.50022e-05) | 0.00387 ± 4.72582e-05 (W 2.1429e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01462 ± 9.84395e-05 (W 5.54977e-05) | 0.01418 ± 4.89932e-05 (W 6.30254e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.014729 ± 0.00011 (W 9.60729e-05) | 0.01412 ± 5.7735e-06 (W 0.000731039) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.040479 ± 0.000126623 (W 0.000113495) | 0.038889 ± 6.37207e-05 (W 7.51146e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.041129 ± 0.000190088 (W 7.05209e-05) | 0.038828 ± 0.000407345 (W 8.85562e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072097 ± 0.000240271 (W 0.000793728) | 0.070718 ± 0.000111505 (W 0.000143003) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072248 ± 0.000300888 (W 0.000151862) | 0.070978 ± 0.000275741 (W 0.000172767) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.435277 ± 0.000440626 (W 0.00139627) | 0.434176 ± 0.00231989 (W 0.00148156) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.436127 ± 0.00276024 (W 0.00213728) | 0.434467 ± 0.00383537 (W 0.00121726) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.08407 ± 0.014547 (W 0.00690356) | 3.09829 ± 0.0227027 (W 0.00872434) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.08298 ± 0.00834432 (W 0.00628902) | 3.16231 ± 0.083712 (W 0.00211679) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00331 ± 1.78979e-05 (W 4.15716e-05) | 0.00357 ± 1.95021e-05 (W 2.23607e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00408 ± 2e-05 (W 4.49444e-05) | 0.00435 ± 6.35085e-06 (W 4.77095e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01136 ± 6.06658e-05 (W 0.000141603) | 0.012039 ± 9.17624e-05 (W 0.000108436) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01295 ± 9.16515e-05 (W 0.000106777) | 0.01383 ± 2.02567e-05 (W 0.000113637) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023739 ± 8.73689e-05 (W 0.000178382) | 0.025409 ± 0.000121244 (W 0.000103408) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.02652 ± 0.00013027 (W 0.0002002) | 0.028729 ± 0.000149778 (W 0.000218092) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.043199 ± 0.000350543 (W 0.000194533) | 0.046179 ± 0.000340309 (W 0.000215713) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.046719 ± 0.000438623 (W 0.000429508) | 0.051529 ± 0.000264513 (W 0.000815197) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.196434 ± 0.000400563 (W 0.00107675) | 0.204893 ± 0.00071133 (W 0.00110982) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.280742 ± 0.00160055 (W 0.00196118) | 0.291541 ± 0.00173829 (W 0.00155036) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.05124 ± 0.00530163 (W 0.00100731) | 1.26919 ± 0.000572975 (W 0.00291465) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.4336 ± 0.0119106 (W 0.0124873) | 1.66874 ± 0.00960826 (W 0.00314011) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00809 ± 2.66521e-05 (W 4.47348e-05) | 0.00557 ± 0.000121655 (W 1.51658e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0089 ± 2.51661e-05 (W 6.47403e-05) | 0.006339 ± 8.69502e-05 (W 3.75792e-05) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029799 ± 5.2915e-05 (W 0.000132665) | 0.022329 ± 0.000426287 (W 2.04524e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.03069 ± 0.000165258 (W 8.92749e-05) | 0.024039 ± 0.00035019 (W 5.1548e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.070238 ± 0.000207846 (W 0.000278295) | 0.055728 ± 0.00035609 (W 9.11334e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071088 ± 0.000358097 (W 8.46121e-05) | 0.058918 ± 0.000464184 (W 0.000425509) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.138626 ± 0.00105358 (W 0.000671865) | 0.127916 ± 0.000301712 (W 0.000994812) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.137005 ± 0.000978482 (W 0.000962083) | 0.128656 ± 0.000863095 (W 0.000824512) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.787335 ± 0.00404389 (W 0.00169468) | 0.819124 ± 0.00216685 (W 0.00562314) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.821814 ± 0.00273866 (W 0.00175641) | 0.840913 ± 0.00250438 (W 0.00727503) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.41643 ± 0.0738667 (W 0.0131826) | 7.89374 ± 0.0593624 (W 0.00852468) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.30985 ± 0.0523102 (W 0.0207357) | 7.73775 ± 0.0391691 (W 0.0237027) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00131 ± 1.0504e-05 (W 1.22556e-05) | 0.00128 ± 2.51661e-05 (W 1.67988e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00172 ± 5.7735e-06 (W 2.87263e-05) | 0.00172 ± 5.7735e-06 (W 4.08656e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0056 ± 0.000727461 (W 1.52709e-05) | 0.00565 ± 6.1101e-05 (W 1.12339e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00665 ± 2.25167e-05 (W 3.79763e-05) | 0.00669 ± 2.95014e-05 (W 3.73256e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01106 ± 5.55608e-05 (W 2.91582e-05) | 0.010709 ± 0.000785638 (W 3.53313e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.0131 ± 9.29157e-05 (W 5.49754e-05) | 0.012669 ± 0.000851685 (W 6.79213e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.01981 ± 0.000101489 (W 2.12908e-05) | 0.019569 ± 6.46555e-05 (W 2.71901e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.023259 ± 5.50757e-05 (W 5.07376e-05) | 0.022869 ± 2e-05 (W 7.44056e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.089527 ± 0.000317857 (W 0.000144326) | 0.088618 ± 0.000344137 (W 0.000121372) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.100977 ± 0.000410671 (W 0.000103861) | 0.101257 ± 0.000482804 (W 0.000206892) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.486094 ± 0.000882043 (W 0.00175106) | 0.481205 ± 0.00138949 (W 0.00189134) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.525023 ± 0.00277245 (W 0.00292938) | 0.530883 ± 0.000686756 (W 0.00229715) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 5.7735e-06 (W 1.94936e-05) | 0.00052 ± 5.7735e-06 (W 1.64317e-05) | 0.00052 ± 5.7735e-06 (W 2.88097e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00128 ± 1.1547e-05 (W 1.81659e-05) | 0.00116 ± 1.52753e-05 (W 1.58114e-05) | 0.00092 ± 5.7735e-06 (W 2.70185e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00197 ± 1.18462e-05 (W 3.11448e-05) | 0.00178 ± 1.58219e-05 (W 2.30217e-05) | 0.00134 ± 1.1547e-05 (W 2.88097e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.47× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00305 ± 1e-05 (W 2.16795e-05) | 0.00278 ± 3.60555e-05 (W 2.38747e-05) | 0.00178 ± 5.7735e-06 (W 1.92354e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.71× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00807 ± 2.51661e-05 (W 3.795e-05) | 0.00759 ± 6.80686e-05 (W 2.09332e-05) | 0.00385 ± 1.52753e-05 (W 2.87785e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.019029 ± 0.000132288 (W 5.9349e-05) | 0.01802 ± 0.000156771 (W 3.42972e-05) | 0.009819 ± 0.000184708 (W 7.49346e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.94× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00402 ± 1e-05 (W 5.74474e-05) | 0.00396 ± 2.12211e-05 (W 2.5499e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00505 ± 4.50925e-05 (W 3.68944e-05) | 0.00483 ± 2e-05 (W 6.61816e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012239 ± 5.02693e-05 (W 5.25481e-05) | 0.012309 ± 6.86319e-05 (W 5.02524e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.014009 ± 0.000149634 (W 0.000131732) | 0.01419 ± 0.0016866 (W 5.62165e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024299 ± 0.000170412 (W 6.56597e-05) | 0.025509 ± 0.0001495 (W 4.36944e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.026989 ± 5.45008e-05 (W 0.000118187) | 0.028749 ± 0.000210943 (W 7.84041e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.042479 ± 0.000111132 (W 0.00013224) | 0.044588 ± 0.0003245 (W 0.000103717) | - | · | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.046059 ± 0.000467789 (W 0.000103876) | 0.049959 ± 0.000296238 (W 0.000124243) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.191044 ± 0.000763697 (W 0.00104928) | 0.198624 ± 0.000845931 (W 0.00127649) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.198213 ± 0.000893717 (W 0.00193914) | 0.285491 ± 0.0016364 (W 0.00316734) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.02274 ± 0.00108094 (W 0.00136093) | 1.19856 ± 0.00578707 (W 0.00333369) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.07216 ± 0.00205209 (W 0.00249459) | 1.633 ± 0.00493667 (W 0.00373292) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00576 ± 7.59408e-05 (W 4.02492e-05) | 0.01087 ± 9.68005e-05 (W 5.61097e-05) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01904 ± 0.00028335 (W 0.000102129) | 0.044528 ± 6.07481e-05 (W 0.000143312) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042369 ± 0.000429616 (W 0.000205064) | 0.094927 ± 0.000368284 (W 0.000929554) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.079677 ± 0.000443629 (W 0.000542778) | 0.158075 ± 0.000272213 (W 0.00129944) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.473216 ± 0.00239775 (W 0.00170522) | 0.537913 ± 0.0025401 (W 0.0015815) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.18662 ± 0.00464621 (W 0.00214123) | 2.39558 ± 0.00221097 (W 0.00293341) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01119 ± 0.000151318 (W 8.7151e-05) | 0.01705 ± 0.000117189 (W 5.58596e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01259 ± 4.98698e-05 (W 0.000177306) | 0.018499 ± 8.41843e-05 (W 8.20567e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.037959 ± 0.000185831 (W 0.000187345) | 0.062768 ± 0.000277849 (W 0.000724175) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.040588 ± 0.000112518 (W 0.000807975) | 0.065638 ± 0.00019975 (W 0.000208279) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.096077 ± 0.000675352 (W 0.000858644) | 0.146055 ± 0.000265581 (W 0.000666075) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.099807 ± 0.000418688 (W 0.00112887) | 0.151245 ± 0.000451331 (W 0.000701815) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.185474 ± 0.000190351 (W 0.000834614) | 0.260812 ± 0.000206463 (W 0.00200495) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.203974 ± 0.000877039 (W 0.00130289) | 0.28225 ± 0.000677924 (W 0.00180879) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.841023 ± 0.00188366 (W 0.00206921) | 0.906522 ± 0.000455105 (W 0.00126071) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.97345 ± 0.00225171 (W 0.00149179) | 1.05297 ± 0.00351351 (W 0.00154345) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.59048 ± 0.0150337 (W 0.0073251) | 4.78775 ± 0.0583214 (W 0.0056449) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.12981 ± 0.0407525 (W 0.00808663) | 5.36179 ± 0.0225638 (W 0.00874165) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.031999 ± 0.000150444 (W 6.80441e-05) | 0.072747 ± 0.000184446 (W 0.000806061) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032289 ± 0.000104403 (W 9.1815e-05) | 0.072878 ± 0.000602246 (W 0.000104753) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.114766 ± 0.000767516 (W 0.000683763) | 0.267082 ± 0.000327159 (W 0.000786974) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115066 ± 0.000584098 (W 0.00017382) | 0.267112 ± 0.000307523 (W 0.0012954) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.249222 ± 0.00155188 (W 0.00094513) | 0.577682 ± 0.000810514 (W 0.00153557) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.249582 ± 0.000958781 (W 0.000767084) | 0.591381 ± 0.00941894 (W 0.00150329) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.435356 ± 0.000663197 (W 0.000991825) | 1.10902 ± 0.00767243 (W 0.00178051) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.436886 ± 0.00145452 (W 0.00162559) | 1.11062 ± 0.0316483 (W 0.00127444) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 2.03749 ± 0.00446935 (W 0.00173574) | 5.0584 ± 0.00284879 (W 0.0040244) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.03728 ± 0.00259045 (W 0.00164273) | 5.04309 ± 0.0266267 (W 0.00663978) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.1821 ± 0.042634 (W 0.0174134) | 26.3601 ± 0.212604 (W 0.037588) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.1593 ± 0.0303167 (W 0.00849716) | 26.2318 ± 0.108145 (W 0.0397015) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.086118 ± 0.000341087 (W 0.000604346) | 0.096827 ± 0.00074144 (W 0.000634255) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.087638 ± 0.000826106 (W 0.000865077) | 0.097157 ± 0.000592818 (W 0.000666183) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.33066 ± 0.000456216 (W 0.000935819) | 0.354409 ± 0.00163315 (W 0.00157775) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33624 ± 0.000763228 (W 0.00115209) | 0.354129 ± 0.00212071 (W 0.00350709) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.752387 ± 0.0132085 (W 0.00131603) | 1.02337 ± 0.00225158 (W 0.00162095) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.753687 ± 0.00164743 (W 0.00116046) | 1.03804 ± 0.00433838 (W 0.00277552) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.32527 ± 0.000506068 (W 0.00135523) | 1.49801 ± 0.00734853 (W 0.00374829) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.32849 ± 0.00351908 (W 0.00145868) | 1.49078 ± 0.00305259 (W 0.00276562) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 5.38209 ± 0.0136753 (W 0.00800665) | 6.90578 ± 0.00381295 (W 0.00577832) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 5.37166 ± 0.00819489 (W 0.00445851) | 6.91073 ± 0.0103228 (W 0.00561064) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 27.6446 ± 0.12012 (W 0.0110142) | 36.2564 ± 0.309209 (W 0.0415761) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 27.5864 ± 0.0234492 (W 0.0271067) | 36.2138 ± 0.146633 (W 0.0365192) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051688 ± 0.000252026 (W 0.000612065) | 0.058168 ± 0.000265141 (W 0.000103132) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052048 ± 0.000255799 (W 0.000134374) | 0.058498 ± 0.000296581 (W 8.2573e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.201204 ± 0.000241316 (W 0.00118684) | 0.214563 ± 0.000969861 (W 0.00104763) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.202034 ± 0.000480867 (W 0.000789411) | 0.215274 ± 0.00059808 (W 0.00260285) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.481116 ± 0.00211218 (W 0.00154384) | 0.502014 ± 0.00232034 (W 0.00130069) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.480456 ± 0.000450622 (W 0.00142295) | 0.501315 ± 0.00171748 (W 0.00123078) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.898794 ± 0.000621387 (W 0.00152786) | 0.99432 ± 0.00510402 (W 0.00227687) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.902122 ± 0.00329572 (W 0.00173294) | 0.994189 ± 0.00289277 (W 0.000823187) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.80239 ± 0.00123304 (W 0.00370957) | 3.59665 ± 0.0144794 (W 0.00762999) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.80034 ± 0.00446503 (W 0.00276763) | 3.59742 ± 0.0143918 (W 0.00761901) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 11.6831 ± 0.0797303 (W 0.0246542) | 16.1308 ± 0.0791837 (W 0.0357265) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 11.8429 ± 0.0506374 (W 0.0131082) | 16.0564 ± 0.0884015 (W 0.0260806) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00435 ± 0.000113725 (W 4.69042e-05) | 0.00425 ± 2.64575e-05 (W 3.34664e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00549 ± 0.000214888 (W 7.23187e-05) | 0.00428 ± 3.21455e-05 (W 1.87083e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01577 ± 0.0001455 (W 4.48475e-05) | 0.01572 ± 3.05014e-05 (W 7.51146e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.015789 ± 9.02238e-05 (W 2.59673e-05) | 0.01568 ± 0.00010116 (W 3.496e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.043989 ± 0.000275264 (W 7.90019e-05) | 0.043218 ± 0.000100201 (W 9.85708e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044198 ± 7.42765e-05 (W 7.61663e-05) | 0.043289 ± 0.00012897 (W 9.08196e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.075557 ± 0.000265029 (W 0.000143395) | 0.075027 ± 0.000138601 (W 0.000735766) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.075508 ± 0.000201329 (W 0.00016562) | 0.075288 ± 4.7648e-05 (W 0.000110201) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.451217 ± 0.00425066 (W 0.000981616) | 0.453336 ± 0.00257405 (W 0.00129005) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.453545 ± 0.00143144 (W 0.000477767) | 0.453856 ± 0.000919293 (W 0.00146246) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.23253 ± 0.0111367 (W 0.00628697) | 3.23806 ± 0.0140088 (W 0.0059165) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.24356 ± 0.023775 (W 0.00453445) | 3.24143 ± 0.0117992 (W 0.00604793) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00667 ± 7.84241e-05 (W 7.98699e-05) | 0.00681 ± 0.000196554 (W 2.03273e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00826 ± 8.96289e-05 (W 3.73658e-05) | 0.0064 ± 8.35484e-05 (W 5.0062e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.023189 ± 4.41626e-05 (W 9.54584e-05) | 0.027919 ± 0.000263502 (W 7.2479e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028749 ± 9.71253e-05 (W 0.00011649) | 0.022829 ± 4.50925e-05 (W 0.000101593) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.052608 ± 0.000369639 (W 0.000165938) | 0.066758 ± 0.000653376 (W 0.000140646) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.065147 ± 0.000309387 (W 0.000488708) | 0.056068 ± 0.000338575 (W 0.00152064) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.095357 ± 0.000142244 (W 8.33499e-05) | 0.186424 ± 0.00190519 (W 0.00172028) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.117126 ± 0.000540636 (W 0.000953149) | 0.109797 ± 0.000604856 (W 0.00178689) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.479856 ± 0.0011526 (W 0.00158795) | 1.74039 ± 0.00603107 (W 0.00904507) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.763918 ± 0.00364922 (W 0.00140945) | 0.766778 ± 0.00287713 (W 0.0022777) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.96472 ± 0.00647365 (W 0.00341275) | 14.3808 ± 0.0318188 (W 0.0333981) | - | 🔵 colmat 4.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.15996 ± 0.0099257 (W 0.00440175) | 5.97565 ± 0.0281992 (W 0.011739) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.009579 ± 7.57188e-05 (W 9.66711e-05) | 0.0071 ± 0.00216509 (W 3.7818e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01243 ± 7.02377e-05 (W 7.97578e-05) | 0.00824 ± 9e-05 (W 5.55725e-05) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.041909 ± 0.000235245 (W 0.000765921) | 0.034619 ± 0.0079005 (W 4.27235e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.050418 ± 0.000305014 (W 7.85449e-05) | 0.037778 ± 0.000119039 (W 8.52889e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.112606 ± 0.000438517 (W 0.0004879) | 0.099717 ± 0.000271539 (W 0.0012924) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.136016 ± 0.000958202 (W 0.00165556) | 0.109937 ± 0.000433563 (W 0.00135763) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.288372 ± 0.00085281 (W 0.00138817) | 0.234623 ± 0.00129614 (W 0.00175337) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.267841 ± 0.000583947 (W 0.00097791) | 0.278271 ± 0.00026674 (W 0.00210753) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.73571 ± 0.00449846 (W 0.00205453) | 2.26013 ± 0.0343297 (W 0.00694286) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.82361 ± 0.00306541 (W 0.00287481) | 2.32427 ± 0.00535282 (W 0.00392126) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.8822 ± 0.145799 (W 0.0304804) | 18.4122 ± 0.0495177 (W 0.0173133) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 13.3415 ± 0.0328074 (W 0.0219303) | 20.3822 ± 0.649232 (W 0.515699) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0085 ± 3.21455e-05 (W 3.59333e-05) | 0.00602 ± 5.7735e-06 (W 2.69481e-05) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00813 ± 1e-05 (W 3.64308e-05) | 0.00811 ± 2.51661e-05 (W 4.24653e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046939 ± 0.000113359 (W 0.000124688) | 0.046218 ± 7.508e-05 (W 2.40271e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044709 ± 6.60328e-05 (W 0.000118875) | 0.044648 ± 0.000115023 (W 6.44616e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071348 ± 8.5049e-05 (W 0.000711314) | 0.29453 ± 0.00184538 (W 0.000945347) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067338 ± 0.000130512 (W 0.000169641) | 0.067788 ± 2.64575e-05 (W 0.000220504) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.127366 ± 0.000397157 (W 0.000549194) | 0.528173 ± 0.00155232 (W 0.00161797) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.124996 ± 0.000242034 (W 0.000367293) | 0.126307 ± 0.000204158 (W 0.000260054) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.463746 ± 0.00179917 (W 0.00275156) | 1.24851 ± 0.00182492 (W 0.00129851) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.449786 ± 0.00168858 (W 0.00191164) | 0.473256 ± 0.00152763 (W 0.00202596) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.23685 ± 0.00795929 (W 0.00300384) | 3.78741 ± 0.0121396 (W 0.00337815) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.08763 ± 0.00423719 (W 0.00153445) | 2.80466 ± 0.00841713 (W 0.00563758) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00074 ± 5.7735e-06 (W 1.81439e-05) | 0.00063 ± 5.7735e-06 (W 1.34164e-05) | 0.00092 ± 5.7735e-06 (W 3.20936e-05) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00167 ± 1.52753e-05 (W 1.48324e-05) | 0.00145 ± 1.1547e-05 (W 1.78885e-05) | 0.00186 ± 1.09697e-05 (W 3.56959e-05) | 🔴 colmat 1.15× slower than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00291 ± 2e-05 (W 1.51658e-05) | 0.00257 ± 0 (W 1.30384e-05) | 0.002879 ± 1.12694e-05 (W 2.77489e-05) | 🔴 colmat 1.13× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00418 ± 1.52753e-05 (W 1.64317e-05) | 0.00369 ± 5.7735e-06 (W 2.80036e-05) | 0.00401 ± 1e-05 (W 2.16795e-05) | 🔴 colmat 1.13× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01085 ± 2.64575e-05 (W 6.06902e-05) | 0.01008 ± 3.56417e-05 (W 1.92146e-05) | 0.00954 ± 0.000110604 (W 2.96699e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035329 ± 0.000602686 (W 0.000155564) | 0.034189 ± 0.00118745 (W 0.000186628) | 0.0279 ± 0.000531542 (W 0.000130189) | · | 🔴 colmat 1.27× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00716 ± 4.12351e-05 (W 2.54008e-05) | 0.00717 ± 0.000110937 (W 4.84995e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009119 ± 4.0501e-05 (W 9.46108e-05) | 0.0075 ± 4.99032e-05 (W 0.000148146) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022789 ± 5.50757e-05 (W 7.11428e-05) | 0.029129 ± 0.000454569 (W 0.000795688) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.029509 ± 0.000112694 (W 5.54076e-05) | 0.024119 ± 4.58258e-05 (W 6.89144e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.050769 ± 0.000147751 (W 0.000166887) | 0.067678 ± 0.0016543 (W 0.00011327) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.064668 ± 0.000145717 (W 9.5289e-05) | 0.057319 ± 0.000247643 (W 0.000142749) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.091247 ± 0.00076523 (W 0.00036242) | 0.144305 ± 0.00296372 (W 0.00321489) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.118356 ± 0.000648445 (W 0.00104568) | 0.136795 ± 0.000599158 (W 0.00118364) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.458966 ± 0.00263359 (W 0.00211287) | 1.30162 ± 0.0044613 (W 0.00483389) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.589712 ± 0.0012589 (W 0.00225654) | 0.749386 ± 0.00264327 (W 0.0029581) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.8829 ± 0.00451233 (W 0.00409883) | 9.9284 ± 0.0424695 (W 0.015438) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.38258 ± 0.000641437 (W 0.00445755) | 5.87405 ± 0.0292632 (W 0.00817997) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019529 ± 9.25761e-05 (W 7.91157e-05) | 0.02326 ± 7.01926e-05 (W 5.84226e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.062808 ± 0.000207846 (W 0.000105688) | 0.115077 ± 0.00029621 (W 0.000151682) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.128976 ± 0.00038371 (W 0.000814414) | 0.252472 ± 0.000938891 (W 0.00105447) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.227313 ± 0.00190008 (W 0.00129343) | 0.459046 ± 0.00214132 (W 0.00123602) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.2973 ± 0.00266403 (W 0.00173739) | 2.0498 ± 0.0149198 (W 0.00297089) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.93069 ± 0.0382275 (W 0.00411371) | 15.3087 ± 0.0532132 (W 0.0110801) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033089 ± 7.50555e-05 (W 0.000114804) | 0.037249 ± 0.000153396 (W 0.000123354) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024449 ± 0.000148863 (W 0.000743695) | 0.033029 ± 8.32666e-05 (W 0.000162265) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.108657 ± 0.000320468 (W 0.000123034) | 0.168024 ± 0.00028969 (W 0.000885917) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.093217 ± 0.000420991 (W 0.000116748) | 0.119826 ± 0.000137394 (W 0.00127509) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.235333 ± 0.000638989 (W 0.00134475) | 0.369389 ± 0.0007155 (W 0.0012964) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.251952 ± 0.00128823 (W 0.000814666) | 0.29474 ± 0.000476802 (W 0.00200202) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.454886 ± 0.00163611 (W 0.00103641) | 0.697268 ± 0.00267992 (W 0.00146565) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.525913 ± 0.0056653 (W 0.00151512) | 0.582712 ± 0.00131074 (W 0.00159306) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.44153 ± 0.0068274 (W 0.00170716) | 3.23179 ± 0.029631 (W 0.00342267) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.62615 ± 0.00718393 (W 0.018085) | 2.76688 ± 0.0175287 (W 0.00283452) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 15.4466 ± 0.158761 (W 0.0171532) | 23.9548 ± 0.0368254 (W 0.0246917) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 15.3878 ± 0.0700243 (W 0.0256896) | 17.5328 ± 0.840497 (W 0.0669199) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038499 ± 0.000211266 (W 5.91709e-05) | 0.079198 ± 0.000177764 (W 8.33625e-05) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.038729 ± 0.000210079 (W 7.9945e-05) | 0.079287 ± 0.000225744 (W 0.00105879) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144096 ± 0.00055636 (W 0.000338095) | 0.30377 ± 0.000766888 (W 0.00093249) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143895 ± 0.00126063 (W 0.00117262) | 0.3047 ± 0.000455496 (W 0.000993182) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.347489 ± 0.000282194 (W 0.000715113) | 0.696988 ± 0.00166265 (W 0.00135971) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.348449 ± 0.000505602 (W 0.00146751) | 0.697848 ± 0.00112545 (W 0.00108441) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.682359 ± 0.000475857 (W 0.00191313) | 1.42012 ± 0.00394506 (W 0.00275337) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.684849 ± 0.00144977 (W 0.00174042) | 1.41546 ± 0.0151172 (W 0.00154257) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.70597 ± 0.0149571 (W 0.0104501) | 7.67195 ± 0.00606556 (W 0.00745032) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.74556 ± 0.0306485 (W 0.00562714) | 7.67822 ± 0.0230737 (W 0.0213484) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 28.3247 ± 0.0989995 (W 0.0517249) | 50.0373 ± 0.0349574 (W 0.0414611) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 28.302 ± 0.0966511 (W 0.0482685) | 49.8405 ± 0.149196 (W 0.0543398) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101767 ± 0.000433474 (W 0.000947135) | 0.114367 ± 0.00089 (W 0.000628421) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102207 ± 0.000434319 (W 0.000207579) | 0.114356 ± 0.000226606 (W 0.00118238) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.412897 ± 0.00124328 (W 0.00107197) | 0.438436 ± 0.0055549 (W 0.00175479) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.413607 ± 0.00526274 (W 0.00135796) | 0.457026 ± 0.00152792 (W 0.00218623) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.985739 ± 0.00106842 (W 0.00057823) | 1.29427 ± 0.00117043 (W 0.00192938) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.991489 ± 0.00615418 (W 0.000491224) | 1.29633 ± 0.0031175 (W 0.00140958) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.85967 ± 0.00383671 (W 0.000884735) | 2.07986 ± 0.0147725 (W 0.00183457) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.85877 ± 0.00562984 (W 0.00276937) | 2.08394 ± 0.0159889 (W 0.00110843) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.75803 ± 0.0123346 (W 0.0091833) | 11.2044 ± 0.00354962 (W 0.00913645) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 8.7595 ± 0.0274788 (W 0.00434121) | 11.252 ± 0.0266848 (W 0.0078845) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 54.5546 ± 0.91923 (W 0.535594) | 70.4141 ± 0.188902 (W 0.0402698) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 54.9042 ± 0.312983 (W 0.0338252) | 71.4351 ± 0.0956831 (W 0.335436) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.062258 ± 0.000225345 (W 0.000115747) | 0.069128 ± 0.000255148 (W 0.000140428) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.062808 ± 0.000291605 (W 0.000103524) | 0.069578 ± 0.000296873 (W 0.000825233) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.246442 ± 0.00146763 (W 0.000919269) | 0.263542 ± 8.45596e-05 (W 0.00172299) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.248792 ± 0.000644296 (W 0.00111752) | 0.264041 ± 8.6122e-05 (W 0.000882602) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.6002 ± 0.00064025 (W 0.00108066) | 0.622481 ± 0.000215307 (W 0.00146997) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.601121 ± 0.000285196 (W 0.00153411) | 0.63885 ± 0.00143878 (W 0.00297402) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.18053 ± 0.00210725 (W 0.000957441) | 1.2852 ± 0.00186926 (W 0.0016673) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.1781 ± 0.00226791 (W 0.00128942) | 1.28614 ± 0.00182239 (W 0.00111129) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 4.7047 ± 0.0179871 (W 0.00292415) | 5.7376 ± 0.0183816 (W 0.0115112) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 4.7133 ± 0.00872766 (W 0.00454281) | 5.7451 ± 0.0190785 (W 0.0100922) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 25.8036 ± 0.181808 (W 0.0153398) | 32.2804 ± 0.0610155 (W 0.0181755) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 25.7796 ± 0.100031 (W 0.0441154) | 32.3324 ± 0.032611 (W 0.0232156) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00872 ± 4.58258e-05 (W 4.96608e-05) | 0.0091 ± 4.04145e-05 (W 8.92928e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00875 ± 1.18462e-05 (W 3.90551e-05) | 0.00911 ± 1.52753e-05 (W 5.29925e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040599 ± 0.00022053 (W 0.00015363) | 0.042259 ± 0.000289638 (W 9.93479e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040389 ± 6.86319e-05 (W 6.07561e-05) | 0.042318 ± 3.04467e-05 (W 7.63544e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.112347 ± 5.80259e-05 (W 0.000752668) | 0.115996 ± 0.000181109 (W 0.00123486) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.112657 ± 0.000245126 (W 0.000999543) | 0.116026 ± 0.000130564 (W 0.000342151) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.228672 ± 0.000783856 (W 0.00160584) | 0.236333 ± 0.000765789 (W 0.00100676) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.228513 ± 0.000680025 (W 0.00150555) | 0.236723 ± 0.000441173 (W 0.00123816) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.4829 ± 0.00422552 (W 0.00121347) | 1.5132 ± 0.00537181 (W 0.00219403) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.48622 ± 0.000929502 (W 0.00173052) | 1.51817 ± 0.00461513 (W 0.00121274) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.782 ± 0.0466664 (W 0.00949871) | 10.9157 ± 0.0459964 (W 0.0128732) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.78 ± 0.0210766 (W 0.00665697) | 10.9306 ± 0.0252645 (W 0.00710016) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0057 ± 7.63763e-05 (W 5.94407e-05) | 0.00536 ± 5.50757e-05 (W 2.86042e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00679 ± 4.39356e-05 (W 9.91927e-05) | 0.00622 ± 6.50641e-05 (W 6.99657e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021169 ± 6.94286e-05 (W 0.000180926) | 0.019659 ± 0.000154662 (W 6.60326e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023579 ± 0.000125831 (W 0.000278452) | 0.022029 ± 0.000166133 (W 0.000116147) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.047878 ± 0.000165158 (W 0.00118629) | 0.045448 ± 6.1403e-05 (W 0.000166959) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.052378 ± 0.000157162 (W 0.0001403) | 0.054499 ± 0.000232265 (W 0.00162438) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.092577 ± 0.000310468 (W 0.000216726) | 0.088548 ± 0.00042 (W 0.000584843) | - | · | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.098906 ± 0.000520539 (W 0.000829181) | 0.094907 ± 0.000595343 (W 0.000398434) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.490024 ± 0.00446813 (W 0.00225689) | 0.476075 ± 0.00358266 (W 0.00140816) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.67733 ± 0.000791274 (W 0.00263632) | 0.665748 ± 0.00170068 (W 0.00218169) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.00565 ± 0.0132968 (W 0.00246159) | 3.24013 ± 0.00431726 (W 0.00550359) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.77539 ± 0.00689789 (W 0.00345488) | 3.94267 ± 0.000790308 (W 0.00518098) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00979 ± 3.60555e-05 (W 5.51842e-05) | 0.00709 ± 4.72582e-05 (W 4.93477e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010969 ± 2.02567e-05 (W 6.5569e-05) | 0.00797 ± 5.68624e-05 (W 5.3209e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.043458 ± 0.0025482 (W 0.000206052) | 0.034559 ± 0.000102144 (W 4.66905e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045269 ± 0.000141952 (W 0.000878727) | 0.037109 ± 0.000110666 (W 6.56293e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.116236 ± 0.00180158 (W 0.000203917) | 0.099636 ± 0.000174586 (W 7.90569e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.123956 ± 0.000304511 (W 0.000740619) | 0.108916 ± 0.00024611 (W 0.00127689) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.243982 ± 0.000925768 (W 0.00129468) | 0.233932 ± 0.00307871 (W 0.00154256) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.271061 ± 0.000455774 (W 0.0010734) | 0.262522 ± 0.00111079 (W 0.00182279) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.58004 ± 0.00332515 (W 0.00571489) | 2.07388 ± 0.00302366 (W 0.00509811) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.74167 ± 0.00337834 (W 0.00244773) | 2.21501 ± 0.0108781 (W 0.00765252) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.6141 ± 0.966538 (W 0.0141424) | 16.7712 ± 0.0845329 (W 0.0118675) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 12.8448 ± 0.0502127 (W 0.0267786) | 17.2119 ± 0.105499 (W 0.0441949) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 1.52753e-05 (W 2.93803e-05) | 0.00763 ± 1.73205e-05 (W 1.95755e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00815 ± 3.06649e-05 (W 4.84386e-05) | 0.00805 ± 1.52753e-05 (W 4.34649e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043469 ± 5.34821e-05 (W 6.28506e-05) | 0.043418 ± 2.00083e-05 (W 0.000112296) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044899 ± 0.000185392 (W 0.000665111) | 0.044599 ± 6.32218e-05 (W 0.000130875) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064748 ± 9.45163e-05 (W 5.5857e-05) | 0.064978 ± 0.000136137 (W 0.000110589) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067538 ± 0.00013 (W 0.000820536) | 0.067708 ± 0.000147615 (W 0.000137474) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.117717 ± 0.00031201 (W 0.000225049) | 0.118847 ± 0.00023418 (W 0.000175645) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121986 ± 0.000247857 (W 0.000204796) | 0.123017 ± 0.00039542 (W 0.000231141) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.402657 ± 0.00152669 (W 0.00127374) | 0.413948 ± 0.00250438 (W 0.0017083) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.419067 ± 0.000689645 (W 0.00188433) | 0.430067 ± 0.0011695 (W 0.00202091) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.89965 ± 0.00460834 (W 0.001017) | 1.94749 ± 0.00179323 (W 0.00105135) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.94792 ± 0.00415605 (W 0.00177053) | 2.00402 ± 0.000454909 (W 0.000834878) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00079 ± 5.7735e-06 (W 1.34164e-05) | 0.00077 ± 1.1547e-05 (W 1.51658e-05) | 0.00071 ± 5.7735e-06 (W 3.27109e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0018 ± 5.7735e-06 (W 1.54984e-05) | 0.00176 ± 1e-05 (W 1.49733e-05) | 0.00147 ± 5.7735e-06 (W 2.60768e-05) | · | 🔴 colmat 1.22× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00337 ± 5.7735e-06 (W 2.44949e-05) | 0.00333 ± 2.51661e-05 (W 1.51658e-05) | 0.00238 ± 5.7735e-06 (W 2.60768e-05) | · | 🔴 colmat 1.42× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00462 ± 2e-05 (W 2.92951e-05) | 0.00458 ± 1.1547e-05 (W 3.79631e-05) | 0.00348 ± 1.67432e-05 (W 2.60768e-05) | · | 🔴 colmat 1.33× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010419 ± 1.00167e-05 (W 4.61433e-05) | 0.01117 ± 5.1316e-05 (W 0.00063303) | 0.0096 ± 2.58908e-05 (W 2.97859e-05) | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.84 of the difference) | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.037679 ± 0.000266521 (W 0.000805193) | 0.036449 ± 0.000340764 (W 0.00200157) | 0.031479 ± 0.000211266 (W 0.000105262) | · | 🔴 colmat 1.20× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.006309 ± 1.70392e-05 (W 2.70961e-05) | 0.00593 ± 1.52753e-05 (W 2.9278e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00753 ± 7.54983e-05 (W 3.17364e-05) | 0.00696 ± 0.000139249 (W 5.83969e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.021799 ± 6.65833e-05 (W 5.06379e-05) | 0.02071 ± 9.66971e-05 (W 6.60098e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.024299 ± 9.07377e-05 (W 6.07964e-05) | 0.02311 ± 9.66971e-05 (W 0.000896635) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.049068 ± 0.000141987 (W 6.52173e-05) | 0.047219 ± 0.000311352 (W 0.000271951) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.053398 ± 0.000132478 (W 0.000119496) | 0.055918 ± 6.97161e-05 (W 0.0015819) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.091527 ± 0.000381576 (W 8.43801e-05) | 0.088278 ± 0.000505091 (W 0.00139448) | - | · | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.097537 ± 0.000308599 (W 0.000815616) | 0.121246 ± 0.000207606 (W 0.000371612) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.476694 ± 0.00178855 (W 0.0019633) | 0.459126 ± 0.00154798 (W 0.00194011) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.509284 ± 0.00122133 (W 0.00176733) | 0.654349 ± 0.00203485 (W 0.0017541) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.93298 ± 0.00774691 (W 0.00164709) | 2.98404 ± 0.00263905 (W 0.00438684) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.02846 ± 0.00346694 (W 0.00209981) | 3.82646 ± 0.011672 (W 0.00439828) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00941 ± 4.46132e-05 (W 2.34563e-05) | 0.017369 ± 0.000143377 (W 6.14353e-05) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040549 ± 0.00178646 (W 9.20771e-05) | 0.069528 ± 0.000424617 (W 0.000264453) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.105037 ± 0.00177216 (W 0.000174987) | 0.155695 ± 0.000380395 (W 0.00124851) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.214154 ± 0.00387481 (W 0.000888632) | 0.277461 ± 0.00204725 (W 0.00098786) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.11771 ± 0.00428982 (W 0.00052179) | 1.20412 ± 0.00464765 (W 0.00142788) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.1568 ± 0.0164068 (W 0.00270234) | 6.52646 ± 0.0153531 (W 0.0062046) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02127 ± 0.000168662 (W 5.69851e-05) | 0.031219 ± 0.000148436 (W 0.000124619) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02324 ± 0.000740406 (W 5.82864e-05) | 0.032859 ± 8.5049e-05 (W 0.000117601) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.085357 ± 0.000628649 (W 8.99066e-05) | 0.114007 ± 2.52389e-05 (W 0.00145785) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.088957 ± 0.00207888 (W 0.000153017) | 0.117697 ± 8.02517e-05 (W 0.000128729) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.219363 ± 0.00239689 (W 0.00100248) | 0.265822 ± 0.00119202 (W 0.00258908) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.244752 ± 0.00587619 (W 0.000228288) | 0.290521 ± 0.000515396 (W 0.00192513) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.446306 ± 0.00858314 (W 0.00114868) | 0.512324 ± 0.00132816 (W 0.00100279) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.506134 ± 0.00141389 (W 0.00139171) | 0.566952 ± 0.00224716 (W 0.00150234) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.25744 ± 0.00637184 (W 0.00185237) | 2.36464 ± 0.00445317 (W 0.00141309) | - | · | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.55024 ± 0.0114091 (W 0.00202734) | 2.67094 ± 0.00934575 (W 0.00232968) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 14.0615 ± 0.0625621 (W 0.00943057) | 14.4698 ± 0.0128839 (W 0.00794481) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 15.0184 ± 0.0536091 (W 0.0158633) | 15.4732 ± 0.059958 (W 0.0137407) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038929 ± 4.64794e-05 (W 6.72926e-05) | 0.078977 ± 7.60285e-05 (W 9.18548e-05) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039279 ± 3e-05 (W 8.40369e-05) | 0.079157 ± 0.000113725 (W 8.40494e-05) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.143425 ± 0.000223249 (W 0.000834384) | 0.2993 ± 0.00076327 (W 0.000996878) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143456 ± 0.000211093 (W 0.00079338) | 0.299661 ± 0.000856582 (W 0.00113314) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.351599 ± 0.000284488 (W 0.000997737) | 0.692638 ± 0.00273013 (W 0.00166582) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.351519 ± 0.000727759 (W 0.00116118) | 0.693758 ± 0.0021177 (W 0.00113612) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.671189 ± 0.00236229 (W 0.00150271) | 1.40056 ± 0.00327095 (W 0.00204794) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.670009 ± 0.000226584 (W 0.00278525) | 1.39637 ± 0.00451194 (W 0.000817652) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.65841 ± 0.0141199 (W 0.0170989) | 7.57279 ± 0.0175668 (W 0.00800141) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.66954 ± 0.0195656 (W 0.00674392) | 7.56544 ± 0.021193 (W 0.00603678) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 24.9626 ± 0.083038 (W 0.08692) | 46.8583 ± 0.149444 (W 0.0424731) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 25.2049 ± 0.0725426 (W 0.0685823) | 46.8153 ± 0.0592524 (W 0.0396477) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.102817 ± 0.000828463 (W 0.0013043) | 0.115047 ± 0.000587342 (W 0.000154238) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.103506 ± 0.00111486 (W 0.000147191) | 0.115546 ± 0.000971614 (W 0.000827707) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.414977 ± 0.000610928 (W 0.00183619) | 0.445476 ± 0.0103929 (W 0.00120672) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.416997 ± 0.00920974 (W 0.0010991) | 0.464566 ± 0.000737001 (W 0.00838062) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.987429 ± 0.00419906 (W 0.000645801) | 1.30538 ± 0.000470851 (W 0.00112224) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.983639 ± 0.00166443 (W 0.000977687) | 1.30802 ± 0.00229277 (W 0.00132937) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.84987 ± 0.00692924 (W 0.00230134) | 2.07022 ± 0.0160462 (W 0.00234866) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.85262 ± 0.00369649 (W 0.00864022) | 2.07077 ± 0.00345703 (W 0.001687) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.68049 ± 0.0244997 (W 0.00924623) | 11.1676 ± 0.0494401 (W 0.00887524) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 8.71292 ± 0.0477569 (W 0.0118424) | 11.1449 ± 0.043577 (W 0.0338288) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 51.3747 ± 0.0651756 (W 0.0649088) | 68.4628 ± 0.179429 (W 0.0466612) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 51.6513 ± 0.0872536 (W 0.0417565) | 68.2362 ± 0.0638453 (W 0.0626441) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.062378 ± 0.000296142 (W 0.000794355) | 0.068787 ± 0.000112962 (W 0.000835069) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.062788 ± 0.000957829 (W 7.51678e-05) | 0.069168 ± 7.50555e-05 (W 7.70065e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.244782 ± 0.000897905 (W 0.0013851) | 0.263822 ± 0.000479538 (W 0.00163216) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.248543 ± 0.000411801 (W 0.0013376) | 0.264212 ± 0.000118731 (W 0.00116386) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.600081 ± 0.00144364 (W 0.00137402) | 0.621491 ± 0.0010595 (W 0.00134099) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.600741 ± 0.000153266 (W 0.00149446) | 0.63833 ± 0.00074467 (W 0.002364) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.17006 ± 0.00124825 (W 0.00138228) | 1.28388 ± 0.000579947 (W 0.00216672) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.17048 ± 0.00939767 (W 0.00199089) | 1.28378 ± 0.00113088 (W 0.00107957) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 4.68751 ± 0.0177331 (W 0.00275121) | 5.70419 ± 0.00815285 (W 0.00857029) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 4.69137 ± 0.0113506 (W 0.00759153) | 5.7256 ± 0.00901238 (W 0.0102516) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 25.6795 ± 0.135832 (W 0.0268472) | 30.8972 ± 0.142537 (W 0.00619248) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 25.6579 ± 0.105655 (W 0.017129) | 31.013 ± 0.0718952 (W 0.0277823) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008969 ± 1.1547e-05 (W 8.78988e-05) | 0.009309 ± 9.50438e-06 (W 5.54076e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0122 ± 0.000211975 (W 3.49328e-05) | 0.00931 ± 4.08697e-05 (W 3.97492e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040529 ± 0.000110138 (W 9.821e-05) | 0.042398 ± 6.1403e-05 (W 8.10555e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040369 ± 8.54225e-05 (W 6.57267e-05) | 0.042338 ± 7.54343e-05 (W 7.84812e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.114786 ± 0.000155307 (W 0.000755055) | 0.118586 ± 0.000283078 (W 0.000698052) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.115116 ± 0.000501431 (W 0.000126444) | 0.118457 ± 0.000256925 (W 0.000308377) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.231133 ± 0.000992633 (W 0.00164132) | 0.237733 ± 0.000362133 (W 0.00120072) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.230383 ± 0.000268217 (W 0.00117641) | 0.237593 ± 0.000869471 (W 0.00111099) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.51398 ± 0.00198042 (W 0.00259073) | 1.53321 ± 0.0138688 (W 0.00101705) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.51391 ± 0.0137671 (W 0.00178712) | 1.54903 ± 0.0131404 (W 0.00168708) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.7356 ± 0.0252922 (W 0.013071) | 10.8406 ± 0.032894 (W 0.00553331) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.7285 ± 0.0248299 (W 0.00421446) | 10.8254 ± 0.0273746 (W 0.00905071) | - | · | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `aed2f0749989b6dea3bbf54b761d1c0f923e620a3e8640bdf2fce17328a11182`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 1 --label p276.2-small-aocl-t1-b --regimes linalg-small,linalg-mid`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T032617Z-p276.2-small-aocl-t1-b/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2953629 kHz, mean 2974731.422 kHz, median 2974550.0 kHz; max 65.85 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 9241 sample(s))
</details>

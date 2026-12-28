# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T07:33:53.422597Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.53%, worst 476.76% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 157 of 1020 engine cells exceed 5% and carry `!`; median within-process relative SD 1.10%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.80521 ± 0.367358 (W 0.496934) | 32.2914 ± 0.42635 (W 0.939277) | - | 🔵 colmat 8.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 6.13387 ± 0.30329 (W 0.111107) | 18.8082 ± 0.0779858 (W 0.12955) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.54675 ± 0.0293484 (W 0.0553614) | 73.3145 ± 1.12912 (W 1.47369) | - | 🔵 colmat 8.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 20.6421 ± 0.24508 (W 0.313352) | 40.6342 ± 0.142936 (W 0.806044) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.31364 ± 0.00627055 (W 0.0116298) | 0.760917 ± 0.0222057 (W 0.0214137) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.485625 ± 0.00419077 (W 0.00305327) | 0.622561 ± 0.0425203 (W 0.0320743) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.265912 ± 0.000346507 (W 0.00236817) | 0.773756 ± 0.0295336 (W 0.0313984) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.491085 ± 0.00304641 (W 0.00294564) | 0.578353 ± 0.0287308 (W 0.0144138) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.951091 ± 0.00424083 (W 0.00286732) | 3.45365 ± 0.0428899 (W 0.0530408) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 2.04024 ± 0.0104675 (W 0.00371729) | 2.9244 ± 0.0631854 (W 0.0921744) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.00196 ± 0.00906611 (W 0.00586597) | 3.52379 ± 9.68756 (W 0.0699569) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 2.05648 ± 0.0970651 (W 0.0145084) | 2.46314 ± 0.453164 (W 0.058125) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 14.1532 ± 0.0207168 (W 0.0208333) | 46.118 ± 0.736341 (W 0.932839) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 17.036 ± 0.136909 (W 0.0910458) | 44.9011 ± 0.408182 (W 0.368491) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 35.0644 ± 0.250858 (W 1.40959) | 103.281 ± 0.744635 (W 2.2261) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 44.3237 ± 0.423266 (W 1.20985) | 105.297 ± 2.85717 (W 2.15483) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.789965 ± 0.00446628 (W 0.00460771) | 1.30427 ± 0.00501518 (W 0.00462174) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.94246 ± 0.00293856 (W 0.00372711) | 1.74957 ± 0.00507063 (W 0.00534818) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.808515 ± 0.0134276 (W 0.00191133) | 1.33617 ± 0.00340967 (W 0.00144523) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.973699 ± 0.0100819 (W 0.0028682) | 1.25281 ± 0.0022379 (W 0.00296764) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.60359 ± 0.0056573 (W 0.00936678) | 7.26034 ± 0.0810585 (W 0.118557) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.28661 ± 0.0165215 (W 0.0187449) | 10.5995 ± 0.148129 (W 0.119572) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.67398 ± 0.0226605 (W 0.0117105) | 7.26601 ± 0.0681609 (W 0.124933) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.37001 ± 0.0135364 (W 0.0101519) | 6.81633 ± 0.0492359 (W 0.0446998) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.46461 ± 0.00679715 (W 0.0825107) | 4.05499 ± 0.0564638 (W 0.0894566) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.42118 ± 0.036682 (W 0.00863705) | 7.1846 ± 0.0296209 (W 0.0838495) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.42454 ± 0.00720127 (W 0.0157804) | 7.31749 ± 0.415497 (W 0.114466) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 5.66886 ± 0.13162 (W 0.0896498) | 15.3711 ± 0.115182 (W 0.101396) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.098667 ± 0.000145717 (W 0.000593324) | 0.407647 ± 0.0377217 (W 0.0509811) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.119836 ± 0.00138735 (W 0.000795939) | 0.257202 ± 0.0180868 (W 0.0113389) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.090637 ± 0.000704438 (W 0.000556809) | 0.363579 ± 0.00879358 (W 0.0323786) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.114196 ± 0.000457286 (W 0.000791563) | 0.232783 ± 0.0135051 (W 0.0181546) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.336299 ± 0.00794794 (W 0.00254209) | 1.21468 ± 0.111716 (W 0.0952616) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.463705 ± 0.00202793 (W 0.00178895) | 1.1308 ± 0.0168691 (W 0.0254863) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.32225 ± 0.00202037 (W 0.00198568) | 1.23972 ± 0.106794 (W 0.0469355) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.523024 ± 0.164023 (W 0.00384484) | 1.05239 ± 0.0247084 (W 0.0182869) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.055048 ± 0.00376293 (W 0.000506591) | 0.066368 ± 0.00427239 (W 0.00426996) | 0.074897 ± 0.00605729 (W 0.000208263) | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.71 of the difference) | 🔵 colmat 1.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1536/b1` | 0.089297 ± 0.000404574 (W 0.000471471) | 0.100417 ± 0.0151294 (W 0.0020355) | 0.162305 ± 0.00178291 (W 0.00242952) | · | 🔵 colmat 1.82× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.008389 ± 4.41626e-05 (W 0.000104668) | 0.00817 ± 4.04145e-05 (W 4.40148e-05) | 0.0057 ± 3e-05 (W 2.61572e-05) | · | 🔴 colmat 1.47× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00853 ± 7.76745e-05 (W 6.44383e-05) | 0.00832 ± 6.55744e-05 (W 5.09038e-05) | 0.005789 ± 2.0502e-05 (W 1.63156e-05) | · | 🔴 colmat 1.47× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.021989 ± 0.000164418 (W 9.80469e-05) | 0.031979 ± 0.000524214 (W 0.000271256) | 0.0216 ± 5.25389e-05 (W 0.000136119) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `triangular_solve/n513/b1` | 0.02112 ± 6.02522e-05 (W 0.00019584) | 0.024769 ± 0.000595114 (W 0.000600954) | 0.021359 ± 0.00022723 (W 0.000173067) | 🔵 colmat 1.17× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.98713 ± 6.59475 (W 0.00678713) | 27.4865 ± 2.89535 (W 1.72007) | - | 🔵 colmat 9.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 5.26999 ± 0.0708223 (W 0.0122482) | 18.0334 ± 1.71201 (W 0.306926) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 7.40151 ± 0.0709225 (W 0.0391608) | 62.4054 ± 0.140922 (W 1.57151) | - | 🔵 colmat 8.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 13.2928 ± 0.0830959 (W 0.20561) | 39.2089 ± 0.132497 (W 0.904681) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.235002 ± 0.00244808 (W 0.00283203) | 0.745886 ± 0.0260467 (W 0.00929919) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.310601 ± 0.00382108 (W 0.00217471) | 0.500804 ± 0.0132164 (W 0.00977637) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.266602 ± 0.000214516 (W 0.0022026) | 0.768676 ± 0.0248525 (W 0.0250732) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.488744 ± 0.00454536 (W 0.00574323) | 0.517673 ± 0.0196372 (W 0.0109892) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.885932 ± 0.00872359 (W 0.00679293) | 3.21679 ± 0.108565 (W 0.0480615) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.97293 ± 0.00739074 (W 0.0594604) | 2.525 ± 0.0261509 (W 0.0598659) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.941031 ± 0.00344238 (W 0.00236199) | 3.24708 ± 0.0239557 (W 0.0557578) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.98368 ± 0.0243533 (W 0.00488022) | 2.30241 ± 0.028256 (W 0.0672395) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 5.4626 ± 0.019033 (W 0.368151) | 61.7727 ± 0.128689 (W 2.03053) | - | 🔵 colmat 11.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 11.7457 ± 0.238754 (W 0.72198) | 149.812 ± 1.3577 (W 2.63952) | - | 🔵 colmat 12.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.474755 ± 0.000429302 (W 0.0020906) | 2.81358 ± 0.0280302 (W 0.0297928) | - | 🔵 colmat 5.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.496255 ± 0.00188266 (W 0.00267284) | 2.89463 ± 0.0471985 (W 0.0219362) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.54665 ± 0.00223318 (W 0.003224) | 10.0193 ± 0.369892 (W 1.25963) | - | 🔵 colmat 6.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n513/b1` | 1.6173 ± 0.000686491 (W 0.00251261) | 8.77039 ± 0.0642749 (W 0.870175) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 8.98508 ± 0.61887 (W 0.0370763) | 73.9456 ± 1.08326 (W 2.55325) | - | 🔵 colmat 8.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 15.2552 ± 0.0400712 (W 0.0560468) | 41.8913 ± 0.526649 (W 2.85577) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 23.0091 ± 0.535851 (W 0.228216) | 179.588 ± 0.732133 (W 2.23575) | - | 🔵 colmat 7.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 38.9109 ± 0.258362 (W 0.224083) | 102.481 ± 2.90164 (W 3.52842) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.63459 ± 0.00260901 (W 0.00324678) | 3.23771 ± 0.0271523 (W 0.0128238) | - | 🔵 colmat 5.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 1.01686 ± 0.00216917 (W 0.00439106) | 2.99679 ± 0.336878 (W 0.249984) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 0.663819 ± 0.0068269 (W 0.00384851) | 3.36962 ± 0.0193094 (W 0.0306868) | - | 🔵 colmat 5.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 1.03835 ± 0.00181486 (W 0.00204618) | 3.07561 ± 0.211263 (W 0.163421) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 2.14973 ± 0.00157185 (W 0.153132) | 12.7289 ± 0.125096 (W 0.13025) | - | 🔵 colmat 5.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 3.63348 ± 0.0117351 (W 0.0157068) | 9.56537 ± 0.560151 (W 0.116559) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 2.19922 ± 0.00950427 (W 0.00703355) | 11.0245 ± 0.154731 (W 0.896186) | - | 🔵 colmat 5.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 3.7309 ± 0.153424 (W 0.553717) | 8.01746 ± 0.0682722 (W 0.110477) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 77.9552 ± 1.44149 (W 1.61445) | 126.508 ± 5.74296 (W 1.90388) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 76.081 ± 1.01825 (W 1.96633) | 128.861 ± 2.43406 (W 2.14603) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 202.912 ± 0.629688 (W 2.3521) | 293.576 ± 2.79459 (W 1.78156) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 209.263 ± 4.38623 (W 3.09213) | 303.83 ± 3.09168 (W 1.39541) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.96915 ± 0.0129487 (W 0.00767617) | 8.04525 ± 0.00984913 (W 0.00770143) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.96545 ± 0.00432294 (W 0.00677043) | 8.32188 ± 0.123431 (W 0.0654892) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.09595 ± 0.00504284 (W 0.00866575) | 6.57091 ± 0.0281398 (W 0.0253229) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 3.09506 ± 0.00676193 (W 0.00563322) | 6.59125 ± 0.0326226 (W 0.0316985) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 12.8205 ± 0.122123 (W 0.0469406) | 31.929 ± 0.730143 (W 0.3) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 12.7447 ± 0.0450609 (W 0.0195385) | 32.5881 ± 0.421386 (W 0.23056) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 13.1559 ± 0.0573099 (W 0.396508) | 23.6082 ± 0.531954 (W 0.737241) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 13.1027 ± 0.0262661 (W 0.0187454) | 23.2582 ± 0.341248 (W 0.126613) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 94.4225 ± 1.00716 (W 1.77582) | 169.364 ± 0.32059 (W 2.28219) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 108.945 ± 0.85265 (W 1.22564) | 185.684 ± 1.99901 (W 4.81295) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 254.34 ± 3.21674 (W 1.1503) | 397.787 ± 3.90994 (W 1.13515) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 287.309 ± 0.667173 (W 2.35055) | 428.02 ± 4.28043 (W 3.47521) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.43839 ± 0.0117286 (W 0.0085426) | 10.5554 ± 0.0134809 (W 0.124407) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.4505 ± 0.0044849 (W 0.00755035) | 11.0456 ± 0.0296588 (W 0.211592) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.58431 ± 0.0154708 (W 0.00937259) | 8.65595 ± 0.0772073 (W 0.0677181) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.58939 ± 0.0228147 (W 0.00953681) | 8.73868 ± 0.0849539 (W 0.127685) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 17.433 ± 0.0474232 (W 0.109056) | 42.6568 ± 0.514643 (W 0.979263) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 17.7029 ± 0.28655 (W 0.614956) | 42.8651 ± 0.617389 (W 1.10922) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 17.7139 ± 0.0858526 (W 0.0526251) | 31.5099 ± 0.0839868 (W 0.796866) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 17.9303 ± 0.0770702 (W 0.380667) | 32.4959 ± 0.440831 (W 1.8284) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 21.2536 ± 0.286032 (W 1.11059) | 71.7681 ± 0.774829 (W 2.52869) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 24.6917 ± 0.291385 (W 0.893326) | 72.5528 ± 0.214497 (W 0.884699) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 50.8089 ± 0.523872 (W 2.16894) | 161.999 ± 0.406908 (W 2.06727) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 59.2363 ± 0.508498 (W 1.82558) | 171.459 ± 1.19971 (W 1.54276) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.49605 ± 0.0054105 (W 0.00517945) | 5.38676 ± 0.113929 (W 0.154527) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.5065 ± 0.00211532 (W 0.00567287) | 5.43651 ± 0.124687 (W 0.180471) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.48808 ± 0.010817 (W 0.00540808) | 5.32725 ± 0.0761717 (W 0.281033) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.51499 ± 0.0112422 (W 0.00392773) | 5.29732 ± 0.0217046 (W 0.0753016) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 5.40025 ± 0.0210264 (W 0.0118368) | 18.8983 ± 0.13311 (W 0.271567) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 5.45615 ± 0.0307219 (W 0.0130247) | 19.1576 ± 0.19438 (W 0.687002) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 5.7411 ± 0.0240161 (W 0.0159632) | 18.3364 ± 0.0526311 (W 0.0681372) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 5.80502 ± 0.0230822 (W 0.223357) | 18.6088 ± 0.160827 (W 0.0984263) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.08708 ± 0.00215624 (W 0.00975775) | 9.18541 ± 0.0366498 (W 0.0551306) | 3.51196 ± 0.013011 (W 0.0192893) | 🔵 colmat 2.98× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 7.10241 ± 0.0361923 (W 0.014999) | 10.2654 ± 0.139068 (W 0.24564) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 7.37991 ± 0.258186 (W 0.0372321) | 18.4233 ± 0.0350118 (W 1.06476) | 7.15768 ± 0.148647 (W 0.107656) | 🔵 colmat 2.50× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n1536/b1 [api-inclusive]` | 17.2161 ± 0.209771 (W 0.120474) | 22.909 ± 0.383242 (W 1.56784) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.193774 ± 0.00176398 (W 0.0013426) | 0.472735 ± 0.046468 (W 0.0380239) | 0.270482 ± 0.005054 (W 0.00431742) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.435896 ± 0.00327564 (W 0.00285885) | 0.543213 ± 0.0125718 (W 0.0318335) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.201093 ± 0.000376227 (W 0.00186532) | 0.470715 ± 0.0259822 (W 0.0164531) | 0.269701 ± 0.00387985 (W 0.00417478) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.436197 ± 0.00407649 (W 0.00273647) | 0.562883 ± 0.0117843 (W 0.0148086) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.776386 ± 0.00518788 (W 0.0055317) | 2.06265 ± 0.0518416 (W 0.0827556) | 0.879602 ± 0.00983047 (W 0.011411) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.81838 ± 0.00793717 (W 0.00538885) | 2.88063 ± 0.0544114 (W 0.0672391) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.826834 ± 0.00504831 (W 0.00480125) | 2.18224 ± 0.0346771 (W 0.093392) | 0.921961 ± 0.101709 (W 0.0103277) | 🔵 colmat 2.64× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n513/b1 [api-inclusive]` | 1.8187 ± 0.0100439 (W 0.0651055) | 2.39387 ± 0.0269267 (W 0.0841642) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.6523 ± 0.402185 (W 0.066789) | 37.9669 ± 0.683018 (W 1.3815) | 549.989 ± 0.565889 (W 0.193058) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 40.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 16.0799 ± 0.0933058 (W 0.817742) | 36.5076 ± 0.0474875 (W 1.21402) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 34.0238 ± 0.175987 (W 1.23176) | 85.4375 ± 0.803633 (W 1.96517) | 1839.8 ± 2.90843 (W 0.628339) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 54.07× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 40.0333 ± 0.103894 (W 1.09165) | 83.471 ± 0.764252 (W 2.68748) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.722098 ± 0.00316418 (W 0.00266118) | 1.30826 ± 0.0024855 (W 0.00268403) | 8.21998 ± 0.00400559 (W 0.0109634) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 11.38× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.884431 ± 0.00414943 (W 0.0021273) | 1.74076 ± 0.00647934 (W 0.00620548) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.724487 ± 0.00413713 (W 0.00222285) | 1.32515 ± 0.00537801 (W 0.00265974) | 8.40195 ± 0.00360095 (W 0.010873) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 11.60× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.898422 ± 0.00675798 (W 0.00219955) | 1.25135 ± 0.00518944 (W 0.00272305) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.31808 ± 0.00825913 (W 0.00545896) | 7.21223 ± 0.0245233 (W 0.207833) | 66.6213 ± 0.00156661 (W 0.0773356) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 20.08× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.04935 ± 0.0363164 (W 0.0117218) | 10.5942 ± 0.114091 (W 0.11503) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.34916 ± 0.00599817 (W 0.011488) | 7.23667 ± 0.0514404 (W 0.0500103) | 67.5504 ± 0.0269782 (W 0.0662068) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 20.17× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.14278 ± 0.0191174 (W 0.013628) | 6.63303 ± 0.231846 (W 0.134692) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.13628 ± 0.00364367 (W 0.00521825) | 2.68026 ± 0.0170371 (W 0.0536578) | 1.60722 ± 0.0583251 (W 0.0673977) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.02421 ± 0.00301509 (W 0.216626) | 3.30795 ± 0.0338243 (W 0.123464) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 2.63411 ± 0.061568 (W 0.0124737) | 4.90352 ± 0.0558938 (W 0.0925902) | 4.74787 ± 0.137963 (W 0.207251) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 4.64993 ± 0.0584688 (W 0.0101256) | 6.32946 ± 0.0525711 (W 0.11724) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.089777 ± 0.000412432 (W 0.000600796) | 0.202094 ± 0.0102973 (W 0.00866796) | 0.286461 ± 0.0183819 (W 0.0248144) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.119546 ± 0.00124034 (W 0.00136988) | 0.261622 ± 0.0080609 (W 0.0153331) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.084558 ± 0.0001455 (W 0.000863375) | 0.184714 ± 0.00222855 (W 0.00960578) | 0.284261 ± 0.0195872 (W 0.017443) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.114126 ± 0.000906808 (W 0.000745602) | 0.237052 ± 0.00697185 (W 0.011716) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.29777 ± 0.00299825 (W 0.00269437) | 0.860453 ± 0.00792421 (W 0.0222994) | 0.817925 ± 0.0364634 (W 0.0822764) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.457675 ± 0.00216567 (W 0.00167454) | 1.09454 ± 0.037449 (W 0.0250773) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.30445 ± 0.000805316 (W 0.00219706) | 0.876033 ± 0.00186548 (W 0.0180559) | 0.858943 ± 0.0666131 (W 0.0706237) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.434947 ± 0.00150976 (W 0.00297966) | 1.03692 ± 0.00690388 (W 0.0250341) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.067167 ± 0.000587759 (W 0.00167953) | 0.077647 ± 0.00179567 (W 0.000727763) | 0.087598 ± 0.00043542 (W 0.000926941) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.120946 ± 0.00281952 (W 0.00111831) | 0.127435 ± 0.00199418 (W 0.00131784) | 0.160395 ± 0.0230271 (W 0.00103609) | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.86 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00918 ± 2.08167e-05 (W 0.00011607) | 0.00908 ± 1.70392e-05 (W 4.53244e-05) | 0.00551 ± 2e-05 (W 2.73532e-05) | · | 🔴 colmat 1.67× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00931 ± 2.46374e-05 (W 7.40149e-05) | 0.00916 ± 0.000119304 (W 6.74181e-05) | 0.00553 ± 1.52753e-05 (W 3.14038e-05) | · | 🔴 colmat 1.68× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.025999 ± 0.00123977 (W 0.000206132) | 0.034329 ± 0.00169665 (W 0.000208327) | 0.022929 ± 0.000206907 (W 0.000257072) | 🔵 colmat 1.32× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n513/b1` | 0.024289 ± 0.000508363 (W 0.000430952) | 0.02916 ± 0.000536936 (W 0.0004169) | 0.02128 ± 0.00070283 (W 0.00018842) | 🔵 colmat 1.20× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.61539 ± 0.0577501 (W 0.0101812) | 8.44892 ± 0.449393 (W 0.15765) | 3.39846 ± 0.00657089 (W 0.0139716) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 3.98614 ± 0.076688 (W 0.0816347) | 9.95388 ± 0.337215 (W 0.167521) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 6.40422 ± 0.0663623 (W 0.0794997) | 16.7902 ± 0.0979951 (W 1.15076) | 7.0277 ± 0.042266 (W 0.088549) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 9.58385 ± 0.377045 (W 0.0669474) | 21.3606 ± 0.170022 (W 0.228194) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.196084 ± 0.00162927 (W 0.00255554) | 0.401598 ± 0.0034305 (W 0.0201625) | 0.262612 ± 0.00169631 (W 0.00283012) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.436887 ± 0.00441181 (W 0.0104635) | 0.499314 ± 0.0466985 (W 0.022953) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.200814 ± 0.00103387 (W 0.00179543) | 0.431627 ± 0.00995531 (W 0.0131676) | 0.268271 ± 0.00132224 (W 0.004116) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.434506 ± 0.00203706 (W 0.00201862) | 0.516183 ± 0.0248627 (W 0.0177891) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.727137 ± 0.00510664 (W 0.00322084) | 1.92506 ± 0.0684693 (W 0.0592817) | 0.888462 ± 0.0126107 (W 0.00662314) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.74723 ± 0.00610751 (W 0.00543432) | 2.49941 ± 0.0427263 (W 0.0473658) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.753746 ± 0.00295391 (W 0.00305084) | 2.00474 ± 0.0197801 (W 0.0649464) | 0.904692 ± 0.00828069 (W 0.00648372) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 1.73874 ± 0.00778856 (W 0.00439613) | 2.2362 ± 0.072546 (W 0.0926228) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.80332 ± 0.140825 (W 0.0929886) | 18.9662 ± 0.173507 (W 1.57478) | 5.72921 ± 0.237017 (W 0.449145) | 🔵 colmat 3.95× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n1536/b1` | 10.7834 ± 0.0307966 (W 0.0852229) | 47.5266 ± 0.599214 (W 1.76741) | 14.037 ± 0.176559 (W 0.314852) | 🔵 colmat 4.41× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.409387 ± 0.00184868 (W 0.00203854) | 2.31777 ± 0.197291 (W 0.720402) | 0.353379 ± 0.00375891 (W 0.00602645) | 🔵 colmat 5.66× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n257/b1` | 0.422867 ± 0.000936641 (W 0.00213533) | 2.15088 ± 0.0414107 (W 0.0213046) | 0.363258 ± 0.00279112 (W 0.00421192) | 🔵 colmat 5.09× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 1.33194 ± 0.00578555 (W 0.00340596) | 5.74261 ± 0.0221919 (W 0.0638393) | 1.49722 ± 0.0100347 (W 0.00987897) | 🔵 colmat 4.31× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 1.3985 ± 0.00721253 (W 0.00342741) | 5.06433 ± 0.0719891 (W 0.123434) | 1.52122 ± 0.011804 (W 0.00897006) | 🔵 colmat 3.62× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 7.70876 ± 0.0709753 (W 0.0124842) | 30.4803 ± 0.705637 (W 1.05962) | 12.4418 ± 0.153201 (W 0.499702) | 🔵 colmat 3.95× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |
| `qr/n1024/b1 [api-inclusive]` | 13.9141 ± 0.54287 (W 0.0990911) | 34.0632 ± 0.164686 (W 3.33073) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 18.7936 ± 0.140596 (W 1.43333) | 75.6941 ± 1.37771 (W 2.46829) | 31.2011 ± 0.138316 (W 0.61818) | 🔵 colmat 4.03× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 35.4293 ± 0.688332 (W 0.555035) | 87.1742 ± 2.58331 (W 5.87865) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.561163 ± 0.00328723 (W 0.00235829) | 2.56641 ± 0.0579679 (W 0.0211494) | 0.598701 ± 0.00324501 (W 0.00262788) | 🔵 colmat 4.57× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.980739 ± 0.00224014 (W 0.00454469) | 3.26793 ± 0.510409 (W 0.430272) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 0.573672 ± 0.00172396 (W 0.00285968) | 2.64535 ± 0.311891 (W 0.242452) | 0.62155 ± 0.00238552 (W 0.00494751) | 🔵 colmat 4.61× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n257/b1 [api-inclusive]` | 0.994348 ± 0.00423388 (W 0.00571827) | 3.11065 ± 0.110193 (W 0.0344505) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 1.85721 ± 0.00866165 (W 0.00473013) | 8.58981 ± 0.418772 (W 0.165487) | 2.57436 ± 0.0226851 (W 0.0127572) | 🔵 colmat 4.63× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n511/b1 [api-inclusive]` | 3.44181 ± 0.0143606 (W 0.0142558) | 9.25417 ± 0.535012 (W 0.0691756) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 1.92444 ± 0.038018 (W 0.0472995) | 7.63294 ± 0.0931621 (W 0.861733) | 2.68333 ± 0.0116627 (W 0.0136154) | 🔵 colmat 3.97× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.45548 ± 0.0143584 (W 0.0140062) | 8.06582 ± 0.0727182 (W 0.341955) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 67.6924 ± 0.56823 (W 1.43221) | 118.71 ± 1.61725 (W 1.88649) | 64.3726 ± 2.26324 (W 2.32963) | 🔵 colmat 1.75× faster than `faer` | · | `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 68.0422 ± 0.0743149 (W 2.04544) | 120.483 ± 1.32088 (W 1.95152) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 184.771 ± 0.573816 (W 2.65266) | 273.548 ± 0.618013 (W 1.98695) | 154.883 ± 2.93418 (W 2.79939) | 🔵 colmat 1.48× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 188.581 ± 1.5058 (W 3.22867) | 283.773 ± 5.31782 (W 3.03025) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.96422 ± 0.00312537 (W 0.00674935) | 8.06337 ± 0.0122941 (W 0.0328887) | 3.58883 ± 0.028693 (W 0.0324645) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.95355 ± 0.00978425 (W 0.00772604) | 8.12659 ± 0.0157772 (W 0.0133932) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.09953 ± 0.00476238 (W 0.00918238) | 6.77492 ± 0.14605 (W 0.236179) | 3.66675 ± 0.0244616 (W 0.00786115) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 3.10915 ± 0.00996273 (W 0.0114796) | 6.56334 ± 0.0599218 (W 0.0157553) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 12.8365 ± 0.385283 (W 0.415935) | 31.8492 ± 0.353643 (W 0.347258) | 12.1424 ± 0.106885 (W 0.848388) | 🔵 colmat 2.48× faster than `faer` | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `svd_values/n511/b1 [api-inclusive]` | 12.6463 ± 0.033229 (W 0.0166838) | 32.9717 ± 0.33884 (W 0.244188) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 13.0804 ± 0.0580602 (W 0.613757) | 22.6595 ± 0.392044 (W 0.652527) | 12.4072 ± 0.0705727 (W 0.841719) | 🔵 colmat 1.73× faster than `faer` | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  |
| `svd_values/n513/b1 [api-inclusive]` | 13.1297 ± 0.0336276 (W 0.0133893) | 23.2711 ± 0.138574 (W 1.18564) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 87.7993 ± 0.464889 (W 1.782) | 166.492 ± 1.83066 (W 2.18653) | 153.935 ± 3.68612 (W 2.86579) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 100.363 ± 0.180946 (W 1.29265) | 177.164 ± 1.47253 (W 2.97399) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 230.5 ± 3.48793 (W 1.12303) | 377.579 ± 1.48629 (W 2.54348) | 360.142 ± 1.11432 (W 5.98322) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 265.257 ± 0.419903 (W 1.42786) | 408.023 ± 2.39379 (W 3.63887) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.44104 ± 0.0112294 (W 0.00650171) | 10.5725 ± 0.0241453 (W 0.256606) | 7.33929 ± 0.00865444 (W 0.0352342) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.45503 ± 0.00298995 (W 0.018132) | 11.0719 ± 0.216125 (W 0.129102) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.57336 ± 0.00293073 (W 0.03277) | 8.69991 ± 0.0471005 (W 0.269713) | 7.53442 ± 3.72016 (W 0.0334961) | 🔵 colmat 1.90× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n257/b1 [api-inclusive]` | 4.59388 ± 0.122243 (W 0.0297835) | 8.80975 ± 0.0244402 (W 0.0695743) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 17.4002 ± 0.0594517 (W 0.0738768) | 42.7759 ± 0.673097 (W 0.614986) | 25.1734 ± 0.124569 (W 1.13681) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 17.4419 ± 0.0201419 (W 0.0330907) | 42.3705 ± 0.461406 (W 1.08892) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 17.7113 ± 0.0682107 (W 0.0827004) | 30.964 ± 0.145208 (W 0.634219) | 25.6623 ± 0.0485672 (W 0.583322) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 17.861 ± 0.0520131 (W 0.512718) | 31.8219 ± 0.2278 (W 0.440008) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 19.8961 ± 0.0273665 (W 0.082836) | 68.8782 ± 0.500803 (W 1.04636) | 57.8207 ± 0.212536 (W 1.8999) | 🔵 colmat 3.46× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 24.1585 ± 0.0678499 (W 0.128235) | 69.9186 ± 1.10568 (W 1.06224) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 47.8316 ± 0.0821308 (W 2.19481) | 153.509 ± 0.849666 (W 1.63434) | 141.784 ± 2.49907 (W 2.81906) | 🔵 colmat 3.21× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 57.9069 ± 0.745707 (W 1.3029) | 162.891 ± 1.61618 (W 2.70935) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.48801 ± 0.00688001 (W 0.00463129) | 5.42453 ± 0.0644367 (W 0.144082) | 3.34335 ± 0.0909796 (W 0.0139824) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n255/b1 [api-inclusive]` | 1.49861 ± 0.00754435 (W 0.00290245) | 5.39135 ± 0.130844 (W 0.107308) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.49402 ± 0.0107304 (W 0.00388408) | 5.25588 ± 0.0370562 (W 0.068689) | 3.34016 ± 0.0673625 (W 0.0145524) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.50564 ± 0.00965274 (W 0.00480773) | 5.25205 ± 0.027992 (W 0.0282811) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 5.40416 ± 0.0167165 (W 0.0117569) | 18.7756 ± 0.0749315 (W 0.191177) | 10.558 ± 0.018332 (W 0.392049) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 5.46816 ± 0.110661 (W 0.0150511) | 19.5026 ± 0.247387 (W 0.612533) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 5.426 ± 0.622466 (W 0.037203) | 18.3155 ± 0.0734264 (W 0.12142) | 10.6852 ± 0.0192997 (W 1.76522) | 🔵 colmat 3.38× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n513/b1 [api-inclusive]` | 5.47585 ± 0.0638505 (W 0.00799525) | 18.5339 ± 0.0853987 (W 0.198313) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.67538 ± 0.158846 (W 0.0239724) | 35.7212 ± 0.142044 (W 1.11354) | - | 🔵 colmat 4.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 17.0306 ± 0.574767 (W 0.179139) | 23.1606 ± 3.37562 (W 0.527941) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 24.2541 ± 0.300119 (W 0.195398) | 78.1338 ± 0.830288 (W 1.4397) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 40.4939 ± 0.393703 (W 0.390547) | 73.0724 ± 3.59908 (W 0.320963) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.592981 ± 0.00090529 (W 0.00667838) | 1.01261 ± 0.0197717 (W 0.0414926) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 1.01219 ± 0.00927727 (W 0.00350448) | 1.05184 ± 0.106096 (W 0.0413553) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.549573 ± 0.00206356 (W 0.0024362) | 0.96342 ± 0.0103122 (W 0.0506696) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 1.00687 ± 0.00797263 (W 0.00325579) | 0.903991 ± 0.0242638 (W 0.0248823) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 2.07667 ± 0.152191 (W 0.0747297) | 4.1647 ± 0.0481273 (W 0.0328114) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 3.9211 ± 0.023808 (W 0.00984858) | 4.23131 ± 0.0788164 (W 0.0872592) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.14105 ± 0.00545917 (W 0.0122099) | 4.21561 ± 0.126383 (W 0.125148) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 3.88777 ± 0.0276642 (W 0.0066579) | 3.88243 ± 0.0904148 (W 0.0698805) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 25.0548 ± 0.117146 (W 1.39077) | 58.5305 ± 0.183339 (W 0.499525) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 32.4141 ± 0.0669011 (W 0.822146) | 59.3067 ± 7.61431 (W 1.12477) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 70.1892 ± 1.19426 (W 1.69195) | 141.45 ± 3.28135 (W 2.08689) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 81.4041 ± 0.946025 (W 1.59671) | 163.873 ± 3.52462 (W 3.39607) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.16259 ± 0.0050301 (W 0.077484) | 2.86162 ± 0.0312107 (W 0.00540956) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.50139 ± 0.00489905 (W 0.00275231) | 3.87417 ± 0.0156229 (W 0.00441377) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.20833 ± 0.00273887 (W 0.00400418) | 2.89799 ± 0.00553097 (W 0.00697745) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.55364 ± 0.00429325 (W 0.0042723) | 2.89737 ± 0.0154727 (W 0.0025979) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 5.86192 ± 0.0291525 (W 0.0882855) | 12.1661 ± 0.0770439 (W 0.0746025) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 7.12619 ± 0.0640408 (W 0.0190911) | 15.8812 ± 0.0368423 (W 0.175333) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.09613 ± 0.0557482 (W 0.0147425) | 12.362 ± 0.0613779 (W 0.0612967) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 7.56575 ± 0.0794405 (W 0.0143014) | 12.2014 ± 0.0803485 (W 0.165175) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.34914 ± 0.160519 (W 0.383067) | 6.41417 ± 0.136727 (W 0.098993) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 5.14268 ± 0.154478 (W 0.351457) | 9.02199 ± 2.27719 (W 0.134926) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 7.31039 ± 0.0339166 (W 0.0296778) | 13.0935 ± 0.0552219 (W 0.205649) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 20.1624 ± 0.110096 (W 0.207837) | 34.0649 ± 0.88838 (W 0.447102) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.250673 ± 0.00114733 (W 0.00132412) | 0.765786 ± 0.0293603 (W 0.0852112) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.297421 ± 0.0015322 (W 0.00111055) | 0.482635 ± 0.0142963 (W 0.016518) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.233373 ± 0.00138739 (W 0.00187461) | 0.824934 ± 0.101184 (W 0.120421) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.285641 ± 0.000300888 (W 0.00221926) | 0.475435 ± 0.014869 (W 0.0124026) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.766036 ± 0.000990152 (W 0.00183095) | 2.36149 ± 0.150906 (W 0.359155) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.16855 ± 0.00199496 (W 0.00272566) | 1.77345 ± 0.0678074 (W 0.041467) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.730777 ± 0.00629023 (W 0.00317731) | 2.43227 ± 0.0713641 (W 0.337232) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.26385 ± 0.0124469 (W 0.0393309) | 1.62216 ± 0.0247509 (W 0.0154408) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.092837 ± 0.00336476 (W 0.000780878) | 0.112077 ± 0.00224232 (W 0.00200275) | 0.248202 ± 0.000439928 (W 0.000963825) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.151965 ± 0.00211889 (W 0.00305852) | 0.207414 ± 0.0140591 (W 0.0021316) | 0.600061 ± 0.00546468 (W 0.00557457) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 3.95× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01455 ± 8.56174e-05 (W 5.98189e-05) | 0.01616 ± 0.000520141 (W 8.80415e-05) | 0.017409 ± 0.000295145 (W 9.35591e-05) | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.014129 ± 0.000123843 (W 8.44825e-05) | 0.01531 ± 0.000108167 (W 6.34216e-05) | 0.017429 ± 3.25115e-05 (W 6.15817e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.035749 ± 9.29157e-05 (W 0.000146244) | 0.060968 ± 0.000362905 (W 0.00152603) | 0.063818 ± 7.93725e-05 (W 0.00117763) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.034779 ± 0.000499633 (W 0.000209526) | 0.041739 ± 0.000523195 (W 0.00141305) | 0.064378 ± 7.2111e-05 (W 0.000125976) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 7.24073 ± 0.567855 (W 0.0222431) | 31.1108 ± 0.238309 (W 0.567165) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 12.1389 ± 0.0852066 (W 0.0959472) | 25.6978 ± 2.10634 (W 0.331606) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 23.3023 ± 0.207832 (W 0.858219) | 71.1307 ± 0.602595 (W 1.96191) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 39.7186 ± 0.506086 (W 0.346469) | 69.4825 ± 3.28242 (W 1.51312) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.470895 ± 0.00229634 (W 0.00322358) | 0.95457 ± 0.0123914 (W 0.0857683) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.998309 ± 0.0079089 (W 0.00325284) | 0.865402 ± 0.0222006 (W 0.0308131) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.535203 ± 0.00474387 (W 0.00355317) | 0.912732 ± 0.0339145 (W 0.0419885) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.988368 ± 0.00562955 (W 0.0065416) | 0.865192 ± 0.0305471 (W 0.0303722) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 1.7241 ± 0.0541542 (W 0.00335919) | 3.99202 ± 0.00786476 (W 0.0749643) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 3.57616 ± 0.0247772 (W 0.00536328) | 3.74815 ± 0.0162516 (W 0.0243227) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.90159 ± 0.0482881 (W 0.00804919) | 4.02361 ± 0.0579484 (W 0.0686797) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.6634 ± 0.00728154 (W 0.0125431) | 5.31714 ± 0.0511334 (W 0.0713972) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 10.696 ± 0.0266678 (W 0.166353) | 72.1841 ± 2.70527 (W 1.5852) | - | 🔵 colmat 6.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n1536/b1` | 31.2093 ± 0.220254 (W 1.14833) | 163.655 ± 3.04379 (W 2.00287) | - | 🔵 colmat 5.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 1.02153 ± 0.00303029 (W 0.00301308) | 3.34639 ± 0.022573 (W 0.0298077) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 1.03848 ± 0.00405009 (W 0.00421367) | 3.40833 ± 0.0547913 (W 0.0314966) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 3.14322 ± 0.0114525 (W 0.0289631) | 11.9798 ± 0.0941956 (W 0.259634) | - | 🔵 colmat 3.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 3.12019 ± 0.00346513 (W 0.00434855) | 12.0183 ± 0.220289 (W 0.701394) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 20.1726 ± 0.169484 (W 1.05062) | 94.6604 ± 2.30508 (W 2.33303) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 35.0933 ± 0.489776 (W 0.474647) | 79.9534 ± 31.9524 (W 4.13652) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 59.5819 ± 1.50522 (W 1.40737) | 220.964 ± 2.81517 (W 1.68561) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 83.1006 ± 1.74105 (W 1.27934) | 183.862 ± 2.9743 (W 1.94121) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.38482 ± 0.0772629 (W 0.00434061) | 4.26431 ± 0.0725786 (W 0.042484) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n255/b1 [api-inclusive]` | 2.09584 ± 0.0094411 (W 0.0338885) | 4.37747 ± 0.0444643 (W 0.0577065) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.40476 ± 0.0419799 (W 0.00596327) | 4.42325 ± 0.0642476 (W 0.716547) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1 [api-inclusive]` | 2.1128 ± 0.0052103 (W 0.00859189) | 4.38077 ± 0.0960877 (W 0.0460654) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 4.60404 ± 0.00441096 (W 0.00886041) | 16.7517 ± 0.143486 (W 1.14282) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 7.30597 ± 0.00946484 (W 0.0227204) | 13.8068 ± 1.54088 (W 0.299361) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.54294 ± 0.0172788 (W 0.0147506) | 17.2637 ± 0.0845111 (W 1.03293) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 7.39091 ± 0.0368441 (W 0.0195681) | 13.0607 ± 0.293412 (W 0.226933) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 110.641 ± 3.73074 (W 1.83349) | 167.348 ± 4.83625 (W 2.32943) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 110.754 ± 0.880858 (W 1.48454) | 156.388 ± 5.44404 (W 3.41786) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 317.299 ± 2.76822 (W 2.7542) | 386.136 ± 4.98305 (W 1.48228) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 329.568 ± 2.65397 (W 2.18214) | 399.214 ± 3.2012 (W 2.86854) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.44677 ± 0.0290921 (W 0.0673058) | 12.9997 ± 0.105054 (W 0.0193145) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 4.4619 ± 0.00440682 (W 0.00967343) | 13.2459 ± 0.0615173 (W 0.12157) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.71286 ± 0.0923097 (W 0.0906538) | 10.8146 ± 0.0492017 (W 0.0396426) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 4.60131 ± 0.0189776 (W 0.0106666) | 10.8365 ± 0.0764056 (W 0.0696064) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 21.715 ± 44.7781 (W 0.688515) | 39.8069 ± 1.04869 (W 1.74119) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n511/b1 [api-inclusive]` | 21.5642 ± 10.6495 (W 0.601621) | 39.6815 ± 0.578133 (W 0.915932) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n513/b1` | 21.79 ± 0.0996388 (W 0.143535) | 31.4741 ± 0.0878837 (W 0.507398) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 21.81 ± 0.146349 (W 0.510363) | 31.7451 ± 0.296877 (W 0.467201) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 147.02 ± 1.21543 (W 2.08396) | 230.176 ± 1.79039 (W 1.3249) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 175.675 ± 0.611985 (W 1.90444) | 255.853 ± 2.33244 (W 2.52326) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 413.525 ± 2.00832 (W 4.51134) | 559.602 ± 3.50184 (W 2.05523) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 471.837 ± 1.10786 (W 3.069) | 617.542 ± 5.28407 (W 4.75898) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.56382 ± 0.0112996 (W 0.0673131) | 16.6751 ± 0.127451 (W 0.116049) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 6.59927 ± 0.011318 (W 0.0143115) | 17.0268 ± 0.033636 (W 0.803203) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.68129 ± 0.172941 (W 0.0452699) | 14.1085 ± 0.104318 (W 0.679201) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 6.7296 ± 0.0519141 (W 0.0289962) | 14.0124 ± 0.0770788 (W 0.128312) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 29.3344 ± 0.0407831 (W 0.0674357) | 54.6528 ± 0.132368 (W 0.513687) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 29.3503 ± 0.126542 (W 0.0688005) | 55.4492 ± 0.566625 (W 1.24947) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 29.5419 ± 0.127351 (W 1.20023) | 45.8949 ± 0.273249 (W 1.13441) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 29.6461 ± 0.177692 (W 1.53648) | 47.3215 ± 0.807315 (W 1.08331) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 39.7713 ± 0.164325 (W 2.04028) | 104.882 ± 0.727765 (W 2.08286) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 46.0353 ± 0.251977 (W 1.23103) | 111.864 ± 0.320565 (W 1.23819) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 109.36 ± 0.418099 (W 1.53777) | 238.767 ± 2.02045 (W 1.64331) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 130.02 ± 1.7713 (W 2.44163) | 261.886 ± 0.766333 (W 3.15262) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.10504 ± 0.0174466 (W 0.00450205) | 7.50817 ± 0.0337151 (W 0.071113) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 2.1452 ± 0.0166895 (W 0.00553744) | 7.62305 ± 0.282304 (W 0.133581) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n257/b1` | 2.1214 ± 0.0126863 (W 0.00476313) | 7.73194 ± 0.0665457 (W 0.12083) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 2.13995 ± 0.00652323 (W 0.00580154) | 7.77507 ± 0.107608 (W 0.059308) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.59583 ± 0.0140552 (W 0.0135628) | 26.4993 ± 0.0282885 (W 0.18025) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 8.70867 ± 0.0243013 (W 0.0192711) | 26.7423 ± 0.115877 (W 0.181222) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.67381 ± 0.0264999 (W 0.018633) | 26.7995 ± 0.107248 (W 0.52883) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 8.81657 ± 0.0155917 (W 0.0949717) | 26.8759 ± 0.191023 (W 0.167032) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.29561 ± 0.226955 (W 0.115599) | 13.2374 ± 0.133297 (W 0.141737) | 12.7443 ± 0.783631 (W 0.101016) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 16.0018 ± 0.45057 (W 0.186944) | 15.8517 ± 0.0531032 (W 0.279664) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 17.9323 ± 0.0651978 (W 1.16369) | 28.9782 ± 2.04767 (W 1.75399) | 29.2874 ± 0.251664 (W 0.323823) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n1536/b1 [api-inclusive]` | 37.0602 ± 0.331317 (W 0.650901) | 51.4335 ± 0.681585 (W 0.864055) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.436436 ± 0.00306314 (W 0.00403581) | 0.841964 ± 0.0278545 (W 0.0272183) | 0.561652 ± 0.00481156 (W 0.0169726) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.974539 ± 0.00848021 (W 0.00517026) | 1.01041 ± 0.0538938 (W 0.0422786) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.473225 ± 0.00161772 (W 0.0043295) | 0.796105 ± 0.0630805 (W 0.07087) | 0.567962 ± 0.00510819 (W 0.00702992) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.95962 ± 0.0125997 (W 0.00329341) | 0.920751 ± 0.0190992 (W 0.043671) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.76283 ± 0.00713575 (W 0.00547301) | 3.30807 ± 0.0226061 (W 0.0645149) | 2.16337 ± 0.0205525 (W 0.00963413) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 3.67598 ± 0.00789626 (W 0.0082069) | 4.27023 ± 0.0275756 (W 0.157735) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.80023 ± 0.00310523 (W 0.00489158) | 3.44143 ± 0.086644 (W 0.0709654) | 2.17832 ± 0.028206 (W 0.0119856) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 3.6659 ± 0.0705369 (W 0.144119) | 3.98921 ± 0.0521655 (W 0.0434323) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 24.0778 ± 0.239548 (W 1.06429) | 51.3029 ± 0.631465 (W 1.49304) | 376.105 ± 1.12362 (W 0.876041) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 15.62× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 30.0076 ± 0.0312459 (W 1.11467) | 51.7326 ± 0.796368 (W 1.74824) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 64.0433 ± 0.127667 (W 2.53967) | 121.713 ± 2.45465 (W 3.04774) | 1731.93 ± 14.0815 (W 3.64528) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 27.04× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 78.5384 ± 0.162231 (W 2.63448) | 138.242 ± 0.533073 (W 1.84112) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.04145 ± 0.0082608 (W 0.00240191) | 2.82542 ± 0.0215056 (W 0.00523521) | 5.51913 ± 0.0109526 (W 0.00810315) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 5.30× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.44256 ± 0.017297 (W 0.00312105) | 3.8391 ± 0.0135499 (W 0.00627242) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.06827 ± 0.0102424 (W 0.00263413) | 2.90644 ± 0.0112929 (W 0.00407564) | 5.6554 ± 0.00675318 (W 0.0130696) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 5.29× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.49271 ± 0.0171806 (W 0.00291469) | 2.90596 ± 0.0187642 (W 0.00348879) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 5.52571 ± 0.0178443 (W 0.0117616) | 12.3855 ± 0.236979 (W 0.240396) | 44.4775 ± 0.0121787 (W 0.0250193) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 8.05× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 6.8013 ± 0.0563684 (W 0.0119027) | 15.889 ± 0.119157 (W 0.196632) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 5.67418 ± 0.03296 (W 0.0555091) | 12.3528 ± 0.0788337 (W 0.081474) | 45.0855 ± 0.0485959 (W 0.0319392) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 7.95× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 7.28233 ± 0.186593 (W 0.0307973) | 12.1126 ± 0.0427374 (W 0.0735132) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.83501 ± 0.0224436 (W 0.00701169) | 4.3646 ± 0.0492964 (W 0.0528877) | 5.28528 ± 0.0889025 (W 0.0619539) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 4.3146 ± 0.0866923 (W 0.0169838) | 5.39477 ± 0.0350381 (W 0.102993) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 6.84199 ± 0.0128175 (W 0.0533774) | 8.96516 ± 0.0900957 (W 0.122213) | 14.1017 ± 0.191034 (W 0.243881) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 18.8154 ± 0.0291752 (W 0.2485) | 23.079 ± 0.164498 (W 0.676734) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.235653 ± 0.000137394 (W 0.00122344) | 0.385248 ± 0.00264156 (W 0.012534) | 0.246973 ± 0.00151477 (W 0.0081048) | 🔵 colmat 1.63× faster than `faer` | · |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.29986 ± 0.00141806 (W 0.00111365) | 0.480055 ± 0.0136357 (W 0.0176166) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.226733 ± 0.00075798 (W 0.000898934) | 0.394038 ± 0.00643757 (W 0.0157343) | 0.275361 ± 0.00710184 (W 0.016507) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.285511 ± 0.00162143 (W 0.0016188) | 0.466285 ± 0.00331919 (W 0.0220683) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.743386 ± 0.00567559 (W 0.00355087) | 1.43449 ± 0.0115774 (W 0.0432998) | 0.704548 ± 0.0115384 (W 0.0140858) | 🔵 colmat 1.93× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-mkl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 1.0628 ± 0.0040672 (W 0.00329841) | 1.76673 ± 0.0218613 (W 0.0313565) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.724267 ± 0.00345585 (W 0.00196011) | 1.3583 ± 0.0274247 (W 0.0378272) | 0.724677 ± 0.0127809 (W 0.0119121) | 🔵 colmat 1.88× faster than `faer` | · |  |
| `cholesky/n513/b1 [api-inclusive]` | 1.12959 ± 0.00695617 (W 0.00348809) | 1.63818 ± 0.0296409 (W 0.0354277) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.134236 ± 0.00232365 (W 0.00144185) | 0.124126 ± 0.00119457 (W 0.00137928) | 0.254102 ± 0.00190218 (W 0.00138019) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.234592 ± 0.00538968 (W 0.00494148) | 0.222583 ± 0.00222738 (W 0.0023834) | 0.626351 ± 0.0203476 (W 0.00416681) | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.88 of the difference) | 🔵 colmat 2.67× faster than `lapack-mkl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.015209 ± 0.000134649 (W 0.00015208) | 0.017139 ± 4.0501e-05 (W 0.000114705) | 0.018099 ± 0.00014 (W 6.6538e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01477 ± 0.000179352 (W 0.000163891) | 0.016979 ± 0.000127163 (W 6.45081e-05) | 0.017779 ± 0.000130577 (W 3.37831e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.041849 ± 0.0011855 (W 0.00100912) | 0.062668 ± 0.000674858 (W 0.000888341) | 0.068017 ± 0.000335202 (W 0.000802866) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.041598 ± 0.000516275 (W 0.00158604) | 0.048598 ± 6.68356e-05 (W 0.000726654) | 0.066808 ± 0.000120666 (W 0.000142475) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.644 ± 0.0192704 (W 0.0903033) | 12.0783 ± 0.176374 (W 0.193379) | 12.0526 ± 0.105527 (W 0.0359217) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 9.69196 ± 0.055907 (W 0.0442338) | 15.1327 ± 0.105444 (W 0.220931) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 16.8008 ± 0.534131 (W 0.123261) | 27.2168 ± 0.120545 (W 0.511873) | 28.6794 ± 0.317706 (W 0.201381) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n1536/b1 [api-inclusive]` | 36.5808 ± 0.219751 (W 0.327861) | 51.1405 ± 0.246858 (W 0.76645) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.420556 ± 0.0026154 (W 0.00262492) | 0.730317 ± 0.0445443 (W 0.0259836) | 0.506754 ± 0.00367663 (W 0.00411988) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.94545 ± 0.00479068 (W 0.0037779) | 0.888422 ± 0.0224576 (W 0.0626636) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.441786 ± 0.0015501 (W 0.00325262) | 0.729617 ± 0.0156475 (W 0.0315346) | 0.522063 ± 0.00141745 (W 0.0113779) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.932881 ± 0.00448964 (W 0.00372379) | 0.883013 ± 0.0215269 (W 0.0260555) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.53426 ± 0.00594475 (W 0.00503898) | 3.17448 ± 0.0200598 (W 0.0522086) | 1.97181 ± 0.0438067 (W 0.00663798) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 3.31703 ± 0.00860749 (W 0.00802785) | 3.75335 ± 0.0343492 (W 0.150321) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.5603 ± 0.0745051 (W 0.00864882) | 3.32516 ± 0.177831 (W 0.394464) | 2.0287 ± 0.0162982 (W 0.00818176) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n513/b1 [api-inclusive]` | 3.39959 ± 0.00385654 (W 0.00923148) | 5.31268 ± 0.0466363 (W 0.0410154) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 10.2158 ± 0.751379 (W 0.724281) | 31.74 ± 0.280294 (W 0.88478) | 17.3207 ± 0.219006 (W 0.268279) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n1536/b1` | 24.7199 ± 0.0942815 (W 0.314561) | 74.5259 ± 0.701566 (W 1.05578) | 51.2284 ± 0.215294 (W 0.706264) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.901682 ± 0.00153324 (W 0.00393227) | 2.60193 ± 0.00942828 (W 0.0290012) | 0.741997 ± 0.0368837 (W 0.00784638) | 🔵 colmat 2.89× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n257/b1` | 0.918521 ± 0.00452269 (W 0.00219789) | 2.6583 ± 0.0282191 (W 0.0433529) | 0.765106 ± 0.00236648 (W 0.00619775) | 🔵 colmat 2.89× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 2.76371 ± 0.00750576 (W 0.00859816) | 8.21739 ± 0.0897257 (W 0.0430429) | 3.6125 ± 0.0608282 (W 0.1758) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 2.72316 ± 0.00474792 (W 0.00442312) | 7.40031 ± 0.0722298 (W 0.101167) | 3.73023 ± 0.0351016 (W 0.159603) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 18.7055 ± 0.155041 (W 1.26964) | 57.1127 ± 0.806936 (W 2.28008) | 39.2049 ± 0.151702 (W 0.452298) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `qr/n1024/b1 [api-inclusive]` | 31.7599 ± 1.01635 (W 1.1096) | 70.9126 ± 2.19252 (W 3.15286) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 50.4296 ± 0.153141 (W 1.26927) | 128.925 ± 1.48208 (W 2.21155) | 117.973 ± 0.688755 (W 0.968651) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 79.7032 ± 0.884923 (W 1.04507) | 163.01 ± 0.664164 (W 2.96581) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.25161 ± 0.00746255 (W 0.00347715) | 3.52571 ± 0.0371434 (W 0.061682) | 1.3042 ± 0.00331548 (W 0.00766131) | 🔵 colmat 2.82× faster than `faer` | · |  |
| `qr/n255/b1 [api-inclusive]` | 2.06406 ± 0.0119986 (W 0.00579452) | 4.32553 ± 0.0250589 (W 0.0243601) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.27067 ± 0.00489216 (W 0.00442626) | 3.67288 ± 0.0954635 (W 0.040501) | 1.42593 ± 0.117177 (W 0.00801525) | 🔵 colmat 2.89× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n257/b1 [api-inclusive]` | 2.13275 ± 0.202407 (W 0.322167) | 4.32604 ± 0.177493 (W 0.2469) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 4.09914 ± 0.012081 (W 0.00524916) | 12.9238 ± 0.127823 (W 0.131878) | 6.66076 ± 0.0428556 (W 0.0185659) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 7.0416 ± 0.222849 (W 0.0351402) | 16.246 ± 1.46237 (W 1.3986) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.07126 ± 0.0165761 (W 0.00322149) | 12.6239 ± 0.428645 (W 0.886299) | 7.02698 ± 0.0168463 (W 0.0171058) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n513/b1 [api-inclusive]` | 7.09425 ± 0.0184904 (W 0.0149517) | 15.3707 ± 1.36457 (W 0.665329) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 104.527 ± 0.159855 (W 2.9274) | 147.418 ± 0.698805 (W 2.59372) | 158.593 ± 2.73235 (W 1.93863) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 104.238 ± 0.568626 (W 3.47119) | 148.076 ± 1.64464 (W 2.408) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 301.094 ± 0.987677 (W 2.1317) | 365.03 ± 0.972768 (W 2.12733) | 409.991 ± 2.84915 (W 1.55064) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 310.125 ± 0.824085 (W 1.38261) | 380.887 ± 11.0184 (W 2.39469) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.46616 ± 0.0279889 (W 0.0138038) | 12.9561 ± 0.0731974 (W 0.030787) | 5.26757 ± 0.269338 (W 0.0279463) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n255/b1 [api-inclusive]` | 4.47374 ± 0.017852 (W 0.00992933) | 13.2669 ± 0.0421945 (W 0.0455299) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.60964 ± 0.00555994 (W 0.0311668) | 10.7324 ± 0.014957 (W 0.0184575) | 6.44722 ± 7.39372 (W 1.02316) | 🔵 colmat 2.33× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n257/b1 [api-inclusive]` | 4.61078 ± 0.00394569 (W 0.0387104) | 10.8061 ± 0.0405867 (W 0.0305485) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 21.5908 ± 0.15267 (W 0.0525629) | 39.5921 ± 0.820686 (W 1.02576) | 21.5887 ± 0.141266 (W 1.23576) | 🔵 colmat 1.83× faster than `faer` | · |  |
| `svd_values/n511/b1 [api-inclusive]` | 21.5343 ± 0.0912156 (W 0.286754) | 40.0869 ± 0.307457 (W 0.915367) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.8332 ± 0.0247775 (W 0.557959) | 31.5265 ± 1.01674 (W 0.731229) | 22.0078 ± 0.0128675 (W 0.139213) | 🔵 colmat 1.44× faster than `faer` | · | `!` between-start range over 5% |
| `svd_values/n513/b1 [api-inclusive]` | 22.0218 ± 0.22314 (W 0.100475) | 32.4646 ± 0.528609 (W 0.743924) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 142.967 ± 1.65634 (W 2.38974) | 230.165 ± 5.18506 (W 1.56503) | 326.025 ± 29.5225 (W 2.07413) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 166.412 ± 0.103459 (W 2.10433) | 249.227 ± 2.05366 (W 4.57866) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 396.776 ± 0.758103 (W 2.89505) | 537.824 ± 4.78054 (W 2.80056) | 737.628 ± 5.0009 (W 2.18468) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 454.054 ± 1.22196 (W 2.05242) | 597.925 ± 4.96658 (W 2.79063) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.61152 ± 0.178863 (W 0.0658515) | 16.6055 ± 0.130879 (W 0.0402187) | 10.0081 ± 0.0185166 (W 0.0652749) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 6.62542 ± 0.0255514 (W 0.0214892) | 17.0618 ± 0.179283 (W 0.655381) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.69788 ± 0.0115223 (W 0.0139192) | 13.861 ± 0.0401399 (W 0.0840028) | 10.3533 ± 0.0281989 (W 0.0713895) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 6.81257 ± 0.162828 (W 0.0911639) | 14.1735 ± 0.503133 (W 0.0942063) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n511/b1` | 29.3443 ± 0.245099 (W 0.276405) | 54.7471 ± 0.0742299 (W 0.681878) | 38.1431 ± 0.127176 (W 1.72324) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 29.6851 ± 0.0143628 (W 0.836868) | 55.4332 ± 1.34525 (W 0.782087) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 29.5416 ± 0.106326 (W 0.836923) | 46.0249 ± 0.0192404 (W 1.4885) | 39.0546 ± 0.133114 (W 1.86231) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 29.6254 ± 0.0520504 (W 1.6067) | 47.6671 ± 1.13739 (W 1.2178) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 38.3829 ± 0.302803 (W 1.36674) | 101.121 ± 0.651363 (W 1.50448) | 114.697 ± 0.441384 (W 3.11596) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 2.99× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 45.0384 ± 0.272167 (W 1.5785) | 107.815 ± 0.607973 (W 1.53855) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 105.395 ± 2.40539 (W 2.91276) | 231.768 ± 1.88179 (W 0.944692) | 322.596 ± 0.585221 (W 1.27855) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 3.06× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 127.667 ± 1.89463 (W 2.94361) | 257.045 ± 1.31601 (W 2.05495) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.11672 ± 0.0172243 (W 0.00920221) | 7.57285 ± 0.174616 (W 0.147565) | 5.85199 ± 0.0275429 (W 0.029567) | 🔵 colmat 3.58× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.15156 ± 0.00500294 (W 0.0627531) | 7.94098 ± 0.218974 (W 0.0365165) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.11777 ± 0.00366158 (W 0.00423704) | 7.61602 ± 0.008966 (W 0.0384998) | 6.0866 ± 0.0217359 (W 0.0284695) | 🔵 colmat 3.60× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.15584 ± 0.00931838 (W 0.0039749) | 7.83605 ± 0.0576521 (W 0.063864) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.29843 ± 0.249273 (W 0.0218354) | 26.3479 ± 0.293382 (W 0.614625) | 22.2759 ± 0.0584987 (W 0.274351) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n511/b1 [api-inclusive]` | 8.44275 ± 0.196285 (W 0.0943897) | 26.7591 ± 0.0708876 (W 1.07577) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.45475 ± 0.572743 (W 0.0564724) | 26.7421 ± 0.037474 (W 0.264062) | 22.4814 ± 0.173019 (W 0.137778) | 🔵 colmat 3.16× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n513/b1 [api-inclusive]` | 8.56606 ± 0.0112956 (W 0.0231957) | 26.7435 ± 0.0788029 (W 0.212742) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.45501 ± 0.0303686 (W 0.0384903) | 2.60192 ± 0.12603 (W 0.196109) | 3.49246 ± 0.0461471 (W 0.0255833) | · | 🔵 colmat 1.42× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 6.68162 ± 0.0480882 (W 0.127118) | 6.67001 ± 0.105126 (W 0.0688707) | 11.0185 ± 0.103812 (W 0.714379) | · | 🔵 colmat 1.65× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.47451 ± 0.0697298 (W 0.0236662) | 2.62052 ± 0.0955246 (W 0.145458) | 3.4213 ± 0.0241287 (W 0.00524547) | · | 🔵 colmat 1.38× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 6.64412 ± 0.0215394 (W 0.0697131) | 6.59125 ± 0.0372249 (W 0.0747454) | 10.989 ± 0.0229264 (W 0.0316561) | · | 🔵 colmat 1.65× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.12372 ± 0.0909368 (W 0.0365729) | 7.14418 ± 0.00377839 (W 0.037064) | 15.9702 ± 0.13553 (W 0.0314526) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 22.5362 ± 0.189544 (W 0.214461) | 22.6247 ± 0.0783298 (W 0.325337) | 51.1132 ± 1.52018 (W 0.599096) | · | 🔵 colmat 2.27× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.14993 ± 0.0263832 (W 0.0362467) | 7.14392 ± 0.0222524 (W 0.0401739) | 15.8088 ± 0.0270736 (W 0.0632799) | · | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 22.5432 ± 0.0203565 (W 0.258599) | 22.5559 ± 0.0897393 (W 0.223773) | 51.0518 ± 0.461785 (W 0.590576) | · | 🔵 colmat 2.26× faster than `lapack-mkl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `f7dbd45eadc05dc09be24f07822ecbabe7c2cc40b28f87a52c5adda6ce350c5c`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/extern/upstream-faer --label evo2-large-mkl-j8575 --reps 5 --aa 3 --prime-ms 250 --threads 16 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T065558Z-evo2-large-mkl-j8575/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2923985.298 kHz, median 2973789.0 kHz; max 55.125 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (9 cell(s), 8834 sample(s))  **WARNING: run0-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (574 sample(s) across 9 cell(s); recorded; run kept).**
</details>

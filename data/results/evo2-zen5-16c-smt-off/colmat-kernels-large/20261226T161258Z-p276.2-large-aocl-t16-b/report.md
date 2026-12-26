# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T16:35:07.737030Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.06%, worst 191.72% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 64 of 272 engine cells exceed 5% and carry `!`; median within-process relative SD 1.72%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.67061 ± 2.01609 (W 0.012821) | 32.4506 ± 14.8773 (W 2.45647) | - | 🔵 colmat 8.84× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 6.14803 ± 1.36024 (W 0.0520329) | 19.1275 ± 1.98562 (W 0.252961) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.4145 ± 0.0387458 (W 0.0582056) | 74.61 ± 0.84187 (W 1.82907) | - | 🔵 colmat 8.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 21.0732 ± 0.393641 (W 0.206323) | 40.713 ± 0.15977 (W 1.10524) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.87247 ± 0.112674 (W 0.560907) | 4.11323 ± 0.0334041 (W 0.06707) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.67616 ± 0.140919 (W 0.0351629) | 7.31515 ± 0.132788 (W 0.219398) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 3.422 ± 0.988148 (W 0.0853539) | 7.06986 ± 0.0760739 (W 0.0963813) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 5.66686 ± 0.0191577 (W 0.0162039) | 15.4718 ± 3.99792 (W 0.164456) | - | 🔵 colmat 2.73× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.17044 ± 0.193498 (W 0.0817133) | 27.4467 ± 0.282842 (W 1.1993) | - | 🔵 colmat 8.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 5.53612 ± 0.266369 (W 0.0255449) | 17.9817 ± 0.857678 (W 0.511415) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 7.57148 ± 0.0265716 (W 0.0611342) | 60.9956 ± 0.672782 (W 1.58516) | - | 🔵 colmat 8.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 13.7072 ± 0.455924 (W 0.51624) | 39.452 ± 0.217597 (W 0.864906) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 5.3862 ± 0.264092 (W 0.0615695) | 63.5277 ± 0.744684 (W 2.2972) | - | 🔵 colmat 11.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n1536/b1` | 12.0737 ± 0.827846 (W 0.517503) | 149.297 ± 1.22766 (W 2.6284) | - | 🔵 colmat 12.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 9.25608 ± 0.192726 (W 0.0135332) | 75.0612 ± 2.0978 (W 2.67966) | - | 🔵 colmat 8.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 15.3456 ± 0.821585 (W 0.9604) | 42.771 ± 4.4024 (W 4.1657) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 24.7313 ± 0.961974 (W 1.30428) | 181.851 ± 1.40579 (W 2.71026) | - | 🔵 colmat 7.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 38.4985 ± 3.32553 (W 1.60346) | 104.755 ± 2.52653 (W 4.74513) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 58.4535 ± 0.497245 (W 1.01123) | 125.35 ± 3.55346 (W 1.57523) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 58.008 ± 0.284333 (W 0.880363) | 129.057 ± 0.587147 (W 2.08112) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 136.443 ± 0.289201 (W 3.44581) | 291.815 ± 0.258259 (W 1.47934) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 140.563 ± 0.744629 (W 2.89) | 306.702 ± 5.41224 (W 12.6637) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 91.7531 ± 1.1666 (W 2.98063) | 170.068 ± 3.21439 (W 2.72635) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 107.847 ± 0.431812 (W 2.7764) | 186.084 ± 1.22432 (W 4.02277) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 213.79 ± 0.385697 (W 0.340426) | 396.909 ± 4.63889 (W 3.0224) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 250.764 ± 0.708269 (W 2.71776) | 425.423 ± 1.92984 (W 5.38979) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 25.7566 ± 0.162737 (W 0.197814) | 72.2356 ± 0.319141 (W 0.702803) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 28.7214 ± 0.314634 (W 1.44597) | 73.4808 ± 0.436418 (W 0.955908) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 63.1427 ± 0.152602 (W 2.40049) | 161.598 ± 0.373133 (W 1.88025) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 69.6888 ± 0.181393 (W 2.60692) | 171.408 ± 7.73383 (W 2.03504) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.1319 ± 0.190955 (W 0.189147) | 9.26532 ± 0.214875 (W 0.237441) | 4.2625 ± 1.60333 (W 0.119851) | 🔵 colmat 2.96× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1024/b1 [api-inclusive]` | 7.06292 ± 1.60659 (W 0.0133804) | 10.2217 ± 0.130219 (W 0.32702) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 7.2526 ± 0.00385058 (W 0.041404) | 18.1961 ± 0.172233 (W 0.378488) | 11.0393 ± 0.0320896 (W 0.200901) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 17.3732 ± 0.0490714 (W 0.15385) | 22.6124 ± 0.0732111 (W 0.258168) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.04776 ± 0.0138299 (W 0.00190616) | 2.58177 ± 0.0435003 (W 0.115581) | 1.08368 ± 0.00449079 (W 0.00515695) | 🔵 colmat 2.46× faster than `faer` | · |  |
| `cholesky/n1024/b1 [api-inclusive]` | 2.00013 ± 0.0214681 (W 0.00552875) | 3.28601 ± 0.033997 (W 0.0310564) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 2.44459 ± 0.0240815 (W 0.00562161) | 4.53458 ± 0.0533127 (W 0.064605) | 2.53291 ± 0.0298042 (W 0.0384909) | 🔵 colmat 1.85× faster than `faer` | · |  |
| `cholesky/n1536/b1 [api-inclusive]` | 4.74505 ± 0.0582626 (W 0.00965732) | 6.28174 ± 0.213937 (W 0.24211) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.80769 ± 0.0787417 (W 0.573672) | 8.27488 ± 0.0852162 (W 0.102192) | 3.04053 ± 0.0257854 (W 0.0726594) | 🔵 colmat 2.95× faster than `faer` | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  |
| `solve/n1024/b1 [api-inclusive]` | 3.90405 ± 0.0105764 (W 0.0443995) | 10.3622 ± 0.189903 (W 0.115824) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.1446 ± 0.0184488 (W 0.0213324) | 16.911 ± 0.159146 (W 1.72157) | 6.62931 ± 0.0669482 (W 0.0234063) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 9.69223 ± 0.105335 (W 0.762852) | 21.0586 ± 0.373069 (W 1.02475) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.74979 ± 0.00909391 (W 0.0106363) | 18.8131 ± 0.426924 (W 1.43876) | 8.28814 ± 0.0320038 (W 0.0333262) | 🔵 colmat 3.96× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 10.744 ± 0.405201 (W 0.653726) | 47.854 ± 7.85096 (W 2.76948) | 20.3874 ± 0.0324732 (W 0.0460758) | 🔵 colmat 4.45× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 7.66555 ± 0.298299 (W 0.0168206) | 30.9527 ± 0.653773 (W 1.93266) | 45.7697 ± 0.401961 (W 2.35442) | 🔵 colmat 4.04× faster than `faer` | 🔵 colmat 5.97× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 13.6323 ± 0.0611985 (W 0.0233803) | 33.5599 ± 0.759412 (W 1.74174) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 18.7985 ± 0.052469 (W 0.465654) | 75.9488 ± 9.31481 (W 3.14883) | 102.971 ± 1.24469 (W 2.50052) | 🔵 colmat 4.04× faster than `faer` | 🔵 colmat 5.48× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1536/b1 [api-inclusive]` | 33.4211 ± 0.873275 (W 0.62624) | 87.0389 ± 3.453 (W 2.95235) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 49.8445 ± 1.04538 (W 1.23326) | 117.863 ± 2.1026 (W 1.73942) | 178.85 ± 0.775217 (W 1.44721) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-aocl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 50.4265 ± 7.42238 (W 3.87942) | 118.307 ± 2.70705 (W 2.56322) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 115.624 ± 3.00775 (W 6.03942) | 273.928 ± 0.23967 (W 1.94157) | 347.269 ± 5.29478 (W 2.9312) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 124.559 ± 13.1111 (W 3.48844) | 284.007 ± 1.59845 (W 2.79048) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 84.2349 ± 0.283361 (W 2.50972) | 160.289 ± 0.581897 (W 2.223) | 264.93 ± 4.46345 (W 2.97504) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-aocl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 98.2058 ± 1.28991 (W 1.70016) | 177.152 ± 4.93464 (W 3.23574) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1536/b1` | 197.161 ± 1.06197 (W 2.24663) | 379.593 ± 1.06085 (W 3.2434) | 574.747 ± 10.7006 (W 8.84492) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 228.879 ± 1.21149 (W 1.72136) | 405.915 ± 3.62103 (W 6.82015) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 24.1633 ± 0.164371 (W 0.0844608) | 69.1801 ± 0.457957 (W 1.10245) | 108.999 ± 0.514645 (W 1.90084) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 4.51× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 28.181 ± 0.169855 (W 0.392352) | 69.9806 ± 0.643022 (W 1.16803) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 60.7411 ± 0.573453 (W 2.26595) | 155.319 ± 0.614956 (W 1.63024) | 278.28 ± 4.75428 (W 44.4318) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 4.58× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 68.2652 ± 0.652382 (W 2.03948) | 162.812 ± 2.10425 (W 1.69561) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 8.0528 ± 0.33433 (W 0.364422) | 36.1541 ± 0.481212 (W 0.903566) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 17.031 ± 2.51968 (W 0.520922) | 23.4157 ± 1.63177 (W 0.875725) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 23.7206 ± 0.405208 (W 0.990278) | 78.24 ± 0.787212 (W 1.56234) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 39.6202 ± 0.99267 (W 0.2939) | 72.2071 ± 3.65949 (W 1.88806) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.92266 ± 0.00711306 (W 0.00953997) | 6.46191 ± 0.0640367 (W 0.120559) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.0783 ± 0.054201 (W 0.0780854) | 9.94303 ± 0.558563 (W 0.431102) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 7.18307 ± 0.328479 (W 0.32099) | 13.3355 ± 0.168712 (W 0.797135) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 20.1238 ± 0.183074 (W 0.257601) | 31.3775 ± 2.97039 (W 0.664084) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 7.20609 ± 0.0890103 (W 0.0143847) | 30.2866 ± 0.486003 (W 0.877939) | - | 🔵 colmat 4.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 11.7046 ± 12.9143 (W 0.369603) | 24.2236 ± 0.768062 (W 0.586232) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 23.2198 ± 0.704738 (W 1.21052) | 70.2619 ± 0.841344 (W 1.27588) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1 [api-inclusive]` | 39.7852 ± 0.337374 (W 0.956598) | 76.9402 ± 5.50188 (W 1.1189) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 10.7632 ± 0.064873 (W 0.0623129) | 70.8249 ± 0.0916429 (W 2.25428) | - | 🔵 colmat 6.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 31.4963 ± 0.283479 (W 1.31442) | 162.258 ± 1.365 (W 2.68063) | - | 🔵 colmat 5.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 20.0995 ± 0.191715 (W 0.203027) | 96.0854 ± 5.38733 (W 2.60641) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 34.6204 ± 9.29338 (W 0.850197) | 71.3271 ± 2.68311 (W 3.49984) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 57.109 ± 0.195103 (W 1.58939) | 222.402 ± 1.62114 (W 1.38738) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 83.4126 ± 0.737004 (W 1.63867) | 180.744 ± 1.29671 (W 2.79165) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 97.1663 ± 1.65628 (W 2.04827) | 165.062 ± 5.84267 (W 2.5826) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 95.1102 ± 31.2316 (W 2.20622) | 158.672 ± 14.9105 (W 2.45277) | - | 🔵 colmat 1.67× faster than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 257.837 ± 6.75189 (W 2.81546) | 382.147 ± 5.57545 (W 3.34439) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 267.008 ± 4.27756 (W 5.73908) | 400.037 ± 4.27728 (W 5.46468) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 142.776 ± 0.20661 (W 2.24644) | 225.183 ± 1.74955 (W 0.550947) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 171.884 ± 1.79185 (W 2.23076) | 254.737 ± 2.04707 (W 5.26247) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 381.103 ± 0.599176 (W 2.77704) | 553.093 ± 3.84883 (W 5.06166) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 440.436 ± 3.33788 (W 1.76046) | 610.945 ± 4.31428 (W 4.93359) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 47.543 ± 0.384067 (W 1.75203) | 107.152 ± 15.1607 (W 1.0275) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1024/b1 [api-inclusive]` | 53.6345 ± 0.0584597 (W 1.05984) | 112.01 ± 0.842238 (W 1.22011) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 124.726 ± 6.56456 (W 3.0028) | 243.44 ± 3.4664 (W 1.80157) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1536/b1 [api-inclusive]` | 149.125 ± 1.01362 (W 2.95924) | 263.161 ± 2.12364 (W 3.35812) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.83734 ± 0.010876 (W 0.0298486) | 13.2669 ± 0.105244 (W 0.199574) | 8.37376 ± 0.190989 (W 0.641028) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 15.4429 ± 0.35806 (W 0.409658) | 16.0782 ± 0.358735 (W 0.2398) | - | · | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 17.0897 ± 0.70027 (W 0.108576) | 29.289 ± 0.146512 (W 1.68207) | 18.8182 ± 0.0338339 (W 0.186895) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5% |
| `lu/n1536/b1 [api-inclusive]` | 36.1145 ± 0.202874 (W 0.164631) | 52.2231 ± 0.68049 (W 1.23886) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.74823 ± 0.114042 (W 0.0130711) | 4.10522 ± 0.0366007 (W 0.0738533) | 9.09206 ± 0.791738 (W 2.00599) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 4.25413 ± 0.056672 (W 0.0105493) | 5.48935 ± 0.0998532 (W 0.14969) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 6.84016 ± 0.0966131 (W 0.127297) | 8.91241 ± 0.575379 (W 0.0826976) | 15.9836 ± 0.724437 (W 0.903504) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 18.1464 ± 0.262674 (W 0.21631) | 22.5683 ± 0.175888 (W 0.440496) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.37399 ± 0.00816531 (W 0.110715) | 11.8955 ± 0.0913273 (W 0.160723) | 7.49869 ± 0.251457 (W 0.779714) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 9.53611 ± 0.194387 (W 0.103606) | 15.5303 ± 0.365896 (W 1.05311) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 16.2889 ± 0.0720147 (W 0.112581) | 27.483 ± 0.044602 (W 1.27499) | 17.0076 ± 0.108469 (W 0.238923) | 🔵 colmat 1.69× faster than `faer` | · |  |
| `solve/n1536/b1 [api-inclusive]` | 35.5006 ± 0.43356 (W 0.437761) | 51.7508 ± 0.257697 (W 0.676916) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 9.93193 ± 0.112514 (W 0.0555903) | 32.144 ± 0.229103 (W 1.63083) | 37.506 ± 0.200237 (W 1.29998) | 🔵 colmat 3.24× faster than `faer` | 🔵 colmat 3.78× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 24.7401 ± 0.155811 (W 1.44372) | 74.4185 ± 1.46011 (W 2.09108) | 85.1852 ± 2.6287 (W 2.53658) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 18.2592 ± 0.384788 (W 0.847721) | 57.2788 ± 0.97791 (W 1.62044) | 56.0147 ± 0.878941 (W 2.2734) | 🔵 colmat 3.14× faster than `faer` | 🔵 colmat 3.07× faster than `lapack-aocl` |  |
| `qr/n1024/b1 [api-inclusive]` | 31.2546 ± 0.371864 (W 0.267289) | 69.5022 ± 0.744967 (W 1.96955) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 50.1455 ± 0.0575756 (W 1.73743) | 130.22 ± 1.06694 (W 2.4577) | 135.344 ± 0.730332 (W 2.20581) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-aocl` |  |
| `qr/n1536/b1 [api-inclusive]` | 79.9613 ± 1.41955 (W 1.12717) | 160.352 ± 1.09528 (W 2.88639) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 85.9998 ± 2.33754 (W 3.16661) | 145.943 ± 2.34978 (W 2.36447) | 155.997 ± 1.00651 (W 1.06913) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 86.5952 ± 2.07913 (W 2.50522) | 145.537 ± 5.06831 (W 5.80569) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 236.726 ± 3.22637 (W 0.826367) | 359.188 ± 2.47817 (W 2.12916) | 436.561 ± 1.87116 (W 1.12467) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 248.786 ± 1.1815 (W 3.01981) | 373.853 ± 1.44202 (W 3.53614) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 135.572 ± 0.532817 (W 2.0112) | 222.972 ± 8.67501 (W 1.95716) | 285.287 ± 15.3637 (W 2.13702) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 163.122 ± 0.623553 (W 1.94581) | 247.785 ± 2.9816 (W 5.65076) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 362.41 ± 1.31879 (W 2.68355) | 531.47 ± 2.87476 (W 3.95672) | 714.651 ± 3.85561 (W 2.16051) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 421.457 ± 1.64002 (W 3.08905) | 591.963 ± 2.85589 (W 2.65871) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 45.7302 ± 0.280862 (W 2.09278) | 102.364 ± 0.393841 (W 1.24692) | 491.971 ± 2.86474 (W 1.11076) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 10.76× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 52.5516 ± 0.184116 (W 1.96687) | 108.58 ± 0.851421 (W 0.868211) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 124.905 ± 0.783268 (W 2.61827) | 235.01 ± 1.37902 (W 1.40194) | 2042.03 ± 4.0943 (W 4.11152) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 16.35× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 146.691 ± 0.75277 (W 2.40588) | 256.766 ± 1.5976 (W 1.63342) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `06905cbfb8cbace247b71dbe9541ba58997b2c1e`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `657219a9141d94d4d2b40f1ea8f02451185526016483f8e703d3d39a93bfbb00`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-large-aocl-t16-b --regimes linalg-large --families lu,cholesky,solve,qr_factor,qr,svd_values,svd_thin,eigh`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T161258Z-p276.2-large-aocl-t16-b/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2899664.849 kHz, median 2975306.0 kHz; max 55.375 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 5031 sample(s))  **WARNING: run0-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (465 sample(s) across 3 cell(s); recorded; run kept).**
</details>

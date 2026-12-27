# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T12:57:54.721401Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.70%, worst 336.14% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 50 of 332 engine cells exceed 5% and carry `!`; median within-process relative SD 1.54%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.67708 ± 0.0106985 (W 0.0132036) | 31.5853 ± 0.114227 (W 0.177841) | - | 🔵 colmat 8.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 5.7034 ± 1.38522 (W 0.0891809) | 18.8198 ± 0.045094 (W 0.23164) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.48745 ± 0.0542367 (W 0.12651) | 73.8315 ± 1.2784 (W 1.35112) | - | 🔵 colmat 8.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 20.1345 ± 0.220814 (W 0.139405) | 40.6266 ± 0.212219 (W 2.42613) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.3992 ± 0.0247687 (W 0.187088) | 45.6887 ± 0.604527 (W 1.18965) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 18.0598 ± 0.106091 (W 1.14458) | 45.2114 ± 0.301521 (W 2.35762) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 34.5256 ± 0.782059 (W 1.58567) | 104.093 ± 1.86535 (W 2.20294) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 45.3588 ± 0.589343 (W 0.998513) | 104.546 ± 2.00131 (W 1.72937) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.92363 ± 0.00313658 (W 0.0104436) | 4.2636 ± 0.0798304 (W 0.106774) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.43117 ± 0.0090521 (W 0.0501702) | 7.16361 ± 0.236041 (W 0.151939) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 3.95646 ± 0.025881 (W 0.0153266) | 7.65398 ± 0.670184 (W 0.072497) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 6.19777 ± 0.235646 (W 0.256713) | 15.4434 ± 0.0753752 (W 0.166664) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.051019 ± 0.000387079 (W 0.00069942) | 0.063418 ± 0.00243681 (W 0.00155916) | 0.075407 ± 0.00645016 (W 0.000406876) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.101947 ± 0.0036394 (W 0.000816419) | 0.102947 ± 0.00388576 (W 0.00507204) | 0.160695 ± 0.000329136 (W 0.00100739) | · | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.23384 ± 0.0942035 (W 0.0963168) | 26.8331 ± 0.399157 (W 0.197386) | - | 🔵 colmat 8.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 5.24923 ± 0.325828 (W 0.0296353) | 20.108 ± 1.01491 (W 0.549327) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 7.62392 ± 0.00692756 (W 0.0424764) | 62.1226 ± 1.04935 (W 1.58179) | - | 🔵 colmat 8.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 13.1595 ± 0.028587 (W 0.158277) | 39.2731 ± 0.089255 (W 0.327892) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 5.34132 ± 0.0075201 (W 0.012183) | 62.1632 ± 0.551405 (W 1.84541) | - | 🔵 colmat 11.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 11.4383 ± 0.0272913 (W 0.107546) | 148.663 ± 0.949776 (W 2.12308) | - | 🔵 colmat 13.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 8.69923 ± 0.07355 (W 0.0240492) | 74.3467 ± 1.19923 (W 1.94244) | - | 🔵 colmat 8.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 15.0803 ± 0.0319636 (W 0.15706) | 44.2942 ± 1.94917 (W 1.8693) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 22.9684 ± 0.0701594 (W 1.38582) | 179.286 ± 1.27925 (W 1.76108) | - | 🔵 colmat 7.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 38.717 ± 0.265195 (W 0.419836) | 106.48 ± 2.46538 (W 4.47768) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 63.4577 ± 2.08319 (W 1.24338) | 125.347 ± 2.24241 (W 2.62025) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 62.2186 ± 0.685867 (W 0.8639) | 128.895 ± 1.76443 (W 2.00001) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 135.676 ± 0.471826 (W 2.21304) | 292.648 ± 2.80871 (W 5.30247) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 140.934 ± 0.35449 (W 2.74014) | 303.753 ± 2.68178 (W 1.24153) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 94.5514 ± 1.29464 (W 2.70593) | 171.041 ± 1.75931 (W 1.9602) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 108.319 ± 2.24166 (W 2.37991) | 186.713 ± 1.83024 (W 3.8779) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 216.016 ± 1.22448 (W 1.07161) | 398.89 ± 1.33423 (W 2.18241) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 248.941 ± 2.19798 (W 1.40964) | 423.302 ± 2.3902 (W 4.95918) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 25.8162 ± 0.174341 (W 2.6174) | 73.0529 ± 0.531545 (W 1.18264) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 28.5372 ± 0.0464023 (W 0.982923) | 72.227 ± 0.219184 (W 0.960652) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 63.9262 ± 0.369927 (W 2.78512) | 163.302 ± 0.327362 (W 2.54341) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 71.2418 ± 0.467492 (W 2.12093) | 171.738 ± 0.394858 (W 1.87607) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.14173 ± 0.0143012 (W 0.0123591) | 9.10892 ± 0.0889041 (W 0.189754) | 3.46215 ± 0.00837807 (W 0.0203001) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 4.23663 ± 0.350903 (W 0.126645) | 10.2414 ± 0.458226 (W 0.911378) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 7.25304 ± 0.129521 (W 0.0842982) | 18.3786 ± 0.143891 (W 0.202186) | 7.02412 ± 0.0714463 (W 0.0762926) | 🔵 colmat 2.53× faster than `faer` | · |  |
| `lu/n1536/b1 [api-inclusive]` | 16.6476 ± 0.481083 (W 0.150524) | 22.4928 ± 0.584327 (W 0.327382) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.0492 ± 0.434632 (W 0.979566) | 37.2835 ± 0.10376 (W 0.907809) | 550.462 ± 0.556916 (W 0.159469) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 42.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 16.2368 ± 0.107995 (W 0.152023) | 36.4425 ± 0.620103 (W 1.32087) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 33.9178 ± 0.0799814 (W 1.55847) | 84.7799 ± 0.681255 (W 2.65422) | 1841.89 ± 1.47896 (W 0.633931) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 54.30× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 40.9011 ± 0.373932 (W 1.95495) | 82.9232 ± 0.494017 (W 1.95969) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.19492 ± 0.105665 (W 0.00719923) | 2.7732 ± 0.107993 (W 0.051167) | 1.99454 ± 0.116008 (W 0.239943) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.00053 ± 0.00104072 (W 0.010762) | 3.2723 ± 0.049549 (W 0.0524982) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 2.71928 ± 0.055335 (W 0.369104) | 4.92806 ± 0.0305092 (W 0.0549604) | 4.56321 ± 0.173237 (W 0.21785) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 4.67818 ± 0.178263 (W 0.0854691) | 6.3373 ± 0.14252 (W 0.377371) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.066148 ± 0.00019975 (W 0.000344786) | 0.073608 ± 0.000948841 (W 0.000636804) | 0.090727 ± 0.00143183 (W 0.00173749) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.120706 ± 0.00378113 (W 0.00067984) | 0.118826 ± 0.00190559 (W 0.000644836) | 0.192634 ± 0.0201129 (W 0.00099653) | · | 🔵 colmat 1.60× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.46481 ± 0.0633618 (W 0.112671) | 8.05108 ± 0.0664426 (W 0.108398) | 3.54964 ± 0.00618474 (W 0.0232957) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.95032 ± 0.00752547 (W 0.0107187) | 10.3157 ± 0.233532 (W 0.239043) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.21622 ± 0.153076 (W 0.587645) | 16.8016 ± 17.0788 (W 1.7732) | 7.24361 ± 0.164328 (W 0.391575) | · | 🔵 colmat 1.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1536/b1 [api-inclusive]` | 9.55222 ± 0.310135 (W 0.347133) | 21.3525 ± 0.122438 (W 0.275701) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.71651 ± 0.0143984 (W 0.0628137) | 18.8241 ± 0.124397 (W 0.174444) | 5.63275 ± 0.03705 (W 0.0419048) | 🔵 colmat 3.99× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 10.6072 ± 0.168427 (W 0.0728104) | 47.9082 ± 0.126296 (W 2.04361) | 14.2834 ± 0.255954 (W 0.355708) | 🔵 colmat 4.52× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 7.67702 ± 0.245965 (W 0.83135) | 31.2502 ± 0.0948266 (W 1.32857) | 12.1038 ± 0.0674107 (W 0.229501) | 🔵 colmat 4.07× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 13.7554 ± 0.0287718 (W 0.0831052) | 32.3116 ± 0.124396 (W 2.76369) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 18.8535 ± 0.122197 (W 1.13044) | 76.2959 ± 0.377137 (W 2.71672) | 31.4011 ± 0.0933251 (W 0.824719) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 34.7167 ± 0.114594 (W 0.502328) | 84.7813 ± 1.91126 (W 5.76701) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 50.1686 ± 0.413858 (W 0.957287) | 119.757 ± 1.86691 (W 2.28141) | 64.7417 ± 1.28106 (W 2.42833) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 50.045 ± 0.0168973 (W 1.04706) | 120.67 ± 2.7992 (W 1.86244) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 113.551 ± 1.31915 (W 1.15378) | 275.488 ± 1.43458 (W 1.32588) | 156.704 ± 0.573263 (W 2.28397) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 119.719 ± 3.02313 (W 3.17559) | 285.45 ± 0.647635 (W 1.74673) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 85.4161 ± 0.299713 (W 1.39798) | 161.523 ± 2.0367 (W 1.7884) | 156.326 ± 1.82335 (W 3.21888) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 98.7377 ± 0.16122 (W 0.938607) | 179.331 ± 1.93304 (W 4.37854) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 199 ± 0.349773 (W 2.20388) | 378.248 ± 1.17589 (W 1.79503) | 364.387 ± 1.31698 (W 3.91948) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 230.308 ± 3.24475 (W 0.36236) | 411.507 ± 1.93486 (W 4.92499) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 23.9391 ± 0.0740153 (W 0.125683) | 71.0772 ± 1.32073 (W 1.42869) | 57.7639 ± 0.282932 (W 1.69929) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 28.2613 ± 0.151664 (W 1.92257) | 70.4958 ± 0.727826 (W 0.809499) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 60.6359 ± 0.263384 (W 2.69942) | 155.138 ± 1.87842 (W 0.91156) | 144.108 ± 1.86673 (W 2.94975) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 69.7129 ± 0.162478 (W 2.18794) | 161.865 ± 1.02171 (W 4.42428) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.71477 ± 0.00458447 (W 0.0427894) | 35.1811 ± 0.18572 (W 1.35733) | - | 🔵 colmat 4.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 17.2009 ± 0.24292 (W 0.205376) | 23.0287 ± 0.0659995 (W 0.457739) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 23.7385 ± 0.201199 (W 1.49771) | 78.3144 ± 0.313589 (W 1.64229) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 40.1591 ± 0.436095 (W 0.980082) | 70.8316 ± 4.0215 (W 1.61427) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 25.0227 ± 0.0826772 (W 0.886786) | 58.9854 ± 0.374275 (W 1.25934) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 32.9995 ± 0.339091 (W 0.880526) | 60.6704 ± 3.22144 (W 1.74428) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 69.5751 ± 0.422115 (W 2.21455) | 139.58 ± 1.79769 (W 2.54084) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 81.4158 ± 0.513274 (W 2.36249) | 161.225 ± 5.87703 (W 3.28886) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.24421 ± 0.0121991 (W 0.0128676) | 6.47388 ± 0.149718 (W 0.149363) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.07615 ± 0.0787033 (W 0.0166957) | 8.99907 ± 2.00602 (W 0.129313) | - | 🔵 colmat 1.77× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 7.14756 ± 0.0490769 (W 0.349076) | 12.9825 ± 0.129044 (W 0.151545) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 20.0333 ± 0.0443331 (W 0.135451) | 30.7602 ± 2.13335 (W 0.333832) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.094937 ± 0.00367672 (W 0.000443227) | 0.106497 ± 0.00130692 (W 0.000814684) | 0.247103 ± 9.78621e-05 (W 0.00101341) | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.167815 ± 0.00554966 (W 0.00226432) | 0.210934 ± 0.0155292 (W 0.00208263) | 0.59848 ± 0.0118708 (W 0.00446819) | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 3.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 7.20118 ± 0.0114179 (W 0.0237568) | 30.9579 ± 1.49154 (W 1.68415) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 12.2086 ± 0.224753 (W 0.535274) | 22.7623 ± 44.075 (W 1.14059) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 23.0415 ± 0.592131 (W 1.30265) | 70.4447 ± 0.30074 (W 1.98633) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 39.2395 ± 0.112426 (W 0.778299) | 73.6188 ± 2.61382 (W 0.735011) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 10.895 ± 0.272615 (W 0.104476) | 71.4139 ± 0.775712 (W 1.40626) | - | 🔵 colmat 6.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 31.1603 ± 0.305751 (W 1.10113) | 161.757 ± 1.40294 (W 1.90056) | - | 🔵 colmat 5.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 20.1795 ± 0.219484 (W 1.38196) | 97.0077 ± 1.0926 (W 1.84381) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 34.3037 ± 0.775463 (W 0.415591) | 73.8783 ± 1.88768 (W 4.12611) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 60.0816 ± 1.38247 (W 1.39572) | 222.38 ± 6.1559 (W 1.92464) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 83.374 ± 0.273909 (W 1.5413) | 183.606 ± 2.5778 (W 2.61928) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 88.3021 ± 1.56891 (W 2.16597) | 156.13 ± 7.02836 (W 2.46912) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 87.8313 ± 1.09056 (W 1.59647) | 158.893 ± 3.94242 (W 2.51882) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 249.645 ± 3.5301 (W 1.39464) | 382.039 ± 6.62677 (W 4.06422) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 260.374 ± 3.93356 (W 3.11775) | 400.018 ± 4.1466 (W 2.71929) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 138.612 ± 1.90435 (W 2.55334) | 229.126 ± 1.51686 (W 1.05713) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 169.412 ± 0.990034 (W 2.59299) | 253.182 ± 2.37615 (W 4.30685) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 376.767 ± 0.534127 (W 2.8984) | 551.073 ± 3.14694 (W 2.99492) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 433.977 ± 1.83683 (W 3.2285) | 612.246 ± 4.39363 (W 6.28614) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 47.0306 ± 0.150947 (W 2.69185) | 105.695 ± 0.518459 (W 1.03875) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 53.3646 ± 0.172548 (W 2.33785) | 110.984 ± 2.47226 (W 1.81443) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 127.616 ± 1.03971 (W 3.50459) | 239.459 ± 2.06422 (W 2.6444) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 149.687 ± 1.7 (W 2.9581) | 265.983 ± 0.8236 (W 2.65911) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.82398 ± 0.333181 (W 0.0751385) | 13.5553 ± 1.60904 (W 1.24751) | 13.0325 ± 0.0245718 (W 0.128679) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1024/b1 [api-inclusive]` | 15.54 ± 0.0303274 (W 0.19736) | 15.6356 ± 0.0703942 (W 0.262423) | - | · | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 17.3298 ± 0.355522 (W 0.936741) | 28.8707 ± 0.117191 (W 0.602887) | 29.0645 ± 0.0727901 (W 0.771548) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` |  |
| `lu/n1536/b1 [api-inclusive]` | 36.0409 ± 0.306138 (W 0.996154) | 51.2476 ± 0.123591 (W 0.821368) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 24.2955 ± 0.187194 (W 0.549242) | 50.9211 ± 4.513 (W 1.81941) | 377.432 ± 0.610547 (W 0.358277) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 15.54× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 30.8814 ± 0.222373 (W 0.857179) | 51.8995 ± 1.4887 (W 0.978362) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 64.0836 ± 1.33963 (W 2.31612) | 119.035 ± 1.9566 (W 1.90438) | 1760.28 ± 19.8279 (W 3.0766) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 27.47× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 77.5045 ± 0.661916 (W 1.7527) | 139.669 ± 1.95647 (W 2.79258) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.88845 ± 0.0505362 (W 0.0116229) | 4.34564 ± 0.0651758 (W 0.0942109) | 4.79747 ± 0.12298 (W 0.120916) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 4.26278 ± 0.0134853 (W 0.00556674) | 5.41664 ± 0.191667 (W 0.219452) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 6.83178 ± 0.0163808 (W 0.542017) | 8.86616 ± 0.0754071 (W 0.073019) | 13.9694 ± 0.271562 (W 0.146022) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 18.4867 ± 0.194809 (W 0.111065) | 22.8086 ± 0.175505 (W 0.195701) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.116526 ± 0.00207768 (W 0.000683433) | 0.117697 ± 0.00116374 (W 0.000663504) | 0.256512 ± 0.00177164 (W 0.00117683) | · | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.204664 ± 0.00128221 (W 0.00180109) | 0.209743 ± 0.00254203 (W 0.00241516) | 0.62329 ± 0.0178057 (W 0.00340242) | · | 🔵 colmat 3.05× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.39316 ± 0.0125392 (W 0.0166365) | 11.808 ± 0.11109 (W 1.06199) | 12.5388 ± 0.0500335 (W 0.067026) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 9.58579 ± 0.0236798 (W 0.0115789) | 15.0122 ± 0.132125 (W 0.137367) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 16.3285 ± 0.51156 (W 0.185552) | 27.215 ± 0.357908 (W 1.42492) | 28.788 ± 0.270462 (W 0.226284) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n1536/b1 [api-inclusive]` | 35.7287 ± 0.324911 (W 0.436499) | 51.627 ± 0.198213 (W 0.908098) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 10.0542 ± 0.0331653 (W 0.0925549) | 31.9425 ± 0.103692 (W 2.04277) | 18.6851 ± 0.110261 (W 0.329705) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 24.8512 ± 0.0595391 (W 0.112516) | 73.8637 ± 0.431913 (W 2.48531) | 51.9206 ± 0.178378 (W 0.622978) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 18.5028 ± 0.584366 (W 0.109269) | 57.2037 ± 0.381867 (W 1.55401) | 40.5184 ± 1.58442 (W 0.163799) | 🔵 colmat 3.09× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 31.6744 ± 0.266053 (W 0.821556) | 65.5935 ± 3.05191 (W 3.25821) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 50.5377 ± 0.215171 (W 1.82764) | 129.903 ± 1.40173 (W 1.61524) | 118.594 ± 0.249296 (W 0.932329) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 80.1997 ± 0.378073 (W 1.13852) | 163.437 ± 1.66948 (W 2.867) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 81.1441 ± 0.75374 (W 2.38682) | 146.811 ± 1.57355 (W 2.01807) | 158.17 ± 2.67916 (W 1.85332) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 80.0196 ± 0.848594 (W 1.77332) | 148.136 ± 3.03498 (W 2.10158) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 230.585 ± 0.800743 (W 1.70841) | 358.9 ± 3.02602 (W 2.15303) | 411.265 ± 1.31506 (W 1.82202) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 239.25 ± 3.22041 (W 0.936182) | 372.669 ± 1.07068 (W 2.22949) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 134.211 ± 2.3626 (W 2.4236) | 221.755 ± 5.01425 (W 1.06636) | 290.738 ± 2.53524 (W 2.03457) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 160.088 ± 1.56145 (W 2.67537) | 245.758 ± 1.87054 (W 2.49974) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 357.806 ± 1.22819 (W 2.74573) | 528.184 ± 4.35429 (W 3.3216) | 745.776 ± 5.98288 (W 9.7136) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 416.528 ± 0.867941 (W 2.9079) | 592.105 ± 5.71912 (W 4.04115) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 45.8613 ± 0.282727 (W 2.52109) | 101.822 ± 0.84907 (W 2.30071) | 115.278 ± 2.93727 (W 2.97805) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 52.3428 ± 0.196755 (W 1.35582) | 107.981 ± 1.01928 (W 0.431175) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 125.33 ± 1.5439 (W 2.51187) | 232.791 ± 2.13311 (W 1.70636) | 322.494 ± 2.59845 (W 1.28371) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 147.151 ± 0.478942 (W 3.0204) | 256.646 ± 1.5295 (W 3.54832) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `89f5f42fce535eca1a5f8158d5c798253dc5882342ae5c6c4c500bdc923fd0fd`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-large-mkl-t16-a --regimes linalg-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T123316Z-p276.2-large-mkl-t16-a/`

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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2900865.412 kHz, median 2974439.0 kHz; max 54.875 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (3 cell(s), 5666 sample(s))  **WARNING: run0-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (491 sample(s) across 3 cell(s); recorded; run kept).**
</details>

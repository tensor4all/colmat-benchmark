# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T10:46:35.369735Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.55%, worst 75.22% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 55 of 348 engine cells exceed 5% and carry `!`; median within-process relative SD 1.37%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.49595 ± 0.0859043 (W 0.09379) | 31.703 ± 0.0459334 (W 1.05923) | - | 🔵 colmat 9.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 5.79015 ± 1.51634 (W 0.0247356) | 18.8154 ± 0.0707965 (W 0.74097) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.43655 ± 0.0375723 (W 0.0620317) | 73.4398 ± 0.724953 (W 1.5524) | - | 🔵 colmat 8.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 21.3908 ± 0.251486 (W 0.620059) | 40.6344 ± 0.11512 (W 0.622812) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.417607 ± 0.000788691 (W 0.0034268) | 0.748267 ± 0.0235844 (W 0.0287998) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.544343 ± 0.0040443 (W 0.00392243) | 0.573862 ± 0.0128228 (W 0.0187712) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.31863 ± 0.00188559 (W 0.00216592) | 0.769806 ± 0.0121553 (W 0.0370518) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.543043 ± 0.00226875 (W 0.00258942) | 0.553393 ± 0.0256262 (W 0.0209124) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 1.01551 ± 0.0034551 (W 0.00445148) | 3.42605 ± 0.226477 (W 0.15217) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 2.18985 ± 0.0468322 (W 0.138151) | 2.8293 ± 0.0415613 (W 0.0623988) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.0799 ± 0.00376041 (W 0.00749237) | 3.6043 ± 0.248101 (W 0.135014) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 2.11424 ± 0.0529125 (W 0.0457626) | 2.37716 ± 0.148292 (W 0.117427) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.84781 ± 0.0486453 (W 0.00783732) | 4.36866 ± 0.0991372 (W 0.461699) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.45661 ± 0.128023 (W 0.0107221) | 7.40383 ± 0.807789 (W 0.0588063) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 3.85037 ± 0.102936 (W 0.0123588) | 7.396 ± 0.072684 (W 0.080917) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 5.67375 ± 0.0188617 (W 0.0282757) | 15.4749 ± 0.108588 (W 0.112561) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.123606 ± 0.000431393 (W 0.00092965) | 0.400357 ± 0.0370989 (W 0.0329862) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.147395 ± 0.0012663 (W 0.00174809) | 0.238423 ± 0.0030215 (W 0.014501) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.114946 ± 0.000486758 (W 0.00120082) | 0.447786 ± 0.0102977 (W 0.0399726) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.143226 ± 0.00371525 (W 0.00275142) | 0.232323 ± 0.00687881 (W 0.0122861) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.379448 ± 0.0081064 (W 0.00267353) | 1.26012 ± 0.00965844 (W 0.045345) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.548883 ± 0.0131405 (W 0.00788921) | 1.11439 ± 0.016441 (W 0.108101) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.370768 ± 0.00322582 (W 0.0024645) | 1.29573 ± 0.0522595 (W 0.425993) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.570712 ± 0.00389466 (W 0.00568104) | 1.03838 ± 0.00223581 (W 0.0266312) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.02669 ± 0.011388 (W 0.0103802) | 27.6609 ± 0.210303 (W 0.980128) | - | 🔵 colmat 9.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 5.2429 ± 0.028568 (W 0.0755583) | 18.2131 ± 0.18639 (W 0.65506) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 7.45088 ± 0.0716475 (W 0.48233) | 63.8735 ± 0.218502 (W 1.10966) | - | 🔵 colmat 8.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 13.3815 ± 0.0785691 (W 0.0644208) | 39.1197 ± 0.180202 (W 1.06126) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.30022 ± 0.00177157 (W 0.00254314) | 0.698788 ± 0.0195499 (W 0.0244544) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.33621 ± 0.00037822 (W 0.00206689) | 0.498144 ± 0.00865431 (W 0.0167561) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.298031 ± 0.00233904 (W 0.00195646) | 0.722397 ± 0.0188415 (W 0.0242216) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.526384 ± 0.00714475 (W 0.00439667) | 0.504254 ± 0.0172257 (W 0.0157184) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.896242 ± 0.00144201 (W 0.00336539) | 3.17949 ± 0.0614324 (W 0.0915271) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 2.07158 ± 0.127064 (W 0.0983535) | 2.5217 ± 0.036861 (W 0.0676706) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1` | 0.95512 ± 0.00701899 (W 0.00336971) | 3.30935 ± 0.0255487 (W 0.0459817) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 2.05773 ± 0.0312984 (W 0.00334624) | 2.26655 ± 0.0426978 (W 0.0589268) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.14622 ± 0.0139208 (W 0.00556156) | 9.27913 ± 0.0546705 (W 0.0837235) | 4.73369 ± 0.0218511 (W 0.0278307) | 🔵 colmat 2.95× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 4.43485 ± 1.8694 (W 0.861851) | 10.4577 ± 0.509369 (W 0.912178) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 7.27003 ± 0.0951647 (W 0.625363) | 18.4887 ± 0.0967831 (W 1.51151) | 8.60061 ± 0.0573519 (W 0.110519) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 16.9045 ± 0.0658511 (W 0.108686) | 21.6772 ± 0.0248941 (W 1.26659) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.247562 ± 0.00112722 (W 0.00119208) | 0.482465 ± 0.0309346 (W 0.0272579) | 0.218103 ± 0.000650333 (W 0.0017332) | 🔵 colmat 1.95× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.486305 ± 0.00327273 (W 0.00332018) | 0.553972 ± 0.0105897 (W 0.0474392) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.261351 ± 0.00143219 (W 0.00190134) | 0.498795 ± 0.0259417 (W 0.0232973) | 0.221394 ± 0.00145416 (W 0.00144176) | 🔵 colmat 1.91× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.497815 ± 0.00233029 (W 0.00195849) | 0.526564 ± 0.0142131 (W 0.0183451) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.862513 ± 0.00253612 (W 0.00595072) | 2.10262 ± 0.0256684 (W 0.0738304) | 1.9693 ± 0.108655 (W 0.0172648) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 1.85876 ± 0.000903899 (W 0.00441119) | 2.81909 ± 0.0846375 (W 0.0622648) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 0.909352 ± 0.00109831 (W 0.00372911) | 2.11564 ± 0.00828338 (W 0.0722145) | 1.97308 ± 0.00860825 (W 0.0138891) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 1.85743 ± 0.015928 (W 0.080715) | 2.4104 ± 0.244948 (W 0.0480748) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.1729 ± 0.00630248 (W 0.00949454) | 2.67931 ± 0.0349779 (W 0.0387562) | 3.00397 ± 0.0339284 (W 0.0284588) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-openblas` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 2.00252 ± 0.0361641 (W 0.0065383) | 3.31652 ± 0.00648597 (W 0.0732987) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 2.63448 ± 0.0221215 (W 0.00895043) | 4.70199 ± 0.0658194 (W 0.0839591) | 5.76724 ± 0.0334245 (W 0.0174657) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 4.70822 ± 0.0524571 (W 0.0131213) | 6.27962 ± 0.0479193 (W 0.0729128) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.112027 ± 0.00165475 (W 0.00223549) | 0.192294 ± 0.00222857 (W 0.00891664) | 0.168295 ± 0.000379329 (W 0.000883133) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.145385 ± 0.000938433 (W 0.00171057) | 0.233913 ± 0.0149137 (W 0.00891627) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.103177 ± 0.00074505 (W 0.00114745) | 0.187894 ± 0.00427857 (W 0.0113368) | 0.143455 ± 0.000858097 (W 0.00129334) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.144465 ± 0.0017021 (W 0.00331273) | 0.237483 ± 0.00464771 (W 0.00781849) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.341719 ± 0.00308263 (W 0.00456535) | 0.873293 ± 0.0140228 (W 0.0375119) | 0.548972 ± 0.00126227 (W 0.00152829) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.523494 ± 0.00479795 (W 0.00381883) | 1.11037 ± 0.0330416 (W 0.0361771) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.348449 ± 0.00328812 (W 0.00251797) | 0.840913 ± 0.0300113 (W 0.0142172) | 0.548513 ± 0.00779575 (W 0.0018641) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.483875 ± 0.00122985 (W 0.00325549) | 1.07518 ± 0.0484712 (W 0.0273831) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.58805 ± 0.00928701 (W 0.00750451) | 8.24901 ± 0.0447982 (W 0.119242) | 4.17352 ± 0.0326441 (W 0.014989) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.9303 ± 0.112698 (W 0.0218349) | 9.83742 ± 0.417984 (W 0.70421) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 6.42116 ± 0.0447452 (W 0.0413695) | 16.4516 ± 0.192407 (W 0.361145) | 7.52892 ± 0.0305007 (W 0.13578) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 9.55085 ± 0.115484 (W 0.0851861) | 21.1188 ± 0.517805 (W 1.48949) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.224133 ± 0.00174846 (W 0.00182668) | 0.396078 ± 0.0068102 (W 0.025397) | 0.794675 ± 0.112853 (W 0.00754049) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 3.55× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.29955 ± 0.00257835 (W 0.00281277) | 0.479835 ± 0.00912308 (W 0.00823478) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.235952 ± 0.000784128 (W 0.00235528) | 0.440906 ± 0.0119049 (W 0.0208782) | 0.806025 ± 0.0116981 (W 0.0785732) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.476415 ± 0.00229991 (W 0.00413239) | 0.497804 ± 0.0104547 (W 0.0200866) | - | · | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.752606 ± 0.0030324 (W 0.00395573) | 1.87601 ± 0.0406996 (W 0.06224) | 1.84601 ± 0.0124951 (W 0.0161886) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-openblas` |  |
| `solve/n511/b1 [api-inclusive]` | 1.77235 ± 0.0418334 (W 0.00559748) | 2.48271 ± 0.06614 (W 0.0744577) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1` | 0.778016 ± 0.00147352 (W 0.006469) | 1.98209 ± 0.0261282 (W 0.0471604) | 1.83758 ± 0.0052359 (W 0.022481) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 1.75804 ± 0.00989471 (W 0.00442885) | 2.27662 ± 0.0582428 (W 0.0689213) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.79535 ± 0.0270003 (W 0.0933662) | 35.1728 ± 0.0108889 (W 1.71819) | - | 🔵 colmat 4.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 17.2109 ± 0.283369 (W 0.146472) | 23.3148 ± 0.198706 (W 1.02013) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 23.811 ± 0.370064 (W 0.753389) | 78.877 ± 0.653809 (W 1.72717) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 39.5329 ± 0.119377 (W 1.04037) | 70.7082 ± 1.37353 (W 1.44216) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.63881 ± 0.00201277 (W 0.00452252) | 1.01561 ± 0.0273313 (W 0.0315747) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 1.04985 ± 0.00151714 (W 0.00319649) | 1.03467 ± 0.0136581 (W 0.0246852) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.616831 ± 0.0016815 (W 0.00385584) | 0.989099 ± 0.00905501 (W 0.0460836) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 1.05984 ± 0.0060499 (W 0.0049172) | 0.896462 ± 0.0308332 (W 0.0347551) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 1.94797 ± 0.00307998 (W 0.0115074) | 4.21993 ± 0.0111534 (W 0.0654693) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.97565 ± 0.0137089 (W 0.0242933) | 4.0899 ± 0.142538 (W 0.0418988) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 2.01047 ± 0.00304523 (W 0.00588948) | 4.27611 ± 0.0486592 (W 0.112118) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.97069 ± 0.0140075 (W 0.0169571) | 3.88761 ± 0.0565532 (W 0.0519406) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.11469 ± 0.0324878 (W 0.00891709) | 6.53916 ± 0.114669 (W 0.183303) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.13313 ± 0.0345415 (W 0.0350854) | 9.16384 ± 1.26227 (W 0.105565) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 7.19632 ± 0.13514 (W 0.0807786) | 13.0854 ± 0.614072 (W 0.160199) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 20.0496 ± 0.0721511 (W 0.183499) | 35.9031 ± 1.46865 (W 0.457091) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.276102 ± 0.00442329 (W 0.00168165) | 0.773856 ± 0.0891017 (W 0.11393) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.33173 ± 0.000443126 (W 0.00163062) | 0.473345 ± 0.0154791 (W 0.0217358) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.245763 ± 0.00174517 (W 0.00108345) | 0.843843 ± 0.103624 (W 0.147771) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.309191 ± 0.0055204 (W 0.00208388) | 0.451345 ± 0.00959246 (W 0.0108664) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.790775 ± 0.0031402 (W 0.00182996) | 2.40118 ± 0.0908041 (W 0.165181) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.19471 ± 0.00494822 (W 0.00605556) | 1.74884 ± 0.017247 (W 0.0250824) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.751716 ± 0.00756285 (W 0.00211185) | 2.27845 ± 0.0137722 (W 0.137054) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.27095 ± 0.00630064 (W 0.0189393) | 1.60947 ± 0.0174831 (W 0.0219283) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 7.28154 ± 0.00922703 (W 0.0202214) | 31.0769 ± 4.12404 (W 0.762506) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 12.0086 ± 0.134981 (W 0.41637) | 24.0811 ± 1.79208 (W 1.08137) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 23.3135 ± 0.171282 (W 0.906365) | 72.249 ± 1.6972 (W 1.45918) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 39.8042 ± 0.410023 (W 0.593944) | 78.8687 ± 0.650333 (W 0.505188) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.518134 ± 0.0032831 (W 0.00373397) | 0.95654 ± 0.0371729 (W 0.0243058) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 1.05601 ± 0.00535616 (W 0.00486268) | 0.845984 ± 0.0127596 (W 0.0353252) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.568872 ± 0.000859826 (W 0.00397703) | 0.929751 ± 0.00801505 (W 0.0279378) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 1.06432 ± 0.00705526 (W 0.00351265) | 0.843384 ± 0.0191453 (W 0.0475855) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.73271 ± 0.00482359 (W 0.0197439) | 4.02277 ± 0.0460561 (W 0.0473748) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.73511 ± 0.0398389 (W 0.0395536) | 3.69303 ± 0.0107052 (W 0.0561457) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.78173 ± 0.00569026 (W 0.00556104) | 4.02928 ± 0.0590789 (W 0.0491763) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.82454 ± 0.0123236 (W 0.00621954) | 5.32371 ± 0.0482561 (W 0.066562) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.87473 ± 0.0536189 (W 0.0249012) | 13.1593 ± 0.0413588 (W 0.149534) | 7.44259 ± 0.0310612 (W 0.589493) | 🔵 colmat 1.91× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) |  |
| `lu/n1024/b1 [api-inclusive]` | 15.3865 ± 0.354032 (W 0.25066) | 15.7791 ± 0.20528 (W 1.02705) | - | · | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 17.7226 ± 0.208276 (W 1.0363) | 28.9298 ± 0.0431352 (W 1.53679) | 16.6734 ± 0.0919267 (W 0.238014) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-openblas` (marginal: spread 0.99 of the difference) |  |
| `lu/n1536/b1 [api-inclusive]` | 36.2122 ± 0.240083 (W 0.853211) | 51.1057 ± 0.340362 (W 1.76991) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.498584 ± 0.00199769 (W 0.00539477) | 0.825515 ± 0.0329299 (W 0.0250525) | 0.93941 ± 0.0121204 (W 0.186288) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.988279 ± 0.00147713 (W 0.00331063) | 0.994439 ± 0.0264217 (W 0.0406598) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.518724 ± 0.000975433 (W 0.00205946) | 0.822474 ± 0.0334092 (W 0.0666714) | 0.95279 ± 0.00644435 (W 0.00934654) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 1.01107 ± 0.00319079 (W 0.00311901) | 0.894132 ± 0.00889485 (W 0.0448982) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.67653 ± 0.00242486 (W 0.0184752) | 3.20837 ± 0.0281673 (W 0.0409891) | 2.09731 ± 0.00197051 (W 0.0149236) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n511/b1 [api-inclusive]` | 3.70653 ± 0.00638253 (W 0.00960585) | 4.17639 ± 0.031504 (W 0.0406565) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.71748 ± 0.00586618 (W 0.00426862) | 3.42899 ± 0.0261849 (W 0.119124) | 2.12116 ± 0.0154401 (W 0.0133958) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 3.70704 ± 0.00985955 (W 0.0470515) | 3.92127 ± 0.00511371 (W 0.0638406) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.81326 ± 0.00528407 (W 0.00648011) | 4.20059 ± 0.081168 (W 0.0527294) | 4.16923 ± 0.0152289 (W 0.0138586) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 4.25862 ± 0.0780063 (W 0.0300108) | 5.3121 ± 0.0841287 (W 0.0635056) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 7.04828 ± 0.479255 (W 0.659432) | 8.83772 ± 0.520868 (W 0.0952127) | 9.27198 ± 0.0998026 (W 0.0160017) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 18.5861 ± 0.145049 (W 0.167281) | 22.767 ± 0.157884 (W 0.339578) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.256372 ± 0.00102196 (W 0.00212777) | 0.368008 ± 0.0108592 (W 0.0153301) | 0.446326 ± 0.00186968 (W 0.00333778) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.329839 ± 0.00572676 (W 0.0019924) | 0.472005 ± 0.0113402 (W 0.0154854) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.238643 ± 0.00039945 (W 0.00264057) | 0.376878 ± 0.00578092 (W 0.0205986) | 0.451696 ± 0.000227685 (W 0.00190134) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.30889 ± 0.00107156 (W 0.00275561) | 0.467395 ± 0.0126788 (W 0.0187545) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.764596 ± 0.00184057 (W 0.0678533) | 1.37995 ± 0.0263927 (W 0.0299707) | 1.65989 ± 0.00338104 (W 0.0477804) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 1.08783 ± 0.00662036 (W 0.00469764) | 1.77725 ± 0.0303473 (W 0.101775) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.731658 ± 0.00367118 (W 0.00242918) | 1.33538 ± 0.0392308 (W 0.0154913) | 1.08388 ± 0.00392565 (W 0.00295722) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.13748 ± 0.0382421 (W 0.00545466) | 1.57765 ± 0.0657268 (W 0.0463349) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.41261 ± 0.156534 (W 0.126207) | 12.1274 ± 0.0948576 (W 0.152598) | 7.23554 ± 0.0285342 (W 0.0592773) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 9.60223 ± 0.00936669 (W 0.129749) | 15.2105 ± 0.229685 (W 0.926337) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 16.4465 ± 0.0701233 (W 0.0884049) | 27.1223 ± 0.0506562 (W 1.16613) | 17.2353 ± 0.378949 (W 0.108442) | 🔵 colmat 1.65× faster than `faer` | · |  |
| `solve/n1536/b1 [api-inclusive]` | 35.4475 ± 0.177245 (W 0.699501) | 50.3398 ± 0.138901 (W 0.997936) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.446526 ± 0.00243132 (W 0.00237774) | 0.715047 ± 0.0141091 (W 0.0253002) | 0.912481 ± 0.00428176 (W 0.00480793) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.978699 ± 0.00529627 (W 0.00717493) | 0.923841 ± 0.0186656 (W 0.100576) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.462515 ± 0.00263975 (W 0.003675) | 0.716198 ± 0.00723028 (W 0.0280955) | 0.926221 ± 0.00113133 (W 0.00536486) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 1.01569 ± 0.00600725 (W 0.00338983) | 0.876542 ± 0.00922973 (W 0.0247674) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.46769 ± 0.00646862 (W 0.00440232) | 3.08794 ± 0.0210022 (W 0.0236023) | 2.0043 ± 0.0108209 (W 0.0624886) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n511/b1 [api-inclusive]` | 3.51084 ± 0.0143719 (W 0.00967967) | 3.70246 ± 0.0243125 (W 0.0318864) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.50228 ± 0.0071455 (W 0.00647014) | 3.07099 ± 0.0145098 (W 0.0496289) | 2.03481 ± 0.00725785 (W 0.00979859) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 3.56882 ± 0.00785132 (W 0.00832364) | 5.28421 ± 0.0791359 (W 0.302615) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.33018 ± 0.00861699 (W 0.00969846) | 2.75729 ± 0.098589 (W 0.147725) | 1.91577 ± 0.00145021 (W 0.0986978) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 6.57292 ± 0.118105 (W 0.144367) | 6.64397 ± 0.0397422 (W 0.0955461) | 6.29786 ± 0.0120008 (W 0.078689) | · | · |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.3368 ± 0.00417822 (W 0.00666772) | 2.76013 ± 0.0695181 (W 0.281596) | 1.9258 ± 0.00967068 (W 0.0954394) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.67 of the difference) | 🔴 colmat 1.21× slower than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 6.60341 ± 0.0417326 (W 0.117113) | 6.5814 ± 0.0511749 (W 0.091283) | 6.31104 ± 0.00754169 (W 0.00899245) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.11935 ± 0.00613445 (W 0.0777913) | 7.12914 ± 0.0111144 (W 0.0644113) | 7.77501 ± 0.0170655 (W 0.0297495) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 22.6552 ± 0.205877 (W 0.443047) | 22.7483 ± 0.250334 (W 0.324735) | 25.818 ± 0.233912 (W 0.0969408) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.12382 ± 0.0502717 (W 0.0344837) | 7.13538 ± 0.0199608 (W 0.0610496) | 7.78162 ± 0.0296405 (W 0.00813284) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 22.2051 ± 0.207276 (W 0.283026) | 22.6557 ± 0.0898876 (W 0.200465) | 25.5638 ± 0.0510507 (W 1.22842) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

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
- measured binary SHA-256: `64aa6bc7211d8c733f63d36deb4163a6b6597706e76f4c1d7c272571a5d1157d`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-large-openblas-t16-all --regimes linalg-large,gemm-large,linalg-boundary`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T103637Z-p276.2-large-openblas-t16-all/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2941217.294 kHz, median 2972439.0 kHz; max 56.5 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (9 cell(s), 2090 sample(s))  **WARNING: run0-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (100 sample(s) across 9 cell(s); recorded; run kept).**
</details>

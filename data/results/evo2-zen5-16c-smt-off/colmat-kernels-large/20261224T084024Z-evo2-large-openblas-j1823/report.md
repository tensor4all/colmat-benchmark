# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T08:50:23.165108Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.74%, worst 1147.52% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 85 of 348 engine cells exceed 5% and carry `!`; median within-process relative SD 1.01%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.4804 ± 0.0816562 (W 0.00827163) | 31.9916 ± 0.129442 (W 0.837443) | - | 🔵 colmat 9.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 5.73564 ± 0.318299 (W 0.0191669) | 18.7852 ± 0.5316 (W 0.343641) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.42974 ± 0.0221548 (W 0.0507802) | 91.7389 ± 5.22823 (W 25.5247) | - | 🔵 colmat 10.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1 [api-inclusive]` | 20.6928 ± 0.653316 (W 0.557934) | 40.6224 ± 0.0535902 (W 7.42438) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.419267 ± 0.00532012 (W 0.00801519) | 0.767125 ± 0.0105247 (W 0.0583027) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.539023 ± 0.00248131 (W 0.00238904) | 0.600601 ± 0.0348284 (W 0.0462397) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.32009 ± 0.001403 (W 0.0023043) | 0.793845 ± 0.0336615 (W 0.0265672) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.540293 ± 0.00372406 (W 0.00331957) | 0.551722 ± 0.00710833 (W 0.0200541) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.01345 ± 0.00805351 (W 0.00541361) | 3.50259 ± 0.0322687 (W 0.781665) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 2.13837 ± 0.00197133 (W 0.00566465) | 2.83863 ± 0.0279245 (W 0.0602471) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.08228 ± 0.00340471 (W 0.335529) | 3.49721 ± 0.0612516 (W 0.0494768) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 2.15159 ± 0.0200178 (W 0.00850232) | 2.44795 ± 0.105628 (W 0.0584664) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.82921 ± 0.0159389 (W 0.00545262) | 4.10991 ± 0.0411512 (W 0.111554) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.45719 ± 0.273817 (W 0.701303) | 7.36466 ± 37.6499 (W 0.0797314) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 3.79351 ± 0.00624202 (W 0.0182771) | 7.4711 ± 0.2367 (W 0.148372) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 6.26682 ± 0.105221 (W 0.307204) | 15.5877 ± 0.116644 (W 0.200707) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.123606 ± 0.00263441 (W 0.000749146) | 0.346979 ± 0.00419908 (W 0.0333377) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.147065 ± 0.00152844 (W 0.000952556) | 0.252362 ± 0.00336902 (W 0.0132962) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.115867 ± 0.00285804 (W 0.0012553) | 0.363949 ± 0.0570676 (W 0.0408976) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.149365 ± 0.00229243 (W 0.00238308) | 0.248872 ± 0.00626027 (W 0.0135425) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.381388 ± 0.0019116 (W 0.00310522) | 1.18214 ± 0.0374605 (W 0.0692001) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.516594 ± 0.00250711 (W 0.0019947) | 1.1192 ± 0.0207856 (W 0.0202613) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.368159 ± 0.000873802 (W 0.00183219) | 1.23576 ± 0.0767496 (W 0.0471318) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.573682 ± 0.0111078 (W 0.00327012) | 1.08189 ± 0.00753349 (W 0.0280803) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.19174 ± 0.0124048 (W 0.00692584) | 27.2531 ± 0.997694 (W 1.24225) | - | 🔵 colmat 8.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 5.20887 ± 0.103893 (W 0.0879923) | 18.0515 ± 0.312734 (W 1.1274) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 7.5949 ± 0.0162131 (W 0.0169101) | 61.8865 ± 0.701146 (W 1.23666) | - | 🔵 colmat 8.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 13.216 ± 0.111069 (W 0.177977) | 39.5458 ± 0.160404 (W 1.98954) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.302411 ± 0.00119304 (W 0.00272883) | 0.736216 ± 0.0159932 (W 0.0349702) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.332879 ± 0.00143667 (W 0.00245127) | 0.527693 ± 0.0358924 (W 0.0298061) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.298951 ± 0.00334217 (W 0.00146279) | 0.714787 ± 0.041906 (W 0.0277686) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.526043 ± 0.00330279 (W 0.00345036) | 0.506914 ± 0.0178487 (W 0.0106211) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.890382 ± 0.00122328 (W 0.0035185) | 3.2401 ± 0.0290127 (W 0.0819675) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 2.07703 ± 0.00335872 (W 0.00606859) | 2.47411 ± 0.0327804 (W 0.0797685) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.96239 ± 0.00111052 (W 0.00371228) | 3.29855 ± 0.0111534 (W 0.107001) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 2.0682 ± 0.0102297 (W 0.00729294) | 2.34469 ± 0.0799784 (W 0.0699879) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.11214 ± 0.012779 (W 0.0240399) | 9.71128 ± 0.0746711 (W 0.298313) | 6.92926 ± 0.16462 (W 0.0140803) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 6.99017 ± 1.64792 (W 0.0282153) | 10.9733 ± 0.450177 (W 3.82327) | - | 🔵 colmat 1.57× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 7.24162 ± 0.0156634 (W 0.0761834) | 19.2576 ± 0.668167 (W 17.7496) | 14.0588 ± 1.41757 (W 0.0852807) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.94× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1536/b1 [api-inclusive]` | 16.7232 ± 0.481321 (W 0.133795) | 22.3173 ± 0.391746 (W 0.400949) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.246302 ± 0.00192858 (W 0.00159692) | 0.472245 ± 0.0307456 (W 0.0257855) | 0.219563 ± 0.00131053 (W 0.00135723) | 🔵 colmat 1.92× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.485445 ± 0.00307357 (W 0.00295335) | 0.560732 ± 0.0358885 (W 0.0501601) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.259342 ± 0.000883572 (W 0.00190594) | 0.466855 ± 0.0319968 (W 0.0198341) | 0.222133 ± 0.000771838 (W 0.000919984) | 🔵 colmat 1.80× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.494945 ± 0.000345302 (W 0.0010331) | 0.543183 ± 0.0387082 (W 0.0211439) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.863463 ± 0.00170326 (W 0.00483005) | 2.14088 ± 0.0813075 (W 0.0571095) | 2.43457 ± 0.0733816 (W 0.0141543) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 1.84315 ± 0.00679415 (W 0.00645916) | 3.00045 ± 0.0966683 (W 0.2595) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 0.905181 ± 0.00493254 (W 0.00856454) | 2.25201 ± 0.315538 (W 0.106665) | 2.45137 ± 0.0466248 (W 0.0104481) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n513/b1 [api-inclusive]` | 1.83591 ± 0.00560645 (W 0.00642448) | 2.42571 ± 0.0662112 (W 0.104943) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.15931 ± 0.00299787 (W 0.00417171) | 2.60303 ± 0.0391359 (W 0.242989) | 3.17263 ± 0.330352 (W 0.0177482) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 1.99655 ± 0.00352804 (W 0.00514468) | 3.26324 ± 0.0127198 (W 0.0594976) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 2.65436 ± 0.0468585 (W 0.0103644) | 5.01706 ± 0.649528 (W 0.655171) | 6.05211 ± 0.124309 (W 0.013215) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 4.73298 ± 0.0115273 (W 0.00968437) | 6.33711 ± 5.24837 (W 0.161651) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.109417 ± 0.00129108 (W 0.00216086) | 0.196244 ± 0.00410742 (W 0.00832103) | 0.169105 ± 0.000715022 (W 0.00115095) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.144926 ± 0.00127039 (W 0.00130409) | 0.251002 ± 0.0108817 (W 0.0114) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.104807 ± 0.00114752 (W 0.00145807) | 0.193294 ± 0.00391032 (W 0.010381) | 0.146615 ± 0.000919944 (W 0.00171305) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.142276 ± 0.00067939 (W 0.00190465) | 0.239582 ± 0.010959 (W 0.00693079) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.346769 ± 0.00189128 (W 0.00186441) | 0.871593 ± 0.00479895 (W 0.00999367) | 0.555273 ± 0.00357562 (W 0.00274612) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.507674 ± 0.00149663 (W 0.00396804) | 1.13244 ± 0.0623315 (W 0.0225668) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.349668 ± 0.00299599 (W 0.00349411) | 0.872503 ± 0.0177771 (W 0.014576) | 0.552803 ± 0.00320566 (W 0.00344165) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.482405 ± 0.00152844 (W 0.00359171) | 1.0507 ± 0.00243176 (W 0.0260507) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.62389 ± 0.00724251 (W 0.00610327) | 8.34365 ± 0.239448 (W 0.0667295) | 6.41048 ± 0.04653 (W 0.0227585) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 3.94306 ± 0.0312888 (W 0.00931003) | 9.9972 ± 0.656874 (W 0.124941) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 6.40864 ± 0.023608 (W 0.0174502) | 17.2484 ± 0.233521 (W 17.4463) | 13.1939 ± 0.0371906 (W 0.0555637) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.06× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 9.5727 ± 0.0221339 (W 0.076858) | 21.1697 ± 0.0389479 (W 2.08751) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.222193 ± 0.000805316 (W 0.00184571) | 0.434516 ± 0.0161788 (W 0.0168503) | 0.984429 ± 0.0082882 (W 0.00548782) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 4.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.29813 ± 0.00100802 (W 0.00211492) | 0.478655 ± 0.0316548 (W 0.0219929) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.236242 ± 0.00041919 (W 0.00113153) | 0.428727 ± 0.00786999 (W 0.0193142) | 0.95681 ± 0.0354125 (W 0.0104488) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 4.05× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.470655 ± 0.00638306 (W 0.00371211) | 0.497854 ± 0.0111917 (W 0.0175927) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.730047 ± 0.00353545 (W 0.00533751) | 1.89076 ± 0.0717339 (W 0.0531941) | 2.33199 ± 0.0084186 (W 0.0223062) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.76601 ± 0.00957377 (W 0.0039531) | 2.56046 ± 0.120086 (W 0.331871) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1` | 0.778625 ± 0.0287455 (W 0.00441914) | 2.02851 ± 0.0641795 (W 0.064782) | 2.32037 ± 0.0415331 (W 0.013229) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 2.98× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n513/b1 [api-inclusive]` | 1.76348 ± 0.0156824 (W 0.00172501) | 2.42867 ± 0.0941009 (W 0.438299) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.63012 ± 0.0129275 (W 0.0144822) | 35.8721 ± 0.627145 (W 4.11562) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 16.4025 ± 0.208048 (W 0.139961) | 23.1735 ± 0.165781 (W 2.33818) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 23.6447 ± 0.279547 (W 0.113102) | 123.791 ± 25.5161 (W 53.0635) | - | 🔵 colmat 5.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1 [api-inclusive]` | 39.2958 ± 0.368256 (W 0.162163) | 71.1563 ± 3.76139 (W 0.650442) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.61854 ± 0.00320194 (W 0.00501916) | 1.00673 ± 0.00326229 (W 0.0435265) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 1.03667 ± 0.0027868 (W 0.00516162) | 1.05764 ± 0.0195781 (W 0.0362448) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.609171 ± 0.0011049 (W 0.00320808) | 0.961669 ± 0.00317096 (W 0.0405989) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 1.04648 ± 0.00221378 (W 0.00403117) | 0.94836 ± 0.0349431 (W 0.683671) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 1.91167 ± 0.0033598 (W 0.0119274) | 4.18363 ± 0.0803586 (W 0.110198) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.91114 ± 0.00796772 (W 0.00734976) | 4.26237 ± 0.221361 (W 0.104255) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 1.98064 ± 0.00704731 (W 0.00444374) | 4.17157 ± 0.125821 (W 0.101372) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 3.90883 ± 0.0172004 (W 0.00600145) | 3.9476 ± 0.0230477 (W 0.0444781) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.22763 ± 0.00946324 (W 0.00574431) | 6.22057 ± 0.0894691 (W 0.2309) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.04734 ± 0.0411823 (W 0.0154884) | 11.0082 ± 0.814013 (W 1.24263) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 7.30387 ± 0.0464886 (W 0.0444766) | 12.9414 ± 0.0704077 (W 0.129096) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 19.967 ± 0.243347 (W 0.138872) | 33.485 ± 1.90867 (W 0.383093) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.275771 ± 0.000610109 (W 0.0021264) | 0.742686 ± 0.0859122 (W 0.0856863) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.328029 ± 0.00406423 (W 0.00205307) | 0.488505 ± 0.00300466 (W 0.0134293) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.245362 ± 0.00755703 (W 0.00139817) | 0.752716 ± 0.0672392 (W 0.0951759) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.30288 ± 0.00338421 (W 0.00301234) | 0.473895 ± 3.13634 (W 0.0131497) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.785475 ± 0.00166051 (W 0.00215181) | 2.2587 ± 0.0983677 (W 0.125691) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.19407 ± 0.00225961 (W 0.00646691) | 1.79725 ± 0.0257167 (W 0.096164) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.747886 ± 0.00258913 (W 0.00189639) | 2.29244 ± 0.0867149 (W 0.0803591) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.26071 ± 0.00695375 (W 0.0354752) | 1.64696 ± 0.0339831 (W 0.0293717) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 7.11291 ± 0.0305188 (W 0.032516) | 31.744 ± 1.9405 (W 0.261055) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 11.8403 ± 0.0863268 (W 0.0742842) | 23.473 ± 1.52435 (W 0.433365) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 22.5365 ± 0.052337 (W 0.229967) | 72.9984 ± 18.0709 (W 4.19014) | - | 🔵 colmat 3.24× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1 [api-inclusive]` | 38.9094 ± 0.883521 (W 0.361411) | 77.5378 ± 4.2401 (W 0.813345) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.493954 ± 0.00281426 (W 0.00207708) | 0.924221 ± 0.00839623 (W 0.0415819) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 1.04176 ± 0.0143276 (W 0.00945659) | 0.903441 ± 0.0159804 (W 0.0213745) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.552963 ± 0.00279585 (W 0.00245683) | 0.92842 ± 0.0361621 (W 0.0242896) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 1.04469 ± 0.00262915 (W 0.00370397) | 0.892322 ± 0.0133672 (W 0.0344281) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.68754 ± 0.0102483 (W 0.00348985) | 4.02619 ± 0.0470062 (W 0.090996) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.68937 ± 0.0181718 (W 0.00609743) | 3.72004 ± 0.0560086 (W 0.270842) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.74211 ± 0.00644873 (W 0.00325908) | 3.99106 ± 0.0390277 (W 0.0908787) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.77986 ± 0.0342767 (W 0.00886774) | 5.43207 ± 0.0795352 (W 0.184489) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.7314 ± 0.00746746 (W 0.0203281) | 13.0847 ± 0.10969 (W 0.222228) | 11.6713 ± 0.110574 (W 0.0385742) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 14.7113 ± 0.110025 (W 0.141647) | 15.9497 ± 9.2554 (W 1.31131) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 16.9363 ± 0.0531013 (W 0.110769) | 28.9329 ± 0.126809 (W 0.22031) | 25.3427 ± 0.194354 (W 0.199429) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 35.8348 ± 0.309131 (W 0.296332) | 51.863 ± 0.34099 (W 89.8457) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.487755 ± 0.00187072 (W 0.00388615) | 0.850413 ± 0.030108 (W 0.0311185) | 1.18648 ± 0.0156533 (W 0.00901732) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.978129 ± 0.00122721 (W 0.00371746) | 1.04908 ± 0.0281114 (W 0.0257499) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.511654 ± 0.00151163 (W 0.00449612) | 0.770196 ± 0.0307776 (W 0.0372534) | 1.19906 ± 0.00259973 (W 0.00732244) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.993758 ± 0.00236584 (W 0.00246162) | 0.9341 ± 0.0613172 (W 0.0473771) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 1.64442 ± 0.0127412 (W 0.0054313) | 3.50562 ± 0.124897 (W 0.153899) | 3.11928 ± 0.00923806 (W 0.0110771) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 3.68713 ± 0.0230312 (W 0.0104649) | 4.16937 ± 0.0185229 (W 0.0634638) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.68494 ± 0.0057712 (W 0.00286249) | 3.38265 ± 0.0227845 (W 0.0726942) | 3.16285 ± 0.00580659 (W 0.00640648) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 3.65816 ± 0.0166347 (W 0.0069873) | 3.86517 ± 0.0686781 (W 0.170859) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.84239 ± 0.015771 (W 0.00833202) | 4.09359 ± 0.0558478 (W 0.0391004) | 4.4938 ± 0.145019 (W 0.0240332) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 4.2442 ± 0.0241319 (W 0.0118921) | 5.36512 ± 0.0520674 (W 0.0784332) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 6.83957 ± 0.0189303 (W 0.01869) | 8.88008 ± 0.407085 (W 0.0637109) | 10.0767 ± 0.180517 (W 0.0196852) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 18.4976 ± 0.173896 (W 0.201554) | 22.4889 ± 0.855956 (W 0.260188) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.256552 ± 0.00142378 (W 0.00194707) | 0.377748 ± 0.00386249 (W 0.010202) | 0.468796 ± 0.00541226 (W 0.00213767) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.3286 ± 0.00113062 (W 0.00354105) | 0.484625 ± 0.0113673 (W 0.0150999) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.234142 ± 0.00160815 (W 0.00266154) | 0.368038 ± 0.00830354 (W 0.0243253) | 0.482305 ± 0.00369221 (W 0.00447738) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.30519 ± 0.000139237 (W 0.00126744) | 0.449515 ± 0.0109832 (W 0.0143131) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.747977 ± 0.00464948 (W 0.0045147) | 1.42033 ± 0.0269796 (W 0.0289831) | 1.69431 ± 0.0155017 (W 0.00555939) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 1.07166 ± 0.00690946 (W 0.00507701) | 1.75829 ± 0.0107165 (W 0.0465824) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.728237 ± 0.00249093 (W 0.00299042) | 1.88921 ± 2.72766 (W 0.339663) | 1.18554 ± 0.00408257 (W 0.00512481) | · | 🔵 colmat 1.63× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.12304 ± 0.00898572 (W 0.0039311) | 1.63289 ± 5.35102 (W 0.650108) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.15653 ± 0.0174171 (W 0.0238484) | 12.1921 ± 0.135315 (W 0.186583) | 11.2261 ± 0.413522 (W 1.14724) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 9.46251 ± 0.0315925 (W 0.0244914) | 20.7349 ± 8.15201 (W 7.71712) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 16.1085 ± 0.363922 (W 0.0735354) | 27.3856 ± 0.17634 (W 0.204704) | 23.7842 ± 0.4074 (W 0.236263) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 34.7794 ± 0.427832 (W 0.40348) | 51.6172 ± 1.03472 (W 12.1575) | - | 🔵 colmat 1.48× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.432846 ± 0.000450814 (W 0.00183852) | 0.744267 ± 0.0264279 (W 0.0333207) | 1.17535 ± 0.0373977 (W 0.00830904) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.94404 ± 0.000969087 (W 0.00382022) | 0.899101 ± 0.0232493 (W 0.0347708) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.455635 ± 0.000221744 (W 0.00210942) | 0.712688 ± 0.00801423 (W 0.0284723) | 1.18058 ± 0.0234266 (W 0.0053421) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.968949 ± 0.00284483 (W 0.00215209) | 0.891862 ± 0.0295834 (W 0.0200225) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 1.41766 ± 0.00402392 (W 0.00692788) | 3.12988 ± 0.0373877 (W 0.465095) | 3.01021 ± 0.0262382 (W 0.0523051) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-openblas` |  |
| `solve/n511/b1 [api-inclusive]` | 3.43462 ± 0.0283544 (W 0.0136963) | 3.73129 ± 0.0724271 (W 0.0449229) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.46295 ± 0.0112504 (W 0.00482977) | 3.13885 ± 0.0221819 (W 0.367139) | 3.01931 ± 0.0172705 (W 0.0260364) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 3.52981 ± 0.0226634 (W 0.00685623) | 5.2468 ± 0.0240975 (W 0.0845876) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.32762 ± 0.0055428 (W 0.00884413) | 2.58911 ± 0.0694977 (W 0.1487) | 2.38793 ± 0.0425628 (W 0.00879749) | 🔵 colmat 1.11× faster than `faer` | · |  |
| `gemm/1536x1536x1536/b1` | 6.60573 ± 0.0130986 (W 0.0999449) | 6.64079 ± 0.0342882 (W 0.0904332) | 6.92757 ± 0.0119063 (W 0.0211548) | · | · |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.32813 ± 0.00475429 (W 0.00853648) | 2.76566 ± 0.107398 (W 0.140666) | 2.45719 ± 0.0441623 (W 0.0067515) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` (marginal: spread 0.68 of the difference) | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 6.4852 ± 0.116002 (W 0.137536) | 6.55248 ± 0.053853 (W 0.0668481) | 6.96346 ± 0.0594955 (W 0.0263257) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.11195 ± 0.0335539 (W 0.0267564) | 7.12955 ± 1.18628 (W 0.0447902) | 8.19633 ± 0.0621889 (W 0.0128178) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 22.5522 ± 4.46846 (W 0.593693) | 22.6591 ± 0.123262 (W 0.289471) | 26.9729 ± 0.0786995 (W 0.0658714) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.11037 ± 0.0135281 (W 0.014678) | 7.12243 ± 0.0347359 (W 0.0403088) | 8.14101 ± 0.0294704 (W 0.0282344) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 22.1325 ± 0.287303 (W 0.218304) | 22.7005 ± 0.0437195 (W 0.279319) | 26.7485 ± 0.102785 (W 0.0392215) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `e4281748f93b36864cf97828614d5fed12713b7e`
- toolkit commit: `ec01be2a6729722109f117e8b645999f044fb1a8`
- measured binary SHA-256: `89123f55053aee3ac55ed3eda3857f324e8158e43f64253be7d2264030e08d99`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-weekly-p14.23/large-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p14.23/large-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p14.23/large-openblas/extern/upstream-faer --label evo2-large-openblas-j1823 --reps 5 --aa 3 --prime-ms 250 --regimes linalg-boundary,linalg-large,gemm-large --no-publish --threads 16`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261224T084024Z-evo2-large-openblas-j1823/`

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
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2923144.919 kHz, median 2971051.5 kHz; max 58.375 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (9 cell(s), 398 sample(s))  **WARNING: run0-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (43 sample(s) across 9 cell(s); recorded; run kept).**
</details>

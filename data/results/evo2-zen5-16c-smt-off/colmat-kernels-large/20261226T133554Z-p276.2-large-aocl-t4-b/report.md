# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T14:14:39.699890Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.95%, worst 141.15% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 20 of 272 engine cells exceed 5% and carry `!`; median within-process relative SD 0.25%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 4.2653 ± 0.0065284 (W 0.00516046) | 40.0491 ± 0.576218 (W 1.39273) | - | 🔵 colmat 9.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 8.38988 ± 0.0386066 (W 0.0139396) | 15.8245 ± 0.176551 (W 0.0716413) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 13.6195 ± 0.112892 (W 0.102221) | 96.1601 ± 0.230367 (W 1.07203) | - | 🔵 colmat 7.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 23.5097 ± 0.1315 (W 0.11398) | 38.3635 ± 0.115961 (W 0.112606) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.46386 ± 0.0182432 (W 0.0069163) | 4.0889 ± 0.0913127 (W 0.0879691) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.78606 ± 0.120825 (W 0.0102524) | 6.4249 ± 0.0767263 (W 0.0229463) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 6.56999 ± 0.0678162 (W 0.00916255) | 9.33775 ± 0.0339231 (W 0.231061) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 7.76627 ± 0.25826 (W 0.0129674) | 16.2845 ± 0.270828 (W 0.064735) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 4.22452 ± 0.0169098 (W 0.0113641) | 28.5935 ± 0.920748 (W 0.445347) | - | 🔵 colmat 6.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 5.69342 ± 0.0296128 (W 0.0261408) | 15.2747 ± 0.0817427 (W 0.143883) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 13.5575 ± 0.0131331 (W 0.074735) | 69.3805 ± 0.53341 (W 1.27577) | - | 🔵 colmat 5.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 16.656 ± 0.0365544 (W 0.0492513) | 37.2609 ± 0.107941 (W 0.158316) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 8.44668 ± 0.0552673 (W 0.0077235) | 52.5694 ± 0.725906 (W 0.488689) | - | 🔵 colmat 6.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 25.7191 ± 0.0448331 (W 0.0493262) | 126.405 ± 0.462945 (W 0.170421) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 18.5205 ± 0.0618311 (W 0.0334306) | 62.6811 ± 0.847019 (W 0.805772) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 21.905 ± 0.538118 (W 0.0105569) | 31.3468 ± 0.885453 (W 0.0448863) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 66.8483 ± 1.70516 (W 0.149623) | 161.743 ± 0.0336406 (W 0.286573) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 65.5312 ± 0.177936 (W 0.224198) | 86.5326 ± 2.07252 (W 1.25128) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 70.8591 ± 0.275927 (W 1.44027) | 136.594 ± 4.92495 (W 0.473299) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 70.7432 ± 1.77073 (W 1.23741) | 137.046 ± 1.64393 (W 0.135583) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 201.554 ± 0.350981 (W 0.390354) | 350.021 ± 2.65078 (W 0.407075) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 206.081 ± 1.3102 (W 0.428018) | 355.674 ± 1.52858 (W 1.17361) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 116.889 ± 1.40596 (W 0.152605) | 174.731 ± 0.253868 (W 0.184867) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 131.989 ± 1.48525 (W 0.331538) | 187.453 ± 2.53701 (W 0.646377) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 332.764 ± 2.53185 (W 0.249284) | 462.878 ± 5.10595 (W 0.346498) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 367.504 ± 4.5388 (W 1.22694) | 488.721 ± 3.51527 (W 2.74424) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 34.2035 ± 0.0385537 (W 0.0442547) | 69.0668 ± 0.430835 (W 0.135532) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 38.9419 ± 0.231123 (W 0.181347) | 69.7458 ± 0.0583132 (W 0.307154) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 103.402 ± 0.183887 (W 0.193004) | 180.279 ± 1.7355 (W 0.114046) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 114.619 ± 0.573167 (W 0.43116) | 193.754 ± 3.58118 (W 2.67522) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.74845 ± 0.00915353 (W 0.0056023) | 7.05222 ± 0.120041 (W 0.0873216) | 9.57278 ± 0.0151054 (W 0.00773381) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 7.01593 ± 0.0636336 (W 0.0122864) | 7.20449 ± 0.0560554 (W 0.106565) | - | · | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 10.4772 ± 0.0932628 (W 0.0181821) | 16.6566 ± 0.0563665 (W 0.13367) | 21.8815 ± 0.203171 (W 0.0207767) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 20.0314 ± 0.0610597 (W 0.0542823) | 18.507 ± 0.0267217 (W 0.193397) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.7967 ± 0.00246393 (W 0.00175458) | 2.32312 ± 0.018129 (W 0.0510324) | 1.63314 ± 0.000206602 (W 0.00576646) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 2.43988 ± 0.00250721 (W 0.00288404) | 2.49403 ± 0.00432499 (W 0.04651) | - | · | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.37321 ± 0.00626251 (W 0.00677005) | 6.33058 ± 0.0414734 (W 0.127165) | 4.94492 ± 0.0108376 (W 0.0145586) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 6.78031 ± 0.0274494 (W 0.0140337) | 7.2245 ± 0.0938566 (W 0.104949) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.60033 ± 0.0035369 (W 0.00401117) | 6.39804 ± 0.0591721 (W 0.125695) | 4.29541 ± 0.0697648 (W 0.0045579) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `solve/n1024/b1 [api-inclusive]` | 4.27755 ± 0.0071139 (W 0.00804745) | 6.718 ± 0.0173613 (W 0.0741507) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 9.9855 ± 0.0284748 (W 0.0243165) | 14.9901 ± 0.0657361 (W 0.093214) | 12.1485 ± 0.0131038 (W 0.0136835) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 12.2399 ± 0.0346116 (W 0.0113258) | 17.7619 ± 0.103074 (W 0.150381) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 7.82636 ± 0.0467231 (W 0.0114735) | 9.79683 ± 0.0137535 (W 0.0231639) | 14.2012 ± 0.0627781 (W 0.0153023) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 22.463 ± 0.0324401 (W 0.0315017) | 27.7222 ± 0.0889408 (W 0.0533248) | 39.2389 ± 0.217126 (W 0.0566841) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 15.8512 ± 0.149242 (W 0.0144532) | 17.621 ± 0.187424 (W 0.0427694) | 51.9867 ± 0.204828 (W 0.0693393) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-aocl` |  |
| `qr/n1024/b1 [api-inclusive]` | 20.642 ± 0.0873488 (W 0.0837861) | 23.1017 ± 0.985897 (W 0.0206184) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 48.1228 ± 0.100456 (W 0.0588363) | 53.3897 ± 0.58892 (W 0.11105) | 133.144 ± 0.397395 (W 0.0782842) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-aocl` |  |
| `qr/n1536/b1 [api-inclusive]` | 60.7704 ± 0.490531 (W 0.183989) | 63.2531 ± 2.42141 (W 0.702955) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 60.126 ± 0.191219 (W 0.0512007) | 127.499 ± 0.879946 (W 0.144812) | 159.678 ± 0.261183 (W 0.534763) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-aocl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 60.2047 ± 0.0531629 (W 0.0641356) | 128.373 ± 0.36055 (W 0.147985) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 179.517 ± 0.672598 (W 1.11826) | 330.325 ± 3.41796 (W 0.155622) | 365.704 ± 2.0054 (W 3.29967) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 183.714 ± 0.362427 (W 0.596527) | 334.477 ± 0.397321 (W 1.42329) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 108.334 ± 0.209806 (W 0.195007) | 165.794 ± 0.215762 (W 0.0934634) | 268.963 ± 3.3939 (W 2.14474) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-aocl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 124.171 ± 0.323945 (W 0.216287) | 179.201 ± 0.739705 (W 0.537437) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 309.62 ± 0.633473 (W 0.160118) | 437.853 ± 2.56205 (W 0.407519) | 642.365 ± 3.0443 (W 1.36817) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 344.654 ± 1.23575 (W 0.654628) | 471.646 ± 6.51143 (W 3.22284) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 33.7643 ± 0.104486 (W 0.0279445) | 65.6567 ± 0.0171524 (W 0.200049) | 109.263 ± 1.24272 (W 0.422238) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 38.3897 ± 0.130843 (W 0.160632) | 65.8251 ± 0.0526584 (W 0.140911) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 102.163 ± 0.25203 (W 0.0759685) | 171.789 ± 0.590728 (W 0.0920198) | 295.519 ± 6.11981 (W 4.06702) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 113.462 ± 0.934195 (W 0.402637) | 182.643 ± 0.744304 (W 0.509812) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 13.3022 ± 0.0164944 (W 0.0322027) | 51.3948 ± 1.54932 (W 1.50048) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 20.9066 ± 0.324806 (W 0.0439654) | 25.4215 ± 1.0539 (W 0.194812) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 46.4884 ± 0.523619 (W 0.23569) | 119.208 ± 0.403408 (W 1.09221) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 57.2827 ± 0.480545 (W 0.18174) | 87.183 ± 0.660453 (W 0.434016) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.7161 ± 0.0124461 (W 0.00577867) | 9.67513 ± 0.00318056 (W 0.174961) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 7.52907 ± 0.0387025 (W 0.00932771) | 18.9105 ± 14.7446 (W 0.189467) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 17.6524 ± 0.112987 (W 0.0148517) | 23.84 ± 0.114528 (W 0.328021) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 29.0272 ± 0.13748 (W 0.0670587) | 40.4003 ± 1.24046 (W 0.311948) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 13.3226 ± 0.0139429 (W 0.0276972) | 37.4886 ± 0.602595 (W 0.92182) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 16.4476 ± 0.0105888 (W 0.0607264) | 25.1552 ± 0.0324809 (W 0.264304) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 46.9029 ± 0.845418 (W 0.341695) | 97.699 ± 2.04201 (W 1.94338) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 57.2357 ± 0.564064 (W 0.0954257) | 86.2309 ± 5.34985 (W 0.687378) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 25.2367 ± 0.0826958 (W 0.05644) | 65.7392 ± 0.937631 (W 0.702557) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 83.9489 ± 0.471376 (W 0.477733) | 161.603 ± 0.45932 (W 0.20847) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 53.4179 ± 0.0746199 (W 0.0472091) | 92.7577 ± 0.228324 (W 0.202466) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 64.99 ± 0.558521 (W 0.0564457) | 77.9358 ± 2.31628 (W 0.240091) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 178.78 ± 7.41615 (W 0.896533) | 258.046 ± 1.23699 (W 0.418415) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 197.928 ± 1.44403 (W 0.366511) | 230.144 ± 1.22906 (W 1.17894) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 143.505 ± 0.81368 (W 0.715785) | 209.813 ± 1.25362 (W 0.922132) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1024/b1 [api-inclusive]` | 143.434 ± 1.90634 (W 0.761232) | 206.663 ± 2.40346 (W 0.327191) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 547.583 ± 5.08312 (W 1.76647) | 691.534 ± 4.03003 (W 1.58596) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 560.35 ± 1.35291 (W 2.89385) | 702.611 ± 1.23758 (W 2.23141) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 232.794 ± 0.161914 (W 0.130803) | 288.319 ± 3.58101 (W 0.585565) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 264.523 ± 3.04429 (W 1.16085) | 317.584 ± 17.2825 (W 2.74804) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1536/b1` | 819.084 ± 12.7983 (W 0.652893) | 949.296 ± 4.082 (W 2.34244) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 884.655 ± 12.3945 (W 5.0036) | 1015.43 ± 2.6608 (W 3.90735) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 89.9433 ± 0.0854492 (W 0.0757223) | 129.84 ± 1.22508 (W 0.19625) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 97.2825 ± 0.490659 (W 0.143292) | 137.088 ± 0.397554 (W 0.272573) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 289.763 ± 0.42518 (W 0.393713) | 373.661 ± 0.141119 (W 0.33991) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 314.858 ± 0.609266 (W 0.741765) | 401.752 ± 1.10526 (W 0.758617) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 11.2054 ± 0.0242115 (W 0.012168) | 14.9967 ± 0.0519229 (W 0.275789) | 19.6489 ± 0.117548 (W 0.0172068) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 19.0815 ± 0.194326 (W 0.051766) | 16.516 ± 0.106438 (W 0.184748) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 35.0107 ± 0.0051594 (W 0.020812) | 43.2762 ± 0.443228 (W 0.581845) | 64.8707 ± 0.38269 (W 0.0997947) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 52.9978 ± 1.03242 (W 0.117661) | 66.9335 ± 0.98374 (W 0.662444) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.5912 ± 0.0207135 (W 0.00553804) | 6.24233 ± 0.0621091 (W 0.161872) | 5.9371 ± 0.00876198 (W 0.0130826) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 6.6993 ± 0.320525 (W 0.00875816) | 7.11171 ± 0.089833 (W 0.131384) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 17.7623 ± 0.0818981 (W 0.0112528) | 18.9038 ± 0.181098 (W 0.242271) | 17.1318 ± 0.0203397 (W 0.0375744) | 🔵 colmat 1.06× faster than `faer` | · |  |
| `cholesky/n1536/b1 [api-inclusive]` | 27.2758 ± 0.111613 (W 0.0460081) | 30.825 ± 0.374667 (W 0.166199) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 10.9605 ± 0.027877 (W 0.0115233) | 14.5063 ± 0.133447 (W 0.216273) | 15.6821 ± 0.142458 (W 0.0121869) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `solve/n1024/b1 [api-inclusive]` | 12.9034 ± 0.017965 (W 0.0197978) | 16.3503 ± 0.0316816 (W 0.157917) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 35.0152 ± 0.0356637 (W 0.0456035) | 42.6635 ± 0.164098 (W 0.619488) | 54.5304 ± 0.134088 (W 0.0822369) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 53.8002 ± 0.901096 (W 0.0855207) | 67.4785 ± 1.55693 (W 0.496752) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 22.9917 ± 0.288629 (W 0.0228993) | 26.3286 ± 0.19908 (W 0.0194329) | 42.9243 ± 10.4172 (W 0.0348342) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-aocl` (marginal: spread 0.91 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1536/b1` | 72.0694 ± 0.343555 (W 0.044104) | 80.7024 ± 0.263611 (W 0.0782621) | 118.758 ± 7.15862 (W 0.213261) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 50.7805 ± 0.172515 (W 0.0376891) | 54.1708 ± 0.269181 (W 0.0482391) | 85.3529 ± 0.751955 (W 0.0867681) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `qr/n1024/b1 [api-inclusive]` | 62.5595 ± 0.159347 (W 0.0698755) | 68.9302 ± 1.15303 (W 0.157909) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 165.623 ± 0.954974 (W 0.125468) | 174.668 ± 0.338261 (W 0.083819) | 253.249 ± 19.019 (W 0.209074) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 194.528 ± 0.672221 (W 0.356665) | 209.618 ± 0.417519 (W 0.25018) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 133.114 ± 0.185005 (W 0.851976) | 198.473 ± 3.29156 (W 0.333349) | 166.564 ± 1.51354 (W 1.28547) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 133.71 ± 0.283798 (W 0.835964) | 197.792 ± 0.522911 (W 0.407244) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 525.452 ± 1.78304 (W 1.62436) | 669.512 ± 1.68654 (W 1.28688) | 510.673 ± 2.53125 (W 2.69196) | 🔵 colmat 1.27× faster than `faer` | · |  |
| `svd_values/n1536/b1 [api-inclusive]` | 536.256 ± 1.27657 (W 0.784615) | 681.95 ± 6.80809 (W 2.38358) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 224.906 ± 0.0828112 (W 0.155947) | 280.407 ± 0.542636 (W 0.399917) | 330.195 ± 6.24542 (W 2.45596) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 254.884 ± 1.90887 (W 0.699542) | 308.089 ± 10.6196 (W 2.78072) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1536/b1` | 799.54 ± 3.52314 (W 0.694294) | 937.779 ± 5.82541 (W 2.3451) | 973.197 ± 9.01749 (W 5.72642) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 865.741 ± 9.78464 (W 3.69526) | 995.04 ± 3.32118 (W 3.35163) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 88.8689 ± 0.159748 (W 0.0464663) | 126.062 ± 0.113692 (W 0.106824) | 499.38 ± 2.19998 (W 0.488764) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 5.62× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 96.8358 ± 0.566375 (W 0.224804) | 133.696 ± 0.34036 (W 0.370423) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 286.647 ± 0.590195 (W 0.235841) | 364.294 ± 0.500246 (W 0.259866) | 2037.4 ± 21.638 (W 1.59473) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 7.11× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 312.822 ± 2.46143 (W 0.539566) | 391.725 ± 1.06569 (W 1.06213) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-large-aocl-t4-b --regimes linalg-large --families lu,cholesky,solve,qr_factor,qr,svd_values,svd_thin,eigh`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T133554Z-p276.2-large-aocl-t4-b/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2931929.202 kHz, median 2968867.0 kHz; max 49.625 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 8242 sample(s))  **WARNING: run0-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (456 sample(s) across 3 cell(s); recorded; run kept).**
</details>

# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T06:13:32.478775Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.73%, worst 25.90% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 42 of 1020 engine cells exceed 5% and carry `!`; median within-process relative SD 0.26%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 4.50461 ± 0.0205507 (W 0.0256455) | 40.1235 ± 0.274877 (W 1.14504) | - | 🔵 colmat 8.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 8.40442 ± 0.0785468 (W 0.0163537) | 15.6217 ± 0.0823523 (W 0.088416) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 14.24 ± 0.0578842 (W 0.082842) | 96.8313 ± 0.673828 (W 3.82832) | - | 🔵 colmat 6.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 23.8298 ± 0.204288 (W 0.049077) | 38.3651 ± 0.153151 (W 0.206792) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.246402 ± 0.000878313 (W 0.00155197) | 0.518644 ± 0.00648981 (W 0.00991567) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.432436 ± 0.00152424 (W 0.00248707) | 0.412077 ± 0.00267657 (W 0.00626061) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.240202 ± 0.00199091 (W 0.0023844) | 0.525204 ± 0.017974 (W 0.011357) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.432796 ± 0.00357816 (W 0.00225429) | 0.371038 ± 0.00314997 (W 0.00891617) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.920571 ± 0.00345248 (W 0.0026266) | 2.06367 ± 0.00974854 (W 0.0139662) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.78875 ± 0.00290471 (W 0.00386135) | 1.93116 ± 0.0359162 (W 0.0259388) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.983079 ± 0.00202944 (W 0.00330937) | 2.13457 ± 0.038254 (W 0.0230915) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.80849 ± 0.0155962 (W 0.00475485) | 1.4208 ± 0.00815112 (W 0.0202263) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 23.3995 ± 0.0878572 (W 0.17154) | 52.4884 ± 0.992438 (W 0.0926917) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 24.2766 ± 0.114265 (W 0.0377453) | 49.5703 ± 0.113964 (W 0.0727131) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 77.7945 ± 0.490957 (W 0.105431) | 138.075 ± 0.246592 (W 0.0622838) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 76.4876 ± 0.595597 (W 0.0812305) | 129.607 ± 0.181455 (W 0.199796) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.761456 ± 0.00760531 (W 0.00279924) | 1.31115 ± 0.00217422 (W 0.00152564) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.920211 ± 0.00380672 (W 0.00350838) | 1.74977 ± 0.00443983 (W 0.00669909) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.771936 ± 0.0022303 (W 0.00327416) | 1.33236 ± 0.00582073 (W 0.00406086) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.936931 ± 0.00758778 (W 0.00232587) | 1.26222 ± 0.109922 (W 0.00383216) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 3.49013 ± 0.00152732 (W 0.0135554) | 6.18874 ± 0.0275669 (W 0.00896199) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.12167 ± 0.0121027 (W 0.0041713) | 9.88153 ± 0.040859 (W 0.0124189) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.61223 ± 0.0122169 (W 0.00871471) | 6.12681 ± 0.0269663 (W 0.005042) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.17451 ± 0.0253315 (W 0.0228161) | 5.61473 ± 0.00999478 (W 0.00607161) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.02343 ± 0.00422871 (W 0.00339673) | 4.11426 ± 0.0593053 (W 0.104033) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.80936 ± 0.0336769 (W 0.039051) | 6.46728 ± 0.0309604 (W 0.0408655) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.67732 ± 0.0822314 (W 0.0112174) | 9.5389 ± 0.0221991 (W 0.224594) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 7.9131 ± 0.0669814 (W 0.0363548) | 16.2139 ± 0.0427251 (W 0.0420373) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.097607 ± 0.000241109 (W 0.000255284) | 0.276172 ± 0.0369354 (W 0.0311714) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.110487 ± 0.000428039 (W 0.000526688) | 0.203944 ± 0.00319641 (W 0.0112137) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.085417 ± 0.000558131 (W 0.000378722) | 0.32279 ± 0.00262023 (W 0.0356249) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.107197 ± 0.00105482 (W 0.000686226) | 0.188344 ± 0.00109037 (W 0.00553265) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.348999 ± 0.00245447 (W 0.00190651) | 0.879592 ± 0.0277887 (W 0.066387) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.445686 ± 0.00391787 (W 0.00126668) | 0.689088 ± 0.015425 (W 0.0244833) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.337339 ± 0.000968143 (W 0.00177356) | 0.93581 ± 0.0666826 (W 0.0540144) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.482514 ± 0.00237599 (W 0.00290357) | 0.591191 ± 0.00146172 (W 0.0178239) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.058449 ± 0.00156512 (W 0.000569069) | 0.062818 ± 0.00304843 (W 0.00274267) | 0.074968 ± 0.000176163 (W 0.00132666) | · | 🔵 colmat 1.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.101536 ± 0.00858504 (W 0.00329135) | 0.110816 ± 0.00691612 (W 0.00774884) | 0.160365 ± 0.000205508 (W 0.000824906) | · | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00774 ± 7.57188e-05 (W 6.06902e-05) | 0.00756 ± 5.08953e-05 (W 4.65425e-05) | 0.00574 ± 2.88675e-05 (W 2.61572e-05) | · | 🔴 colmat 1.35× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00797 ± 5.50757e-05 (W 0.000100126) | 0.0077 ± 4.56107e-05 (W 6.36647e-05) | 0.00586 ± 6.08276e-06 (W 1.44637e-05) | · | 🔴 colmat 1.36× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.02011 ± 0.000150111 (W 7.10725e-05) | 0.026789 ± 0.00186602 (W 0.000186091) | 0.02256 ± 0.00031297 (W 0.000225538) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.01935 ± 0.000119151 (W 7.61794e-05) | 0.0206 ± 0.000732903 (W 0.000234336) | 0.021619 ± 0.00021 (W 0.00026422) | · | 🔵 colmat 1.12× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 4.2917 ± 0.00428316 (W 0.0191746) | 30.2172 ± 0.569278 (W 0.626917) | - | 🔵 colmat 7.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 5.81562 ± 0.0432993 (W 0.0543324) | 15.2019 ± 0.0996891 (W 0.153937) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 13.7999 ± 0.0830346 (W 0.0620598) | 73.3799 ± 1.61964 (W 1.94079) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 16.6736 ± 0.0793771 (W 0.0706228) | 37.4354 ± 0.0849187 (W 0.139974) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.194154 ± 0.00108011 (W 0.00143134) | 0.502594 ± 0.00538501 (W 0.0106017) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.262292 ± 0.000991852 (W 0.00122336) | 0.371268 ± 0.00409891 (W 0.00999341) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.236962 ± 0.000465758 (W 0.00476241) | 0.509304 ± 0.00722507 (W 0.0108672) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.434516 ± 0.00245956 (W 0.00218088) | 0.349429 ± 0.00577882 (W 0.00347072) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.886272 ± 0.00581478 (W 0.00212104) | 2.04289 ± 0.0324119 (W 0.0492089) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.77019 ± 0.00260995 (W 0.00515404) | 1.66143 ± 0.0396335 (W 0.0376412) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.94613 ± 0.00819815 (W 0.00349612) | 2.05761 ± 0.0142294 (W 0.0138074) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.7813 ± 0.0141798 (W 0.00673929) | 1.34451 ± 0.0124473 (W 0.0149288) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 8.74016 ± 0.0620667 (W 0.0173491) | 53.6422 ± 0.258391 (W 0.243332) | - | 🔵 colmat 6.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 26.5101 ± 0.184923 (W 0.0648751) | 126.473 ± 0.646514 (W 0.809011) | - | 🔵 colmat 4.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.435727 ± 0.00128718 (W 0.00184221) | 1.50121 ± 0.011427 (W 0.0077256) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.456025 ± 0.000253654 (W 0.00202421) | 1.56373 ± 0.00854666 (W 0.0150735) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.7856 ± 0.00295833 (W 0.0109276) | 6.07276 ± 0.0062925 (W 0.0324453) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.73377 ± 0.00881063 (W 0.00674452) | 5.75928 ± 0.029167 (W 0.0327444) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 17.3382 ± 0.791776 (W 0.0202405) | 63.3326 ± 0.396491 (W 0.178759) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 22.3121 ± 0.0429784 (W 0.0443199) | 30.5033 ± 0.776403 (W 0.987482) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 63.2858 ± 1.32722 (W 0.139317) | 162.005 ± 1.38798 (W 1.38935) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 66.0263 ± 0.214036 (W 0.150174) | 89.0984 ± 1.31111 (W 2.96967) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.62544 ± 0.00379463 (W 0.00172853) | 1.67935 ± 0.00497502 (W 0.011987) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.941271 ± 0.00431537 (W 0.00399707) | 1.34098 ± 0.0114674 (W 0.00945512) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.655589 ± 0.00242823 (W 0.00207418) | 1.75317 ± 0.00928195 (W 0.00933047) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.96091 ± 0.00420555 (W 0.00293477) | 1.39071 ± 0.00610489 (W 0.00401765) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.93718 ± 0.0177879 (W 0.00669765) | 7.202 ± 0.0160402 (W 0.036278) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 4.21066 ± 0.0206491 (W 0.0060887) | 5.06373 ± 0.0272368 (W 0.0126013) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.8819 ± 0.00666676 (W 0.0103906) | 6.89894 ± 0.026608 (W 0.0256736) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 4.14988 ± 0.024446 (W 0.00905559) | 4.53288 ± 0.240913 (W 0.0126021) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 84.5275 ± 1.71658 (W 0.196575) | 136.456 ± 7.67771 (W 0.288536) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 87.6723 ± 1.76462 (W 1.27103) | 133.999 ± 3.79721 (W 0.147682) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 226.481 ± 0.568452 (W 1.67777) | 349.862 ± 0.552019 (W 0.106274) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 231.165 ± 1.01146 (W 0.774237) | 356.157 ± 1.11435 (W 1.29495) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.76479 ± 0.00251201 (W 0.00835544) | 7.07154 ± 0.00532327 (W 0.0101582) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.76457 ± 0.00315513 (W 0.00789367) | 7.09169 ± 0.0122171 (W 0.00559944) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.85879 ± 0.0154347 (W 0.00761779) | 5.38943 ± 0.0367015 (W 0.0105328) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.86408 ± 0.00433758 (W 0.0125499) | 5.39516 ± 0.0181666 (W 0.00787756) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 13.8717 ± 0.0719921 (W 0.0351686) | 28.5662 ± 0.520466 (W 0.0240587) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 13.9656 ± 0.0157848 (W 0.0396387) | 28.4239 ± 0.0339212 (W 0.0273174) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 14.0753 ± 0.0567413 (W 0.027219) | 19.5099 ± 0.0317271 (W 0.0223955) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 14.0005 ± 0.0485892 (W 0.0248321) | 19.4616 ± 0.018927 (W 0.0175187) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 118.435 ± 0.0739419 (W 0.0666738) | 174.427 ± 0.437151 (W 1.1637) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 133.529 ± 0.654718 (W 0.296921) | 187.807 ± 0.37243 (W 3.43288) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 328.129 ± 1.67429 (W 0.134536) | 462.073 ± 3.3671 (W 0.21226) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 362.12 ± 3.05326 (W 1.13247) | 487.526 ± 3.65815 (W 3.3389) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.19406 ± 0.0166151 (W 0.0100366) | 8.64583 ± 0.00993988 (W 0.0115694) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.22635 ± 0.0134852 (W 0.0109281) | 8.70491 ± 0.00681432 (W 0.00802421) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.33577 ± 0.010734 (W 0.00707271) | 6.39043 ± 0.0356882 (W 0.0107477) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.35738 ± 0.0114966 (W 0.00711327) | 6.4013 ± 0.00372924 (W 0.00946681) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.1737 ± 0.0783005 (W 0.0263597) | 35.8974 ± 0.630379 (W 0.0246262) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 20.2835 ± 0.0995057 (W 0.034285) | 35.1392 ± 0.0549743 (W 0.203854) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 20.3407 ± 0.0531278 (W 0.0426343) | 24.7853 ± 0.00815065 (W 0.0431203) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 20.4776 ± 0.0355584 (W 0.033102) | 24.9652 ± 0.00749267 (W 0.136304) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 34.3753 ± 0.147137 (W 0.0607842) | 70.1042 ± 0.671136 (W 0.0571284) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 39.247 ± 0.224482 (W 0.264137) | 69.4918 ± 0.27743 (W 0.259911) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 103.9 ± 0.052762 (W 0.152078) | 181.318 ± 0.95282 (W 0.401446) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 114.307 ± 0.175178 (W 0.533656) | 192.945 ± 1.38835 (W 0.710539) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.50756 ± 0.00899862 (W 0.00257363) | 4.54913 ± 0.00342109 (W 0.00674995) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.50331 ± 0.00200214 (W 0.00343203) | 4.53177 ± 0.00324134 (W 0.00455946) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.52396 ± 0.0031072 (W 0.00236193) | 4.5241 ± 0.00618245 (W 0.00625758) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.52555 ± 0.00377641 (W 0.00283529) | 4.53286 ± 0.0161944 (W 0.00731485) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.41959 ± 0.0694615 (W 0.00957098) | 15.9273 ± 0.0299907 (W 0.0259579) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 6.35635 ± 0.0742766 (W 0.0113671) | 15.6379 ± 0.0423872 (W 0.0110937) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.48519 ± 0.0223967 (W 0.00898021) | 15.6386 ± 0.0153739 (W 0.0162886) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 6.52857 ± 0.00148162 (W 0.0126019) | 15.5793 ± 0.0460319 (W 0.025012) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.75921 ± 0.00657746 (W 0.00480409) | 6.87386 ± 0.0708964 (W 0.0946254) | 5.77392 ± 0.00796676 (W 0.00711698) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 7.08152 ± 0.0199898 (W 0.0151132) | 7.34825 ± 0.0204076 (W 0.0878838) | - | · | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 10.5609 ± 0.0128335 (W 0.0249968) | 16.9514 ± 0.0653686 (W 0.250416) | 17.6686 ± 0.0141149 (W 0.0138193) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `lu/n1536/b1 [api-inclusive]` | 19.8849 ± 0.230528 (W 0.0470385) | 18.6804 ± 0.516098 (W 0.234143) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.171194 ± 0.00131091 (W 0.00128827) | 0.321449 ± 0.00281436 (W 0.0113056) | 0.194284 ± 0.00259828 (W 0.0021491) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.374448 ± 0.0018335 (W 0.00138811) | 0.403827 ± 0.00264149 (W 0.00403518) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.179555 ± 0.0015213 (W 0.00101988) | 0.32282 ± 0.0028541 (W 0.0106426) | 0.197974 ± 0.0018383 (W 0.00134682) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.370568 ± 0.00554617 (W 0.00233408) | 0.363908 ± 0.000234194 (W 0.00683372) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.740816 ± 0.0016615 (W 0.00183409) | 1.25388 ± 0.0142984 (W 0.0318294) | 0.94051 ± 0.00389234 (W 0.00328955) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.56241 ± 0.0121824 (W 0.00343294) | 1.89455 ± 0.0466069 (W 0.0420964) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.797355 ± 0.000635295 (W 0.00224948) | 1.27688 ± 0.0232452 (W 0.0243118) | 0.95276 ± 0.00240527 (W 0.0031616) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 1.586 ± 0.00556097 (W 0.0044327) | 1.38679 ± 0.00834776 (W 0.0212346) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 23.0455 ± 0.104498 (W 0.0175377) | 44.554 ± 0.561078 (W 0.0386519) | 551.645 ± 0.551677 (W 0.247303) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 23.94× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 23.0877 ± 0.0535294 (W 0.0489029) | 40.83 ± 0.0730224 (W 0.137899) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 74.0303 ± 0.0901101 (W 0.128276) | 120.159 ± 0.192877 (W 0.101363) | 1843.03 ± 1.07844 (W 0.869512) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 24.90× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 72.0432 ± 0.310685 (W 0.173895) | 109.589 ± 0.298887 (W 0.224402) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.711018 ± 0.00793807 (W 0.00521417) | 1.31061 ± 0.00159653 (W 0.00193532) | 8.21962 ± 0.00294478 (W 0.0101663) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 11.56× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.852133 ± 0.00364626 (W 0.0023626) | 1.90333 ± 0.00361233 (W 0.00524604) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.706418 ± 0.00128269 (W 0.00389116) | 1.33552 ± 0.00556995 (W 0.00216959) | 8.41304 ± 0.00237139 (W 0.0101273) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 11.91× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.872862 ± 0.0180786 (W 0.0030462) | 1.4323 ± 0.104735 (W 0.00377079) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 3.34106 ± 0.0227101 (W 0.00220165) | 6.12312 ± 0.0275814 (W 0.0114068) | 66.6544 ± 0.073693 (W 0.0448576) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 19.95× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.87532 ± 0.00817036 (W 0.00948366) | 9.77797 ± 0.0482078 (W 0.015504) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.40339 ± 0.0208782 (W 0.00494628) | 6.19121 ± 0.039262 (W 0.0107163) | 67.608 ± 0.0240601 (W 0.0378237) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 19.86× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.9138 ± 0.00797818 (W 0.00684975) | 5.5622 ± 0.014336 (W 0.00608563) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.91578 ± 0.00312537 (W 0.0020418) | 2.37725 ± 0.0315898 (W 0.0684559) | 4.3879 ± 0.122734 (W 0.018533) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.44111 ± 0.0386852 (W 0.0310651) | 2.57243 ± 0.0132366 (W 0.0393137) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.65219 ± 0.00777984 (W 0.00908413) | 6.60471 ± 0.0518282 (W 0.0870072) | 10.6128 ± 0.0328577 (W 0.0137596) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 6.83115 ± 0.00929077 (W 0.0152121) | 7.43473 ± 0.0990714 (W 0.12364) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.088027 ± 0.000572043 (W 0.000600232) | 0.175035 ± 0.00201083 (W 0.0138062) | 0.153545 ± 0.00179536 (W 0.00640036) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.111846 ± 0.0017731 (W 0.000288268) | 0.209453 ± 0.000637414 (W 0.00995627) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083527 ± 0.000536703 (W 0.000579626) | 0.166435 ± 0.0017198 (W 0.00325825) | 0.168845 ± 0.00541339 (W 0.00626084) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.105616 ± 0.000711351 (W 0.000661493) | 0.186504 ± 0.0042466 (W 0.00672089) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.336219 ± 0.00232808 (W 0.00176647) | 0.502794 ± 0.0220948 (W 0.0281784) | 0.793435 ± 0.0015997 (W 0.00750945) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.442276 ± 0.00424274 (W 0.00503725) | 0.684218 ± 0.0141078 (W 0.026063) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.341719 ± 0.0011664 (W 0.00169338) | 0.535393 ± 0.00778794 (W 0.0100488) | 0.826424 ± 0.00462604 (W 0.0102756) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.394898 ± 0.00154503 (W 0.00201978) | 0.603581 ± 0.00703026 (W 0.0223605) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.081618 ± 0.000982237 (W 0.00250602) | 0.071178 ± 0.000366652 (W 0.00067539) | 0.074148 ± 0.000605558 (W 0.000190768) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.165015 ± 0.00414136 (W 0.00154069) | 0.130646 ± 0.000330807 (W 0.000933236) | 0.160625 ± 0.000924626 (W 0.000732316) | 🔴 colmat 1.26× slower than `faer` | · |  |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.008419 ± 7.55667e-05 (W 7.37306e-05) | 0.00807 ± 3.09892e-05 (W 4.90031e-05) | 0.00554 ± 5.50757e-05 (W 1.77539e-05) | · | 🔴 colmat 1.52× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00861 ± 2.3094e-05 (W 4.75416e-05) | 0.008229 ± 2.62742e-05 (W 4.45343e-05) | 0.00554 ± 2.64575e-05 (W 2.52626e-05) | · | 🔴 colmat 1.55× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.023459 ± 5.05008e-05 (W 0.000370977) | 0.030639 ± 0.000259294 (W 0.000146799) | 0.021709 ± 0.0012077 (W 0.000157262) | 🔵 colmat 1.31× faster than `faer` | · | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.021319 ± 0.000335112 (W 0.000376659) | 0.023459 ± 0.000270617 (W 0.000229249) | 0.021309 ± 0.000481692 (W 0.000132481) | 🔵 colmat 1.10× faster than `faer` | · |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.59619 ± 0.00525911 (W 0.00632522) | 6.42972 ± 0.119128 (W 0.0776598) | 5.75006 ± 0.00168792 (W 0.00469954) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 4.33402 ± 0.00330561 (W 0.00789311) | 6.78317 ± 0.0193899 (W 0.0748244) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 10.3435 ± 0.0207759 (W 0.0157733) | 15.8322 ± 0.130847 (W 0.150969) | 17.7323 ± 0.0171757 (W 0.00981442) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 12.4583 ± 0.00824404 (W 0.0159155) | 17.7722 ± 0.124138 (W 0.127463) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.168495 ± 0.000379474 (W 0.0011124) | 0.303631 ± 0.0027347 (W 0.0078877) | 0.187374 ± 0.00141989 (W 0.00106919) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.376968 ± 0.00111939 (W 0.00111651) | 0.363859 ± 0.00136787 (W 0.00718448) | - | · | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.171765 ± 0.000817068 (W 0.0011711) | 0.30514 ± 0.00403774 (W 0.00799361) | 0.191034 ± 0.000402865 (W 0.00133636) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.374838 ± 0.00199028 (W 0.00296266) | 0.336209 ± 0.00442482 (W 0.00846243) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.721748 ± 0.00604747 (W 0.00245851) | 1.18182 ± 0.0141222 (W 0.0252246) | 0.926551 ± 0.00150961 (W 0.00534459) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.54996 ± 0.00706892 (W 0.00483481) | 1.67381 ± 0.0176649 (W 0.0446286) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.753916 ± 0.00108404 (W 0.00180709) | 1.19381 ± 0.014986 (W 0.0182774) | 0.94743 ± 0.00132752 (W 0.00453849) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 1.55272 ± 0.0104185 (W 0.00468267) | 1.2976 ± 0.00948329 (W 0.0201783) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 8.02423 ± 0.0117119 (W 0.00506426) | 9.90774 ± 0.0953181 (W 0.0180689) | 12.1538 ± 0.035638 (W 0.00960231) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 22.7917 ± 0.15671 (W 0.0227107) | 28.0009 ± 0.114398 (W 0.0629478) | 38.9905 ± 0.213958 (W 0.194383) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.385998 ± 0.0014121 (W 0.00158038) | 0.826034 ± 0.0066557 (W 0.00239497) | 0.393727 ± 0.000280238 (W 0.00207804) | 🔵 colmat 2.14× faster than `faer` | · |  |
| `qr_factor/n257/b1` | 0.395957 ± 0.00198283 (W 0.00141704) | 0.843463 ± 0.00555265 (W 0.00219254) | 0.405217 ± 0.00197973 (W 0.00151747) | 🔵 colmat 2.13× faster than `faer` | · |  |
| `qr_factor/n511/b1` | 1.60658 ± 0.00358031 (W 0.00251108) | 2.48563 ± 0.0169885 (W 0.00955185) | 2.24456 ± 0.00208416 (W 0.00641113) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 1.55172 ± 0.00655059 (W 0.00324423) | 2.32134 ± 0.00951373 (W 0.00516557) | 2.28544 ± 0.00157717 (W 0.00142478) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 15.9227 ± 0.02068 (W 0.0162848) | 17.9362 ± 0.179003 (W 0.0233998) | 35.1855 ± 0.132946 (W 0.0329164) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `qr/n1024/b1 [api-inclusive]` | 20.8612 ± 0.115482 (W 0.0330876) | 21.9043 ± 0.939948 (W 0.0739597) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 48.3074 ± 0.0224054 (W 0.0471449) | 54.0511 ± 0.373107 (W 0.0605937) | 105.247 ± 0.20338 (W 0.265552) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 61.8773 ± 0.251552 (W 0.20407) | 65.732 ± 1.35634 (W 0.559665) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.568732 ± 0.000773822 (W 0.00171962) | 1.00165 ± 0.00191251 (W 0.00399631) | 0.857443 ± 0.00111772 (W 0.0024846) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.884852 ± 0.00104806 (W 0.00289896) | 1.31059 ± 0.00309281 (W 0.00221226) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.587552 ± 0.00757946 (W 0.00186387) | 1.02307 ± 0.00356042 (W 0.00562424) | 0.893791 ± 0.00120267 (W 0.00162801) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 0.903392 ± 0.00566269 (W 0.00318992) | 1.35308 ± 0.0090606 (W 0.00445386) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.69386 ± 0.0137122 (W 0.00827899) | 3.57164 ± 0.035003 (W 0.00906195) | 4.9051 ± 0.0218323 (W 0.00787571) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.96003 ± 0.00953594 (W 0.00481978) | 4.91376 ± 0.0096613 (W 0.00973613) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.70813 ± 0.0171205 (W 0.00522163) | 3.48523 ± 0.0165355 (W 0.0119235) | 5.04844 ± 0.0136886 (W 0.00671326) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.91207 ± 0.016995 (W 0.00750369) | 4.40586 ± 0.192859 (W 0.015553) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 73.9952 ± 0.209425 (W 0.0992831) | 127.596 ± 0.840189 (W 0.137956) | 84.5908 ± 0.199622 (W 0.0349849) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 74.232 ± 0.194385 (W 0.117738) | 128.373 ± 0.279901 (W 0.139876) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 205.205 ± 0.451781 (W 0.842539) | 327.821 ± 2.03254 (W 0.239823) | 226.808 ± 2.41181 (W 0.738733) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 209.97 ± 0.478985 (W 0.55478) | 334.254 ± 1.13854 (W 0.877226) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.76033 ± 0.00824244 (W 0.00894319) | 7.09155 ± 0.0108655 (W 0.00773518) | 3.34675 ± 0.00744625 (W 0.00528756) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.7626 ± 0.00233545 (W 0.00366184) | 7.0973 ± 0.0177721 (W 0.00879779) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.86808 ± 0.00951627 (W 0.00699132) | 5.32838 ± 0.0348151 (W 0.00701965) | 3.39475 ± 0.00674776 (W 0.00385178) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.87043 ± 0.0052844 (W 0.00578098) | 5.37749 ± 0.00214099 (W 0.00365143) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 13.8187 ± 0.018113 (W 0.0359858) | 29.0009 ± 0.231331 (W 0.0295123) | 12.4322 ± 0.0673712 (W 0.0122453) | 🔵 colmat 2.10× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-mkl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 13.8788 ± 0.0417711 (W 0.0326586) | 29.0481 ± 0.40558 (W 0.0285601) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 14.0198 ± 0.0592787 (W 0.0214181) | 19.4214 ± 0.041088 (W 0.0162462) | 12.5591 ± 0.0545885 (W 0.0118949) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 14.0037 ± 0.011305 (W 0.0269977) | 19.4016 ± 0.00962773 (W 0.0174737) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 110.268 ± 0.15857 (W 0.0636194) | 166.249 ± 0.614617 (W 0.194481) | 210.724 ± 2.67642 (W 0.392325) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 125.088 ± 0.357655 (W 0.287888) | 179.465 ± 0.798826 (W 1.96804) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 309.97 ± 0.734855 (W 0.273413) | 439.259 ± 2.50675 (W 0.563222) | 554.677 ± 0.515795 (W 1.04963) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 342.556 ± 1.11694 (W 0.929505) | 470.027 ± 1.40215 (W 2.5783) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.19918 ± 0.00262308 (W 0.0101852) | 8.70985 ± 0.0259309 (W 0.00697819) | 6.51222 ± 0.0053641 (W 0.0141859) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.20784 ± 0.00312341 (W 0.00796073) | 8.75125 ± 0.00252764 (W 0.0129651) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.32246 ± 0.0166245 (W 0.00655665) | 6.40912 ± 0.0148204 (W 0.0132353) | 6.64624 ± 0.00387537 (W 0.0142273) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.33985 ± 0.00667135 (W 0.00778865) | 6.43704 ± 0.00598713 (W 0.0182415) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.1089 ± 0.0856843 (W 0.0329981) | 34.9312 ± 0.476644 (W 0.0325279) | 26.2069 ± 0.0597801 (W 0.0304817) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 20.0874 ± 0.119888 (W 0.0287551) | 35.0379 ± 0.0670203 (W 0.242135) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 20.354 ± 0.0739561 (W 0.039695) | 24.7042 ± 0.00651008 (W 0.0186589) | 26.6086 ± 0.107779 (W 0.0268048) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 20.5169 ± 0.0442565 (W 0.0316519) | 24.9154 ± 0.0632256 (W 0.140971) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 33.9346 ± 0.0339717 (W 0.0549029) | 65.6476 ± 0.806505 (W 0.161976) | 77.4183 ± 0.108506 (W 0.198074) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 38.8338 ± 0.1485 (W 0.12422) | 65.3738 ± 0.34098 (W 0.19038) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 103.156 ± 0.363823 (W 0.190639) | 170.861 ± 0.154137 (W 0.141161) | 218.674 ± 0.120826 (W 0.305283) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 112.917 ± 0.268065 (W 0.505818) | 182.157 ± 0.68256 (W 0.406907) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.51143 ± 0.00397715 (W 0.00466802) | 4.56069 ± 0.0151437 (W 0.00890788) | 2.90335 ± 0.00598539 (W 0.00392941) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.51032 ± 0.00782533 (W 0.00542166) | 4.51794 ± 0.00965349 (W 0.00794574) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.51845 ± 0.00136122 (W 0.00342507) | 4.51553 ± 0.00765343 (W 0.00637628) | 2.96059 ± 0.00269384 (W 0.00397405) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.52487 ± 0.00582535 (W 0.00274241) | 4.52734 ± 0.00630174 (W 0.00443465) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.44078 ± 0.00840486 (W 0.00692548) | 15.864 ± 0.0195001 (W 0.0155525) | 12.0571 ± 0.0185251 (W 0.0221451) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 6.35776 ± 0.0253204 (W 0.00735811) | 15.685 ± 0.0305418 (W 0.0127711) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.39155 ± 0.0150111 (W 0.012359) | 15.6233 ± 0.0106973 (W 0.0117651) | 12.1733 ± 0.00936997 (W 0.0101408) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 6.39723 ± 0.0115283 (W 0.00980239) | 15.6453 ± 0.076981 (W 0.0218947) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 13.4313 ± 0.0646162 (W 0.0456427) | 50.4438 ± 0.86555 (W 1.81686) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 20.8731 ± 0.0984982 (W 0.0958384) | 25.0391 ± 0.155417 (W 0.248048) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 46.0104 ± 0.177477 (W 0.199949) | 120.061 ± 0.965993 (W 1.22449) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 57.2788 ± 0.16214 (W 0.139662) | 86.2388 ± 2.0042 (W 1.04197) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.473505 ± 0.00356036 (W 0.00239754) | 0.725457 ± 0.00211369 (W 0.00947313) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.883063 ± 0.00525108 (W 0.00298182) | 0.763186 ± 0.00855001 (W 0.0111591) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.499764 ± 0.00113072 (W 0.00215537) | 0.723797 ± 0.00783232 (W 0.0162325) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.886792 ± 0.00219992 (W 0.00112991) | 0.684228 ± 0.0105109 (W 0.0068146) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 2.13673 ± 0.00696645 (W 0.00512763) | 3.13748 ± 0.0431014 (W 0.0676286) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.73229 ± 0.015129 (W 0.00383388) | 3.18026 ± 0.02472 (W 0.048297) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.23908 ± 0.00500616 (W 0.00592383) | 3.11093 ± 0.0135192 (W 0.063904) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.78361 ± 0.0154469 (W 0.00414483) | 2.96589 ± 0.0258343 (W 0.0609618) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 52.7168 ± 0.0581511 (W 0.0814374) | 82.5059 ± 0.164757 (W 0.164574) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 54.8546 ± 0.0628903 (W 0.0682404) | 81.7903 ± 0.815992 (W 0.630877) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 237.351 ± 0.445844 (W 1.03246) | 295.262 ± 16.2104 (W 0.985737) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 227.519 ± 1.14099 (W 1.80793) | 300.618 ± 1.80526 (W 6.67203) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.19039 ± 0.0121799 (W 0.00517703) | 2.82183 ± 0.00927968 (W 0.00736494) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.5681 ± 0.00215265 (W 0.00289902) | 3.8452 ± 0.0190905 (W 0.00625473) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.23576 ± 0.0264332 (W 0.00277329) | 2.90453 ± 0.00058509 (W 0.00376225) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.60584 ± 0.00572612 (W 0.00494103) | 2.8981 ± 0.00133178 (W 0.00648098) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.79296 ± 0.0391603 (W 0.0146634) | 12.3712 ± 0.00660149 (W 0.0059446) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 8.1755 ± 0.0198738 (W 0.0123357) | 16.3334 ± 0.138057 (W 0.0163043) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.87588 ± 0.0410342 (W 0.012805) | 12.4957 ± 0.00357269 (W 0.0113695) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.27955 ± 0.0116239 (W 0.0116919) | 12.2068 ± 0.0611049 (W 0.0162461) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.83097 ± 0.0217569 (W 0.00736392) | 9.70922 ± 0.0387302 (W 0.204252) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 7.56691 ± 0.0204224 (W 0.0127143) | 10.8679 ± 0.555805 (W 0.0960161) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 17.8114 ± 0.148308 (W 0.0308191) | 23.8875 ± 0.138851 (W 0.251249) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 29.1352 ± 0.216045 (W 0.0624002) | 40.4001 ± 1.03814 (W 0.246781) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.247992 ± 0.00106282 (W 0.00125017) | 0.976389 ± 0.00389759 (W 0.00813169) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.275741 ± 0.000736646 (W 0.00141255) | 0.420056 ± 0.00361224 (W 0.00733314) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.222363 ± 0.00106927 (W 0.000870391) | 0.983069 ± 0.00715476 (W 0.0777268) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.252022 ± 0.00138193 (W 0.00167815) | 0.389338 ± 0.000801149 (W 0.00881296) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.977809 ± 0.000190088 (W 0.00115848) | 2.69606 ± 0.0452203 (W 0.0809654) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 1.21692 ± 0.00344502 (W 0.00499815) | 1.43453 ± 0.0478524 (W 0.0485455) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.94272 ± 0.00390753 (W 0.00121395) | 2.70353 ± 0.0539577 (W 0.0516931) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.37342 ± 0.00603034 (W 0.0292975) | 1.35427 ± 0.0225352 (W 0.0461875) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.106747 ± 0.00170473 (W 0.000250201) | 0.118697 ± 0.000983528 (W 0.000894615) | 0.247982 ± 0.000264575 (W 0.00195222) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.220103 ± 0.00486057 (W 0.00134531) | 0.268012 ± 0.00385007 (W 0.00187485) | 0.597601 ± 0.00841852 (W 0.00239136) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` |  |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.014319 ± 0.000115052 (W 0.000102129) | 0.015899 ± 0.000525763 (W 0.00080375) | 0.01745 ± 9.60746e-05 (W 0.000105765) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01378 ± 0.00029023 (W 7.90715e-05) | 0.0154 ± 8.88819e-05 (W 4.3558e-05) | 0.017499 ± 3.66106e-05 (W 4.36612e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.037119 ± 0.000633167 (W 0.000411343) | 0.058789 ± 0.00095245 (W 0.000300284) | 0.066158 ± 0.000223681 (W 0.000197884) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.036449 ± 0.000458258 (W 0.000399771) | 0.040808 ± 0.00016773 (W 0.000258877) | 0.065378 ± 0.000122202 (W 0.000875283) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 13.2516 ± 0.0225076 (W 0.0519419) | 37.8229 ± 0.200691 (W 0.870393) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 16.4424 ± 0.0325345 (W 0.0420761) | 25.1543 ± 0.196319 (W 0.161124) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 46.4008 ± 0.259663 (W 0.334657) | 99.1977 ± 0.57631 (W 0.522714) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 57.4766 ± 0.568509 (W 0.0437921) | 87.8661 ± 5.03551 (W 0.701097) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.415537 ± 0.00210324 (W 0.00135774) | 0.719738 ± 0.000696841 (W 0.011858) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.878772 ± 0.00355257 (W 0.00219688) | 0.692938 ± 0.00447171 (W 0.0128789) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.490425 ± 0.00259503 (W 0.00168875) | 0.732437 ± 0.0150616 (W 0.0142027) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.890912 ± 0.00190001 (W 0.00130546) | 0.681548 ± 0.0053261 (W 0.0143968) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 2.09704 ± 0.00747255 (W 0.00439926) | 3.12659 ± 0.00530381 (W 0.0633157) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.66409 ± 0.010027 (W 0.00334564) | 3.08557 ± 0.0291311 (W 0.0399977) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 2.17501 ± 0.00293532 (W 0.00407565) | 3.16203 ± 0.00900754 (W 0.046369) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.77328 ± 0.0162458 (W 0.00598565) | 2.99704 ± 0.0363987 (W 0.0675886) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 25.3025 ± 0.0549517 (W 0.0485673) | 67.4052 ± 0.946001 (W 0.683039) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 84.372 ± 0.215134 (W 0.382223) | 161.842 ± 0.0334804 (W 0.277942) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.907601 ± 0.00469927 (W 0.00230845) | 2.03635 ± 0.0118824 (W 0.0062469) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.94606 ± 0.00143932 (W 0.00292307) | 2.07909 ± 0.00558705 (W 0.00910417) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 4.38893 ± 0.0109114 (W 0.00345102) | 8.40469 ± 0.0109815 (W 0.0349568) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 4.16556 ± 0.0137805 (W 0.00523616) | 8.87149 ± 0.0156382 (W 0.024594) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 54.9386 ± 1.57741 (W 0.0922706) | 97.3747 ± 0.243291 (W 1.24869) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 65.7453 ± 0.357625 (W 0.0624704) | 77.2892 ± 3.00074 (W 0.0680127) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 180.791 ± 0.168461 (W 0.419954) | 257.546 ± 6.29651 (W 0.506626) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 197.445 ± 0.586324 (W 0.47781) | 231.553 ± 2.59659 (W 0.978865) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.48245 ± 0.00392039 (W 0.00355371) | 2.63347 ± 0.00859351 (W 0.00590101) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 2.12229 ± 0.00860347 (W 0.00547) | 2.69876 ± 0.00640063 (W 0.00507528) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.55444 ± 0.004173 (W 0.00255921) | 2.70005 ± 0.00838412 (W 0.00608867) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 2.19151 ± 0.00690804 (W 0.00796843) | 2.74656 ± 0.00484009 (W 0.00914779) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 8.26783 ± 0.0478572 (W 0.0116925) | 12.3471 ± 0.0919158 (W 0.044641) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 10.6763 ± 0.0355535 (W 0.0192249) | 11.8466 ± 0.02853 (W 0.014571) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 8.14019 ± 0.0184345 (W 0.0141406) | 12.8623 ± 0.0480341 (W 0.0388725) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 10.4888 ± 0.0218153 (W 0.045508) | 11.7958 ± 0.0320912 (W 0.0193772) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 136.476 ± 0.640765 (W 0.321697) | 211.491 ± 1.78069 (W 0.57168) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1024/b1 [api-inclusive]` | 136.445 ± 0.236328 (W 0.333409) | 208.627 ± 0.800176 (W 0.239748) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 537.079 ± 3.22381 (W 1.68458) | 695.664 ± 5.01633 (W 1.62114) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 550.883 ± 80.6159 (W 5.16099) | 712.673 ± 19.8647 (W 3.90393) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.01865 ± 0.00382403 (W 0.0105712) | 11.2505 ± 0.0246997 (W 0.0123076) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 4.0258 ± 0.00531177 (W 0.00987387) | 11.2192 ± 0.0699254 (W 0.034675) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.14316 ± 0.0152238 (W 0.0148149) | 8.65393 ± 0.00163004 (W 0.0167704) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 4.11364 ± 0.00244602 (W 0.00902154) | 8.63296 ± 0.125442 (W 0.0120324) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 21.116 ± 0.0036564 (W 0.0652194) | 38.8808 ± 0.32021 (W 0.0308115) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 21.1374 ± 0.179747 (W 0.0345805) | 38.9781 ± 0.174291 (W 0.081286) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.3334 ± 0.0332868 (W 0.0494049) | 30.6476 ± 0.0288878 (W 0.0301582) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 21.1396 ± 0.0906326 (W 0.063354) | 30.746 ± 0.0709779 (W 0.0151656) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 216.305 ± 0.486597 (W 0.280336) | 291.965 ± 4.99961 (W 0.437204) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 246.204 ± 1.03295 (W 0.995718) | 322.778 ± 0.238153 (W 2.27185) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 792.64 ± 11.5698 (W 0.672846) | 953.079 ± 3.8072 (W 1.01501) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 849.947 ± 2.4983 (W 1.91262) | 1025.29 ± 4.67233 (W 2.68322) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.45176 ± 0.0316388 (W 0.0103922) | 13.7386 ± 0.0838458 (W 0.0274762) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 6.46898 ± 0.0172098 (W 0.0166566) | 13.7323 ± 0.0611241 (W 0.0169028) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.58003 ± 0.0069638 (W 0.0140485) | 10.5665 ± 0.0325527 (W 0.0156962) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 6.6133 ± 0.0112918 (W 0.0244662) | 10.5881 ± 0.0182716 (W 0.0237791) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 33.9875 ± 0.091059 (W 0.0319418) | 51.7869 ± 0.341862 (W 0.0589984) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 34.1418 ± 0.0740326 (W 0.0523251) | 52.1689 ± 0.422858 (W 0.133205) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 34.2686 ± 0.119288 (W 0.0581092) | 42.5337 ± 0.0680378 (W 0.0429804) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 34.175 ± 0.162248 (W 0.0667819) | 42.7951 ± 0.066737 (W 0.0524289) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 89.7792 ± 0.157272 (W 0.105398) | 129.969 ± 0.558879 (W 0.0940437) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 97.1497 ± 0.205318 (W 0.249962) | 137.163 ± 1.5248 (W 0.387283) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 288.713 ± 0.324517 (W 0.265623) | 372.723 ± 0.883706 (W 0.340803) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 313.253 ± 0.116752 (W 1.31592) | 400.569 ± 0.235712 (W 0.780858) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.44271 ± 0.0907292 (W 0.00677038) | 7.00699 ± 0.017507 (W 0.0102511) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n255/b1 [api-inclusive]` | 2.4513 ± 0.00413385 (W 0.00417131) | 7.08451 ± 0.105676 (W 0.014002) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.45868 ± 0.00925564 (W 0.00717136) | 7.02728 ± 0.00548837 (W 0.00485478) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 2.47121 ± 0.00858523 (W 0.00339816) | 7.03498 ± 0.0091712 (W 0.0102685) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 13.3004 ± 0.0166421 (W 0.0280628) | 25.8454 ± 0.0329153 (W 0.0241481) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 13.3708 ± 0.0674659 (W 0.0113124) | 26.1464 ± 0.0797538 (W 0.210414) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 13.3254 ± 0.0354198 (W 0.0178225) | 25.9109 ± 0.102216 (W 0.0390859) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 13.4813 ± 0.0465352 (W 0.0272061) | 26.0498 ± 0.024849 (W 0.158493) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 11.1825 ± 0.0183005 (W 0.0100245) | 14.8702 ± 0.185221 (W 0.355248) | 24.818 ± 0.00422083 (W 0.0306334) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 18.8412 ± 0.0652365 (W 0.0226472) | 16.1777 ± 0.0923246 (W 0.125866) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 35.1852 ± 0.0270602 (W 0.0539188) | 43.0565 ± 0.319444 (W 0.62276) | 77.5349 ± 0.690656 (W 0.0429299) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `lu/n1536/b1 [api-inclusive]` | 53.8217 ± 0.65785 (W 0.124233) | 66.903 ± 0.503533 (W 0.716811) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.404427 ± 0.00172668 (W 0.00149212) | 0.604601 ± 0.00117957 (W 0.00985034) | 0.522963 ± 0.00049684 (W 0.0016818) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.818194 ± 0.00356915 (W 0.00260052) | 0.756506 ± 0.00344318 (W 0.00945768) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.420476 ± 0.0015 (W 0.00231899) | 0.617171 ± 0.00828288 (W 0.0165772) | 0.546563 ± 0.0017587 (W 0.00267736) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.826444 ± 0.00590269 (W 0.00208602) | 0.687218 ± 0.00380818 (W 0.0077138) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.9222 ± 0.00496328 (W 0.00370015) | 2.74531 ± 0.022137 (W 0.0743032) | 3.22662 ± 0.00803698 (W 0.00694775) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 3.49099 ± 0.00767317 (W 0.0059514) | 3.17474 ± 0.0129611 (W 0.0580211) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.00859 ± 0.0105027 (W 0.00668673) | 2.77765 ± 0.00581478 (W 0.055486) | 3.29199 ± 0.0129811 (W 0.0060115) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 3.53095 ± 0.00265097 (W 0.00308487) | 3.00094 ± 0.0226895 (W 0.084828) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 50.705 ± 0.0656355 (W 0.0560274) | 75.4409 ± 0.225293 (W 0.0605319) | 376.759 ± 2.28639 (W 0.20498) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 7.43× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 53.0709 ± 0.0240006 (W 0.0781518) | 72.9589 ± 1.50756 (W 0.118463) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 229.195 ± 2.78028 (W 0.427286) | 274.268 ± 1.3875 (W 0.776114) | 1735.06 ± 16.1004 (W 3.14879) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 7.57× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 224.244 ± 2.99053 (W 2.93191) | 282.551 ± 5.45406 (W 3.16809) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.13053 ± 0.00671644 (W 0.00103114) | 2.82935 ± 0.0216591 (W 0.0016078) | 5.52997 ± 0.00986592 (W 0.00475626) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 4.89× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.50251 ± 0.00250388 (W 0.00298207) | 3.83125 ± 0.0142393 (W 0.00685286) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.14873 ± 0.00275123 (W 0.00322367) | 2.89928 ± 0.016016 (W 0.00482688) | 5.67616 ± 0.0202101 (W 0.00937624) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 4.94× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.53854 ± 0.00854448 (W 0.0041871) | 2.88557 ± 0.0029835 (W 0.00424684) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.55607 ± 0.00941445 (W 0.00730065) | 12.4242 ± 0.0275861 (W 0.00862412) | 44.4831 ± 0.0574629 (W 0.037644) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 6.79× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 7.90024 ± 0.0149666 (W 0.0130823) | 16.3022 ± 0.0169874 (W 0.0294552) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.63489 ± 0.0060028 (W 0.0124938) | 12.5695 ± 0.0630403 (W 0.0185623) | 45.1141 ± 0.0485371 (W 0.0391351) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 6.80× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.06265 ± 0.0967448 (W 0.00813937) | 12.2064 ± 0.0439886 (W 0.00735454) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.6577 ± 0.014204 (W 0.0112688) | 6.5213 ± 0.085465 (W 0.144871) | 12.194 ± 0.0158043 (W 0.0225589) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 6.74615 ± 0.00783174 (W 0.0206341) | 7.2283 ± 0.183555 (W 0.176355) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 17.8053 ± 0.0681931 (W 0.0198365) | 19.0953 ± 0.0592787 (W 0.234464) | 42.0877 ± 0.248486 (W 0.0608763) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 27.3934 ± 0.0748275 (W 0.0452667) | 31.178 ± 0.167358 (W 0.26792) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.237822 ± 0.00276345 (W 0.000776182) | 0.352449 ± 0.00195919 (W 0.00335191) | 0.29582 ± 0.00210214 (W 0.00371289) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.276381 ± 0.000780534 (W 0.00137133) | 0.422267 ± 0.00159941 (W 0.00472149) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.215293 ± 0.000913223 (W 0.00104156) | 0.33559 ± 0.00434306 (W 0.00455023) | 0.2955 ± 0.00948281 (W 0.00320116) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.252792 ± 0.000193477 (W 0.00131424) | 0.388557 ± 0.00482457 (W 0.00620236) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.94046 ± 0.000685223 (W 0.00270421) | 1.26338 ± 0.0432435 (W 0.0343753) | 1.64708 ± 0.00259743 (W 0.00877923) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.10834 ± 0.000981648 (W 0.00219464) | 1.44949 ± 0.0211448 (W 0.0519862) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.922801 ± 0.00252282 (W 0.00100144) | 1.228 ± 0.0347821 (W 0.0332823) | 1.69884 ± 0.00424602 (W 0.00619274) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 1.23365 ± 0.00210649 (W 0.0448289) | 1.32845 ± 0.0354117 (W 0.0274229) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.117446 ± 0.00151967 (W 0.00116279) | 0.124266 ± 0.00179911 (W 0.000526944) | 0.257121 ± 0.000672719 (W 0.0010603) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.242572 ± 0.00759786 (W 0.00263308) | 0.284441 ± 0.00335911 (W 0.00273112) | 0.611671 ± 0.0146187 (W 0.00323681) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01382 ± 0.000363346 (W 0.000194474) | 0.01687 ± 0.000110546 (W 9.95153e-05) | 0.01794 ± 0.000172975 (W 6.76262e-05) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.013429 ± 0.000141387 (W 0.000205908) | 0.01674 ± 4.68722e-05 (W 6.38929e-05) | 0.017949 ± 1.0504e-05 (W 3.54866e-05) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.039139 ± 0.00016 (W 0.000295891) | 0.060878 ± 0.000208087 (W 0.00103406) | 0.068187 ± 0.000408016 (W 0.000128535) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.040369 ± 0.000410496 (W 0.00063745) | 0.045008 ± 0.000416693 (W 0.00106308) | 0.067168 ± 0.000205508 (W 0.000133529) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 11.1194 ± 0.0151633 (W 0.013851) | 14.8523 ± 0.133187 (W 0.282594) | 23.8308 ± 0.253774 (W 0.01678) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 13.06 ± 0.026162 (W 0.017042) | 16.1502 ± 0.162763 (W 0.168615) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 35.1155 ± 0.0660513 (W 0.0420058) | 42.2555 ± 0.234076 (W 0.331192) | 74.4501 ± 0.680328 (W 0.1025) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 53.6005 ± 0.539702 (W 0.0762973) | 66.4984 ± 0.391586 (W 0.377216) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.401977 ± 0.00123122 (W 0.00166281) | 0.591672 ± 0.00870958 (W 0.00942654) | 0.494414 ± 0.00191935 (W 0.00169115) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.823874 ± 0.00234154 (W 0.00275395) | 0.687159 ± 0.0108701 (W 0.0103307) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.416527 ± 0.00169045 (W 0.00187497) | 0.614441 ± 0.00535722 (W 0.0177747) | 0.512373 ± 0.000647941 (W 0.00143401) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.830124 ± 0.00420646 (W 0.00281854) | 0.685378 ± 0.00968481 (W 0.010626) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.9147 ± 0.000945664 (W 0.00529528) | 2.76392 ± 0.0322535 (W 0.087077) | 3.15166 ± 0.00999137 (W 0.00448537) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 3.43524 ± 0.0332716 (W 0.00781031) | 3.06812 ± 0.045756 (W 0.0768414) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.97672 ± 0.002242 (W 0.00540073) | 2.74506 ± 0.0250619 (W 0.0614941) | 3.22059 ± 0.00623521 (W 0.00778922) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 3.52032 ± 0.0109248 (W 0.00658051) | 3.0299 ± 0.0206021 (W 0.0663014) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 23.499 ± 0.054419 (W 0.00998587) | 26.4304 ± 0.149119 (W 0.034578) | 47.6818 ± 0.0742507 (W 0.0244651) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 72.3473 ± 0.147749 (W 0.0933471) | 80.751 ± 0.239617 (W 0.0804931) | 153.034 ± 0.646145 (W 0.707174) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.843033 ± 0.00348331 (W 0.00238635) | 1.42701 ± 0.00435931 (W 0.00283414) | 1.02153 ± 0.000933011 (W 0.00159555) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.868313 ± 0.00526875 (W 0.00177519) | 1.44877 ± 0.00519737 (W 0.00291008) | 1.05227 ± 0.00157185 (W 0.00195025) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 4.17133 ± 0.00899935 (W 0.0123116) | 5.15699 ± 0.0179834 (W 0.00555144) | 7.0139 ± 0.0129941 (W 0.00964902) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 3.9288 ± 0.00342723 (W 0.00665458) | 5.08769 ± 0.0182489 (W 0.00415649) | 7.12082 ± 0.0147099 (W 0.00698438) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 51.3382 ± 0.316965 (W 0.0362862) | 54.687 ± 0.151774 (W 0.0612217) | 117.081 ± 0.587441 (W 0.0526556) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `qr/n1024/b1 [api-inclusive]` | 63.7486 ± 0.0643851 (W 0.185027) | 65.1711 ± 2.41916 (W 0.101731) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 166.101 ± 1.14542 (W 0.17467) | 173.784 ± 0.541157 (W 0.255505) | 378.838 ± 1.95057 (W 0.246249) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 194.797 ± 0.905543 (W 0.495239) | 210.278 ± 0.697374 (W 0.735984) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.41949 ± 0.000841606 (W 0.00286673) | 2.02403 ± 0.00140358 (W 0.00501872) | 2.57183 ± 0.00101318 (W 0.00581663) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 2.0486 ± 0.00475926 (W 0.00439107) | 2.67812 ± 0.00611764 (W 0.0083461) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.4619 ± 0.004419 (W 0.00367507) | 2.0655 ± 0.00942833 (W 0.0048346) | 2.63623 ± 0.000433563 (W 0.00402434) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 2.13189 ± 0.00376966 (W 0.00532556) | 2.74207 ± 0.00823789 (W 0.00401504) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 7.9585 ± 0.0173038 (W 0.00848953) | 8.99268 ± 0.0274146 (W 0.00618941) | 16.3916 ± 0.0226609 (W 0.0173529) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 10.4043 ± 0.011925 (W 0.02867) | 11.69 ± 0.0223691 (W 0.0197613) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 7.84721 ± 0.0275441 (W 0.022919) | 9.07284 ± 0.0281938 (W 0.0178634) | 16.7683 ± 0.0504764 (W 0.00917125) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 10.2724 ± 0.0020027 (W 0.137515) | 11.6357 ± 0.402819 (W 0.014969) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 127.415 ± 0.218809 (W 0.271618) | 202.105 ± 0.192942 (W 0.206385) | 278.089 ± 0.0429188 (W 0.0968711) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 127.64 ± 0.304085 (W 0.337353) | 199.981 ± 0.788737 (W 0.21846) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 524.227 ± 2.19508 (W 1.56856) | 677.346 ± 1.15449 (W 0.658464) | 888.761 ± 1.28637 (W 0.90538) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 531.632 ± 2.80433 (W 1.5099) | 693.668 ± 2.85509 (W 2.39343) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.04514 ± 0.0160082 (W 0.0100649) | 11.2055 ± 0.0622391 (W 0.0235747) | 4.91897 ± 0.0085973 (W 0.004781) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 4.06421 ± 0.0365535 (W 0.0150048) | 11.2528 ± 0.031294 (W 0.0138843) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.13864 ± 0.0109887 (W 0.0408681) | 8.65926 ± 0.00549969 (W 0.0183422) | 5.03671 ± 0.176446 (W 0.00370162) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n257/b1 [api-inclusive]` | 4.12566 ± 0.0157246 (W 0.010319) | 8.66539 ± 0.138797 (W 0.00634007) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 21.18 ± 0.0295187 (W 0.059896) | 39.0437 ± 0.0648335 (W 0.0399618) | 26.11 ± 0.0891153 (W 0.0207012) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 21.1673 ± 0.0181272 (W 0.0440472) | 39.1106 ± 0.448908 (W 0.0913799) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.3146 ± 0.111663 (W 0.0636004) | 30.6957 ± 0.0257952 (W 0.0143585) | 26.4373 ± 0.10733 (W 0.027916) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 21.4039 ± 0.0943179 (W 0.026897) | 30.7199 ± 0.0219092 (W 0.0207783) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 208.179 ± 0.411116 (W 0.136776) | 283.394 ± 0.671926 (W 0.300073) | 515.17 ± 0.771742 (W 0.631025) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 237.079 ± 0.967211 (W 0.390977) | 312.53 ± 1.6247 (W 2.96212) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 768.476 ± 32.5471 (W 0.651641) | 942.147 ± 51.8646 (W 2.43578) | 1591.12 ± 28.2179 (W 3.12699) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n1536/b1 [api-inclusive]` | 831.444 ± 5.18388 (W 8.16815) | 1003.21 ± 1.77041 (W 3.26164) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.46821 ± 0.00828675 (W 0.0161248) | 13.7657 ± 0.0200803 (W 0.0147993) | 10.2967 ± 0.0110775 (W 0.00868243) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 6.49622 ± 0.0205096 (W 0.014593) | 13.7411 ± 0.0570517 (W 0.0273145) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.57835 ± 0.00690173 (W 0.0184713) | 10.5694 ± 0.00883898 (W 0.0101064) | 10.4933 ± 0.0231075 (W 0.0221811) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 6.63784 ± 0.0206405 (W 0.0165952) | 10.6128 ± 0.0101697 (W 0.0187807) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 34.0047 ± 0.190976 (W 0.107842) | 51.9772 ± 0.736478 (W 0.0531163) | 54.0772 ± 0.0906524 (W 0.0353711) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 34.1079 ± 0.324678 (W 0.0589433) | 51.6879 ± 0.34873 (W 0.230404) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 34.2711 ± 0.191679 (W 0.0696144) | 42.3007 ± 0.0201813 (W 0.0447651) | 54.6174 ± 0.038349 (W 0.0477303) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 34.3096 ± 0.115136 (W 0.0919799) | 42.5085 ± 0.058514 (W 0.0443873) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 88.6974 ± 0.0579634 (W 0.0571037) | 126.238 ± 0.335346 (W 0.20959) | 204.835 ± 0.769694 (W 0.310962) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 96.5957 ± 0.159897 (W 0.306353) | 133.16 ± 0.222678 (W 0.409651) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 285.61 ± 0.565362 (W 0.201621) | 364.112 ± 0.15752 (W 0.224838) | 643.324 ± 2.2859 (W 0.346326) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 311.029 ± 0.274943 (W 0.612741) | 390.689 ± 0.269724 (W 0.627173) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.43748 ± 0.00453104 (W 0.0034448) | 7.02201 ± 0.0250314 (W 0.0128124) | 5.93132 ± 0.00939181 (W 0.0116006) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.44166 ± 0.00515373 (W 0.00683525) | 7.0469 ± 0.0271581 (W 0.010657) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.46279 ± 0.00904579 (W 0.00439511) | 7.00968 ± 0.0101703 (W 0.00764912) | 6.01427 ± 0.00393178 (W 0.00437543) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.4801 ± 0.00556918 (W 0.00678818) | 7.03198 ± 0.00931494 (W 0.00951695) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 13.2371 ± 0.0268779 (W 0.0164429) | 25.757 ± 0.0343971 (W 0.0192407) | 30.1865 ± 0.0219378 (W 0.0184552) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 13.2932 ± 0.0140044 (W 0.00953241) | 25.8791 ± 0.0204902 (W 0.20201) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 13.2317 ± 0.0270832 (W 0.0178973) | 25.8561 ± 0.00953171 (W 0.0171682) | 30.3229 ± 0.0345932 (W 0.0193009) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 13.363 ± 0.00842588 (W 0.0203619) | 25.9983 ± 0.0596723 (W 0.161999) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.19008 ± 0.0155812 (W 0.00963253) | 6.14852 ± 0.002785 (W 0.00663008) | 13.8429 ± 0.0649848 (W 0.0163928) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 22.0896 ± 0.23238 (W 0.02083) | 21.6757 ± 0.144721 (W 0.0131489) | 41.9539 ± 0.140538 (W 0.0320371) | · | 🔵 colmat 1.90× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.17955 ± 0.0491338 (W 0.0067076) | 6.1589 ± 0.0395951 (W 0.0088394) | 13.873 ± 0.0437534 (W 0.0175676) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 22.1465 ± 0.130878 (W 0.135094) | 21.6877 ± 0.0894628 (W 0.025374) | 41.8132 ± 0.0815796 (W 0.0597064) | · | 🔵 colmat 1.89× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.7925 ± 0.0446976 (W 0.0266857) | 23.8198 ± 0.0618941 (W 0.0262697) | 72.9498 ± 0.0263327 (W 0.0428388) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 80.1611 ± 0.299709 (W 0.0457599) | 80.4942 ± 0.206262 (W 0.0231542) | 246.3 ± 0.450151 (W 0.19771) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.8326 ± 0.0410072 (W 0.0334998) | 23.819 ± 0.0427051 (W 0.0127172) | 72.9692 ± 0.0588745 (W 0.0279956) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 80.4103 ± 0.142171 (W 0.0535763) | 80.3754 ± 0.192822 (W 0.0167601) | 245.878 ± 0.305536 (W 0.172308) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/extern/upstream-faer --label evo2-large-mkl-j8573 --reps 5 --aa 3 --prime-ms 250 --threads 4 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T051607Z-evo2-large-mkl-j8573/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2938778.637 kHz, median 2968130.0 kHz; max 50.375 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 12634 sample(s))  **WARNING: run0-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (566 sample(s) across 9 cell(s); recorded; run kept).**
</details>

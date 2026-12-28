# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T01:18:11.648778Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.98%, worst 110.57% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 117 of 2136 engine cells exceed 5% and carry `!`; median within-process relative SD 0.53%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00446 ± 6.08276e-05 (W 4.5607e-05) | 0.00542 ± 4.2194e-05 (W 2.29608e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0057 ± 0.000130128 (W 0.000110405) | 0.00491 ± 2.02567e-05 (W 3.19374e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.019559 ± 0.000350709 (W 0.000374123) | 0.023969 ± 0.000328075 (W 0.000211237) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01988 ± 0.00014283 (W 0.000115626) | 0.02021 ± 0.000209841 (W 0.000248039) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042248 ± 0.000598574 (W 0.000724258) | 0.058168 ± 0.000517906 (W 0.000522563) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.046509 ± 0.000510033 (W 0.00121798) | 0.049558 ± 0.000159939 (W 0.00172065) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.079588 ± 0.00011756 (W 0.000858245) | 0.177904 ± 0.00294611 (W 0.00119663) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.067648 ± 0.000157162 (W 0.000297465) | 0.093038 ± 0.000430372 (W 0.000795792) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.196264 ± 0.0017251 (W 0.00120435) | 1.47551 ± 0.00818716 (W 0.0182476) | - | 🔵 colmat 7.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.416417 ± 0.00156286 (W 0.00160477) | 0.505424 ± 0.00884993 (W 0.0148918) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.690258 ± 0.000974775 (W 0.00221771) | 8.54354 ± 0.0458353 (W 0.0906551) | - | 🔵 colmat 12.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.68227 ± 0.0311826 (W 0.00413806) | 3.89099 ± 0.0502995 (W 0.0392044) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0082 ± 7.50555e-05 (W 5.98181e-05) | 0.00604 ± 3.78594e-05 (W 4.27691e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01074 ± 2.3094e-05 (W 8.78652e-05) | 0.0071 ± 6.9282e-05 (W 4.61541e-05) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.033889 ± 0.000237136 (W 0.000598498) | 0.028859 ± 0.000472864 (W 7.30767e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040739 ± 0.000952397 (W 7.09528e-05) | 0.031229 ± 0.000570731 (W 0.000151228) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.091707 ± 0.00172362 (W 0.000445828) | 0.079677 ± 0.000251854 (W 0.000762667) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.110756 ± 0.00255451 (W 0.00137965) | 0.089177 ± 0.000285365 (W 0.00149189) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.170214 ± 0.00540885 (W 0.000900557) | 0.204003 ± 0.000885302 (W 0.00174251) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.177754 ± 0.00394681 (W 0.00101186) | 0.206984 ± 0.00186615 (W 0.00149293) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.591391 ± 0.00371767 (W 0.00187955) | 2.04749 ± 0.00318909 (W 0.00512712) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.827304 ± 0.00439702 (W 0.00432454) | 1.83734 ± 0.0033306 (W 0.00513786) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.20951 ± 0.0270138 (W 0.00991164) | 11.5312 ± 0.0494412 (W 0.0133951) | - | 🔵 colmat 5.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.17393 ± 0.0256008 (W 0.011646) | 11.3274 ± 0.76992 (W 0.0468742) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002139 ± 0.000136273 (W 2.86566e-05) | 0.00268 ± 5.7735e-06 (W 2.77489e-05) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00217 ± 1.52753e-05 (W 5.94138e-05) | 0.00227 ± 4.07063e-05 (W 3.3663e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00766 ± 6.02246e-05 (W 5.60375e-05) | 0.019129 ± 5.2915e-05 (W 1.36125e-05) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00764 ± 1.47309e-05 (W 5.40305e-05) | 0.011069 ± 5.50757e-06 (W 2.22778e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017779 ± 0.000360861 (W 8.97847e-05) | 0.032619 ± 0.00412519 (W 0.00367405) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01777 ± 0.000130193 (W 7.50153e-05) | 0.024749 ± 0.000453961 (W 0.000355017) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.028339 ± 0.000333816 (W 0.000166283) | 0.064448 ± 0.000579511 (W 0.00117308) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034019 ± 0.000264071 (W 0.000157169) | 0.045888 ± 0.000271036 (W 0.000443945) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.103277 ± 0.000692943 (W 0.000952903) | 0.351129 ± 0.0163403 (W 0.019944) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.125316 ± 0.000915442 (W 0.000453839) | 0.248283 ± 0.0160803 (W 0.017593) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.511794 ± 0.0016372 (W 0.00223542) | 1.26737 ± 0.0166248 (W 0.0127421) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.482865 ± 0.0168126 (W 0.00199123) | 1.45545 ± 0.0276826 (W 0.0163098) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00055 ± 1.1547e-05 (W 2.19089e-05) | 0.00045 ± 0 (W 1.64317e-05) | 0.00035 ± 5.7735e-06 (W 2.24767e-05) | 🔴 colmat 1.22× slower than `faer` | 🔴 colmat 1.57× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00117 ± 5.7735e-06 (W 4.20714e-05) | 0.00102 ± 1.52753e-05 (W 1.78885e-05) | 0.00073 ± 5.7735e-06 (W 2.48998e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.60× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00202 ± 2.08167e-05 (W 2.91067e-05) | 0.0018 ± 5.7735e-06 (W 2.30217e-05) | 0.00122 ± 5.7735e-06 (W 1.30384e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.66× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.003189 ± 3.04467e-05 (W 5.43801e-05) | 0.00284 ± 3.60555e-05 (W 3.49285e-05) | 0.00181 ± 1.1547e-05 (W 1.91364e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.76× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.007469 ± 0.000123923 (W 9.20614e-05) | 0.00762 ± 1.1547e-05 (W 2.78604e-05) | 0.00522 ± 5.7735e-07 (W 2.47022e-05) | · | 🔴 colmat 1.43× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.017529 ± 9.54481e-05 (W 7.31662e-05) | 0.019169 ± 0.000198578 (W 0.00019964) | 0.02128 ± 0.00014526 (W 0.000196604) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00475 ± 4.93288e-05 (W 3.17836e-05) | 0.00563 ± 4.3589e-05 (W 4.24641e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00655 ± 1.67432e-05 (W 5.93144e-05) | 0.00561 ± 0.000114806 (W 0.000117983) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01701 ± 0.000235443 (W 0.000401302) | 0.024759 ± 3.05505e-05 (W 0.000266166) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021129 ± 2.51661e-05 (W 0.000133136) | 0.0203 ± 0.000175861 (W 0.000235355) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034189 ± 0.000295127 (W 0.000560473) | 0.055188 ± 0.000439007 (W 0.000347793) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049119 ± 0.00036566 (W 0.00170033) | 0.047779 ± 0.000317302 (W 0.000481008) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.052738 ± 0.000279762 (W 0.000277186) | 0.137186 ± 0.00249477 (W 0.000809304) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.069308 ± 0.000237978 (W 0.000278324) | 0.090757 ± 0.00100717 (W 0.000980034) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.193353 ± 0.00169309 (W 0.00119587) | 1.11345 ± 0.0127694 (W 0.00719211) | - | 🔵 colmat 5.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.250672 ± 0.00740507 (W 0.000841305) | 0.447466 ± 0.0154378 (W 0.0167159) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.702287 ± 0.00525247 (W 0.00365933) | 7.27186 ± 0.366211 (W 0.0752015) | - | 🔵 colmat 10.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.9634 ± 0.0475468 (W 0.0090769) | 3.62333 ± 0.0368702 (W 0.0303203) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01287 ± 9.21973e-05 (W 0.000123172) | 0.034259 ± 0.000153948 (W 0.000608671) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02658 ± 0.000102715 (W 0.000107597) | 0.162165 ± 0.00294881 (W 0.00171663) | - | 🔵 colmat 6.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.059708 ± 9.57096e-05 (W 0.000145524) | 0.33464 ± 0.000752516 (W 0.0037399) | - | 🔵 colmat 5.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.116456 ± 0.000130512 (W 0.000450592) | 0.554152 ± 0.00667955 (W 0.00442342) | - | 🔵 colmat 4.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.402847 ± 0.00183233 (W 0.00201858) | 2.20263 ± 0.00968058 (W 0.0104372) | - | 🔵 colmat 5.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.22959 ± 0.00337991 (W 0.00239608) | 12.595 ± 0.0442138 (W 0.0540837) | - | 🔵 colmat 10.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02061 ± 0.000190238 (W 8.81153e-05) | 0.041879 ± 0.00107955 (W 0.000564198) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.013699 ± 0.000121903 (W 7.32072e-05) | 0.035679 ± 0.000540093 (W 0.00033826) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.051499 ± 0.000118731 (W 0.00045617) | 0.187884 ± 0.00662358 (W 0.00203346) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.046979 ± 0.000150965 (W 0.000827234) | 0.149436 ± 0.00190241 (W 0.000969932) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.105787 ± 0.000873545 (W 0.00182127) | 0.378718 ± 0.000505668 (W 0.00241487) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.121366 ± 0.000120968 (W 0.00123127) | 0.3212 ± 0.00125731 (W 0.0019616) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.193634 ± 0.000907952 (W 0.001207) | 0.64627 ± 0.00526003 (W 0.00568174) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.240163 ± 8.1304e-05 (W 0.0012342) | 0.519254 ± 0.00643156 (W 0.0026151) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.536813 ± 0.00143041 (W 0.001784) | 2.46166 ± 0.0287321 (W 0.014403) | - | 🔵 colmat 4.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.87881 ± 0.00533495 (W 0.00273199) | 1.45887 ± 0.0344622 (W 0.0749611) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.20077 ± 0.0126773 (W 0.00301724) | 13.868 ± 0.108561 (W 0.0379124) | - | 🔵 colmat 6.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.26543 ± 0.0452387 (W 0.0122382) | 6.34034 ± 0.642646 (W 0.385389) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040249 ± 0.000134649 (W 0.000136708) | 0.093237 ± 0.000124231 (W 0.000856878) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040699 ± 6.08276e-05 (W 0.000103239) | 0.093387 ± 0.000160935 (W 0.000109909) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144605 ± 0.000880739 (W 0.000196322) | 0.342859 ± 0.00087306 (W 0.00158681) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148645 ± 0.000935521 (W 0.000196711) | 0.343209 ± 0.00103265 (W 0.00108159) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.356439 ± 0.00157303 (W 0.000795268) | 0.787974 ± 0.00185529 (W 0.00104871) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.35629 ± 0.00059124 (W 0.00110014) | 0.788856 ± 0.00418462 (W 0.00147632) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.677157 ± 0.00279202 (W 0.00145086) | 1.44335 ± 0.00611172 (W 0.0038065) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.677149 ± 0.000514537 (W 0.00170972) | 1.44308 ± 0.00430877 (W 0.00382032) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.65216 ± 0.00406047 (W 0.00510515) | 6.9645 ± 0.0297564 (W 0.0130188) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.65987 ± 0.0250869 (W 0.00722299) | 6.94955 ± 0.00570976 (W 0.00884016) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.0524 ± 0.0357115 (W 0.0126674) | 29.3041 ± 1.25771 (W 0.0276634) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 12.1005 ± 0.763146 (W 0.0140431) | 29.419 ± 0.00900322 (W 0.0244309) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104267 ± 0.000738411 (W 0.000157115) | 0.121476 ± 0.000292973 (W 0.000973408) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104886 ± 0.000330697 (W 0.000280589) | 0.121676 ± 0.000195116 (W 0.00115338) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.357488 ± 0.00106303 (W 0.00116454) | 0.603832 ± 0.000847213 (W 0.00214483) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.359889 ± 0.00136163 (W 0.00185081) | 0.603121 ± 0.00276437 (W 0.00172574) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.733637 ± 0.00236547 (W 0.00270152) | 1.39582 ± 0.00304295 (W 0.0033382) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.739058 ± 0.00275128 (W 0.00173287) | 1.4004 ± 0.00129644 (W 0.00244339) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.28656 ± 0.00472905 (W 0.00452813) | 1.83508 ± 0.00171487 (W 0.0051172) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.29732 ± 0.00518672 (W 0.00435006) | 1.83921 ± 0.000994523 (W 0.00266627) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.66356 ± 0.00597815 (W 0.00930174) | 8.57928 ± 0.00911736 (W 0.0360828) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.68983 ± 0.0265118 (W 0.00643446) | 8.59242 ± 0.0133476 (W 0.0201071) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 19.754 ± 0.0523942 (W 0.0303138) | 35.8905 ± 0.0108248 (W 0.0596734) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 19.8188 ± 0.0215251 (W 0.02188) | 36.2985 ± 0.638081 (W 0.543965) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.040228 ± 0.000224522 (W 0.000143224) | 0.074438 ± 4.90951e-05 (W 0.000968721) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.040868 ± 0.00027184 (W 0.000147225) | 0.075057 ± 6.97878e-05 (W 0.000118145) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103526 ± 0.000618757 (W 0.000495027) | 0.31897 ± 0.00074715 (W 0.00103525) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.112727 ± 0.000566068 (W 0.000786983) | 0.32025 ± 0.000976996 (W 0.00145553) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.204904 ± 0.000240069 (W 0.000926257) | 0.752288 ± 0.00142433 (W 0.00137264) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.205774 ± 0.00104333 (W 0.00143596) | 0.757427 ± 0.00167651 (W 0.002492) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.339979 ± 0.0032983 (W 0.00145862) | 1.43847 ± 0.00118689 (W 0.00369894) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.34466 ± 0.00254138 (W 0.00151725) | 1.44134 ± 0.00226106 (W 0.00364455) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.17807 ± 0.00429323 (W 0.00250693) | 4.43421 ± 0.00783692 (W 0.0158805) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.16887 ± 0.00104583 (W 0.00311058) | 4.4064 ± 0.00752193 (W 0.0092088) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.6586 ± 0.0376389 (W 0.00720506) | 15.3045 ± 0.0233483 (W 0.0393646) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.58422 ± 0.0220695 (W 0.00932504) | 15.3999 ± 0.353362 (W 0.0160339) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.278541 ± 0.000416522 (W 0.00102365) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 1.50724 ± 0.00443581 (W 0.00271486) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.35655 ± 0.0119192 (W 0.0112769) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.59867 ± 0.0190888 (W 0.00810516) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.9864 ± 0.0781978 (W 0.0342869) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 156.382 ± 1.76407 (W 0.156574) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00439 ± 4.6188e-05 (W 0.000173174) | 0.00452 ± 5.63057e-05 (W 6.05244e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.003709 ± 8.02517e-05 (W 8.90685e-05) | 0.00456 ± 2e-05 (W 4.08656e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01046 ± 0.000193236 (W 0.00024964) | 0.01303 ± 0.000160365 (W 0.000325837) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00924 ± 0.00010208 (W 6.20484e-05) | 0.01291 ± 3.51188e-05 (W 0.000400506) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.020569 ± 0.000220205 (W 0.000279145) | 0.034089 ± 6.245e-05 (W 0.000824482) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.019459 ± 0.000316686 (W 0.000379835) | 0.034099 ± 0.000525389 (W 0.000946404) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.035289 ± 0.000187705 (W 0.000431358) | 0.056739 ± 0.000164226 (W 0.00174398) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.035629 ± 0.000869379 (W 0.000511044) | 0.055678 ± 0.000985343 (W 0.00138925) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.143336 ± 0.000932347 (W 0.00258092) | 0.225393 ± 0.00402855 (W 0.0062592) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.142755 ± 0.000446766 (W 0.000947388) | 0.223883 ± 0.00283045 (W 0.00668473) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.0524 ± 0.0156432 (W 0.0039918) | 1.3199 ± 0.0695077 (W 0.115681) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.04699 ± 0.014892 (W 0.00661655) | 1.30393 ± 0.0105229 (W 0.0959247) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00364 ± 5.7735e-06 (W 4.15933e-05) | 0.00394 ± 7.2111e-05 (W 2.38747e-05) | 0.00692 ± 6.55769e-05 (W 9.13411e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00461 ± 4e-05 (W 4.79187e-05) | 0.00479 ± 2.51661e-05 (W 5.80448e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014139 ± 0.000138684 (W 0.000121476) | 0.01659 ± 0.000243824 (W 0.000573224) | 0.022729 ± 8.68159e-05 (W 6.43063e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01608 ± 8.50706e-05 (W 0.000220464) | 0.019499 ± 0.00022723 (W 0.000357324) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.025619 ± 8.88819e-05 (W 0.00026874) | 0.036939 ± 0.000166233 (W 0.00106109) | 0.050558 ± 0.000295127 (W 0.000114531) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037968 ± 2.28108e-05 (W 0.000188301) | 0.048188 ± 0.000275893 (W 0.00138944) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.046858 ± 0.000297204 (W 0.000251369) | 0.070728 ± 0.000805171 (W 0.000691014) | 0.092647 ± 0.000221886 (W 0.000595945) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.054308 ± 0.000333242 (W 0.000352636) | 0.078698 ± 0.000785897 (W 0.00107304) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.166455 ± 0.000314802 (W 0.00111136) | 0.386358 ± 0.0162312 (W 0.0177841) | 0.188994 ± 0.000897905 (W 0.00298525) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.358839 ± 0.00207534 (W 0.00220689) | 0.404517 ± 0.0140784 (W 0.0168011) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.63587 ± 0.00376201 (W 0.0013922) | 1.79236 ± 0.0102492 (W 0.04434) | 0.743577 ± 0.00509809 (W 0.00431711) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.42969 ± 0.00435304 (W 0.00353059) | 1.82994 ± 0.0132733 (W 0.0390192) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00864 ± 0.000132288 (W 6.5827e-05) | 0.00611 ± 0.000219978 (W 7.25948e-05) | 0.01651 ± 2.70247e-05 (W 7.6094e-05) | 🔴 colmat 1.41× slower than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00952 ± 6.39296e-05 (W 8.23122e-05) | 0.007099 ± 7.25971e-05 (W 4.52791e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.034199 ± 0.000134536 (W 0.000100768) | 0.028029 ± 0.000163707 (W 6.71431e-05) | 0.128077 ± 0.000185608 (W 0.000809741) | 🔴 colmat 1.22× slower than `faer` | 🔵 colmat 3.75× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.037028 ± 0.000205808 (W 9.80979e-05) | 0.03059 ± 0.000355613 (W 8.95545e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.091237 ± 0.00109108 (W 0.00086369) | 0.079848 ± 0.000632166 (W 0.000108099) | 0.431367 ± 0.000247972 (W 0.001589) | 🔴 colmat 1.14× slower than `faer` | 🔵 colmat 4.73× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.104637 ± 0.00175808 (W 0.00201472) | 0.088167 ± 0.000470567 (W 0.00107162) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.166674 ± 0.00415908 (W 0.000911788) | 0.199044 ± 0.000308383 (W 0.00120458) | 1.04118 ± 0.00325029 (W 0.00182545) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 6.25× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.167665 ± 0.00262468 (W 0.000882172) | 0.192854 ± 0.000342685 (W 0.00131843) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.598821 ± 0.00525111 (W 0.00383997) | 1.84565 ± 0.0035466 (W 0.00556057) | 8.82718 ± 0.0124409 (W 0.013954) | 🔵 colmat 3.08× faster than `faer` | 🔵 colmat 14.74× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.763276 ± 0.0117546 (W 0.00224226) | 1.7433 ± 0.00277839 (W 0.0059343) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.3171 ± 0.0284239 (W 0.00570415) | 9.73625 ± 0.0252416 (W 0.0171171) | 70.9649 ± 0.0272153 (W 0.0377529) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 30.63× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.95718 ± 0.0226154 (W 0.0102834) | 9.3519 ± 0.0556296 (W 0.017753) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00147 ± 0.000125033 (W 2.83408e-05) | 0.00185 ± 1.57162e-05 (W 2.955e-05) | 0.00197 ± 5.7735e-06 (W 4.98116e-05) | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 1.34× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00212 ± 1.1547e-05 (W 3.56371e-05) | 0.00221 ± 5.7735e-06 (W 2.77489e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00613 ± 0.000295466 (W 3.28055e-05) | 0.00985 ± 0.00121248 (W 2.1594e-05) | 0.008439 ± 0.000319797 (W 5.94828e-05) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007569 ± 3.23574e-05 (W 4.2145e-05) | 0.01085 ± 2e-05 (W 3.67872e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.014439 ± 0.000404731 (W 9.695e-05) | 0.021019 ± 0.000195517 (W 0.000146882) | 0.023169 ± 0.000503001 (W 6.78697e-05) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017689 ± 0.000104069 (W 8.20018e-05) | 0.024299 ± 0.000215663 (W 0.000284581) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02472 ± 0.00059496 (W 0.000135508) | 0.036878 ± 0.000253154 (W 0.000245923) | 0.059008 ± 0.000455785 (W 0.00025273) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030319 ± 1.73205e-05 (W 0.000228189) | 0.041619 ± 0.00018231 (W 0.000275718) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.082397 ± 0.00062506 (W 0.000597703) | 0.161685 ± 0.00248572 (W 0.0148416) | 0.160615 ± 0.00155605 (W 0.00205544) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.103677 ± 0.00114204 (W 0.000986819) | 0.179974 ± 0.0154066 (W 0.0138329) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.30248 ± 0.00200178 (W 0.00190683) | 0.551553 ± 0.00964217 (W 0.0282798) | 0.63876 ± 0.00741096 (W 0.00917014) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.370368 ± 0.00187637 (W 0.00142079) | 0.63035 ± 0.00581944 (W 0.0171782) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00062 ± 1.52753e-05 (W 2.60768e-05) | 0.00052 ± 5.7735e-06 (W 1.67332e-05) | 0.00033 ± 0 (W 1.78885e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.88× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00138 ± 1e-05 (W 4.72229e-05) | 0.00121 ± 1.52753e-05 (W 1.73205e-05) | 0.000689 ± 5.50757e-06 (W 3.49285e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 2.00× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00231 ± 5.7735e-06 (W 1.64317e-05) | 0.00212 ± 1.52753e-05 (W 1.92354e-05) | 0.00116 ± 1.1547e-05 (W 2.16795e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.99× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0036 ± 2.51661e-05 (W 3.91689e-05) | 0.00332 ± 1.1547e-05 (W 2.22531e-05) | 0.00171 ± 1.1547e-05 (W 2.38747e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 2.11× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00892 ± 9.59184e-05 (W 0.000145966) | 0.008349 ± 7.88057e-05 (W 4.97715e-05) | 0.00503 ± 6.08276e-06 (W 1.22556e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.77× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.022269 ± 0.000141774 (W 0.000167503) | 0.02213 ± 0.000147886 (W 0.000223186) | 0.020439 ± 0.00102123 (W 0.000140898) | · | · | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0043 ± 3.17857e-05 (W 1.92354e-05) | 0.00427 ± 3.60555e-05 (W 3.16228e-05) | 0.00691 ± 1.00167e-05 (W 4.77095e-05) | · | 🔵 colmat 1.61× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00538 ± 9.50438e-06 (W 4.16317e-05) | 0.0052 ± 4.72582e-05 (W 2.69852e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01472 ± 3.49333e-05 (W 6.18328e-05) | 0.016779 ± 0.000121766 (W 0.000181652) | 0.022319 ± 0.000162891 (W 8.42989e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01713 ± 0.000121162 (W 0.000136012) | 0.019059 ± 0.00032089 (W 0.00018024) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.027329 ± 0.000456216 (W 0.000158177) | 0.035199 ± 6.245e-05 (W 0.000169777) | 0.049399 ± 0 (W 0.000111388) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.041419 ± 0.000315769 (W 0.00180386) | 0.046739 ± 0.000147039 (W 0.00158959) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.044938 ± 0.000215871 (W 0.000299336) | 0.064748 ± 0.000332866 (W 0.000286568) | 0.091648 ± 0.000136591 (W 0.000176494) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.054978 ± 0.000589661 (W 0.000261747) | 0.075308 ± 0.0004395 (W 0.000424851) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.160475 ± 0.00195 (W 0.00113294) | 0.33754 ± 0.001475 (W 0.0143999) | 0.178955 ± 0.00164696 (W 0.00179415) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.190974 ± 0.00190284 (W 0.000897845) | 0.375208 ± 0.0153182 (W 0.0177463) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.599981 ± 0.00412585 (W 0.00308735) | 1.50397 ± 0.0179114 (W 0.0515415) | 0.711567 ± 0.00256431 (W 0.00526118) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 0.715708 ± 0.00152163 (W 0.00250161) | 1.60026 ± 0.011741 (W 0.0433754) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00575 ± 4.58258e-05 (W 3.85513e-05) | 0.027249 ± 0.000693109 (W 0.000597069) | 0.00698 ± 7.81025e-05 (W 6.14508e-05) | 🔵 colmat 4.74× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020789 ± 0.000127671 (W 7.5896e-05) | 0.124776 ± 0.00181329 (W 0.00132131) | 0.035869 ± 0.000322909 (W 0.000887917) | 🔵 colmat 6.00× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.051868 ± 0.00147672 (W 0.00011145) | 0.243332 ± 0.00188879 (W 0.00213713) | 0.110207 ± 0.000310054 (W 0.000120786) | 🔵 colmat 4.69× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.108417 ± 0.00043501 (W 0.00020203) | 0.361228 ± 0.00858799 (W 0.00257835) | 0.094737 ± 0.00140082 (W 0.00143533) | 🔵 colmat 3.33× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.369158 ± 0.00477866 (W 0.0016577) | 1.02019 ± 0.00651035 (W 0.00618472) | 0.3315 ± 0.0012378 (W 0.00170224) | 🔵 colmat 2.76× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 1.11833 ± 0.00429003 (W 0.0019153) | 2.89088 ± 0.005795 (W 0.00509302) | 1.36778 ± 0.00440848 (W 0.00335839) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011309 ± 4.7085e-05 (W 5.27939e-05) | 0.034039 ± 0.000150997 (W 0.000512283) | 0.014109 ± 0.000153646 (W 5.6403e-05) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012599 ± 0.000125607 (W 7.27276e-05) | 0.035799 ± 0.000240624 (W 0.000544592) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.038489 ± 0.000327159 (W 0.000240743) | 0.143666 ± 0.00304405 (W 0.00215219) | 0.056588 ± 0.00037072 (W 0.000731579) | 🔵 colmat 3.73× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.042759 ± 0.000106927 (W 0.000245264) | 0.148046 ± 0.000781025 (W 0.00128366) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.084047 ± 0.00036799 (W 0.000222814) | 0.292141 ± 0.00740491 (W 0.00211512) | 0.145786 ± 0.0003555 (W 0.000894081) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.114507 ± 0.000361677 (W 0.00208484) | 0.31644 ± 0.00446712 (W 0.00296666) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.156945 ± 0.00648063 (W 0.000544135) | 0.428287 ± 0.00506008 (W 0.00311976) | 0.154705 ± 0.000265462 (W 0.000732482) | 🔵 colmat 2.73× faster than `faer` | · | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.227112 ± 0.000387991 (W 0.00169596) | 0.491285 ± 0.00677648 (W 0.00255611) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.485845 ± 0.00214798 (W 0.000822059) | 1.26525 ± 0.00625581 (W 0.00708827) | 0.65629 ± 0.000881301 (W 0.00458117) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.816635 ± 0.00339293 (W 0.00300515) | 1.3313 ± 0.0118328 (W 0.075515) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.7707 ± 0.00216488 (W 0.00440875) | 4.17248 ± 0.0118748 (W 0.0238827) | 3.48519 ± 0.0526824 (W 0.00985918) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.00471 ± 0.0143547 (W 0.00440137) | 4.30927 ± 0.0205247 (W 0.0120652) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040148 ± 0.000176834 (W 0.000129183) | 0.094287 ± 0.000393234 (W 0.000742617) | 0.036999 ± 0.000160104 (W 0.000139176) | 🔵 colmat 2.35× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040439 ± 6.65833e-05 (W 0.000103384) | 0.094487 ± 0.000371147 (W 0.000100006) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145596 ± 0.000960797 (W 0.000198774) | 0.356719 ± 0.00074144 (W 0.000667421) | 0.163805 ± 0.000225744 (W 0.000818474) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.149975 ± 0.000407226 (W 0.000315986) | 0.356969 ± 0.00118935 (W 0.00133105) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.363968 ± 0.000283032 (W 0.00127579) | 0.791625 ± 0.00227398 (W 0.00106003) | 0.377718 ± 0.00062094 (W 0.00111002) | 🔵 colmat 2.17× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.363678 ± 0.00105736 (W 0.000895849) | 0.794905 ± 0.00111557 (W 0.00112543) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.66548 ± 0.00719047 (W 0.00174639) | 1.39977 ± 0.00429897 (W 0.00351872) | 0.708316 ± 0.00291818 (W 0.003451) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.659459 ± 0.00237556 (W 0.00165463) | 1.39666 ± 0.00229097 (W 0.00332321) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.58049 ± 0.0182454 (W 0.00723406) | 6.84669 ± 0.00384977 (W 0.0107823) | 3.85763 ± 0.0050893 (W 0.00707005) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.57247 ± 0.0148558 (W 0.00689559) | 6.85035 ± 0.0131499 (W 0.00932454) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 10.0437 ± 0.0134253 (W 0.0109789) | 27.5394 ± 0.291216 (W 0.0266626) | 17.1556 ± 0.556466 (W 0.0268479) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 10.0472 ± 0.0131815 (W 0.0122615) | 27.375 ± 0.0382592 (W 0.0225646) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.105757 ± 0.0005866 (W 0.000129458) | 0.122227 ± 0.000360777 (W 0.00103975) | 0.117526 ± 0.000442369 (W 0.000710748) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.106677 ± 0.00145074 (W 0.000164543) | 0.123096 ± 0.000119304 (W 0.000229412) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.357859 ± 0.00130024 (W 0.00159212) | 0.632681 ± 0.00178866 (W 0.00117121) | 0.419417 ± 0.000357506 (W 0.00154242) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.361848 ± 0.00216818 (W 0.00123438) | 0.631341 ± 0.000861331 (W 0.00116605) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.745608 ± 0.00228504 (W 0.00375424) | 1.39588 ± 0.00290201 (W 0.00191686) | 0.851234 ± 0.00281732 (W 0.00180485) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.750996 ± 0.00309449 (W 0.00172885) | 1.39833 ± 0.00195072 (W 0.00253447) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.277 ± 0.0136045 (W 0.00247508) | 1.82535 ± 0.00174583 (W 0.00274632) | 1.60375 ± 0.0010322 (W 0.00307951) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.27854 ± 0.00167346 (W 0.00340215) | 1.82431 ± 0.0039413 (W 0.00513335) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.56428 ± 0.0144627 (W 0.00830861) | 8.5085 ± 0.018723 (W 0.0171983) | 7.49989 ± 0.0168442 (W 0.0132842) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.57144 ± 0.00659295 (W 0.00725319) | 8.5048 ± 0.0240014 (W 0.0160651) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.6951 ± 0.0367504 (W 0.0175178) | 33.9799 ± 0.0578039 (W 0.0324093) | 37.9245 ± 0.32945 (W 0.112164) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 17.754 ± 0.0152199 (W 0.0146742) | 34.728 ± 0.411918 (W 0.114871) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.040299 ± 0.00018037 (W 0.000129778) | 0.074578 ± 0.000111505 (W 0.000130186) | 0.067818 ± 0.000241109 (W 0.000637081) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.040629 ± 0.000373939 (W 0.000182228) | 0.075267 ± 0.0001945 (W 0.000196233) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103506 ± 0.000551471 (W 0.00128596) | 0.31913 ± 0.000651639 (W 0.00129833) | 0.168204 ± 0.000213613 (W 0.000846357) | 🔵 colmat 3.08× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.111977 ± 0.000147422 (W 0.00188499) | 0.3192 ± 0.000545885 (W 0.00106515) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.205914 ± 0.0016638 (W 0.00105413) | 0.752396 ± 0.00150215 (W 0.0018031) | 0.373828 ± 0.000611703 (W 0.00128636) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.206764 ± 0.00222465 (W 0.00103082) | 0.754736 ± 0.00159836 (W 0.000817324) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.33688 ± 0.00256753 (W 0.00159902) | 1.43848 ± 0.000836271 (W 0.00361693) | 0.659221 ± 0.00346629 (W 0.00222974) | 🔵 colmat 4.27× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.337918 ± 0.00077271 (W 0.00147189) | 1.4396 ± 0.01536 (W 0.00408556) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.14412 ± 0.0134152 (W 0.00371077) | 4.41623 ± 0.0100861 (W 0.0220326) | 2.55503 ± 0.00457002 (W 0.00531117) | 🔵 colmat 3.86× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.13438 ± 0.00299204 (W 0.00318403) | 4.38002 ± 0.00981254 (W 0.0151695) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.5178 ± 0.00846718 (W 0.00631295) | 14.5523 ± 0.0836967 (W 0.0108521) | 9.3459 ± 0.0808435 (W 0.0192922) | 🔵 colmat 3.22× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 4.4615 ± 0.00442013 (W 0.00971168) | 14.563 ± 0.0173761 (W 0.0339016) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.304651 ± 0.00066105 (W 0.000919423) | - | 0.205804 ± 6.50641e-05 (W 0.000731243) | - | 🔴 colmat 1.48× slower than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 1.48537 ± 0.00143658 (W 0.00314138) | - | 1.19958 ± 0.00109363 (W 0.00149694) | - | 🔴 colmat 1.24× slower than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.17658 ± 0.00530971 (W 0.00531347) | - | 3.62257 ± 0.00961941 (W 0.00700586) | - | 🔵 colmat 1.14× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.45525 ± 0.0143744 (W 0.00863221) | - | 6.81301 ± 0.024838 (W 0.00985156) | - | 🔵 colmat 1.25× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 23.309 ± 0.0364267 (W 0.0437671) | - | 26.4771 ± 0.0361024 (W 0.0208678) | - | 🔵 colmat 1.14× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 148.185 ± 0.211205 (W 0.109545) | - | 316.809 ± 0.742024 (W 0.167272) | - | 🔵 colmat 2.14× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00379 ± 3.78594e-05 (W 7.89303e-05) | 0.00455 ± 4.45758e-05 (W 2.93973e-05) | 0.037999 ± 0.000115326 (W 0.00219171) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 10.03× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.003769 ± 3.50761e-05 (W 6.90652e-05) | 0.0045 ± 3.45977e-05 (W 5.25376e-05) | 0.00779 ± 3.05505e-05 (W 1.17132e-05) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.009089 ± 0.00012356 (W 0.000125293) | 0.01219 ± 0.000200749 (W 0.000130131) | 0.082438 ± 0.00355709 (W 0.00584142) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 9.07× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00925 ± 9.45163e-05 (W 0.000105945) | 0.01232 ± 6e-05 (W 0.000250428) | 0.020279 ± 6.08276e-06 (W 0.000265472) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.017969 ± 0.000140429 (W 0.000225793) | 0.032179 ± 0.000135769 (W 0.000766844) | 0.091777 ± 0.00285507 (W 0.00509323) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 5.11× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.017829 ± 0.000186815 (W 0.000188609) | 0.032689 ± 0.000415812 (W 0.000565217) | 0.033889 ± 0.000224796 (W 0.000686112) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.032629 ± 0.000315013 (W 0.0004503) | 0.055309 ± 0.000420143 (W 0.00181954) | 0.262052 ± 0.00286325 (W 0.00342723) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 8.03× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.032889 ± 0.000529434 (W 0.000168018) | 0.055868 ± 0.000786575 (W 0.000689478) | 0.059998 ± 0.000855005 (W 0.000390474) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.142755 ± 0.000796974 (W 0.00171633) | 0.215284 ± 0.000967915 (W 0.00497529) | 1.20271 ± 0.0191417 (W 0.00396593) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 8.43× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.143096 ± 0.000316118 (W 0.00115805) | 0.216123 ± 0.00273507 (W 0.00394826) | 0.321839 ± 0.0021595 (W 0.00184557) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.03042 ± 0.00659259 (W 0.00267993) | 1.14097 ± 0.142981 (W 0.127041) | 9.5024 ± 0.179102 (W 0.0224164) | · | 🔵 colmat 9.22× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.02897 ± 0.00991106 (W 0.00540554) | 1.35161 ± 0.137508 (W 0.135434) | 2.06573 ± 0.0021806 (W 0.0108197) | 🔵 colmat 1.31× faster than `faer` (marginal: spread 0.79 of the difference) | 🔵 colmat 2.01× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00858 ± 8.73689e-05 (W 6.02188e-05) | 0.007189 ± 6.12127e-05 (W 2.59075e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01038 ± 8e-05 (W 5.83027e-05) | 0.0078 ± 4.58258e-05 (W 5.42881e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.032589 ± 0.000498631 (W 0.000325699) | 0.032819 ± 0.00031607 (W 0.00109946) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.037018 ± 6.97878e-05 (W 0.000285972) | 0.032209 ± 9.64365e-05 (W 6.94262e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.082508 ± 0.000936429 (W 0.000352686) | 0.082128 ± 0.000335629 (W 0.000999738) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.113996 ± 0.000593661 (W 0.000884374) | 0.081527 ± 0.00037072 (W 0.00133506) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.128036 ± 0.000663425 (W 0.000590287) | 0.364459 ± 0.00117517 (W 0.00217586) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.206003 ± 0.00126737 (W 0.00190086) | 0.177255 ± 0.00121928 (W 0.00156813) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.406697 ± 0.00102191 (W 0.00155212) | 2.74524 ± 0.0256975 (W 0.0189089) | - | 🔵 colmat 6.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.837484 ± 0.00449648 (W 0.00966049) | 1.03176 ± 0.107358 (W 0.00627793) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.46022 ± 0.0302961 (W 0.00432958) | 9.18875 ± 0.0428548 (W 0.13367) | - | 🔵 colmat 6.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.22819 ± 0.0549157 (W 0.00590127) | 4.56298 ± 0.0159274 (W 0.020544) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01203 ± 0.00010843 (W 7.0401e-05) | 0.00918 ± 5.22526e-05 (W 3.98786e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01523 ± 2.00083e-05 (W 0.000123005) | 0.010429 ± 0.000221315 (W 0.000109892) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.059908 ± 0.00272368 (W 0.000339971) | 0.056058 ± 0.000106381 (W 0.000218587) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.075617 ± 0.000150965 (W 0.000480993) | 0.060878 ± 0.000337254 (W 0.000341902) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.130686 ± 0.00192729 (W 0.000752941) | 0.171705 ± 0.000254513 (W 0.000809039) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.150986 ± 0.00395945 (W 0.00111411) | 0.175795 ± 9.48701e-05 (W 0.000972266) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.248503 ± 0.00664255 (W 0.00182552) | 0.524613 ± 0.00196422 (W 0.00392401) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.260992 ± 0.00333879 (W 0.00140593) | 0.515434 ± 0.00284534 (W 0.00303118) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.871602 ± 0.00642797 (W 0.0018157) | 4.21732 ± 0.0241998 (W 0.0120277) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.31665 ± 0.00775918 (W 0.00411241) | 4.34438 ± 0.0605127 (W 0.0179161) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.97744 ± 0.0154077 (W 0.00425154) | 17.136 ± 0.0261167 (W 0.026479) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.79568 ± 0.00957223 (W 0.00853172) | 17.8719 ± 0.98003 (W 0.0345232) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00341 ± 6.4291e-05 (W 2.28035e-05) | 0.008539 ± 2.47049e-05 (W 2.4499e-05) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00352 ± 0.0001253 (W 4.79583e-05) | 0.00348 ± 0 (W 3.34664e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.017149 ± 7.89958e-05 (W 7.41573e-05) | 0.067308 ± 0.000251064 (W 0.000652779) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01812 ± 5.57704e-05 (W 7.99456e-05) | 0.020239 ± 2.62742e-05 (W 6.95076e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.041389 ± 0.000342199 (W 0.00019793) | 0.102847 ± 0.000115036 (W 0.00103727) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044189 ± 0.000299511 (W 0.000208534) | 0.050659 ± 0.000245832 (W 0.000492172) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.071168 ± 7.37111e-05 (W 0.000348866) | 0.340699 ± 0.0807559 (W 0.121274) | - | 🔵 colmat 4.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.083917 ± 0.000560446 (W 0.000731406) | 0.098117 ± 0.000250599 (W 0.000390335) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.233604 ± 0.00186382 (W 0.000878364) | 0.909603 ± 0.0024163 (W 0.118413) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.282721 ± 0.000371201 (W 0.0012528) | 0.473954 ± 0.0552725 (W 0.0136886) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.762358 ± 0.00407377 (W 0.00173075) | 2.32986 ± 0.166514 (W 0.129084) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.17076 ± 0.00303201 (W 0.0247144) | 1.8786 ± 0.085949 (W 0.0198628) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00084 ± 5.7735e-06 (W 2.94958e-05) | 0.00071 ± 5.7735e-06 (W 1.78885e-05) | 0.00064 ± 0 (W 2.68328e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00202 ± 5.7735e-06 (W 2.12132e-05) | 0.00174 ± 5.7735e-06 (W 1.81659e-05) | 0.00167 ± 1.52753e-05 (W 2.30217e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00356 ± 1.52753e-05 (W 4.64564e-05) | 0.00318 ± 3.09892e-05 (W 3.78576e-05) | 0.00312 ± 5.7735e-06 (W 1.91625e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00531 ± 3.50761e-05 (W 4.81788e-05) | 0.00479 ± 5.7735e-06 (W 2.48636e-05) | 0.00504 ± 2.64575e-05 (W 1.93442e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.05× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01253 ± 5.25389e-05 (W 5.10911e-05) | 0.01518 ± 0.00012454 (W 6.80316e-05) | 0.01735 ± 0.000100002 (W 7.87483e-05) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030679 ± 0.000346747 (W 0.000320515) | 0.039549 ± 0.00110609 (W 0.000226195) | 0.064748 ± 0.000323574 (W 0.000147919) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00877 ± 5.82266e-05 (W 4.82214e-05) | 0.00786 ± 4.99032e-05 (W 4.38201e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011369 ± 8.20183e-05 (W 8.6996e-05) | 0.00867 ± 3.51188e-05 (W 4.38885e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.029299 ± 0.00019975 (W 0.00019311) | 0.033819 ± 0.00043501 (W 0.000696082) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.038409 ± 0.000242487 (W 0.000178995) | 0.034039 ± 4.72582e-05 (W 0.000144963) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068848 ± 0.000480312 (W 0.000362877) | 0.084048 ± 0.000789456 (W 0.000372062) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.073897 ± 7.99396e-05 (W 0.000272295) | 0.083327 ± 0.0001395 (W 0.000431041) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.107606 ± 0.000118773 (W 0.000508945) | 0.248953 ± 0.000680412 (W 0.00207581) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.126026 ± 0.00074505 (W 0.000256613) | 0.169174 ± 0.000771823 (W 0.00215298) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.373318 ± 0.0159747 (W 0.00141478) | 2.11378 ± 0.0110072 (W 0.0310494) | - | 🔵 colmat 5.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.486275 ± 0.00184969 (W 0.00136518) | 0.931091 ± 0.0115113 (W 0.00949156) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.41292 ± 0.00174909 (W 0.00267639) | 7.53193 ± 0.0820633 (W 0.102081) | - | 🔵 colmat 5.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.2046 ± 0.0200319 (W 0.0279255) | 4.39353 ± 0.00237027 (W 0.0240919) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024239 ± 0.000459239 (W 0.000595873) | 0.044939 ± 0.000289194 (W 0.000514894) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.058748 ± 0.000362951 (W 0.000831968) | 0.208784 ± 0.00196474 (W 0.00420136) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.165725 ± 0.000731118 (W 0.000961629) | 0.398788 ± 0.00249656 (W 0.00579857) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.257291 ± 0.000487648 (W 0.00133078) | 0.711428 ± 0.00637308 (W 0.0030413) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.819824 ± 0.00153035 (W 0.00182297) | 3.32515 ± 0.0142395 (W 0.0196762) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.51683 ± 0.00587597 (W 0.00665643) | 13.6873 ± 0.330525 (W 0.0489608) | - | 🔵 colmat 5.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.041158 ± 0.000236369 (W 0.000449514) | 0.066068 ± 0.000953642 (W 0.000840018) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024569 ± 0.000127307 (W 8.31817e-05) | 0.059498 ± 0.000568821 (W 0.00043803) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.098017 ± 0.000248261 (W 0.000357113) | 0.275781 ± 0.00370485 (W 0.00273883) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.118286 ± 0.000533217 (W 0.00205206) | 0.238802 ± 0.00211162 (W 0.00159467) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.230003 ± 0.00101239 (W 0.00129995) | 0.510835 ± 0.00879485 (W 0.00679239) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.30574 ± 0.000465393 (W 0.0015509) | 0.486275 ± 0.00471877 (W 0.00270445) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.367888 ± 0.00203643 (W 0.00138198) | 0.895312 ± 0.0103374 (W 0.00823302) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.509894 ± 0.00270448 (W 0.00236114) | 0.799214 ± 0.00403201 (W 0.00278858) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.17252 ± 0.00555971 (W 0.00219624) | 3.89711 ± 0.049772 (W 0.0253277) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.83922 ± 0.00516066 (W 0.00577471) | 2.54261 ± 0.332271 (W 0.0126554) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.01965 ± 0.011887 (W 0.00768176) | 16.6701 ± 0.230821 (W 0.106809) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.25827 ± 0.0329015 (W 0.0117614) | 10.3287 ± 0.355464 (W 0.0773538) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050369 ± 3.59212e-05 (W 0.000348434) | 0.106296 ± 9.11976e-05 (W 6.77067e-05) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.050488 ± 3.78594e-05 (W 0.000166962) | 0.106637 ± 0.000259422 (W 0.00113597) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.213893 ± 0.000704562 (W 0.000907918) | 0.425777 ± 0.00117901 (W 0.00126987) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.214184 ± 0.000206027 (W 0.00147256) | 0.427266 ± 0.000380553 (W 0.00120839) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.494194 ± 0.00218276 (W 0.00135063) | 0.987199 ± 0.000836684 (W 0.000868846) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.494265 ± 0.000420536 (W 0.00234034) | 0.992239 ± 0.00173127 (W 0.00134691) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.846604 ± 0.000500027 (W 0.00251544) | 1.9538 ± 0.00672788 (W 0.00510326) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.849763 ± 0.00302537 (W 0.00153964) | 1.9494 ± 0.00447988 (W 0.00545693) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.83126 ± 0.0227393 (W 0.0111877) | 10.7846 ± 0.027797 (W 0.0106448) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.8482 ± 0.1084 (W 0.0112614) | 10.8561 ± 0.047731 (W 0.0160562) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 18.0282 ± 0.761111 (W 0.0340267) | 35.1712 ± 0.0304603 (W 0.0251931) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 18.0654 ± 0.313961 (W 0.144669) | 35.2553 ± 0.0475132 (W 0.045904) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.131206 ± 0.000351331 (W 0.00027846) | 0.156385 ± 0.00354557 (W 0.00101315) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.131306 ± 0.000119304 (W 0.000237026) | 0.155895 ± 0.000357258 (W 0.000295459) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.468106 ± 0.00168066 (W 0.00107254) | 0.735357 ± 0.000527451 (W 0.00123904) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.469996 ± 0.00139336 (W 0.00229557) | 0.739897 ± 0.00240626 (W 0.00213067) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.95975 ± 0.00151318 (W 0.00262836) | 1.78965 ± 0.000709353 (W 0.00213227) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.96285 ± 0.00156569 (W 0.00207367) | 1.79639 ± 0.00263676 (W 0.00339029) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.59846 ± 0.00793281 (W 0.00314883) | 2.55551 ± 0.00068929 (W 0.00560821) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.60602 ± 0.00214649 (W 0.00384101) | 2.56314 ± 0.00488317 (W 0.00461968) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.47698 ± 0.172634 (W 0.0112265) | 13.3294 ± 0.0563145 (W 0.0222991) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.47298 ± 0.191914 (W 0.0178584) | 13.4013 ± 0.00452027 (W 0.0790693) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 30.64 ± 0.772139 (W 0.0860746) | 46.1661 ± 0.218818 (W 0.126873) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 29.4653 ± 0.0452536 (W 0.0496892) | 47.8682 ± 0.583573 (W 0.587051) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.050829 ± 0.000679993 (W 0.000204042) | 0.093847 ± 0.000181475 (W 0.000166965) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.051378 ± 0.000572975 (W 0.000189191) | 0.094237 ± 5.68624e-05 (W 0.000893437) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.149975 ± 0.00084683 (W 0.000636441) | 0.396838 ± 0.00110362 (W 0.00107533) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.152545 ± 0.000494267 (W 0.000511709) | 0.398098 ± 0.00095828 (W 0.00131083) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.288982 ± 0.00280629 (W 0.0012454) | 0.927922 ± 0.000514626 (W 0.00187665) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.291321 ± 0.00255602 (W 0.00240582) | 0.93154 ± 0.00168691 (W 0.00367701) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.491065 ± 0.00273609 (W 0.00165) | 1.82043 ± 0.00289311 (W 0.00361409) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.496974 ± 0.0035581 (W 0.00148469) | 1.81864 ± 0.00112694 (W 0.00310861) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.84892 ± 0.00281965 (W 0.00342748) | 6.97727 ± 0.034737 (W 0.0125916) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.85975 ± 0.0101343 (W 0.00371717) | 7.05179 ± 0.0296292 (W 0.0114983) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.66298 ± 0.0124372 (W 0.026296) | 24.1036 ± 0.0571049 (W 0.0790192) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.74863 ± 0.0162836 (W 0.0225055) | 23.8249 ± 0.293856 (W 0.341472) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.405297 ± 0.000892239 (W 0.0010842) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.20592 ± 0.00342912 (W 0.00431707) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.72982 ± 0.0126849 (W 0.0128708) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3399 ± 0.0286509 (W 0.0298937) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 44.0061 ± 0.242768 (W 0.047401) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 173.754 ± 2.6288 (W 0.303194) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00702 ± 8.36082e-05 (W 0.000229206) | 0.01406 ± 2.94449e-05 (W 6.79213e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00738 ± 9.2376e-05 (W 0.000113926) | 0.01394 ± 6.50641e-05 (W 7.85003e-05) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.02242 ± 8.3668e-05 (W 0.000223207) | 0.036829 ± 0.000292524 (W 0.000251635) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022279 ± 8.88819e-05 (W 0.000167778) | 0.036589 ± 0.000215716 (W 0.000138816) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.047898 ± 0.000229384 (W 0.00031523) | 0.079098 ± 0.000228108 (W 0.000388424) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.047499 ± 0.000484211 (W 0.000356562) | 0.079107 ± 0.000393002 (W 0.000300192) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.098517 ± 0.000960052 (W 0.000401833) | 0.125976 ± 0.000989892 (W 0.00164897) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.098887 ± 0.00109546 (W 0.00113928) | 0.129246 ± 0.000804757 (W 0.0012319) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.433156 ± 0.00206805 (W 0.00182779) | 0.554282 ± 0.0246347 (W 0.0269051) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.431467 ± 0.00531442 (W 0.00259084) | 0.564952 ± 0.0238748 (W 0.0248111) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.77088 ± 0.046454 (W 0.00574158) | 3.53702 ± 0.0523479 (W 0.394569) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.774 ± 0.0153847 (W 0.0046441) | 3.51868 ± 0.0746295 (W 0.360257) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00782 ± 0.000100167 (W 8.72708e-05) | 0.00673 ± 3.51188e-05 (W 5.29453e-05) | 0.01071 ± 4.04145e-05 (W 5.78645e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00906 ± 6.15386e-05 (W 4.27235e-05) | 0.007929 ± 8.98907e-05 (W 6.84266e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.027819 ± 0.000325628 (W 0.000272011) | 0.027569 ± 6.4291e-05 (W 5.84808e-05) | 0.052778 ± 0.000166584 (W 9.49431e-05) | · | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.032839 ± 0.000155671 (W 0.000322909) | 0.030989 ± 0.000131149 (W 7.3927e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.056628 ± 0.000572917 (W 0.000287193) | 0.072427 ± 0.000123964 (W 0.0010083) | 0.133605 ± 0.000298547 (W 0.000940709) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.103957 ± 0.00101941 (W 0.000820744) | 0.079298 ± 0.000367233 (W 0.00110579) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.095358 ± 0.000238307 (W 0.000669307) | 0.144415 ± 0.000624286 (W 0.00185211) | 0.286051 ± 0.00100637 (W 0.00145411) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.187304 ± 0.00196505 (W 0.00171618) | 0.156806 ± 0.0021215 (W 0.0017578) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.360459 ± 0.00297645 (W 0.00127819) | 0.71865 ± 0.00313297 (W 0.00674276) | 0.376419 ± 0.00312478 (W 0.00296239) | 🔵 colmat 1.99× faster than `faer` | · |  |
| `lu/n256/b1 [api-inclusive]` | 0.764386 ± 0.00115783 (W 0.00268535) | 0.772958 ± 0.00427459 (W 0.00814202) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.38491 ± 0.00458492 (W 0.00305358) | 2.51214 ± 0.0251897 (W 0.030879) | 2.0969 ± 0.00974332 (W 0.00555211) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.97498 ± 0.0441724 (W 0.0073971) | 2.71304 ± 0.0120432 (W 0.0210166) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.012269 ± 0.00019173 (W 2.9177e-05) | 0.00916 ± 4.07063e-05 (W 3.50043e-05) | 0.01471 ± 0.000129642 (W 3.03694e-05) | 🔴 colmat 1.34× slower than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013769 ± 0.000111312 (W 4.8211e-05) | 0.0104 ± 5.19615e-05 (W 6.45933e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.061778 ± 0.00100165 (W 0.000371187) | 0.055929 ± 0.00022519 (W 0.000203812) | 0.098767 ± 0.000340735 (W 0.00017225) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.069998 ± 0.000282985 (W 0.000644741) | 0.059428 ± 7.02377e-05 (W 0.000178856) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.132345 ± 0.00133099 (W 0.000828943) | 0.171035 ± 0.000217946 (W 0.000810669) | 0.311861 ± 0.000761766 (W 0.000966131) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.176384 ± 0.00187337 (W 0.00135252) | 0.174254 ± 0.000357823 (W 0.00107188) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.231074 ± 0.00491788 (W 0.00210986) | 0.494354 ± 0.00301211 (W 0.00340786) | 0.812134 ± 0.00398361 (W 0.00266975) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.317991 ± 0.00336662 (W 0.0027023) | 0.492694 ± 0.000804119 (W 0.00381378) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.859415 ± 0.00461398 (W 0.0020338) | 3.89962 ± 0.0561873 (W 0.00874061) | 6.57986 ± 0.0272493 (W 0.0178659) | 🔵 colmat 4.54× faster than `faer` | 🔵 colmat 7.66× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.23642 ± 0.00633462 (W 0.00645783) | 3.86371 ± 0.0255815 (W 0.00670216) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.03347 ± 0.00524172 (W 0.0173761) | 15.4073 ± 0.0141321 (W 0.0247134) | 49.512 ± 0.0865271 (W 0.0324684) | 🔵 colmat 3.82× faster than `faer` | 🔵 colmat 12.28× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.45436 ± 0.00461058 (W 0.0082683) | 14.7005 ± 0.189818 (W 0.0143571) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00293 ± 9.29157e-05 (W 2.88097e-05) | 0.00299 ± 1e-05 (W 2.52626e-05) | 0.004639 ± 6.00028e-05 (W 3.76988e-05) | · | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0035 ± 7.50555e-05 (W 2.48837e-05) | 0.003479 ± 5.50757e-06 (W 3.36779e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015669 ± 0.000215716 (W 7.62188e-05) | 0.018549 ± 3.82143e-05 (W 4.21699e-05) | 0.02735 ± 0.000287002 (W 7.22724e-05) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01783 ± 0.000177755 (W 0.000101184) | 0.02007 ± 5.04017e-05 (W 7.64284e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039049 ± 6.4291e-05 (W 0.000159393) | 0.045709 ± 0.000180851 (W 0.000243241) | 0.078917 ± 9.60052e-05 (W 8.509e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044038 ± 0.000206374 (W 0.000152867) | 0.050178 ± 0.000127163 (W 0.000245074) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.066768 ± 0.000259519 (W 0.000392326) | 0.083488 ± 0.000178551 (W 0.000152991) | 0.264192 ± 0.000962098 (W 0.00285846) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 3.96× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.075787 ± 0.00037954 (W 0.000240673) | 0.090327 ± 0.000498679 (W 0.000706693) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.218174 ± 0.00173581 (W 0.00157231) | 0.363809 ± 0.0053707 (W 0.0137368) | 0.267191 ± 0.00084778 (W 0.00220671) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.250912 ± 0.00209981 (W 0.00125153) | 0.404849 ± 0.0128094 (W 0.0157424) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.725949 ± 0.00633476 (W 0.00125519) | 1.05715 ± 0.00635163 (W 0.0126973) | 1.13534 ± 0.0222723 (W 0.0109974) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.999839 ± 0.00114321 (W 0.00338489) | 1.17489 ± 0.0168211 (W 0.0268531) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00087 ± 0 (W 3.36155e-05) | 0.00084 ± 0 (W 2.16795e-05) | 0.00065 ± 5.7735e-06 (W 6.21707e-05) | · | 🔴 colmat 1.34× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00216 ± 5.7735e-06 (W 2.77489e-05) | 0.00212 ± 1.1547e-05 (W 1.92354e-05) | 0.00165 ± 0 (W 1.78885e-05) | · | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0034 ± 2.51661e-05 (W 3.53553e-05) | 0.00335 ± 2.91605e-05 (W 1.52381e-05) | 0.00313 ± 5.7735e-06 (W 1.747e-05) | · | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00512 ± 0.000253654 (W 3.0971e-05) | 0.005 ± 1.52753e-05 (W 2.30695e-05) | 0.00508 ± 1.1547e-05 (W 1.52709e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01333 ± 1.53948e-05 (W 0.000119538) | 0.01534 ± 9.80833e-05 (W 7.05564e-05) | 0.017679 ± 0.00028335 (W 4.80656e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.036359 ± 0.000467665 (W 0.00034132) | 0.041869 ± 0.000395137 (W 0.000291803) | 0.066558 ± 7e-05 (W 0.00015248) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.008359 ± 6.64605e-05 (W 4.17516e-05) | 0.00727 ± 1.0504e-05 (W 2.58689e-05) | 0.01061 ± 4.41626e-05 (W 4.54456e-05) | 🔴 colmat 1.15× slower than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009899 ± 1.00167e-05 (W 3.37979e-05) | 0.00858 ± 3.56417e-05 (W 5.47193e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.028439 ± 0.000155027 (W 0.000197939) | 0.028749 ± 9.71253e-05 (W 4.3359e-05) | 0.050938 ± 0.000122231 (W 0.000715175) | · | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.033609 ± 0.000136504 (W 0.000286304) | 0.032889 ± 0.000194251 (W 8.06424e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.056738 ± 0.000149823 (W 0.000253041) | 0.075907 ± 0.000213589 (W 0.000324629) | 0.129146 ± 0.00214314 (W 0.00104075) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.101607 ± 0.000372693 (W 0.00153962) | 0.081837 ± 0.000313172 (W 0.00112449) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.095488 ± 0.000441905 (W 0.000184221) | 0.138686 ± 0.000292079 (W 0.00120634) | 0.276102 ± 0.000382867 (W 0.00168224) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.185334 ± 0.00161593 (W 0.00135242) | 0.148616 ± 0.0011088 (W 0.0011349) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.349759 ± 0.00189 (W 0.00280964) | 0.63701 ± 0.003169 (W 0.00959716) | 0.354509 ± 0.00102971 (W 0.0028642) | 🔵 colmat 1.82× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.410577 ± 0.00236476 (W 0.000750686) | 0.684478 ± 0.00798141 (W 0.00509893) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.32777 ± 0.00363587 (W 0.00266132) | 2.35301 ± 0.0120249 (W 0.0183105) | 1.94852 ± 0.00320351 (W 0.00539225) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.68529 ± 0.00758965 (W 0.0248006) | 2.56817 ± 0.00953875 (W 0.0147477) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01004 ± 7.55667e-05 (W 5.9138e-05) | 0.036499 ± 0.000658294 (W 0.000439466) | 0.01705 ± 0.000265513 (W 6.18894e-05) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.053549 ± 0.000856637 (W 7.15003e-05) | 0.156885 ± 0.00168876 (W 0.00204042) | 0.099807 ± 0.000591988 (W 0.000770969) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.154905 ± 0.000330465 (W 0.000582536) | 0.31171 ± 0.000686695 (W 0.00177487) | 0.310151 ± 0.00130928 (W 0.00126989) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.242033 ± 0.0011754 (W 0.000892423) | 0.476315 ± 0.00780334 (W 0.00303405) | 0.194194 ± 0.000534821 (W 0.00173533) | 🔵 colmat 1.97× faster than `faer` | 🔴 colmat 1.25× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.771026 ± 0.00175515 (W 0.00213866) | 1.56817 ± 0.0117585 (W 0.00568703) | 0.934781 ± 0.00208515 (W 0.00256169) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 2.40172 ± 0.00297472 (W 0.0068048) | 5.13042 ± 0.0188984 (W 0.0447589) | 3.62116 ± 0.0176799 (W 0.00426947) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021009 ± 0.000115902 (W 8.30379e-05) | 0.057559 ± 0.000546361 (W 0.000615918) | 0.034529 ± 7.03586e-05 (W 0.000708146) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023379 ± 0.000219044 (W 6.7604e-05) | 0.059178 ± 0.000353493 (W 0.000697782) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.085627 ± 0.00102704 (W 0.00016305) | 0.218133 ± 0.00255055 (W 0.00130835) | 0.155275 ± 0.000536775 (W 0.000752961) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.114366 ± 0.001262 (W 0.00215205) | 0.240792 ± 0.00184236 (W 0.00222882) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.211423 ± 0.000579051 (W 0.00210901) | 0.408597 ± 0.00133222 (W 0.00231108) | 0.413157 ± 0.000459021 (W 0.00106967) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.294231 ± 0.00119035 (W 0.0019972) | 0.482385 ± 0.000901795 (W 0.00132308) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.337319 ± 0.00110054 (W 0.00158452) | 0.64951 ± 0.0108525 (W 0.00303621) | 0.373678 ± 0.00173452 (W 0.00221649) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.488685 ± 0.00055984 (W 0.00204024) | 0.789985 ± 0.00697626 (W 0.00269309) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.10443 ± 0.0024626 (W 0.00251267) | 2.18655 ± 0.0151995 (W 0.0107082) | 1.93502 ± 0.00513311 (W 0.00938864) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.757 ± 0.0110163 (W 0.0051253) | 2.26798 ± 0.113692 (W 0.0267131) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.46119 ± 0.0214873 (W 0.00532222) | 8.17089 ± 0.0221203 (W 0.098011) | 9.21316 ± 0.00565869 (W 0.0161435) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 6.94718 ± 0.0198811 (W 0.00546511) | 8.54107 ± 0.910191 (W 0.353406) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050708 ± 0.000256373 (W 0.000180223) | 0.105057 ± 0.000410671 (W 6.90883e-05) | 0.063478 ± 0.000478783 (W 8.18535e-05) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.051218 ± 0.000229674 (W 0.000161268) | 0.105087 ± 7e-05 (W 0.000921251) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.211504 ± 0.00110985 (W 0.00119551) | 0.410227 ± 0.000378065 (W 0.00116094) | 0.30352 ± 0.00138863 (W 0.0011195) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.212683 ± 0.000702607 (W 0.00106666) | 0.410297 ± 0.00083606 (W 0.00156543) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.491675 ± 0.00244188 (W 0.00303187) | 0.969201 ± 0.00154581 (W 0.000313436) | 0.857353 ± 0.00309238 (W 0.000802735) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.494915 ± 0.00346766 (W 0.00187973) | 0.973849 ± 0.00138778 (W 0.000360795) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.834854 ± 0.00277 (W 0.00234985) | 1.93047 ± 0.00195479 (W 0.00335883) | 1.21069 ± 0.00117779 (W 0.00321937) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.837914 ± 0.00822054 (W 0.00135993) | 1.92434 ± 0.00119008 (W 0.00518242) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.61765 ± 0.0200689 (W 0.0151594) | 10.6041 ± 0.0327135 (W 0.0102321) | 6.75479 ± 0.0247497 (W 0.0151247) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.61861 ± 0.00678909 (W 0.0169213) | 10.4338 ± 0.0471246 (W 0.0168806) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 16.0061 ± 0.0653524 (W 0.0316856) | 33.8406 ± 0.290907 (W 0.0574194) | 32.6953 ± 0.282178 (W 0.0620208) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 16.0074 ± 0.0675703 (W 0.0445455) | 34.0559 ± 0.373898 (W 0.0345981) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.130306 ± 0.000387341 (W 0.0003055) | 0.154245 ± 0.00020108 (W 0.000954243) | 0.171544 ± 0.000527485 (W 0.000715457) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.129746 ± 0.000529182 (W 0.000726271) | 0.154275 ± 0.000445571 (W 0.000947996) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.459106 ± 0.00228661 (W 0.00127401) | 0.755496 ± 0.000106397 (W 0.00142646) | 0.62886 ± 0.00225693 (W 0.0010767) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.462765 ± 0.00287198 (W 0.00132511) | 0.761917 ± 0.00193594 (W 0.00292001) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.96023 ± 0.00207723 (W 0.00665466) | 1.75805 ± 0.00156388 (W 0.00345198) | 1.49951 ± 0.00273071 (W 0.00202205) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.9657 ± 0.00485874 (W 0.00130503) | 1.77083 ± 0.00173713 (W 0.00322775) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.58791 ± 0.0018556 (W 0.00455585) | 2.54707 ± 0.00225465 (W 0.00670595) | 2.30883 ± 0.00308399 (W 0.00342296) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.59809 ± 0.00228618 (W 0.0029492) | 2.55326 ± 0.00298093 (W 0.00439046) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.21246 ± 0.0133334 (W 0.00987201) | 13.0643 ± 0.019503 (W 0.0204634) | 11.6467 ± 0.149261 (W 0.0106294) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 6.23531 ± 0.0109312 (W 0.0135789) | 13.062 ± 0.0784631 (W 0.101087) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 27.4768 ± 0.0562218 (W 0.0530075) | 44.9621 ± 0.7071 (W 0.102207) | 62.4006 ± 0.137257 (W 0.101474) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 27.6396 ± 0.0761271 (W 0.062579) | 45.3412 ± 0.235963 (W 0.106752) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.050759 ± 0.000271754 (W 0.000149727) | 0.094297 ± 0.000787221 (W 0.000172482) | 0.098837 ± 0.000284488 (W 0.00116655) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.051108 ± 0.00036795 (W 0.000180755) | 0.094497 ± 0.000733848 (W 0.000981692) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.150955 ± 0.000792654 (W 0.000268667) | 0.395727 ± 0.000799923 (W 0.00136237) | 0.330909 ± 0.000492809 (W 0.00141437) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.152775 ± 0.000610109 (W 0.000379579) | 0.396408 ± 0.0014294 (W 0.00164337) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.287451 ± 0.00362654 (W 0.00142894) | 0.928692 ± 0.000709623 (W 0.00218759) | 0.64927 ± 0.00103737 (W 0.00197413) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.289291 ± 0.00163957 (W 0.00200814) | 0.93131 ± 0.000336167 (W 0.00125882) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.483355 ± 0.0041235 (W 0.00195909) | 1.81083 ± 0.000456772 (W 0.00405856) | 1.04202 ± 0.00113669 (W 0.00304857) | 🔵 colmat 3.75× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.482835 ± 0.00285033 (W 0.00177084) | 1.81347 ± 0.000956244 (W 0.00335015) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.80377 ± 0.00857089 (W 0.00250613) | 6.91789 ± 0.0149744 (W 0.0110106) | 4.85071 ± 0.0012176 (W 0.0128582) | 🔵 colmat 3.84× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.81742 ± 0.00493037 (W 0.00299575) | 6.95903 ± 0.030726 (W 0.0121774) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.55118 ± 0.0432094 (W 0.0153287) | 23.0405 ± 0.173505 (W 0.0526363) | 21.8149 ± 0.056309 (W 0.0333748) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 8.62777 ± 0.0365859 (W 0.0165671) | 23.1822 ± 0.232715 (W 0.0692251) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.405797 ± 0.000879223 (W 0.00149496) | - | 0.63259 ± 0.017147 (W 0.00173092) | - | 🔵 colmat 1.56× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19131 ± 0.0028985 (W 0.00723176) | - | 3.47611 ± 0.0100455 (W 0.00619078) | - | 🔵 colmat 1.59× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.86183 ± 0.0149519 (W 0.00527777) | - | 8.7146 ± 0.0189641 (W 0.0103799) | - | 🔵 colmat 1.49× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3758 ± 0.0418223 (W 0.0217467) | - | 16.7633 ± 0.0369954 (W 0.011679) | - | 🔵 colmat 1.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 43.4024 ± 0.0870754 (W 0.0347032) | - | 61.5299 ± 0.189522 (W 0.0573426) | - | 🔵 colmat 1.42× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 168.145 ± 0.176746 (W 0.0720452) | - | 396.745 ± 4.87391 (W 0.492442) | - | 🔵 colmat 2.36× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00704 ± 8.49725e-05 (W 9.5374e-05) | 0.013789 ± 2.08167e-05 (W 4.90642e-05) | 0.00842 ± 5.03322e-05 (W 0.000112251) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00716 ± 6.37992e-05 (W 8.75854e-05) | 0.01391 ± 1.00167e-05 (W 3.90794e-05) | 0.021259 ± 0.000204712 (W 5.56624e-05) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.022629 ± 0.0001245 (W 0.0002002) | 0.036839 ± 0.000200083 (W 0.000244193) | 0.080267 ± 0.00144185 (W 0.00219167) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 3.55× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022539 ± 0.000191364 (W 0.000210523) | 0.036959 ± 0.000135277 (W 0.000377266) | 0.052839 ± 0.000245832 (W 0.000249205) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.046479 ± 0.000329647 (W 0.000672707) | 0.077978 ± 0.000491952 (W 0.000536965) | 0.086877 ± 0.000261547 (W 0.00106405) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.046479 ± 0.000463217 (W 0.00041825) | 0.078127 ± 5.82266e-05 (W 0.000668421) | 0.098537 ± 0.000336765 (W 0.000742449) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.097447 ± 0.000502096 (W 0.000395057) | 0.123556 ± 0.000220076 (W 0.000882882) | 0.345329 ± 0.00109436 (W 0.00265414) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 3.54× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.096607 ± 0.000286182 (W 0.000389833) | 0.123616 ± 0.000229544 (W 0.000673165) | 0.173745 ± 0.000187172 (W 0.000696349) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.422847 ± 0.00452528 (W 0.00258548) | 0.561212 ± 0.0273071 (W 0.0325479) | 2.81641 ± 0.0662055 (W 0.0102889) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 6.66× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.424576 ± 0.00497991 (W 0.0019974) | 0.522884 ± 0.0278037 (W 0.0285524) | 0.977979 ± 0.000805067 (W 0.00515803) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.74809 ± 0.00543275 (W 0.00450165) | 3.69865 ± 0.533865 (W 0.468445) | 14.5184 ± 0.55085 (W 0.0244969) | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.98 of the difference) | 🔵 colmat 5.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.74884 ± 0.00298946 (W 0.00696138) | 3.72274 ± 0.0109455 (W 0.427446) | 5.45463 ± 0.00713044 (W 0.00803867) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00425 ± 6.4291e-05 (W 4.08069e-05) | 0.005109 ± 9.0185e-05 (W 2.86217e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0055 ± 0.000164044 (W 3.9309e-05) | 0.00462 ± 5.89661e-05 (W 7.89443e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01314 ± 9.50807e-05 (W 4.99129e-05) | 0.02356 ± 0.000450011 (W 0.000157405) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01739 ± 0.000104532 (W 9.02458e-05) | 0.017419 ± 4.64794e-05 (W 0.00021508) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042668 ± 0.000863088 (W 0.00112807) | 0.059208 ± 0.00109108 (W 0.000529641) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036949 ± 0.000340783 (W 0.000191711) | 0.040849 ± 0.000732667 (W 0.000450001) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.064318 ± 0.000621316 (W 0.000822751) | 0.115497 ± 0.00175292 (W 0.000654959) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059218 ± 0.000170588 (W 0.0005755) | 0.074868 ± 0.000395517 (W 0.000701179) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.144556 ± 0.000554807 (W 0.000931776) | 0.97419 ± 0.00466897 (W 0.0163171) | - | 🔵 colmat 6.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.278081 ± 0.000652253 (W 0.00171223) | 0.379408 ± 0.00385314 (W 0.00673144) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.533203 ± 0.00109891 (W 0.00353359) | 4.86197 ± 0.0396052 (W 0.0470662) | - | 🔵 colmat 9.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.10774 ± 0.00374428 (W 0.00275268) | 1.99198 ± 0.0157305 (W 0.0628822) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00855 ± 0.00153004 (W 5.01029e-05) | 0.00557 ± 2.47049e-05 (W 2.5499e-05) | - | 🔴 colmat 1.54× slower than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010999 ± 6.26126e-05 (W 6.1606e-05) | 0.00671 ± 7.6922e-05 (W 5.18382e-05) | - | 🔴 colmat 1.64× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029689 ± 0.000175158 (W 9.95299e-05) | 0.023679 ± 0.000291027 (W 3.3709e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.037058 ± 0.000359514 (W 0.000111943) | 0.025619 ± 0.000135277 (W 6.06894e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.066918 ± 0.000889401 (W 0.000176975) | 0.056959 ± 6.07481e-05 (W 0.000632371) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.081857 ± 0.000531162 (W 0.000158784) | 0.061038 ± 0.000550545 (W 0.000872554) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137856 ± 0.00120358 (W 0.000631206) | 0.125476 ± 0.00126152 (W 0.000242136) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.150995 ± 0.000176381 (W 0.000844811) | 0.134395 ± 6.5041e-05 (W 0.000896131) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.468046 ± 0.00850171 (W 0.00175399) | 0.874402 ± 0.00335578 (W 0.0150321) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.61296 ± 0.00176163 (W 0.00131855) | 0.844413 ± 0.00302912 (W 0.00621915) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.65826 ± 0.0117253 (W 0.00446696) | 6.53709 ± 0.00908878 (W 0.0115183) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.27274 ± 0.0230368 (W 0.00891871) | 5.98592 ± 0.0452395 (W 0.0111726) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00178 ± 5.7735e-06 (W 2.16795e-05) | 0.00266 ± 0.000805419 (W 2.77489e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00178 ± 1.1547e-05 (W 3.43511e-05) | 0.0017 ± 3.05505e-05 (W 3.84708e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.007559 ± 4.33628e-05 (W 2.71514e-05) | 0.019039 ± 9.02053e-05 (W 1.66823e-05) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00678 ± 3.51188e-05 (W 3.1372e-05) | 0.00665 ± 2.08167e-05 (W 5.40759e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01481 ± 0.000844042 (W 5.10421e-05) | 0.030689 ± 0.00485011 (W 0.0271707) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01345 ± 0.00012766 (W 6.22037e-05) | 0.01744 ± 0.000230088 (W 0.000215922) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025529 ± 0.000135277 (W 0.000195975) | 0.058458 ± 0.0365838 (W 0.00156081) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.02453 ± 0.000115023 (W 0.000154859) | 0.030909 ± 0.000366924 (W 0.000847691) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.085477 ± 0.000191808 (W 0.000255578) | 0.219773 ± 0.0326927 (W 0.0317647) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.105816 ± 2.62742e-05 (W 0.00115826) | 0.182274 ± 0.00432877 (W 0.00558371) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.339929 ± 0.00293081 (W 0.00223469) | 0.857684 ± 0.0639925 (W 0.0656944) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.357709 ± 0.000688065 (W 0.00139051) | 0.726967 ± 0.0155863 (W 0.0295387) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 5.7735e-06 (W 2.07364e-05) | 0.00047 ± 1.52753e-05 (W 1.41421e-05) | 0.00031 ± 0 (W 2.07364e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.81× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00116 ± 1.1547e-05 (W 2.60768e-05) | 0.00098 ± 5.7735e-06 (W 1.87083e-05) | 0.0006 ± 0 (W 1.94936e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.93× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00187 ± 1.52753e-05 (W 2.16795e-05) | 0.00167 ± 1.48436e-05 (W 1.09545e-05) | 0.00093 ± 6.08276e-06 (W 3.27109e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 2.01× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00255 ± 2.47049e-05 (W 2.16795e-05) | 0.00225 ± 1.52753e-05 (W 1.87083e-05) | 0.00131 ± 5.7735e-06 (W 2.82843e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.95× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00665 ± 3.27159e-05 (W 6.39469e-05) | 0.00604 ± 4.63717e-05 (W 3.35142e-05) | 0.00338 ± 4.72582e-05 (W 2.30478e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.97× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01461 ± 0.000133043 (W 8.14819e-05) | 0.013559 ± 0.000161494 (W 8.54769e-05) | 0.01079 ± 0.000222801 (W 8.54412e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00485 ± 5.2915e-05 (W 2.84113e-05) | 0.0056 ± 4.89932e-05 (W 2.91582e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00648 ± 1.52753e-05 (W 5.12367e-05) | 0.0055 ± 0.000133742 (W 9.59958e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01303 ± 0.000205508 (W 8.18676e-05) | 0.024029 ± 4.95008e-05 (W 0.000145915) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018239 ± 7.83603e-05 (W 5.09931e-05) | 0.017969 ± 0.000100583 (W 0.000213816) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.033599 ± 0.000870019 (W 0.000805283) | 0.056208 ± 0.00111038 (W 0.000430664) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038029 ± 0.000372872 (W 0.000135773) | 0.039419 ± 0.000211266 (W 0.000363679) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045838 ± 0.000752474 (W 0.000521427) | 0.106997 ± 0.00038371 (W 0.000670421) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.061818 ± 0.000497427 (W 0.000565747) | 0.073587 ± 0.000287918 (W 0.000431847) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.144085 ± 0.00101933 (W 0.000817511) | 0.686609 ± 0.00717051 (W 0.00781961) | - | 🔵 colmat 4.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.203863 ± 0.00192723 (W 0.00114099) | 0.365078 ± 0.00491742 (W 0.00829553) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.518294 ± 0.00124064 (W 0.0024522) | 3.93984 ± 0.06804 (W 0.0503493) | - | 🔵 colmat 7.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.747716 ± 0.00218256 (W 0.0030508) | 1.96519 ± 0.11221 (W 0.088862) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01187 ± 2.88675e-05 (W 7.78023e-05) | 0.030499 ± 0.000753459 (W 0.000463843) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.024349 ± 0.000282902 (W 0.000279273) | 0.154175 ± 0.00110542 (W 0.00134541) | - | 🔵 colmat 6.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.050009 ± 0.000315305 (W 0.000155946) | 0.313011 ± 0.00221927 (W 0.00344589) | - | 🔵 colmat 6.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.088667 ± 0.000211266 (W 0.000285348) | 0.501434 ± 0.00455669 (W 0.00450168) | - | 🔵 colmat 5.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.33031 ± 0.000528772 (W 0.00206534) | 1.72879 ± 0.0224044 (W 0.0102375) | - | 🔵 colmat 5.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 0.97082 ± 0.00563698 (W 0.00217255) | 7.75517 ± 0.0466102 (W 0.0331959) | - | 🔵 colmat 7.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.018789 ± 0.000131149 (W 0.000110789) | 0.036809 ± 0.000637338 (W 0.000552883) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013759 ± 8.18535e-05 (W 0.000239272) | 0.034288 ± 0.000441407 (W 0.000432342) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.047598 ± 0.000747182 (W 0.000936307) | 0.180765 ± 0.00287745 (W 0.00205405) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.043809 ± 0.000373774 (W 0.000290528) | 0.145845 ± 0.000676373 (W 0.00169171) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.093427 ± 0.000576964 (W 0.000724606) | 0.372149 ± 0.000230072 (W 0.0059985) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.090817 ± 0.00108542 (W 0.00100084) | 0.295921 ± 0.000922605 (W 0.00211735) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.164625 ± 0.000447698 (W 0.00090508) | 0.635381 ± 0.00578229 (W 0.0059807) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.170665 ± 0.00117911 (W 0.00145311) | 0.506654 ± 0.00344217 (W 0.00642919) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.432566 ± 0.00155667 (W 0.00205215) | 1.94841 ± 0.00488705 (W 0.00858598) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.61069 ± 0.0019633 (W 0.00207229) | 1.30837 ± 0.00322336 (W 0.00850381) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.41099 ± 0.00145213 (W 0.00276699) | 8.80465 ± 0.0991968 (W 0.0621683) | - | 🔵 colmat 6.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.20041 ± 0.00665572 (W 0.00343699) | 4.32573 ± 0.303522 (W 0.022209) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032939 ± 6.35085e-05 (W 7.24168e-05) | 0.073387 ± 0.000270186 (W 0.000927622) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033189 ± 0.000127017 (W 0.00012818) | 0.073628 ± 0.000251064 (W 7.66107e-05) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115927 ± 7.10422e-05 (W 0.000291555) | 0.267042 ± 0.000100664 (W 0.000819183) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.117116 ± 0.000751783 (W 0.000823413) | 0.266082 ± 0.000355012 (W 0.00132073) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.257152 ± 0.000485009 (W 0.00101786) | 0.588932 ± 0.00120926 (W 0.00115532) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.256843 ± 0.00147593 (W 0.000959338) | 0.590192 ± 0.00776571 (W 0.0011716) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.477395 ± 0.00392644 (W 0.00167488) | 0.95586 ± 0.00226685 (W 0.00187172) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.476365 ± 0.000696685 (W 0.00126273) | 0.952351 ± 0.00228699 (W 0.0013722) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.94907 ± 0.00614285 (W 0.00545618) | 4.41278 ± 0.00767818 (W 0.0191484) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.96269 ± 0.00686802 (W 0.00517067) | 4.41937 ± 0.0191783 (W 0.00731112) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.81679 ± 0.212143 (W 0.00912749) | 18.2888 ± 0.0864677 (W 0.0192264) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 7.79523 ± 0.189852 (W 0.0162111) | 18.5578 ± 0.170564 (W 0.0227433) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.083228 ± 0.000217946 (W 0.000315563) | 0.090577 ± 0.00210545 (W 0.000163806) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.083877 ± 0.00126831 (W 0.000276075) | 0.091617 ± 0.000677717 (W 0.00110605) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.282461 ± 0.000662174 (W 0.00206302) | 0.361379 ± 0.000988753 (W 0.00146196) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.29434 ± 0.00103443 (W 0.00226586) | 0.362759 ± 0.00243061 (W 0.00152612) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.559392 ± 0.00157644 (W 0.00284651) | 1.03728 ± 0.00166937 (W 0.00149914) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.574552 ± 0.00142334 (W 0.00236594) | 1.03822 ± 0.00230048 (W 0.00347228) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.96008 ± 0.00237184 (W 0.00231332) | 1.29768 ± 0.00363596 (W 0.00724789) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.961231 ± 0.000985042 (W 0.00352485) | 1.2983 ± 0.0105233 (W 0.00794918) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.42027 ± 0.00497641 (W 0.00733306) | 5.59665 ± 0.00308577 (W 0.0167209) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.42416 ± 0.00649374 (W 0.00704141) | 5.62382 ± 0.00358485 (W 0.0141065) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 13.2235 ± 0.0409586 (W 0.0123116) | 22.4619 ± 0.0919319 (W 0.0279314) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 13.2949 ± 0.0803921 (W 0.0177125) | 22.48 ± 0.250493 (W 0.0683334) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.035799 ± 0.000267734 (W 0.000267058) | 0.057838 ± 0.00016563 (W 0.000140763) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.036487 ± 0.000267958 (W 0.000179034) | 0.058428 ± 0.00012384 (W 0.000167619) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.095597 ± 0.000726108 (W 0.000591921) | 0.216133 ± 0.00114631 (W 0.00104504) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.095967 ± 0.00133527 (W 0.000601016) | 0.218403 ± 0.00112594 (W 0.00129602) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.195524 ± 0.000217141 (W 0.00102178) | 0.508344 ± 0.00206095 (W 0.00269923) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.206104 ± 0.00208819 (W 0.00260297) | 0.508754 ± 0.00182111 (W 0.00271779) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.304611 ± 0.00347554 (W 0.00148882) | 1.00712 ± 0.00370783 (W 0.00774936) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.30584 ± 0.0022095 (W 0.00127018) | 1.00597 ± 0.00521221 (W 0.00465844) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 0.973699 ± 0.00376171 (W 0.00200364) | 2.77599 ± 0.0101382 (W 0.0143479) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 0.978968 ± 0.00341984 (W 0.00303577) | 2.78314 ± 0.0154009 (W 0.0149564) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.64962 ± 0.0113919 (W 0.00446224) | 9.28603 ± 0.045523 (W 0.0293606) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.64291 ± 0.0103367 (W 0.00399395) | 9.264 ± 0.0185109 (W 0.0343391) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00392 ± 0.000349896 (W 0.000352966) | 0.00402 ± 3.78594e-05 (W 6.65582e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00394 ± 8.5049e-05 (W 0.000207182) | 0.00407 ± 7.0946e-05 (W 2.54951e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.008829 ± 0.000344684 (W 0.000470245) | 0.017459 ± 0.000291885 (W 0.000687809) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00798 ± 0.000153731 (W 0.000226385) | 0.01727 ± 0.00093843 (W 0.00119467) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.015889 ± 0.0002155 (W 0.000261763) | 0.027999 ± 0.00044859 (W 0.000822265) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.016059 ± 0.000150401 (W 0.000429127) | 0.027289 ± 0.000255891 (W 0.000752163) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.025999 ± 0.000323471 (W 0.000760004) | 0.043218 ± 0.00111289 (W 0.000691684) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.023569 ± 0.000721411 (W 0.000580302) | 0.043439 ± 0.00103998 (W 0.00175792) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.088757 ± 0.000517912 (W 0.00163187) | 0.172275 ± 0.00261307 (W 0.0089969) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.090057 ± 0.00117517 (W 0.00118481) | 0.180454 ± 0.00722912 (W 0.00782886) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.475985 ± 0.00376326 (W 0.00349805) | 0.705408 ± 0.0549008 (W 0.064119) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.479284 ± 0.00241091 (W 0.00263466) | 0.705407 ± 0.0470477 (W 0.0460872) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00329 ± 7.0946e-05 (W 3.4641e-05) | 0.00363 ± 3.21455e-05 (W 2.30217e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004199 ± 5.50757e-06 (W 4.43847e-05) | 0.00439 ± 5.19615e-05 (W 4.73519e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011479 ± 6.69104e-05 (W 0.00010306) | 0.01441 ± 7.54343e-05 (W 0.000162642) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01312 ± 0.000129988 (W 0.000163937) | 0.016829 ± 0.000282348 (W 0.00010891) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023569 ± 0.000262869 (W 0.000224623) | 0.035599 ± 0.000231805 (W 0.00077461) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026539 ± 0.000343123 (W 0.000278184) | 0.038959 ± 0.00026818 (W 0.000596165) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.038439 ± 0.000172715 (W 0.000253026) | 0.064718 ± 0.000645523 (W 0.000557611) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043228 ± 0.000360597 (W 0.000467812) | 0.071207 ± 0.000375016 (W 0.00095934) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.118016 ± 0.000713485 (W 0.000946667) | 0.293701 ± 0.00206044 (W 0.00469631) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.211793 ± 0.00242504 (W 0.00163558) | 0.31487 ± 0.00173986 (W 0.00562886) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.431197 ± 0.00154199 (W 0.00214737) | 1.22032 ± 0.0106763 (W 0.0584778) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.829053 ± 0.00274494 (W 0.00295575) | 1.2903 ± 0.0745692 (W 0.0701086) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00858 ± 0.000216749 (W 4.82421e-05) | 0.00564 ± 2.04206e-05 (W 2.81283e-05) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009659 ± 0.00010724 (W 6.33111e-05) | 0.00649 ± 6.1101e-05 (W 6.23715e-05) | - | 🔴 colmat 1.49× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030569 ± 8.5049e-05 (W 9.5551e-05) | 0.0231 ± 9.92321e-05 (W 2.45622e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031879 ± 0.000536749 (W 0.000126768) | 0.024859 ± 6.02771e-05 (W 9.77047e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.069218 ± 0.000578878 (W 0.000150987) | 0.056548 ± 0.000167482 (W 0.000929708) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071568 ± 0.000507674 (W 0.000237393) | 0.059478 ± 0.000757166 (W 0.000774487) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.127986 ± 0.000488955 (W 0.000636333) | 0.125107 ± 0.000363658 (W 0.000998223) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.133696 ± 0.00138286 (W 0.000672905) | 0.128816 ± 0.000258134 (W 0.00025548) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.474285 ± 0.0130162 (W 0.00379294) | 0.827844 ± 0.00232785 (W 0.00325542) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.534573 ± 0.00576542 (W 0.00260875) | 0.777046 ± 0.00338434 (W 0.00448969) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.71613 ± 0.0171624 (W 0.00565735) | 5.61923 ± 0.0128814 (W 0.0129642) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 1.97636 ± 0.0126335 (W 0.00434074) | 5.3932 ± 0.0127883 (W 0.0107505) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00131 ± 0.000133167 (W 1.67332e-05) | 0.00126 ± 1.73205e-05 (W 1.78885e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00172 ± 1e-05 (W 4.3589e-05) | 0.00163 ± 1.52753e-05 (W 4.5607e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00568 ± 4.32474e-05 (W 2.04744e-05) | 0.00558 ± 2.08167e-05 (W 2.59654e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0067 ± 3.10966e-05 (W 4.20714e-05) | 0.006489 ± 5.47449e-05 (W 4.98116e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01111 ± 0.000877895 (W 2.90379e-05) | 0.0146 ± 4.50925e-05 (W 0.00033519) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01321 ± 4.58258e-05 (W 7.08117e-05) | 0.01708 ± 0.000195244 (W 0.000416499) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.020059 ± 0.000114529 (W 0.000116234) | 0.02562 ± 9.21973e-05 (W 0.00042524) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.02396 ± 0.000145145 (W 0.000184275) | 0.029799 ± 0.0001249 (W 0.00044178) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.068158 ± 0.000713583 (W 0.000870701) | 0.141126 ± 0.00612639 (W 0.00566061) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.081248 ± 0.000441396 (W 0.00111517) | 0.157765 ± 0.00186388 (W 0.00463927) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.204484 ± 0.00124664 (W 0.00196566) | 0.435046 ± 0.0424346 (W 0.0421808) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.253192 ± 0.0007508 (W 0.00126525) | 0.538212 ± 0.0262867 (W 0.0298983) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 1.1547e-05 (W 1.14018e-05) | 0.00051 ± 5.7735e-06 (W 1.34164e-05) | 0.00031 ± 1.1547e-05 (W 5.49545e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.84× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00131 ± 1.52753e-05 (W 2.16795e-05) | 0.00113 ± 1e-05 (W 1.92354e-05) | 0.00057 ± 1e-05 (W 3.16228e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 2.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00199 ± 2.3094e-05 (W 2.96648e-05) | 0.00175 ± 5.7735e-06 (W 2.07364e-05) | 0.00088 ± 1e-05 (W 3.08221e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 2.26× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00298 ± 3.51188e-05 (W 3.44122e-05) | 0.00274 ± 3.21455e-05 (W 4.32435e-05) | 0.00124 ± 5.7735e-06 (W 2.48998e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 2.40× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.007769 ± 3.05014e-05 (W 5.13926e-05) | 0.00724 ± 5.7735e-06 (W 5.31347e-05) | 0.00322 ± 9.50438e-06 (W 2.91548e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 2.41× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.017839 ± 2.00083e-05 (W 0.000226703) | 0.017249 ± 0.000129384 (W 0.000243042) | 0.01008 ± 0.000133167 (W 4.15608e-05) | · | 🔴 colmat 1.77× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00406 ± 3.78594e-05 (W 3.94107e-05) | 0.004 ± 4.58258e-05 (W 3.56371e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00517 ± 2.51064e-05 (W 5.06952e-05) | 0.00497 ± 3.01164e-05 (W 9.36654e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01221 ± 3.55012e-05 (W 6.35555e-05) | 0.014719 ± 5.18684e-05 (W 0.000197996) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0138 ± 3.25115e-05 (W 7.44533e-05) | 0.01672 ± 0.000180306 (W 0.000223721) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024859 ± 0.000140119 (W 0.000263981) | 0.033779 ± 0.000222981 (W 0.000381255) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027949 ± 0.00026 (W 0.000240483) | 0.036899 ± 0.000533292 (W 0.000238533) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.039309 ± 0.00060985 (W 0.000416179) | 0.061428 ± 0.000411015 (W 0.00118631) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044388 ± 0.000116991 (W 0.000466349) | 0.067128 ± 0.000605337 (W 0.000482537) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.112506 ± 0.000478017 (W 0.00046372) | 0.266952 ± 0.00661093 (W 0.01091) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.136116 ± 0.000772075 (W 0.00137445) | 0.3035 ± 0.000349343 (W 0.00653001) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.413057 ± 0.00149547 (W 0.000966111) | 1.19055 ± 0.0610016 (W 0.070683) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.472335 ± 0.000650013 (W 0.00118612) | 1.23405 ± 0.0666502 (W 0.0624208) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00581 ± 0.000140631 (W 3.10032e-05) | 0.025369 ± 0.000635044 (W 0.000679341) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01929 ± 0.00018014 (W 0.000130745) | 0.118626 ± 0.000315548 (W 0.00167954) | - | 🔵 colmat 6.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.043488 ± 0.000128582 (W 0.000202374) | 0.236913 ± 0.00177849 (W 0.0023338) | - | 🔵 colmat 5.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.081187 ± 0.000644366 (W 0.000596406) | 0.362069 ± 0.00619845 (W 0.00227866) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.301831 ± 0.000379908 (W 0.00110342) | 0.950081 ± 0.00333258 (W 0.00269887) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 0.871193 ± 0.00174965 (W 0.00139758) | 2.65536 ± 0.0260398 (W 0.0155866) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011199 ± 2.25167e-05 (W 9.24024e-05) | 0.031109 ± 0.000320364 (W 0.000378867) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01236 ± 0.000154824 (W 0.000144289) | 0.032389 ± 0.000700381 (W 0.000569763) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.037149 ± 0.000284178 (W 0.00021547) | 0.140996 ± 0.000684471 (W 0.000850418) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.039948 ± 0.000230088 (W 0.000309737) | 0.144546 ± 0.000692893 (W 0.00126822) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.076088 ± 0.00036428 (W 0.000305246) | 0.285822 ± 0.00433914 (W 0.00247784) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.081137 ± 0.000573734 (W 0.000403055) | 0.290641 ± 0.00567321 (W 0.00373779) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.127456 ± 0.00322863 (W 0.000265462) | 0.481665 ± 0.00225411 (W 0.00494954) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.151585 ± 0.00151685 (W 0.000941852) | 0.492425 ± 0.0024492 (W 0.00551382) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.386797 ± 0.000984241 (W 0.00198619) | 1.18176 ± 0.0115332 (W 0.00806456) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.542383 ± 0.00215738 (W 0.00279659) | 1.23786 ± 0.0148178 (W 0.00811462) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.25851 ± 0.006335 (W 0.00378062) | 3.49931 ± 0.0561312 (W 0.0186163) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 1.91563 ± 0.0104652 (W 0.00485564) | 3.64038 ± 0.0268896 (W 0.0158025) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033629 ± 0.000205994 (W 0.000106081) | 0.072808 ± 6.4291e-05 (W 0.000700129) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033449 ± 0.000253837 (W 6.78233e-05) | 0.073078 ± 7.93725e-05 (W 0.000122234) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.117956 ± 0.000279321 (W 0.000358539) | 0.267102 ± 0.000514578 (W 0.00357907) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.119106 ± 0.000210587 (W 0.000353325) | 0.267182 ± 0.000650754 (W 0.000980004) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.260042 ± 0.000455448 (W 0.00108495) | 0.577832 ± 0.00182958 (W 0.00237352) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.259542 ± 0.00132549 (W 0.000990823) | 0.578162 ± 0.0029824 (W 0.00121436) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.473025 ± 0.000572742 (W 0.00172299) | 0.93084 ± 0.00406064 (W 0.00243219) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.473225 ± 0.0013927 (W 0.00147781) | 0.92972 ± 0.000491089 (W 0.00286061) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.88436 ± 0.00758811 (W 0.00271389) | 4.30844 ± 0.00920176 (W 0.00828342) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.89347 ± 0.00363043 (W 0.00468928) | 4.29924 ± 0.0316287 (W 0.00859197) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.0122 ± 0.02815 (W 0.0115221) | 17.7092 ± 0.030056 (W 0.0146923) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.01729 ± 0.0150374 (W 0.00839554) | 17.7781 ± 0.0239313 (W 0.0213094) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.089017 ± 0.00138838 (W 0.000304469) | 0.096422 ± 0.000863264 (W 0.000608207) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.089137 ± 0.000403163 (W 0.000360091) | 0.096727 ± 0.00226385 (W 0.000722516) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.280981 ± 0.00122714 (W 0.0015206) | 0.364759 ± 0.00526044 (W 0.00149019) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.290781 ± 0.00488424 (W 0.00209553) | 0.365289 ± 0.010668 (W 0.00139115) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.565452 ± 0.000763374 (W 0.00163877) | 1.03633 ± 0.00299365 (W 0.00194553) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.577311 ± 0.000328771 (W 0.00198631) | 1.03631 ± 0.00470468 (W 0.00466612) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.960089 ± 0.00236564 (W 0.00099636) | 1.29858 ± 0.00930295 (W 0.00765067) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.96303 ± 0.0012954 (W 0.00140302) | 1.30017 ± 0.00109344 (W 0.0103983) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.35943 ± 0.0108526 (W 0.0122614) | 5.61138 ± 0.01126 (W 0.0318162) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.36214 ± 0.00438974 (W 0.00609714) | 5.62849 ± 0.00987348 (W 0.0173683) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 12.6118 ± 0.0424224 (W 0.0189418) | 21.9685 ± 0.0552343 (W 0.0569242) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 12.6256 ± 0.0365727 (W 0.0127961) | 21.9912 ± 0.081522 (W 0.100374) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.035919 ± 0.000144338 (W 0.000187649) | 0.057748 ± 0.000106397 (W 0.000616301) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.036739 ± 0.0002474 (W 0.000143039) | 0.058378 ± 0.000226053 (W 0.000103156) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.095047 ± 0.000338083 (W 0.00138824) | 0.216753 ± 0.000427707 (W 0.00105423) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.095077 ± 0.000361663 (W 0.00091609) | 0.218033 ± 0.000566286 (W 0.00157322) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.196734 ± 0.00128302 (W 0.00115984) | 0.508284 ± 0.00218175 (W 0.00270011) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.205314 ± 0.00252022 (W 0.00364914) | 0.505195 ± 0.00153708 (W 0.00246746) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.30377 ± 0.001425 (W 0.00165851) | 1.00453 ± 0.00152338 (W 0.00291666) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.30465 ± 0.0017795 (W 0.0013411) | 1.00284 ± 0.00588953 (W 0.00450323) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 0.941459 ± 0.0103192 (W 0.00204119) | 2.7586 ± 0.00240779 (W 0.0122684) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 0.956049 ± 0.00640957 (W 0.00129984) | 2.76514 ± 0.0196059 (W 0.00953538) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.507 ± 0.0313863 (W 0.00902656) | 9.13518 ± 0.0571529 (W 0.0300345) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.49312 ± 0.0242789 (W 0.00477094) | 9.04643 ± 0.0112132 (W 0.02431) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00332 ± 4.58258e-05 (W 0.000123759) | 0.004399 ± 3.23574e-05 (W 5.24423e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00333 ± 7e-05 (W 4.76445e-05) | 0.00444 ± 1.73205e-05 (W 3.05647e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.0071 ± 0.000174738 (W 0.000181489) | 0.01834 ± 0.000363456 (W 0.00164899) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.007039 ± 0.000157386 (W 0.000177212) | 0.018189 ± 0.00105112 (W 0.00179189) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.0136 ± 0.000130908 (W 0.000252872) | 0.025509 ± 0.000158745 (W 0.00164039) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01373 ± 8.32666e-05 (W 0.000503313) | 0.025889 ± 0.00074009 (W 0.000611269) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.022699 ± 0.000142244 (W 0.00041047) | 0.044139 ± 0.000408534 (W 0.00106855) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.02174 ± 0.000161122 (W 0.000437776) | 0.044618 ± 0.000904095 (W 0.000834865) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.091477 ± 0.00122932 (W 0.000905456) | 0.191884 ± 0.00486133 (W 0.00446201) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.090937 ± 0.000622174 (W 0.000511175) | 0.185404 ± 0.0018941 (W 0.00486463) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.502593 ± 0.00398171 (W 0.00342386) | 0.688938 ± 0.0388968 (W 0.0607284) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.505754 ± 0.0030515 (W 0.00250733) | 0.685288 ± 0.0574519 (W 0.0567242) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006689 ± 2.51064e-05 (W 4.88897e-05) | 0.00649 ± 2.08167e-05 (W 3.76191e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008129 ± 2.62742e-05 (W 7.95626e-05) | 0.00628 ± 0.0001249 (W 5.87809e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.027169 ± 0.000294845 (W 0.000243167) | 0.029459 ± 8.73689e-05 (W 8.87694e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.026859 ± 0.000177764 (W 0.000240977) | 0.02548 ± 0.000187511 (W 0.000176327) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061958 ± 0.000395517 (W 0.000451221) | 0.071747 ± 0.000570526 (W 0.000247415) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.064008 ± 0.000728583 (W 0.00124633) | 0.062688 ± 0.000459384 (W 0.00154675) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103637 ± 0.0012788 (W 0.000976342) | 0.193593 ± 0.000413691 (W 0.00162692) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.090067 ± 0.000314696 (W 0.000311641) | 0.116216 ± 0.000584044 (W 0.00149211) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.2799 ± 0.000722535 (W 0.00131929) | 1.53735 ± 0.00990249 (W 0.0188677) | - | 🔵 colmat 5.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.504054 ± 0.0026628 (W 0.00207896) | 0.562562 ± 0.00626479 (W 0.0149419) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.06246 ± 0.022276 (W 0.00231084) | 8.50489 ± 0.160666 (W 0.0663653) | - | 🔵 colmat 8.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.09201 ± 0.0105079 (W 0.00330456) | 3.8784 ± 0.0201133 (W 0.0449843) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010189 ± 0.000195671 (W 4.79302e-05) | 0.00712 ± 4.58258e-05 (W 4.69489e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013059 ± 8.56757e-05 (W 9.26785e-05) | 0.00828 ± 2.51661e-05 (W 7.52941e-05) | - | 🔴 colmat 1.58× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.042779 ± 0.00023094 (W 0.000174291) | 0.035039 ± 0.000145029 (W 4.3359e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.050699 ± 0.000372582 (W 9.25165e-05) | 0.038099 ± 0.000219955 (W 9.38999e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.102337 ± 0.00103741 (W 0.00066879) | 0.099767 ± 0.000511175 (W 0.000106664) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.129886 ± 0.00163861 (W 0.000945859) | 0.109337 ± 0.000243599 (W 0.000602094) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.196554 ± 0.00261242 (W 0.00137904) | 0.234522 ± 0.000983569 (W 0.00136215) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.202794 ± 0.00236195 (W 0.00185138) | 0.253102 ± 0.000120981 (W 0.00177365) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.661719 ± 0.00673563 (W 0.0020865) | 2.26618 ± 0.0120348 (W 0.0069148) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.887912 ± 0.004202 (W 0.00371786) | 2.18499 ± 0.00396253 (W 0.00309743) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.56093 ± 0.027964 (W 0.00806012) | 12.1323 ± 0.0493437 (W 0.0175496) | - | 🔵 colmat 4.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.59278 ± 0.0139444 (W 0.00586371) | 12.4493 ± 0.11934 (W 0.0188255) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00809 ± 3.60555e-05 (W 2.72433e-05) | 0.00749 ± 4.50925e-05 (W 2.96513e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00812 ± 1.52753e-05 (W 5.29547e-05) | 0.008099 ± 2.28108e-05 (W 5.99183e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.045189 ± 0.000115326 (W 7.03228e-05) | 0.059078 ± 0.000176098 (W 0.000806375) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044819 ± 0.000217417 (W 7.34527e-05) | 0.044649 ± 0.000122748 (W 0.000145445) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.068148 ± 0.000280416 (W 0.000274631) | 0.086767 ± 0.000214554 (W 0.00067594) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067388 ± 0.000158178 (W 0.00017841) | 0.072388 ± 7.59408e-05 (W 0.000402397) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.119316 ± 0.00011142 (W 0.000243933) | 0.157995 ± 0.000461137 (W 0.10285) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121085 ± 9.23093e-05 (W 0.000418235) | 0.128495 ± 2.9e-05 (W 0.000895283) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.338649 ± 0.000601618 (W 0.00102112) | 0.852074 ± 0.10568 (W 0.0823098) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.336839 ± 0.00115483 (W 0.00083826) | 0.424077 ± 0.0155405 (W 0.0154148) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.96075 ± 0.00263168 (W 0.00320171) | 1.85089 ± 0.00826315 (W 0.110035) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.991579 ± 0.00471833 (W 0.00247013) | 1.85511 ± 0.0198637 (W 0.0143452) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00078 ± 5.7735e-06 (W 2.30217e-05) | 0.00064 ± 5.7735e-06 (W 1.30384e-05) | 0.00068 ± 5.7735e-06 (W 2.77705e-05) | 🔴 colmat 1.22× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00174 ± 3.10966e-05 (W 2.30695e-05) | 0.00144 ± 1.47309e-05 (W 1.81659e-05) | 0.00152 ± 5.7735e-06 (W 3.11448e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00294 ± 2.08167e-05 (W 4.08191e-05) | 0.00256 ± 1e-05 (W 1.64317e-05) | 0.00255 ± 5.7735e-06 (W 1.73205e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00423 ± 1e-05 (W 3.7446e-05) | 0.003699 ± 1.70392e-05 (W 1.58177e-05) | 0.00383 ± 5.7735e-06 (W 1.92354e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00977 ± 6.35085e-06 (W 3.61981e-05) | 0.00996 ± 3.46458e-05 (W 3.23929e-05) | 0.01113 ± 6.78994e-05 (W 3.74606e-05) | · | 🔵 colmat 1.14× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.022569 ± 0.000205508 (W 0.000123605) | 0.023779 ± 0.000220076 (W 0.000125129) | 0.037289 ± 0.000159897 (W 0.00013536) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007389 ± 2.0664e-05 (W 5.16449e-05) | 0.007119 ± 1.57162e-05 (W 3.05483e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009119 ± 4.90951e-05 (W 7.42038e-05) | 0.00739 ± 3.72872e-05 (W 0.000121079) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02355 ± 0.000204035 (W 0.000123082) | 0.030729 ± 0.000205508 (W 0.000325454) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.027999 ± 0.000175214 (W 0.000189518) | 0.02647 ± 0.000167124 (W 0.000688515) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.051879 ± 0.000543854 (W 0.000447225) | 0.070088 ± 0.00010504 (W 0.000757563) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.065078 ± 0.000575706 (W 0.000222261) | 0.062968 ± 0.000428525 (W 0.0016521) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.073318 ± 0.000145294 (W 0.000502387) | 0.154125 ± 0.00119754 (W 0.00085696) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.092187 ± 0.000471403 (W 0.00018593) | 0.116786 ± 0.00022053 (W 0.00101646) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.268551 ± 0.00131014 (W 0.00174689) | 1.17411 ± 0.0143951 (W 0.0211648) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.33333 ± 0.00116297 (W 0.00168985) | 0.531253 ± 0.0189305 (W 0.0137881) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.0143 ± 0.00588818 (W 0.00228136) | 6.72202 ± 0.0683879 (W 0.0344045) | - | 🔵 colmat 6.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.34009 ± 0.00348998 (W 0.00211879) | 3.68606 ± 0.0192515 (W 0.0270546) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02024 ± 0.00019713 (W 8.28933e-05) | 0.038398 ± 0.000104245 (W 0.000662248) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.045989 ± 0.00156699 (W 0.000135175) | 0.182224 ± 0.000563516 (W 0.00315988) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.120637 ± 0.000489721 (W 0.000198945) | 0.358338 ± 0.00344399 (W 0.00441334) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.182924 ± 0.00209474 (W 0.000643465) | 0.556472 ± 0.00278626 (W 0.0100065) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.567702 ± 8e-05 (W 0.00215684) | 2.19721 ± 0.0165157 (W 0.00942055) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.75978 ± 0.00466336 (W 0.00373961) | 11.7968 ± 0.673885 (W 0.0881761) | - | 🔵 colmat 6.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034049 ± 0.000238607 (W 0.000108766) | 0.052428 ± 0.000789071 (W 0.000569952) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024 ± 4.07063e-05 (W 5.9726e-05) | 0.047468 ± 0.000449062 (W 0.000480559) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.075888 ± 0.000376076 (W 0.000476981) | 0.226683 ± 0.00181468 (W 0.00292525) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.075038 ± 0.000402782 (W 0.000235506) | 0.179834 ± 0.00233771 (W 0.00208784) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.174725 ± 0.000454023 (W 0.00176065) | 0.432747 ± 0.00223748 (W 0.00299068) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.198574 ± 0.000835045 (W 0.00194437) | 0.366488 ± 0.000343657 (W 0.00383712) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.271291 ± 0.00190269 (W 0.00129034) | 0.687088 ± 0.0102538 (W 0.00928716) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.331049 ± 0.000156781 (W 0.00159049) | 0.584642 ± 0.00297095 (W 0.00196954) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.760636 ± 0.00251291 (W 0.00205466) | 2.55824 ± 0.0111329 (W 0.0133506) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.13559 ± 0.00322567 (W 0.0026288) | 1.72166 ± 0.0228958 (W 0.00804076) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.05645 ± 0.0116996 (W 0.00270818) | 13.7722 ± 0.294555 (W 0.0697754) | - | 🔵 colmat 4.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.28977 ± 0.0040954 (W 0.0102869) | 7.77672 ± 0.027997 (W 0.0233366) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040059 ± 4.50925e-05 (W 0.000155188) | 0.078848 ± 0.000359305 (W 0.000122594) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040459 ± 0.000496901 (W 0.000174875) | 0.078857 ± 0.000228868 (W 5.97604e-05) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148786 ± 0.000861375 (W 0.000335409) | 0.301501 ± 0.00094016 (W 0.0011496) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148885 ± 0.000515044 (W 0.000272816) | 0.302491 ± 0.00113238 (W 0.000886613) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.357429 ± 4.62637e-05 (W 0.00104776) | 0.688648 ± 0.00297857 (W 0.00126642) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.359269 ± 0.00081525 (W 0.00170494) | 0.695098 ± 0.000954045 (W 0.00148351) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.657159 ± 0.0019993 (W 0.00200004) | 1.21485 ± 0.0110775 (W 0.00302879) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.658549 ± 0.00294009 (W 0.00287389) | 1.21009 ± 0.00246114 (W 0.00293011) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.62766 ± 0.010978 (W 0.00560901) | 6.48076 ± 0.0117385 (W 0.0192248) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.63691 ± 0.0142925 (W 0.00702977) | 6.48952 ± 0.00253136 (W 0.0549922) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.9924 ± 0.0216219 (W 0.0178964) | 27.7003 ± 0.0518903 (W 0.0602759) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.0566 ± 0.707771 (W 0.0707888) | 27.7932 ± 0.0863415 (W 0.0869818) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.103857 ± 0.000686389 (W 6.23394e-05) | 0.112287 ± 0.00042483 (W 0.000891468) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104387 ± 0.00605323 (W 9.59911e-05) | 0.113117 ± 0.000143075 (W 0.00013317) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.338349 ± 0.00183512 (W 0.000957164) | 0.422716 ± 0.0101925 (W 0.00127597) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.34187 ± 0.00188187 (W 0.00100602) | 0.421396 ± 0.000782793 (W 0.00105875) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.703478 ± 0.00321685 (W 0.00254384) | 1.19913 ± 0.000742116 (W 0.00241423) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.70727 ± 0.003805 (W 0.00299394) | 1.20407 ± 0.00171262 (W 0.00252845) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.23023 ± 0.00132274 (W 0.00390074) | 1.61101 ± 0.00467799 (W 0.00360569) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.23719 ± 0.00550406 (W 0.00303172) | 1.60546 ± 0.0134878 (W 0.00466949) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.51805 ± 0.0168768 (W 0.00512526) | 8.1283 ± 0.0144263 (W 0.014051) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.53053 ± 0.0134218 (W 0.00541492) | 8.15913 ± 0.00170637 (W 0.0519642) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 19.6279 ± 0.0266849 (W 0.0279924) | 34.2494 ± 0.0748646 (W 0.0687868) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 19.7028 ± 0.0305412 (W 0.0179322) | 34.6298 ± 0.812812 (W 0.574981) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046229 ± 0.00034 (W 0.000123103) | 0.069057 ± 0.000186039 (W 0.000747715) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.046619 ± 7.25282e-05 (W 0.000127708) | 0.069118 ± 0.000135769 (W 0.000120706) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.125776 ± 0.000580029 (W 0.000310838) | 0.256032 ± 0.000763501 (W 0.00125525) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.127076 ± 0.000844531 (W 0.000449466) | 0.256312 ± 0.000692844 (W 0.000813554) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.256302 ± 0.00108565 (W 0.00167033) | 0.578252 ± 0.000474271 (W 0.00227993) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.257872 ± 0.000620833 (W 0.00171082) | 0.579132 ± 0.00100395 (W 0.00194344) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.410037 ± 0.00322974 (W 0.00205555) | 1.16752 ± 0.000572364 (W 0.00252826) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.415957 ± 0.00441711 (W 0.00285365) | 1.17046 ± 0.00038 (W 0.00215517) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.45008 ± 0.00354891 (W 0.00344933) | 4.13677 ± 0.0036025 (W 0.0667179) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.44718 ± 0.00554951 (W 0.0022251) | 4.12745 ± 0.00338764 (W 0.0757414) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.10107 ± 0.00556044 (W 0.00496514) | 15.1283 ± 0.301205 (W 0.145624) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.12706 ± 0.0194006 (W 0.018336) | 14.7008 ± 0.318451 (W 0.0346999) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00566 ± 0.000126623 (W 0.000162801) | 0.009279 ± 0.000121766 (W 5.20317e-05) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00503 ± 0.000104484 (W 0.00015111) | 0.00923 ± 3.25115e-05 (W 6.27949e-05) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01509 ± 0.000253963 (W 0.000329662) | 0.022299 ± 0.000334351 (W 0.000462661) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.014939 ± 0.000173494 (W 0.000315877) | 0.022339 ± 0.000246847 (W 0.000421613) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.031719 ± 0.000265016 (W 0.000313337) | 0.054468 ± 0.000127594 (W 0.000704009) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.031179 ± 0.000283784 (W 0.000356132) | 0.054148 ± 0.000291222 (W 0.00122567) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.057128 ± 0.000415853 (W 0.000587747) | 0.085347 ± 0.000894276 (W 0.00151851) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.057268 ± 0.000365906 (W 0.000444039) | 0.085587 ± 0.000579741 (W 0.0012909) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.228033 ± 0.00160739 (W 0.00160156) | 0.337189 ± 0.00931283 (W 0.0201995) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.230433 ± 0.00114054 (W 0.00218572) | 0.32161 ± 0.0104691 (W 0.0118693) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.49472 ± 0.00150296 (W 0.0024821) | 1.9297 ± 0.25538 (W 0.221589) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.4968 ± 0.00508129 (W 0.00310659) | 1.93973 ± 0.206187 (W 0.2815) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0057 ± 5.7735e-06 (W 4.11607e-05) | 0.005199 ± 1.70392e-05 (W 3.28634e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00668 ± 4.6188e-05 (W 4.71402e-05) | 0.00614 ± 6.35085e-06 (W 4.63379e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.019509 ± 5.52298e-05 (W 0.000236648) | 0.021939 ± 9.86577e-05 (W 0.000213984) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.022069 ± 0.000194054 (W 0.000100141) | 0.02455 ± 0.000198411 (W 0.000218786) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.040629 ± 0.000110151 (W 0.000315872) | 0.050039 ± 0.000295382 (W 0.000365545) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.052979 ± 0.000165198 (W 0.00158553) | 0.061238 ± 0.000334515 (W 0.00131608) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.065728 ± 0.000412593 (W 0.000414451) | 0.092687 ± 0.000647328 (W 0.000786562) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.073298 ± 0.000435469 (W 0.000342079) | 0.102437 ± 0.00105057 (W 0.000654264) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.244482 ± 0.00094471 (W 0.00106833) | 0.417887 ± 0.00291586 (W 0.0165963) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.437696 ± 0.00413414 (W 0.00234803) | 0.472344 ± 0.000763748 (W 0.014521) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.983628 ± 0.00123751 (W 0.00195586) | 1.75184 ± 0.0239088 (W 0.0305813) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.78356 ± 0.010388 (W 0.00486594) | 1.82316 ± 0.0318175 (W 0.0350011) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01033 ± 0.000145661 (W 4.07345e-05) | 0.00723 ± 0.000210317 (W 1.89526e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01161 ± 0.000133167 (W 7.6989e-05) | 0.00818 ± 8.5049e-05 (W 4.0377e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.043968 ± 0.00035171 (W 9.90823e-05) | 0.034939 ± 0.000165025 (W 6.34823e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.046529 ± 0.000355819 (W 0.000132496) | 0.037559 ± 0.000280951 (W 4.60435e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.104406 ± 0.00209635 (W 0.00100144) | 0.099677 ± 0.000448144 (W 0.000359932) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.119036 ± 0.00198997 (W 0.00133846) | 0.108297 ± 0.000540981 (W 0.0014328) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.185994 ± 0.00380472 (W 0.00081369) | 0.233412 ± 0.000781795 (W 0.0013413) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.184244 ± 0.000783455 (W 0.0021588) | 0.237502 ± 0.00078487 (W 0.00124855) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.637049 ± 0.00703452 (W 0.00393651) | 2.0776 ± 0.00704226 (W 0.00780586) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.817585 ± 0.0110785 (W 0.00464898) | 2.07848 ± 0.00303291 (W 0.00624283) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.58617 ± 0.0140704 (W 0.00961495) | 10.5134 ± 0.00978614 (W 0.00790304) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.27386 ± 0.0183264 (W 0.0101389) | 10.3975 ± 0.0272707 (W 0.0131723) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00766 ± 4.16333e-05 (W 2.3816e-05) | 0.00764 ± 1.52753e-05 (W 4.27691e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00821 ± 3.52184e-05 (W 8.37986e-05) | 0.00804 ± 2e-05 (W 4.70128e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043479 ± 0.000190788 (W 0.000163986) | 0.043539 ± 7.93725e-05 (W 0.00088604) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044608 ± 0.000219864 (W 7.75455e-05) | 0.044528 ± 0.000108307 (W 0.000105973) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064488 ± 5.03322e-05 (W 0.000180056) | 0.068528 ± 0.000162583 (W 0.000233345) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067288 ± 0.000253246 (W 0.000122963) | 0.071928 ± 0.000220303 (W 0.000729472) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112317 ± 0.000305123 (W 0.000173128) | 0.118736 ± 0.000223681 (W 0.000375915) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116597 ± 6.40859e-05 (W 0.000247027) | 0.123676 ± 0.000608241 (W 0.000617438) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.289161 ± 0.000677717 (W 0.00134844) | 0.366028 ± 0.0083994 (W 0.0159625) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.30729 ± 0.00250094 (W 0.00157568) | 0.392798 ± 0.0150189 (W 0.0155394) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.770825 ± 0.00152916 (W 0.00209044) | 0.96702 ± 0.00405842 (W 0.0196145) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.849462 ± 0.00346857 (W 0.0019134) | 1.05234 ± 0.00932121 (W 0.0239163) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00082 ± 5.7735e-06 (W 1.67332e-05) | 0.00075 ± 5.7735e-06 (W 2.48998e-05) | 0.00063 ± 0 (W 2.68328e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00181 ± 0 (W 2.48998e-05) | 0.00173 ± 5.7735e-06 (W 1.64317e-05) | 0.0014 ± 5.7735e-06 (W 2.16795e-05) | · | 🔴 colmat 1.29× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00296 ± 2.08167e-05 (W 3e-05) | 0.002889 ± 5.50757e-06 (W 1.81659e-05) | 0.00242 ± 1.0504e-05 (W 3.04007e-05) | · | 🔴 colmat 1.22× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00456 ± 2.08167e-05 (W 3.90922e-05) | 0.004459 ± 1.51767e-05 (W 4.03733e-05) | 0.003649 ± 1.00167e-05 (W 2.16795e-05) | · | 🔴 colmat 1.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01075 ± 6.02771e-05 (W 5.89339e-05) | 0.01041 ± 6.75056e-05 (W 4.44218e-05) | 0.010919 ± 1.00167e-05 (W 3.02043e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.026529 ± 0.000316596 (W 0.000148153) | 0.02815 ± 0.000351767 (W 0.000333647) | 0.037649 ± 0.000167432 (W 0.00014077) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00641 ± 3.21455e-05 (W 3.14992e-05) | 0.005859 ± 1.51767e-05 (W 3.22211e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00772 ± 2.13776e-05 (W 7.38932e-05) | 0.00689 ± 2.08167e-05 (W 8.30795e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02071 ± 6.0803e-05 (W 0.000124829) | 0.023059 ± 0.000273008 (W 0.00020666) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.02321 ± 0.00022581 (W 9.84901e-05) | 0.025449 ± 3.99625e-05 (W 0.000560661) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.041619 ± 0.000147986 (W 0.000276966) | 0.049519 ± 8.05005e-05 (W 0.000876394) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.055248 ± 0.0014542 (W 0.00210119) | 0.061409 ± 0.000136273 (W 0.00195325) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.063718 ± 0.000322542 (W 0.000315515) | 0.089577 ± 0.000560277 (W 0.000265612) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.075178 ± 0.000486292 (W 0.000400877) | 0.101627 ± 0.000291433 (W 0.000529252) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.235802 ± 0.000787964 (W 0.00172071) | 0.380358 ± 0.00300007 (W 0.0149314) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.265991 ± 0.000720327 (W 0.00142522) | 0.410697 ± 0.0156479 (W 0.0141493) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.898192 ± 0.00109226 (W 0.00330069) | 1.55098 ± 0.012538 (W 0.0303282) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.04189 ± 0.00458443 (W 0.00278388) | 1.67631 ± 0.0159999 (W 0.0385679) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009239 ± 0.000351767 (W 2.87089e-05) | 0.030869 ± 0.000164621 (W 0.000541729) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040079 ± 0.000911482 (W 0.000103225) | 0.136836 ± 0.00211629 (W 0.0010099) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.113867 ± 0.000571898 (W 0.000373967) | 0.265592 ± 0.00126434 (W 0.00266123) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.175734 ± 0.00187993 (W 0.000810526) | 0.393268 ± 0.00152055 (W 0.00189642) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.530523 ± 0.00086726 (W 0.00153084) | 1.20255 ± 0.00205757 (W 0.00483293) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.63068 ± 0.00356084 (W 0.00332561) | 3.72574 ± 0.0323447 (W 0.0217383) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02127 ± 0.000332916 (W 3.34843e-05) | 0.044679 ± 0.000248154 (W 0.000970893) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.022809 ± 0.000129732 (W 4.78884e-05) | 0.046539 ± 0.0002695 (W 0.000682017) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.065428 ± 0.000346458 (W 0.000238286) | 0.172765 ± 0.00149815 (W 0.00109359) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.070058 ± 0.000214524 (W 0.00030334) | 0.176105 ± 0.00202928 (W 0.0016637) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.154445 ± 0.000919039 (W 0.000722101) | 0.33543 ± 0.00444654 (W 0.00286884) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.188474 ± 0.000595741 (W 0.00212708) | 0.36475 ± 0.00258996 (W 0.0028539) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.240532 ± 0.00174001 (W 0.00175951) | 0.508714 ± 0.0112479 (W 0.00256917) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.31558 ± 0.00180857 (W 0.00155422) | 0.573312 ± 0.00638856 (W 0.0022729) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.725067 ± 0.00200343 (W 0.00157191) | 1.56677 ± 0.0152559 (W 0.00962397) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.06569 ± 0.00313726 (W 0.00930994) | 1.6393 ± 0.138883 (W 0.0725989) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.7509 ± 0.00114896 (W 0.00451954) | 5.49827 ± 0.0371323 (W 0.0524712) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.98805 ± 0.0191363 (W 0.0581947) | 5.72565 ± 0.0221276 (W 0.0285423) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040918 ± 0.000152895 (W 0.000177621) | 0.078477 ± 0.000407308 (W 8.33745e-05) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.041138 ± 0.000395235 (W 7.55394e-05) | 0.078698 ± 0.00035144 (W 9.02513e-05) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148426 ± 0.00102794 (W 0.000169839) | 0.297061 ± 0.000820183 (W 0.00142177) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.149115 ± 0.000459638 (W 0.000391946) | 0.297591 ± 0.000966592 (W 0.000806072) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.361769 ± 0.00144992 (W 0.00086434) | 0.68666 ± 0.000476894 (W 0.00134404) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.362908 ± 0.00125903 (W 0.00142198) | 0.6886 ± 0.00138392 (W 0.00201846) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.643099 ± 0.00340284 (W 0.00242852) | 1.2005 ± 0.0010602 (W 0.00328718) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.64399 ± 0.00528241 (W 0.00158197) | 1.19874 ± 0.00318134 (W 0.00149614) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.53686 ± 0.00805527 (W 0.00655212) | 6.39572 ± 0.0143529 (W 0.016662) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.55705 ± 0.00845124 (W 0.00336753) | 6.40006 ± 0.00339868 (W 0.0124715) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 10.1408 ± 0.0438674 (W 0.0400776) | 26.2486 ± 0.376594 (W 0.0455255) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 10.143 ± 0.0444134 (W 0.0406611) | 25.7714 ± 0.0267798 (W 0.0688582) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104017 ± 0.00157645 (W 0.000136638) | 0.113966 ± 0.000587577 (W 0.00110451) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.105657 ± 0.000379487 (W 0.000269179) | 0.114687 ± 0.000338575 (W 0.000914846) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.336959 ± 0.000355359 (W 0.00105594) | 0.428026 ± 0.0156423 (W 0.00117745) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.3393 ± 0.000921711 (W 0.0019363) | 0.428577 ± 0.00100278 (W 0.00159801) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.704187 ± 0.00103166 (W 0.00259049) | 1.20781 ± 0.0017668 (W 0.00315569) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.708978 ± 0.00363033 (W 0.00252586) | 1.21364 ± 0.00233669 (W 0.00144856) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.22233 ± 0.00427589 (W 0.00274734) | 1.5955 ± 0.0152658 (W 0.00340123) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.2228 ± 0.00218468 (W 0.00158603) | 1.59356 ± 0.00494983 (W 0.00487493) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.43515 ± 0.00366142 (W 0.00512859) | 8.04427 ± 0.00611124 (W 0.0275392) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.45077 ± 0.0381719 (W 0.0143386) | 8.0994 ± 0.0157283 (W 0.0333181) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.6667 ± 0.0187495 (W 0.0172667) | 32.38 ± 0.114387 (W 0.0817105) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 17.7501 ± 0.00634244 (W 0.0193801) | 32.5468 ± 0.373483 (W 0.266527) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047058 ± 0.000690386 (W 0.00011839) | 0.068768 ± 0.000465188 (W 0.000915995) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.046708 ± 0.00113676 (W 0.00017704) | 0.068998 ± 0.000192873 (W 9.66913e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.124876 ± 0.000332466 (W 0.00060144) | 0.255962 ± 0.0007 (W 0.00109492) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.126246 ± 0.000275741 (W 0.00066453) | 0.255892 ± 0.000918168 (W 0.0011633) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.255212 ± 0.00198757 (W 0.00147286) | 0.578712 ± 0.00212163 (W 0.00273507) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.254992 ± 0.00257045 (W 0.00159744) | 0.579661 ± 0.00131503 (W 0.00205008) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.405467 ± 0.00209428 (W 0.00181887) | 1.16533 ± 0.00215045 (W 0.00194577) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.407007 ± 0.00495888 (W 0.00235694) | 1.16767 ± 0.000831885 (W 0.00172791) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.41246 ± 0.00255596 (W 0.00260335) | 4.08749 ± 0.00817384 (W 0.00893777) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.41103 ± 0.00048 (W 0.00258675) | 4.08518 ± 0.00327763 (W 0.0107483) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.96391 ± 0.0404996 (W 0.011244) | 13.7962 ± 0.0123107 (W 0.0283989) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.97327 ± 0.0123125 (W 0.00983891) | 13.9032 ± 0.0523853 (W 0.0420881) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00498 ± 8.75233e-05 (W 7.29808e-05) | 0.009389 ± 1.70392e-05 (W 5.96599e-05) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00513 ± 5.03322e-05 (W 0.000106232) | 0.00933 ± 8.83195e-05 (W 6.22896e-05) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.015199 ± 0.000128376 (W 0.000275453) | 0.02191 ± 0.00013604 (W 0.000168197) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01511 ± 0.000127241 (W 0.000228292) | 0.021839 ± 0.0001249 (W 0.000293817) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02916 ± 0.000480902 (W 0.00022963) | 0.053238 ± 0.000395677 (W 0.000942696) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.029469 ± 0.000335609 (W 0.000335887) | 0.053478 ± 0.000451811 (W 0.000733762) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.054979 ± 0.000284676 (W 0.000252078) | 0.087407 ± 0.00116089 (W 0.0017778) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.055718 ± 0.000404475 (W 0.000497519) | 0.086828 ± 0.000270439 (W 0.00137414) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.231173 ± 0.00191061 (W 0.00127503) | 0.334329 ± 0.00278204 (W 0.0140862) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.233163 ± 0.000809341 (W 0.00128788) | 0.334519 ± 0.00106048 (W 0.0158045) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.51123 ± 0.00118999 (W 0.004114) | 1.96448 ± 0.24338 (W 0.259689) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.50894 ± 0.00374268 (W 0.00195054) | 1.99941 ± 0.2618 (W 0.256524) | - | 🔵 colmat 1.33× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-small-mkl-t8-b --regimes linalg-small,linalg-mid`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T004633Z-p276.2-small-mkl-t8-b/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2808780.058 kHz, median 2966807.0 kHz; max 48.125 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 8185 sample(s))  **WARNING: run0-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (1664 sample(s) across 6 cell(s); recorded; run kept).**
</details>

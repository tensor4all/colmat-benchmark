# `p378-516-1t` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T00:04:42.351368Z`
- colmat (fork, measured) commit: `460d103b6dafff60850a99233decaecf7a1550cf`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.43%, worst 61.53% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 21 of 306 engine cells exceed 5% and carry `!`; median within-process relative SD 0.70%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/23x8/b1` | 0.00047 ± 1e-05 (W 1.67988e-05) | 0.00068 ± 1.52753e-05 (W 2.12132e-05) | 0.00057 ± 2.08167e-05 (W 2.58844e-05) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/23x8/b1 [api-inclusive]` | 0.0008 ± 1.73205e-05 (W 3.04959e-05) | 0.00103 ± 3.51188e-05 (W 2.94958e-05) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1` | 0.00054 ± 2.02567e-05 (W 2.29826e-05) | 0.0009 ± 0 (W 1.84445e-05) | 0.00066 ± 2.64575e-05 (W 2.88097e-05) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1 [api-inclusive]` | 0.00094 ± 1e-05 (W 1.09545e-05) | 0.00122 ± 2e-05 (W 2.91548e-05) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1` | 0.00142 ± 7.02377e-05 (W 1.87083e-05) | 0.00219 ± 1.52753e-05 (W 2.28035e-05) | 0.0017 ± 4.16333e-05 (W 4.23934e-05) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1 [api-inclusive]` | 0.00217 ± 3.21455e-05 (W 4.81664e-05) | 0.0028 ± 4.16333e-05 (W 3.80789e-05) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1` | 0.00055 ± 5.7735e-06 (W 1.48324e-05) | 0.00098 ± 2.51661e-05 (W 2.68924e-05) | 0.00063 ± 1e-05 (W 2.54951e-05) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1 [api-inclusive]` | 0.0009 ± 3.21455e-05 (W 3.36155e-05) | 0.00131 ± 3.60555e-05 (W 2.94958e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n23/b1` | 0.00209 ± 1.1547e-05 (W 3e-05) | 0.00236 ± 2.08167e-05 (W 2.12132e-05) | 0.00273 ± 6.07481e-05 (W 3.29272e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n23/b1 [api-inclusive]` | 0.00287 ± 2.0502e-05 (W 4.44972e-05) | 0.00312 ± 4.93288e-05 (W 3.42053e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1` | 0.00353 ± 3.21455e-05 (W 4.16437e-05) | 0.00395 ± 1.1547e-05 (W 3.1305e-05) | 0.00478 ± 0.000119304 (W 0.000114517) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00452 ± 3.60555e-05 (W 4.24052e-05) | 0.00482 ± 2.70247e-05 (W 4.73519e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n33/b1` | 0.0041 ± 2.88675e-05 (W 6.07388e-05) | 0.00423 ± 2e-05 (W 4.38201e-05) | 0.00544 ± 5.7735e-06 (W 7.28848e-05) | · | 🔵 colmat 1.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n33/b1 [api-inclusive]` | 0.00522 ± 3.55012e-05 (W 8.69322e-05) | 0.00532 ± 6.7159e-05 (W 0.000111316) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n34/b1` | 0.00449 ± 5.13842e-05 (W 5.49545e-05) | 0.00467 ± 2.46374e-05 (W 3.46295e-05) | 0.00536 ± 2.51661e-05 (W 5.22494e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n34/b1 [api-inclusive]` | 0.005599 ± 1.51767e-05 (W 4.80229e-05) | 0.00581 ± 5.7735e-06 (W 2.5499e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n35/b1` | 0.00479 ± 2.6839e-05 (W 9.65619e-05) | 0.005019 ± 1.12694e-05 (W 3.35887e-05) | 0.00599 ± 0.000135242 (W 3.56399e-05) | · | 🔵 colmat 1.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n35/b1 [api-inclusive]` | 0.00593 ± 3.56417e-05 (W 5.25376e-05) | 0.006069 ± 2.91605e-05 (W 9.13904e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n36/b1` | 0.00473 ± 4.39356e-05 (W 5.31808e-05) | 0.00502 ± 2.3388e-05 (W 4.3763e-05) | 0.00603 ± 3.50761e-05 (W 5.94407e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n36/b1 [api-inclusive]` | 0.00584 ± 7.50555e-05 (W 5.24404e-05) | 0.00605 ± 4.30155e-05 (W 4.58498e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n37/b1` | 0.00492 ± 3.60555e-05 (W 3.6086e-05) | 0.00528 ± 1.0504e-05 (W 3.31843e-05) | 0.00698 ± 4e-05 (W 5.61979e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n37/b1 [api-inclusive]` | 0.006109 ± 1.53948e-05 (W 6.3704e-05) | 0.00643 ± 1.76163e-05 (W 5.66233e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n38/b1` | 0.005259 ± 0.000105025 (W 5.1674e-05) | 0.00565 ± 4.32474e-05 (W 3.14038e-05) | 0.00682 ± 7.37111e-05 (W 5.7483e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n38/b1 [api-inclusive]` | 0.00648 ± 6.05007e-05 (W 6.3476e-05) | 0.006889 ± 4.39356e-05 (W 0.000100927) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n39/b1` | 0.00534 ± 9e-05 (W 4.59587e-05) | 0.00584 ± 3.21455e-05 (W 2.28035e-05) | 0.00745 ± 2.08167e-05 (W 4.04252e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n39/b1 [api-inclusive]` | 0.00646 ± 4.52806e-05 (W 6.55607e-05) | 0.00698 ± 1.52753e-05 (W 5.37699e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n40/b1` | 0.00537 ± 5.80259e-05 (W 5.6745e-05) | 0.00605 ± 4.58258e-05 (W 4.11242e-05) | 0.00744 ± 5.7735e-06 (W 5.2509e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n40/b1 [api-inclusive]` | 0.00668 ± 3.60555e-05 (W 8.19402e-05) | 0.00719 ± 4e-05 (W 5.46562e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n41/b1` | 0.00633 ± 9.53939e-05 (W 5.61445e-05) | 0.00643 ± 4.93288e-05 (W 2.98865e-05) | 0.008199 ± 6.02246e-05 (W 5.80276e-05) | · | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n41/b1 [api-inclusive]` | 0.00753 ± 9e-05 (W 6.35468e-05) | 0.00773 ± 3.21455e-05 (W 0.000100828) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n42/b1` | 0.00643 ± 7.0946e-05 (W 5.55986e-05) | 0.00661 ± 4.72582e-05 (W 2.72268e-05) | 0.007979 ± 9.0813e-05 (W 5.85594e-05) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n42/b1 [api-inclusive]` | 0.00784 ± 8.14453e-05 (W 7.81492e-05) | 0.00807 ± 3.15753e-05 (W 3.99775e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n43/b1` | 0.006839 ± 0.000105406 (W 0.000112086) | 0.00701 ± 5.03322e-05 (W 3.7526e-05) | 0.0087 ± 6.0803e-05 (W 7.54798e-05) | · | 🔵 colmat 1.27× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n43/b1 [api-inclusive]` | 0.008039 ± 6.86319e-05 (W 7.46277e-05) | 0.00842 ± 2.95014e-05 (W 0.000100201) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n44/b1` | 0.006889 ± 4.00042e-05 (W 3.80552e-05) | 0.00723 ± 6.55744e-05 (W 6.35232e-05) | 0.008849 ± 8.19776e-05 (W 5.71857e-05) | · | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n44/b1 [api-inclusive]` | 0.008319 ± 7.13933e-05 (W 7.43115e-05) | 0.008619 ± 5.19615e-05 (W 6.98377e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n45/b1` | 0.00709 ± 5.1316e-05 (W 9.60729e-05) | 0.00735 ± 3.21455e-05 (W 3.89256e-05) | 0.009779 ± 0.000117347 (W 6.97947e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n45/b1 [api-inclusive]` | 0.00855 ± 7.76745e-05 (W 0.000100798) | 0.00895 ± 6.84617e-05 (W 5.20692e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n46/b1` | 0.00724 ± 2.64575e-05 (W 5.93902e-05) | 0.007799 ± 0.000109911 (W 6.753e-05) | 0.009499 ± 7.47685e-05 (W 6.84273e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n46/b1 [api-inclusive]` | 0.00868 ± 5.2915e-05 (W 6.94068e-05) | 0.00928 ± 5.22526e-05 (W 0.000109687) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n47/b1` | 0.007449 ± 7.22519e-05 (W 0.000104658) | 0.007799 ± 3.25115e-05 (W 3.06137e-05) | 0.01005 ± 1.95021e-05 (W 6.91679e-05) | · | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n47/b1 [api-inclusive]` | 0.008959 ± 5.48361e-05 (W 0.000109441) | 0.00936 ± 1.48436e-05 (W 6.20588e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n50/b1` | 0.00867 ± 8.0829e-05 (W 7.8613e-05) | 0.00911 ± 7.02377e-05 (W 0.000106368) | 0.01093 ± 9.64365e-05 (W 3.21294e-05) | · | 🔵 colmat 1.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n50/b1 [api-inclusive]` | 0.01014 ± 1.52753e-05 (W 6.06325e-05) | 0.01093 ± 5.1316e-05 (W 0.000172277) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/23x8/b1` | 0.00098 ± 4.72582e-05 (W 3e-05) | 0.00075 ± 2.64575e-05 (W 3.56371e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/23x8/b1 [api-inclusive]` | 0.00157 ± 3.05505e-05 (W 2.18906e-05) | 0.0013 ± 1.52753e-05 (W 3.83406e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1` | 0.00116 ± 6.245e-05 (W 3.76829e-05) | 0.00088 ± 5.7735e-06 (W 1.48728e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1 [api-inclusive]` | 0.00179 ± 1.73205e-05 (W 3.08221e-05) | 0.0015 ± 2.64575e-05 (W 3.70135e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1` | 0.00325 ± 6.65833e-05 (W 3.27109e-05) | 0.00255 ± 4.04145e-05 (W 2.12132e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1 [api-inclusive]` | 0.00406 ± 0.000209277 (W 3.7526e-05) | 0.00334 ± 1.52753e-05 (W 4.59587e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1` | 0.0012 ± 3.78594e-05 (W 1.92354e-05) | 0.00092 ± 2.64575e-05 (W 1.92354e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1 [api-inclusive]` | 0.00179 ± 4.93288e-05 (W 3.06627e-05) | 0.00151 ± 0.000147309 (W 3.16228e-05) | - | 🔴 colmat 1.19× slower than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1` | 0.00423 ± 3.60555e-05 (W 1.39714e-05) | 0.00389 ± 0.000158925 (W 2.24767e-05) | 0.00601 ± 0.000140119 (W 2.35839e-05) | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.91 of the difference) | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1 [api-inclusive]` | 0.00502 ± 3.55949e-05 (W 5.55626e-05) | 0.00478 ± 0.00016563 (W 7.58235e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1` | 0.00652 ± 7.05006e-05 (W 3.9436e-05) | 0.00577 ± 0.00204384 (W 2.56164e-05) | 0.01433 ± 3.21455e-05 (W 3.75273e-05) | · | 🔵 colmat 2.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00735 ± 2.3094e-05 (W 4.64349e-05) | 0.00684 ± 4.50925e-05 (W 0.000100842) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1` | 0.00817 ± 6.76782e-05 (W 2.30911e-05) | 0.00781 ± 0.000171561 (W 2.07171e-05) | 0.01525 ± 1.00167e-05 (W 0.000751348) | · | 🔵 colmat 1.87× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1 [api-inclusive]` | 0.009179 ± 7.13933e-05 (W 2.59287e-05) | 0.00899 ± 8.03762e-05 (W 9.11603e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1` | 0.00851 ± 2.51661e-05 (W 3.6513e-05) | 0.0081 ± 6.37992e-05 (W 2.53417e-05) | 0.016639 ± 9.21973e-05 (W 4.42979e-05) | · | 🔵 colmat 1.96× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1 [api-inclusive]` | 0.00957 ± 8.0829e-05 (W 4.51464e-05) | 0.00936 ± 4.3589e-05 (W 3.32445e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1` | 0.009199 ± 6.12127e-05 (W 3.87711e-05) | 0.00874 ± 0.00167681 (W 8.3666e-06) | 0.01805 ± 6.46555e-05 (W 4.05993e-05) | · | 🔵 colmat 1.96× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1 [api-inclusive]` | 0.01022 ± 6.39296e-05 (W 7.70857e-05) | 0.00997 ± 5.34821e-05 (W 8.00637e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1` | 0.008339 ± 0.00010065 (W 3.20203e-05) | 0.0077 ± 0.000103684 (W 2.51436e-05) | 0.019409 ± 5.25389e-05 (W 5.14908e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 2.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1 [api-inclusive]` | 0.00927 ± 8.544e-05 (W 2.81478e-05) | 0.00878 ± 0.000135769 (W 5.08449e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1` | 0.01032 ± 3.66106e-05 (W 2.79517e-05) | 0.00977 ± 0.000222785 (W 1.80056e-05) | 0.020839 ± 8.5049e-05 (W 3.15959e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 2.02× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1 [api-inclusive]` | 0.011399 ± 0.000109865 (W 7.56459e-05) | 0.011079 ± 7.64875e-05 (W 6.04343e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1` | 0.0107 ± 4.50925e-05 (W 3.68416e-05) | 0.0102 ± 6e-05 (W 3.36051e-05) | 0.02208 ± 0.000222636 (W 7.85697e-05) | · | 🔵 colmat 2.06× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1 [api-inclusive]` | 0.01183 ± 0.000121655 (W 4.55555e-05) | 0.011549 ± 6.5041e-05 (W 0.000109537) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1` | 0.01134 ± 3.60555e-05 (W 2.78604e-05) | 0.01088 ± 7.23418e-05 (W 2.91084e-05) | 0.023769 ± 0.000225019 (W 0.00021114) | · | 🔵 colmat 2.10× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1 [api-inclusive]` | 0.012519 ± 2.66521e-05 (W 3.52321e-05) | 0.012249 ± 7.2111e-05 (W 8.48428e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1` | 0.010279 ± 5.0797e-05 (W 3.20047e-05) | 0.00944 ± 3.09892e-05 (W 2.7646e-05) | 0.025949 ± 0.000106927 (W 6.42199e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.52× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1 [api-inclusive]` | 0.01126 ± 5.50757e-05 (W 5.73515e-05) | 0.01053 ± 0.000154457 (W 9.65106e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1` | 0.01271 ± 0.00015885 (W 3.84357e-05) | 0.01206 ± 0.000105057 (W 2.79696e-05) | 0.027749 ± 0.000217332 (W 8.10555e-05) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 2.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1 [api-inclusive]` | 0.013709 ± 0.000167989 (W 5.53742e-05) | 0.013339 ± 9.9985e-05 (W 7.31662e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1` | 0.013169 ± 0.000230059 (W 4.31891e-05) | 0.01261 ± 3.27159e-05 (W 1.62573e-05) | 0.029369 ± 0.000109697 (W 9.1214e-05) | · | 🔵 colmat 2.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1 [api-inclusive]` | 0.01435 ± 0.000145558 (W 8.0674e-05) | 0.0141 ± 0.000125301 (W 6.30579e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1` | 0.013889 ± 0.000126623 (W 5.3435e-05) | 0.013259 ± 0.000151659 (W 1.49766e-05) | 0.031119 ± 6.55744e-05 (W 3.28634e-05) | · | 🔵 colmat 2.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1 [api-inclusive]` | 0.01504 ± 0.000213332 (W 7.05216e-05) | 0.0148 ± 2.52389e-05 (W 8.34763e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1` | 0.01252 ± 2.85832e-05 (W 4.81176e-05) | 0.011859 ± 9.12707e-05 (W 3.39603e-05) | 0.033669 ± 0.000138924 (W 7.98123e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.69× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1 [api-inclusive]` | 0.01365 ± 0.000106381 (W 1.95525e-05) | 0.012899 ± 6.6335e-05 (W 3.80039e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1` | 0.01536 ± 0.000274409 (W 5.05302e-05) | 0.015 ± 0.000252798 (W 2.40894e-05) | 0.035799 ± 0.000366074 (W 9.1214e-05) | · | 🔵 colmat 2.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1 [api-inclusive]` | 0.016639 ± 8.96289e-05 (W 6.27957e-05) | 0.01625 ± 8.0829e-05 (W 7.99894e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1` | 0.015839 ± 0.00012822 (W 4.58617e-05) | 0.015219 ± 9.59705e-05 (W 3.38866e-05) | 0.037508 ± 0.00017094 (W 0.00020788) | · | 🔵 colmat 2.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1 [api-inclusive]` | 0.017449 ± 0.00037581 (W 8.661e-05) | 0.016949 ± 0.000131074 (W 4.83663e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1` | 0.01662 ± 2.58908e-05 (W 6.06325e-05) | 0.016039 ± 0.00015885 (W 2.2832e-05) | 0.040449 ± 0.000334515 (W 0.000717487) | · | 🔵 colmat 2.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1 [api-inclusive]` | 0.017969 ± 0.000217233 (W 4.945e-05) | 0.017649 ± 8.63153e-05 (W 5.35378e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1` | 0.018729 ± 0.000154306 (W 3.37387e-05) | 0.018689 ± 0.00049 (W 3.74606e-05) | 0.047729 ± 0.000295691 (W 0.000156353) | · | 🔵 colmat 2.55× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1 [api-inclusive]` | 0.02039 ± 7.57188e-05 (W 6.8791e-05) | 0.020389 ± 0.000555068 (W 0.00010269) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/23x8`, `full_piv_lu/38x8`, `full_piv_lu/39x16`, `full_piv_lu/39x8`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n23/b1` | 0.00258 ± 2.64575e-05 (W 1.64317e-05) | 0.002619 ± 5.50757e-06 (W 1.87136e-05) | 0.00292 ± 2.04206e-05 (W 2.58844e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n23/b1 [api-inclusive]` | 0.00342 ± 2.08167e-05 (W 2.38747e-05) | 0.00349 ± 4.51331e-05 (W 6.17754e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1` | 0.00412 ± 2.3094e-05 (W 4.9972e-05) | 0.00421 ± 4.50925e-05 (W 3.33497e-05) | 0.00486 ± 3.98372e-05 (W 4.03733e-05) | · | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00517 ± 1.73205e-05 (W 3.15785e-05) | 0.00523 ± 1.73205e-05 (W 7.13036e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n33/b1` | 0.00485 ± 6.55744e-05 (W 3.91152e-05) | 0.004609 ± 3.80832e-05 (W 3.83562e-05) | 0.005399 ± 5.00033e-05 (W 7.18345e-05) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n33/b1 [api-inclusive]` | 0.00595 ± 4.58258e-05 (W 3.41057e-05) | 0.00576 ± 5.50757e-05 (W 8.19219e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n34/b1` | 0.00515 ± 1.1547e-05 (W 2.90723e-05) | 0.005029 ± 4.38216e-05 (W 2.70592e-05) | 0.00546 ± 1.52753e-05 (W 3.87582e-05) | · | 🔵 colmat 1.06× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n34/b1 [api-inclusive]` | 0.0062 ± 1e-05 (W 3.34245e-05) | 0.0062 ± 7.23418e-05 (W 0.000108325) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n35/b1` | 0.005289 ± 1.76163e-05 (W 1.001e-05) | 0.00529 ± 7.2111e-05 (W 5.18864e-05) | 0.00605 ± 2.64575e-05 (W 4.53674e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n35/b1 [api-inclusive]` | 0.0064 ± 7.63763e-05 (W 7.57311e-05) | 0.00642 ± 2.88675e-05 (W 7.21332e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n36/b1` | 0.00543 ± 2.5632e-05 (W 4.76445e-05) | 0.00534 ± 1.52753e-05 (W 4.81373e-05) | 0.00612 ± 1.47309e-05 (W 5.4582e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n36/b1 [api-inclusive]` | 0.00656 ± 2e-05 (W 3.44122e-05) | 0.00663 ± 7.5368e-05 (W 7.98386e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n37/b1` | 0.0057 ± 0 (W 3.31391e-05) | 0.00568 ± 6.50641e-05 (W 3.33497e-05) | 0.006899 ± 5.25389e-05 (W 2.6025e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n37/b1 [api-inclusive]` | 0.00682 ± 5.08953e-05 (W 2.09093e-05) | 0.00693 ± 6.50641e-05 (W 7.57707e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n38/b1` | 0.00583 ± 4.58258e-05 (W 3.68673e-05) | 0.00593 ± 3.01164e-05 (W 2.96176e-05) | 0.00669 ± 2.91605e-05 (W 4.93072e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n38/b1 [api-inclusive]` | 0.00696 ± 2.08167e-05 (W 3.20967e-05) | 0.0072 ± 1.58219e-05 (W 8.94159e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n39/b1` | 0.005989 ± 4.00042e-05 (W 2.38579e-05) | 0.00611 ± 6.55744e-05 (W 2.45194e-05) | 0.007399 ± 5.27289e-05 (W 4.04636e-05) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n39/b1 [api-inclusive]` | 0.00718 ± 2.64575e-05 (W 6.17268e-05) | 0.00742 ± 6.4291e-05 (W 6.73884e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n40/b1` | 0.00601 ± 2.3388e-05 (W 4.42967e-05) | 0.00609 ± 7.97517e-05 (W 2.5499e-05) | 0.00737 ± 6.55515e-05 (W 4.07333e-05) | · | 🔵 colmat 1.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n40/b1 [api-inclusive]` | 0.00723 ± 7.25282e-05 (W 4.05857e-05) | 0.007439 ± 3.59212e-05 (W 6.90304e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n41/b1` | 0.00698 ± 3e-05 (W 3.39116e-05) | 0.00705 ± 6.7159e-05 (W 6.61151e-05) | 0.0081 ± 5e-05 (W 4.57515e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n41/b1 [api-inclusive]` | 0.008239 ± 1.0504e-05 (W 5.05787e-05) | 0.00808 ± 3.78594e-05 (W 7.52742e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n42/b1` | 0.00717 ± 3.17857e-05 (W 4.22173e-05) | 0.007029 ± 2.60832e-05 (W 3.22227e-05) | 0.0081 ± 3.82143e-05 (W 4.02765e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n42/b1 [api-inclusive]` | 0.00846 ± 2.6839e-05 (W 6.51552e-05) | 0.00827 ± 3.98372e-05 (W 5.56884e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n43/b1` | 0.00738 ± 4.98029e-05 (W 2.71698e-05) | 0.00747 ± 3.01164e-05 (W 2.24767e-05) | 0.008959 ± 7.64875e-05 (W 3.55415e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n43/b1 [api-inclusive]` | 0.00869 ± 3.64737e-05 (W 5.14228e-05) | 0.008699 ± 8.3668e-05 (W 7.23554e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n44/b1` | 0.00773 ± 1.67432e-05 (W 3.69486e-05) | 0.00726 ± 8.0829e-05 (W 4.28859e-05) | 0.008839 ± 2.3388e-05 (W 7.21679e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n44/b1 [api-inclusive]` | 0.00884 ± 4.59021e-05 (W 0.000111513) | 0.008749 ± 7.62911e-05 (W 6.48406e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n45/b1` | 0.0081 ± 4.93288e-05 (W 1.66193e-05) | 0.00794 ± 5.19615e-05 (W 3.52732e-05) | 0.00974 ± 5.19615e-05 (W 6.28673e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n45/b1 [api-inclusive]` | 0.00929 ± 5.03322e-05 (W 5.78204e-05) | 0.00922 ± 2.95014e-05 (W 6.38216e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n46/b1` | 0.00824 ± 6.05558e-05 (W 4.79719e-05) | 0.00811 ± 4.04145e-05 (W 4.16917e-05) | 0.009499 ± 0.000133043 (W 0.000101465) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n46/b1 [api-inclusive]` | 0.00955 ± 0.000115326 (W 0.000106931) | 0.00964 ± 0.000135094 (W 7.87102e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n47/b1` | 0.00846 ± 8.14453e-05 (W 1.96774e-05) | 0.00858 ± 0.00010116 (W 5.72031e-05) | 0.01022 ± 7.76745e-05 (W 5.83198e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n47/b1 [api-inclusive]` | 0.009779 ± 3.23574e-05 (W 7.42509e-05) | 0.00988 ± 7.08543e-05 (W 6.28983e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n50/b1` | 0.00947 ± 0.000193236 (W 4.37184e-05) | 0.00973 ± 6.35085e-05 (W 3.65281e-05) | 0.011029 ± 3.21455e-05 (W 3.82139e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n50/b1 [api-inclusive]` | 0.011069 ± 9.0185e-05 (W 6.76114e-05) | 0.011259 ± 0.000113227 (W 8.94444e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `solve/23x8`, `solve/38x8`, `solve/39x16`, `solve/39x8`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `a5295a04167f058429b92d047168e0f8ea4c0345`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `88b0cb4b5113b998a7ff22fe98bfb0a15584790388db971692d3c73061d654d3`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-1t --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes target --threads 1 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-1t-r1-j10278 --job-id 10278 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-1t/20261230T235946Z-p378.1-516-before-1t-r1-j10278/`

**What was measured**

The `colmat-rs#516 short f64 LU 1T default-threshold squares and narrow panels (38x8, 39x8, 39x16, 23x8) across lu, full_piv_lu, solve, f64 F, ABBA 3 rounds` workload, declared in `benchmarks/suites/p378-516-1t.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 1T: min 2970500 kHz, mean 2979742.217 kHz, median 2980222.0 kHz; max 42.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1089 sample(s))
</details>

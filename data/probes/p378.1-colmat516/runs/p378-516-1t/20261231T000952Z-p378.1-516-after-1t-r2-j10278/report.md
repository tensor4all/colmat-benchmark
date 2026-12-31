# `p378-516-1t` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T00:14:47.847354Z`
- colmat (fork, measured) commit: `61c0d883cf7136b6ee652a2a534ac361fc388966`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.35%, worst 33.98% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 13 of 306 engine cells exceed 5% and carry `!`; median within-process relative SD 0.76%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/23x8/b1` | 0.00044 ± 0 (W 1.87083e-05) | 0.00066 ± 2.3094e-05 (W 1.92354e-05) | 0.00055 ± 1.52753e-05 (W 2.16795e-05) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/23x8/b1 [api-inclusive]` | 0.00083 ± 2.3094e-05 (W 4.20714e-05) | 0.001 ± 5.7735e-06 (W 5.3162e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1` | 0.00061 ± 1.57162e-05 (W 3.31662e-05) | 0.00084 ± 5.7735e-06 (W 2.60768e-05) | 0.00063 ± 5.7735e-06 (W 3.28512e-05) | 🔵 colmat 1.38× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1 [api-inclusive]` | 0.00096 ± 2.51661e-05 (W 4.69042e-05) | 0.00119 ± 2.51661e-05 (W 5.80517e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1` | 0.00147 ± 1.52753e-05 (W 2.96648e-05) | 0.00217 ± 1.18462e-05 (W 4.23698e-05) | 0.00172 ± 3e-05 (W 0.000136858) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/39x16/b1 [api-inclusive]` | 0.00228 ± 1.52753e-05 (W 9.22291e-05) | 0.00279 ± 3.4641e-05 (W 4.38178e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1` | 0.00061 ± 2.64575e-05 (W 2.48998e-05) | 0.00093 ± 1.1547e-05 (W 2.28035e-05) | 0.00063 ± 5.7735e-06 (W 3.42053e-05) | 🔵 colmat 1.52× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1 [api-inclusive]` | 0.00101 ± 1e-05 (W 0.000114105) | 0.00126 ± 3.78594e-05 (W 2.86356e-05) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n23/b1` | 0.00201 ± 1e-05 (W 2.70185e-05) | 0.00232 ± 1.76163e-05 (W 2.92438e-05) | 0.00272 ± 1e-05 (W 4.68956e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n23/b1 [api-inclusive]` | 0.002869 ± 1.12694e-05 (W 5.02016e-05) | 0.00301 ± 6.18897e-05 (W 5.89067e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1` | 0.00351 ± 1.67432e-05 (W 4.09414e-05) | 0.00394 ± 4.50925e-05 (W 3.64692e-05) | 0.00473 ± 8.14453e-05 (W 0.000100241) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00444 ± 2.3094e-05 (W 4.01273e-05) | 0.00483 ± 0.000105357 (W 2.93973e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n33/b1` | 0.004 ± 6.65833e-05 (W 9.04997e-05) | 0.00415 ± 2e-05 (W 5.60375e-05) | 0.00535 ± 3.51188e-05 (W 8.75283e-05) | · | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n33/b1 [api-inclusive]` | 0.00507 ± 7.63763e-05 (W 9.78172e-05) | 0.00536 ± 5.19615e-05 (W 0.000142583) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n34/b1` | 0.00443 ± 2.3094e-05 (W 4.65833e-05) | 0.00465 ± 5.89661e-05 (W 3.36155e-05) | 0.00539 ± 3.46458e-05 (W 4.44545e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n34/b1 [api-inclusive]` | 0.00557 ± 9.84886e-05 (W 4.61541e-05) | 0.00589 ± 6.60328e-05 (W 0.000119345) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n35/b1` | 0.004699 ± 4.39356e-05 (W 9.03947e-05) | 0.00484 ± 8.41843e-05 (W 5.09431e-05) | 0.00595 ± 8.19776e-05 (W 7.2043e-05) | · | 🔵 colmat 1.27× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n35/b1 [api-inclusive]` | 0.005809 ± 5.27289e-05 (W 6.37668e-05) | 0.006039 ± 9.01499e-05 (W 3.52307e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n36/b1` | 0.00463 ± 3e-05 (W 4.86436e-05) | 0.004979 ± 2.0664e-05 (W 2.16795e-05) | 0.00602 ± 3.55012e-05 (W 3.67042e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n36/b1 [api-inclusive]` | 0.0058 ± 7e-05 (W 3.66633e-05) | 0.0061 ± 8.36082e-05 (W 3.55556e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n37/b1` | 0.00494 ± 9.16515e-05 (W 7.75887e-05) | 0.00529 ± 2.51661e-05 (W 3.29424e-05) | 0.0069 ± 3.99625e-05 (W 0.000103808) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n37/b1 [api-inclusive]` | 0.0061 ± 5.1316e-05 (W 7.08886e-05) | 0.00647 ± 8.27063e-05 (W 9.53688e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n38/b1` | 0.00519 ± 3e-05 (W 5.64907e-05) | 0.00552 ± 4.50925e-05 (W 6.94349e-05) | 0.00671 ± 3.25115e-05 (W 5.72905e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n38/b1 [api-inclusive]` | 0.006349 ± 2.85832e-05 (W 7.82943e-05) | 0.006809 ± 7.38941e-05 (W 5.25661e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n39/b1` | 0.00544 ± 3.05505e-05 (W 8e-05) | 0.00563 ± 3.05505e-05 (W 6.58027e-05) | 0.007499 ± 8.09135e-05 (W 6.21796e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n39/b1 [api-inclusive]` | 0.00653 ± 3.27159e-05 (W 9.15926e-05) | 0.00692 ± 6.1101e-05 (W 9.04997e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n40/b1` | 0.005429 ± 7.01926e-05 (W 5.35182e-05) | 0.00594 ± 9.29157e-05 (W 5.46919e-05) | 0.00749 ± 3.78594e-05 (W 9.90959e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n40/b1 [api-inclusive]` | 0.00671 ± 4.2194e-05 (W 5.81137e-05) | 0.00718 ± 9.76746e-05 (W 8.56458e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n41/b1` | 0.00614 ± 3.15753e-05 (W 5.73254e-05) | 0.00633 ± 6.40859e-05 (W 6.19855e-05) | 0.00814 ± 3.17857e-05 (W 6.4608e-05) | · | 🔵 colmat 1.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n41/b1 [api-inclusive]` | 0.007409 ± 5.50757e-06 (W 5.94491e-05) | 0.007789 ± 0.000110092 (W 0.000142816) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n42/b1` | 0.00638 ± 4.04145e-05 (W 6.5614e-05) | 0.00666 ± 0.000123423 (W 2.71514e-05) | 0.00803 ± 7.19745e-05 (W 7.98762e-05) | · | 🔵 colmat 1.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n42/b1 [api-inclusive]` | 0.00774 ± 5.7735e-06 (W 9.02397e-05) | 0.008029 ± 0.000151659 (W 9.95299e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n43/b1` | 0.00679 ± 0.0001205 (W 8.18425e-05) | 0.006989 ± 5.48361e-05 (W 5.43157e-05) | 0.00877 ± 3.17857e-05 (W 8.1273e-05) | · | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n43/b1 [api-inclusive]` | 0.00803 ± 5.0797e-05 (W 9.77967e-05) | 0.00834 ± 0.00016953 (W 7.01235e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n44/b1` | 0.00686 ± 2.88675e-05 (W 7.00157e-05) | 0.00712 ± 3.55949e-05 (W 3.29879e-05) | 0.00901 ± 0.000129642 (W 6.90652e-05) | · | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n44/b1 [api-inclusive]` | 0.00834 ± 7.20208e-05 (W 9.2754e-05) | 0.00864 ± 0.000110151 (W 0.000125993) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n45/b1` | 0.00721 ± 0.000120554 (W 0.000116603) | 0.00724 ± 4.04145e-05 (W 7.22094e-05) | 0.00973 ± 0.000164418 (W 0.000107113) | · | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n45/b1 [api-inclusive]` | 0.0085 ± 7.26659e-05 (W 9.52796e-05) | 0.00888 ± 7.45676e-05 (W 0.000102549) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n46/b1` | 0.007169 ± 5.31068e-05 (W 8.69207e-05) | 0.00758 ± 6.50641e-05 (W 5.65703e-05) | 0.00945 ± 8.18535e-05 (W 6.94709e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n46/b1 [api-inclusive]` | 0.00868 ± 8.66045e-05 (W 0.000118116) | 0.009179 ± 5.5109e-05 (W 8.70764e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n47/b1` | 0.00748 ± 8.18535e-05 (W 5.72294e-05) | 0.00774 ± 0.00013 (W 4.09292e-05) | 0.01014 ± 3.06649e-05 (W 0.000104667) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n47/b1 [api-inclusive]` | 0.00894 ± 5.1316e-05 (W 5.66321e-05) | 0.00937 ± 7.50355e-05 (W 9.26132e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n50/b1` | 0.0085 ± 1.12694e-05 (W 6.10434e-05) | 0.009 ± 0.0001253 (W 4.23226e-05) | 0.011089 ± 7.55006e-05 (W 5.44077e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n50/b1 [api-inclusive]` | 0.010189 ± 5.83981e-05 (W 0.000881489) | 0.01092 ± 0.000101195 (W 0.000117798) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/23x8/b1` | 0.00097 ± 1.1547e-05 (W 2.73861e-05) | 0.00076 ± 1e-05 (W 2.38747e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/23x8/b1 [api-inclusive]` | 0.00158 ± 3e-05 (W 3.11448e-05) | 0.00131 ± 1e-05 (W 1.30384e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1` | 0.00117 ± 6.35085e-05 (W 2.47427e-05) | 0.00092 ± 0.000100167 (W 2.07364e-05) | - | 🔴 colmat 1.27× slower than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1 [api-inclusive]` | 0.00177 ± 2.51661e-05 (W 6.1887e-05) | 0.00149 ± 0.000112694 (W 4.03733e-05) | - | 🔴 colmat 1.19× slower than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1` | 0.003149 ± 3.50761e-05 (W 4.20262e-05) | 0.00266 ± 1.52753e-05 (W 3.42053e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1 [api-inclusive]` | 0.00389 ± 2.46374e-05 (W 6.53315e-05) | 0.00334 ± 1.21244e-05 (W 3.39441e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1` | 0.00119 ± 1.95021e-05 (W 2.99199e-05) | 0.00094 ± 2.08167e-05 (W 2.94958e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1 [api-inclusive]` | 0.00181 ± 2e-05 (W 3.71484e-05) | 0.00155 ± 1.52753e-05 (W 0.000112344) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1` | 0.00413 ± 3.21455e-05 (W 3.0679e-05) | 0.00389 ± 2.64575e-05 (W 3.05647e-05) | 0.00608 ± 4.16333e-05 (W 4.98417e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1 [api-inclusive]` | 0.00491 ± 2.3094e-05 (W 3.97492e-05) | 0.00467 ± 7.93725e-05 (W 3.04992e-05) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1` | 0.006449 ± 2.62742e-05 (W 3.84604e-05) | 0.00595 ± 4.04145e-05 (W 2.71146e-05) | 0.01425 ± 3.15753e-05 (W 3.72062e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 2.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007359 ± 6.78994e-05 (W 3.82387e-05) | 0.00698 ± 1e-05 (W 5.86447e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1` | 0.00814 ± 1.48436e-05 (W 2.56944e-05) | 0.0079 ± 4.16333e-05 (W 2.58515e-05) | 0.015319 ± 6.68356e-05 (W 3.43555e-05) | · | 🔵 colmat 1.88× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1 [api-inclusive]` | 0.009169 ± 0.000117898 (W 5.51108e-05) | 0.00898 ± 3.21455e-05 (W 7.10014e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1` | 0.00862 ± 4.00042e-05 (W 4.09426e-05) | 0.0083 ± 4.09512e-05 (W 1.93442e-05) | 0.01655 ± 6.45781e-05 (W 4.19202e-05) | · | 🔵 colmat 1.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1 [api-inclusive]` | 0.00966 ± 5.85947e-05 (W 6.04996e-05) | 0.009499 ± 8.1304e-05 (W 0.000105992) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1` | 0.00928 ± 6.9282e-05 (W 2.98027e-05) | 0.00904 ± 5.50757e-05 (W 3.75127e-05) | 0.017889 ± 0.00015102 (W 3.59347e-05) | · | 🔵 colmat 1.93× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1 [api-inclusive]` | 0.01038 ± 6.35085e-05 (W 0.000116096) | 0.010099 ± 8.00021e-05 (W 7.14584e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1` | 0.008179 ± 7.55667e-05 (W 2.19841e-05) | 0.00771 ± 4.16333e-05 (W 3.87711e-05) | 0.019419 ± 3.751e-05 (W 4.90642e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1 [api-inclusive]` | 0.009069 ± 0.000121903 (W 5.53371e-05) | 0.00885 ± 9.61787e-05 (W 8.67191e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1` | 0.010339 ± 4.0501e-05 (W 3.37683e-05) | 0.01001 ± 4.6188e-05 (W 1.88202e-05) | 0.020909 ± 0.000247205 (W 6.64695e-05) | · | 🔵 colmat 2.02× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1 [api-inclusive]` | 0.01142 ± 9e-05 (W 4.89929e-05) | 0.0114 ± 0.000141234 (W 0.000100907) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1` | 0.01066 ± 0.000115182 (W 4.00537e-05) | 0.01043 ± 9.84395e-05 (W 1.79805e-05) | 0.022369 ± 9.15442e-05 (W 6.70768e-05) | · | 🔵 colmat 2.10× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1 [api-inclusive]` | 0.011939 ± 5.67186e-05 (W 4.58617e-05) | 0.01173 ± 8.08723e-05 (W 0.000126761) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1` | 0.011269 ± 6.61589e-05 (W 4.18844e-05) | 0.01106 ± 6.46555e-05 (W 3.20656e-05) | 0.023919 ± 9.02053e-05 (W 5.94332e-05) | · | 🔵 colmat 2.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1 [api-inclusive]` | 0.012479 ± 0.000107364 (W 6.4632e-05) | 0.0124 ± 4.16333e-05 (W 0.000129326) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1` | 0.01011 ± 8.69502e-05 (W 2.48032e-05) | 0.00939 ± 0.000150111 (W 4.7742e-05) | 0.026079 ± 0.000175215 (W 5.44353e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 2.58× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1 [api-inclusive]` | 0.01112 ± 3.64737e-05 (W 6.68603e-05) | 0.010719 ± 0.000176381 (W 0.000121096) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1` | 0.01256 ± 5.71577e-05 (W 3.82662e-05) | 0.01245 ± 0.00238923 (W 1.79805e-05) | 0.027779 ± 0.000146482 (W 0.000133147) | · | 🔵 colmat 2.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1 [api-inclusive]` | 0.013739 ± 0.000236996 (W 5.84577e-05) | 0.01349 ± 0.000126623 (W 8.35362e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1` | 0.01329 ± 9.97848e-05 (W 4.88907e-05) | 0.013 ± 9.62306e-05 (W 3.06154e-05) | 0.029659 ± 0.000106927 (W 6.36569e-05) | · | 🔵 colmat 2.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1 [api-inclusive]` | 0.01453 ± 8.90524e-05 (W 7.21131e-05) | 0.01449 ± 8.0829e-05 (W 0.000153959) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1` | 0.01393 ± 0.000148314 (W 3.71793e-05) | 0.01369 ± 4.96689e-05 (W 2.56379e-05) | 0.031139 ± 5.1316e-05 (W 7.58288e-05) | · | 🔵 colmat 2.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1 [api-inclusive]` | 0.01507 ± 0.0001249 (W 6.88062e-05) | 0.01517 ± 8.87149e-05 (W 0.000101658) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1` | 0.012509 ± 1.12694e-05 (W 3.79645e-05) | 0.011899 ± 0.000300683 (W 4.97222e-05) | 0.033849 ± 0.000228108 (W 0.000105688) | · | 🔵 colmat 2.71× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1 [api-inclusive]` | 0.013629 ± 6.55515e-05 (W 6.32953e-05) | 0.01303 ± 8.44808e-05 (W 0.000139561) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1` | 0.015429 ± 6.29312e-05 (W 4.39238e-05) | 0.014849 ± 0.000825671 (W 3.97152e-05) | 0.035949 ± 0.000183394 (W 6.45229e-05) | · | 🔵 colmat 2.33× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1 [api-inclusive]` | 0.01667 ± 0.000129423 (W 5.37801e-05) | 0.01631 ± 0.00103155 (W 0.000108579) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1` | 0.01589 ± 0.000201669 (W 2.80767e-05) | 0.01564 ± 7.0946e-05 (W 3.56973e-05) | 0.037849 ± 0.00018 (W 4.84685e-05) | · | 🔵 colmat 2.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1 [api-inclusive]` | 0.01738 ± 5.97523e-05 (W 5.53381e-05) | 0.017079 ± 0.000119528 (W 0.000103239) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1` | 0.016869 ± 0.000191469 (W 6.32084e-05) | 0.0167 ± 4.56107e-05 (W 3.31104e-05) | 0.040369 ± 9.64365e-05 (W 0.000180959) | · | 🔵 colmat 2.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1 [api-inclusive]` | 0.01841 ± 0.000130577 (W 4.89826e-05) | 0.01828 ± 0.000174738 (W 9.60172e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1` | 0.01863 ± 6.69104e-05 (W 5.95508e-05) | 0.018669 ± 1.58219e-05 (W 6.05087e-05) | 0.047708 ± 0.000295466 (W 0.000114888) | · | 🔵 colmat 2.56× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1 [api-inclusive]` | 0.020119 ± 8.07279e-05 (W 4.32574e-05) | 0.02041 ± 4.03361e-05 (W 6.19056e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/23x8`, `full_piv_lu/38x8`, `full_piv_lu/39x16`, `full_piv_lu/39x8`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n23/b1` | 0.0026 ± 2.3388e-05 (W 2.49239e-05) | 0.0026 ± 4.93288e-05 (W 2.44377e-05) | 0.0029 ± 4.50925e-05 (W 4.98618e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n23/b1 [api-inclusive]` | 0.00347 ± 4.50925e-05 (W 2.58844e-05) | 0.00338 ± 3.95011e-05 (W 2.18449e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1` | 0.00424 ± 1.52753e-05 (W 3.11448e-05) | 0.00419 ± 3.05505e-05 (W 4.96709e-05) | 0.00484 ± 4.58258e-05 (W 3.94107e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00523 ± 2e-05 (W 4.18115e-05) | 0.005189 ± 1.48436e-05 (W 3.90154e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n33/b1` | 0.00477 ± 3.4641e-05 (W 2.34521e-05) | 0.00457 ± 5e-05 (W 2.86356e-05) | 0.00536 ± 2.3094e-05 (W 7.09225e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n33/b1 [api-inclusive]` | 0.00591 ± 0.00023516 (W 4.92971e-05) | 0.00567 ± 1.76163e-05 (W 5.26802e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n34/b1` | 0.00506 ± 2.12211e-05 (W 3.71484e-05) | 0.00495 ± 3.21455e-05 (W 2.28035e-05) | 0.00545 ± 2.08167e-05 (W 4.76466e-05) | · | 🔵 colmat 1.08× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n34/b1 [api-inclusive]` | 0.00617 ± 2.3094e-05 (W 4.18593e-05) | 0.006199 ± 5.5109e-05 (W 6.3594e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n35/b1` | 0.00527 ± 4.04145e-05 (W 1.97028e-05) | 0.00522 ± 9.16515e-05 (W 4.06227e-05) | 0.00604 ± 3.21455e-05 (W 5.55986e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n35/b1 [api-inclusive]` | 0.00637 ± 1.52753e-05 (W 4.06596e-05) | 0.00632 ± 3.78594e-05 (W 5.77685e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n36/b1` | 0.00541 ± 1.76163e-05 (W 2.4984e-05) | 0.00528 ± 5.03322e-05 (W 4.09414e-05) | 0.006139 ± 5.50757e-06 (W 5.60107e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n36/b1 [api-inclusive]` | 0.00655 ± 5.82266e-05 (W 5.37327e-05) | 0.00648 ± 0.000121655 (W 4.63702e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n37/b1` | 0.005759 ± 2.46374e-05 (W 5.29641e-05) | 0.00567 ± 7.81025e-05 (W 4.56968e-05) | 0.00683 ± 4.08697e-05 (W 5.66586e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n37/b1 [api-inclusive]` | 0.0069 ± 0.000100167 (W 4.43419e-05) | 0.006809 ± 7.97308e-05 (W 5.62512e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n38/b1` | 0.00583 ± 1.48436e-05 (W 4.26638e-05) | 0.00578 ± 3.25115e-05 (W 3.2345e-05) | 0.006749 ± 4.33628e-05 (W 6.02179e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n38/b1 [api-inclusive]` | 0.0071 ± 7.37111e-05 (W 5.12367e-05) | 0.007089 ± 5.56507e-05 (W 3.26696e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n39/b1` | 0.00607 ± 3.78594e-05 (W 3.68266e-05) | 0.00597 ± 7.50555e-05 (W 2.64424e-05) | 0.00733 ± 5.45008e-05 (W 5.85764e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n39/b1 [api-inclusive]` | 0.007299 ± 5.83981e-05 (W 6.24115e-05) | 0.00726 ± 1.73205e-05 (W 5.67556e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n40/b1` | 0.00603 ± 1.52753e-05 (W 3.74166e-05) | 0.00599 ± 5.68624e-05 (W 4.5926e-05) | 0.007299 ± 7.59408e-05 (W 6.82803e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n40/b1 [api-inclusive]` | 0.00734 ± 2.70247e-05 (W 3.30333e-05) | 0.00732 ± 8.5967e-05 (W 6.08539e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n41/b1` | 0.006809 ± 1.21244e-05 (W 2.955e-05) | 0.00694 ± 4.3589e-05 (W 2.59654e-05) | 0.00816 ± 4.04145e-05 (W 4.12092e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n41/b1 [api-inclusive]` | 0.00806 ± 0.000165862 (W 3.79645e-05) | 0.00802 ± 4.50925e-05 (W 4.28742e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n42/b1` | 0.007029 ± 3.06649e-05 (W 5.54995e-05) | 0.00702 ± 4.93288e-05 (W 3.26986e-05) | 0.00806 ± 7.0946e-05 (W 8.07539e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n42/b1 [api-inclusive]` | 0.00839 ± 5.52298e-05 (W 4.68316e-05) | 0.00836 ± 7.86787e-05 (W 3.994e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n43/b1` | 0.00733 ± 8.3865e-05 (W 2.80214e-05) | 0.00733 ± 7.81025e-05 (W 3.64582e-05) | 0.00887 ± 3.84318e-05 (W 7.79179e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n43/b1 [api-inclusive]` | 0.008629 ± 5.08953e-05 (W 2.89016e-05) | 0.00845 ± 8.14453e-05 (W 4.73202e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n44/b1` | 0.0077 ± 1.1547e-05 (W 4.44882e-05) | 0.00713 ± 6.9282e-05 (W 3.07116e-05) | 0.00881 ± 8.09135e-05 (W 5.42973e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n44/b1 [api-inclusive]` | 0.00884 ± 2.3094e-05 (W 3.2775e-05) | 0.00873 ± 7.63763e-05 (W 8.16658e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n45/b1` | 0.008109 ± 3.51188e-05 (W 3.17049e-05) | 0.00776 ± 4.10731e-05 (W 5.26707e-05) | 0.00975 ± 9.53939e-05 (W 3.73658e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n45/b1 [api-inclusive]` | 0.009259 ± 0.000229144 (W 5.66498e-05) | 0.00905 ± 4.16333e-05 (W 3.93472e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n46/b1` | 0.00827 ± 1.52753e-05 (W 4.94894e-05) | 0.00798 ± 7e-05 (W 4.66905e-05) | 0.0093 ± 3.60555e-05 (W 7.11983e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n46/b1 [api-inclusive]` | 0.00949 ± 1.57162e-05 (W 9.21265e-05) | 0.00944 ± 9.50438e-06 (W 0.000109632) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n47/b1` | 0.00851 ± 0.000227531 (W 6.05739e-05) | 0.00844 ± 4.03361e-05 (W 4.49132e-05) | 0.01013 ± 1.48436e-05 (W 5.21085e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n47/b1 [api-inclusive]` | 0.009769 ± 4.33628e-05 (W 6.18409e-05) | 0.00976 ± 7.02377e-05 (W 7.45138e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n50/b1` | 0.00918 ± 6.69104e-05 (W 2.96361e-05) | 0.009589 ± 6.245e-05 (W 3.36482e-05) | 0.0109 ± 5.2915e-05 (W 9.48277e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n50/b1 [api-inclusive]` | 0.0108 ± 8.62168e-05 (W 4.00275e-05) | 0.01116 ± 5.50757e-05 (W 9.39058e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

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
- measured binary SHA-256: `8e9b3404b5af6c915b0f43ce7e40a4011cd727c42d105b58fecc62414b6492d0`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-1t --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes target --threads 1 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-1t-r2-j10278 --job-id 10278 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-1t/20261231T000952Z-p378.1-516-after-1t-r2-j10278/`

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
  - 1T: min 2969450 kHz, mean 2974508.271 kHz, median 2974278.0 kHz; max 37.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1089 sample(s))
</details>

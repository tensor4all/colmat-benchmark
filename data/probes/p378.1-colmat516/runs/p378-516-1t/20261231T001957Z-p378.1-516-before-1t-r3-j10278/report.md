# `p378-516-1t` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T00:24:53.299326Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.35%, worst 33.30% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 12 of 306 engine cells exceed 5% and carry `!`; median within-process relative SD 0.69%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/23x8/b1` | 0.00049 ± 2.08167e-05 (W 1.94936e-05) | 0.00066 ± 2.51661e-05 (W 1.51658e-05) | 0.00057 ± 2.08167e-05 (W 1.81659e-05) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/23x8/b1 [api-inclusive]` | 0.00081 ± 5.7735e-06 (W 2.88097e-05) | 0.00103 ± 2e-05 (W 2.86356e-05) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1` | 0.00056 ± 5.7735e-06 (W 2.28035e-05) | 0.00089 ± 5.7735e-06 (W 2.96648e-05) | 0.00063 ± 5.7735e-06 (W 1.67332e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/38x8/b1 [api-inclusive]` | 0.00089 ± 3e-05 (W 3.49285e-05) | 0.00121 ± 5.7735e-06 (W 3.27109e-05) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1` | 0.00139 ± 2.64575e-05 (W 2.44949e-05) | 0.00225 ± 1.1547e-05 (W 2.94958e-05) | 0.0017 ± 2.25167e-05 (W 4.38178e-05) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/39x16/b1 [api-inclusive]` | 0.002119 ± 2.62742e-05 (W 3.56371e-05) | 0.00282 ± 3.21455e-05 (W 6.59545e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1` | 0.00055 ± 0 (W 2.19089e-05) | 0.00095 ± 1.52753e-05 (W 2.16795e-05) | 0.00065 ± 1.52753e-05 (W 2.77489e-05) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/39x8/b1 [api-inclusive]` | 0.00092 ± 4.04145e-05 (W 2.77489e-05) | 0.00135 ± 1e-05 (W 5.1672e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n23/b1` | 0.00212 ± 1.1547e-05 (W 1.93959e-05) | 0.0024 ± 6.08276e-05 (W 3.91152e-05) | 0.00272 ± 3.05505e-05 (W 5.94138e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n23/b1 [api-inclusive]` | 0.00291 ± 5.7735e-06 (W 4.3359e-05) | 0.00313 ± 3e-05 (W 2.77489e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1` | 0.00358 ± 3.10966e-05 (W 4.55434e-05) | 0.00396 ± 2.08167e-05 (W 1.6559e-05) | 0.004819 ± 5.48361e-05 (W 6.85361e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00449 ± 2.64575e-05 (W 4.36142e-05) | 0.00486 ± 5.7735e-06 (W 5.1896e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n33/b1` | 0.0041 ± 5.0797e-05 (W 7.40689e-05) | 0.00424 ± 2.08167e-05 (W 5.25852e-05) | 0.0055 ± 6.16468e-05 (W 7.68062e-05) | · | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n33/b1 [api-inclusive]` | 0.00512 ± 4.58258e-05 (W 0.000108315) | 0.0053 ± 1.48436e-05 (W 0.000113226) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n34/b1` | 0.00451 ± 2.51661e-05 (W 8.14813e-05) | 0.004659 ± 3.50761e-05 (W 3.03677e-05) | 0.00551 ± 0.000141892 (W 5.24519e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n34/b1 [api-inclusive]` | 0.005589 ± 1.53948e-05 (W 4.23462e-05) | 0.00583 ± 4.3589e-05 (W 6.01764e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n35/b1` | 0.00476 ± 0.00013 (W 7.07333e-05) | 0.00497 ± 3.60555e-05 (W 1.48728e-05) | 0.00596 ± 2.64575e-05 (W 4.27575e-05) | · | 🔵 colmat 1.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n35/b1 [api-inclusive]` | 0.00596 ± 5.2915e-05 (W 5.32654e-05) | 0.006079 ± 3.50761e-05 (W 2.58109e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n36/b1` | 0.004769 ± 7.55667e-05 (W 5.58498e-05) | 0.00502 ± 1.52753e-05 (W 3.84708e-05) | 0.006139 ± 1.00167e-05 (W 4.94995e-05) | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n36/b1 [api-inclusive]` | 0.00592 ± 5.19615e-05 (W 5.19249e-05) | 0.00613 ± 2.3094e-05 (W 2.09332e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n37/b1` | 0.004909 ± 8.34286e-05 (W 5.25947e-05) | 0.005319 ± 5.70117e-05 (W 2.69852e-05) | 0.00691 ± 6.5041e-05 (W 7.54069e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n37/b1 [api-inclusive]` | 0.0061 ± 5e-05 (W 6.55378e-05) | 0.00651 ± 5.1316e-05 (W 7.41903e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n38/b1` | 0.005299 ± 5.02693e-05 (W 6.26897e-05) | 0.00566 ± 1.1547e-05 (W 4.04747e-05) | 0.00683 ± 5.85947e-05 (W 5.65084e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n38/b1 [api-inclusive]` | 0.00644 ± 3.21455e-05 (W 7.83211e-05) | 0.00688 ± 4.30155e-05 (W 5.40851e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n39/b1` | 0.005319 ± 4.2194e-05 (W 8.33679e-05) | 0.00571 ± 8.0829e-05 (W 4.26052e-05) | 0.0075 ± 1.95021e-05 (W 7.39547e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n39/b1 [api-inclusive]` | 0.00643 ± 6.08276e-05 (W 6.41576e-05) | 0.00696 ± 5.03322e-05 (W 4.73096e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n40/b1` | 0.00549 ± 3.60555e-05 (W 9.55521e-05) | 0.0061 ± 0.000138684 (W 3.2345e-05) | 0.00751 ± 3.60555e-05 (W 5.29651e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n40/b1 [api-inclusive]` | 0.006809 ± 7.20902e-05 (W 4.26404e-05) | 0.00721 ± 6.50641e-05 (W 4.92057e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n41/b1` | 0.00624 ± 3.05505e-05 (W 5.78377e-05) | 0.00643 ± 3.60555e-05 (W 3.92963e-05) | 0.00818 ± 5.54106e-05 (W 7.64153e-05) | · | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n41/b1 [api-inclusive]` | 0.00752 ± 5.7735e-06 (W 7.87483e-05) | 0.007849 ± 5.67186e-05 (W 4.94297e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n42/b1` | 0.00654 ± 9.95004e-05 (W 6.21466e-05) | 0.0067 ± 1e-05 (W 2.87089e-05) | 0.00804 ± 8.27063e-05 (W 6.57214e-05) | · | 🔵 colmat 1.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n42/b1 [api-inclusive]` | 0.007809 ± 4.20357e-05 (W 8.36851e-05) | 0.008119 ± 8.05005e-05 (W 6.59333e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n43/b1` | 0.00682 ± 1.57162e-05 (W 0.00010687) | 0.007099 ± 9.0813e-05 (W 2.61954e-05) | 0.00881 ± 5.48361e-05 (W 5.24423e-05) | · | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n43/b1 [api-inclusive]` | 0.00807 ± 3.05505e-05 (W 8.06796e-05) | 0.00845 ± 3.78594e-05 (W 9.71082e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n44/b1` | 0.00697 ± 4.16333e-05 (W 9.84794e-05) | 0.00721 ± 3.51188e-05 (W 3.10371e-05) | 0.00889 ± 0.000101933 (W 0.000112903) | · | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n44/b1 [api-inclusive]` | 0.00829 ± 2.6839e-05 (W 5.69052e-05) | 0.00878 ± 4.50925e-05 (W 4.77095e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n45/b1` | 0.00719 ± 7.81025e-05 (W 7.4948e-05) | 0.007449 ± 8.32666e-05 (W 5.26042e-05) | 0.00979 ± 8.12835e-05 (W 7.93612e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n45/b1 [api-inclusive]` | 0.008699 ± 1.51767e-05 (W 3.65541e-05) | 0.00901 ± 4.3589e-05 (W 4.57843e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n46/b1` | 0.007259 ± 2.66521e-05 (W 8.87874e-05) | 0.007789 ± 2.58908e-05 (W 5.59661e-05) | 0.00949 ± 4.50925e-05 (W 4.48241e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n46/b1 [api-inclusive]` | 0.00865 ± 0.000125301 (W 8.35596e-05) | 0.00934 ± 3.55012e-05 (W 8.08598e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n47/b1` | 0.00748 ± 6.05558e-05 (W 6.18248e-05) | 0.00779 ± 3.40637e-05 (W 5.88073e-05) | 0.01015 ± 6.02771e-05 (W 5.44546e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n47/b1 [api-inclusive]` | 0.00895 ± 3.49333e-05 (W 8.0201e-05) | 0.0094 ± 5.56776e-05 (W 2.59461e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n50/b1` | 0.00868 ± 3.05505e-05 (W 9.11054e-05) | 0.00918 ± 6.02522e-05 (W 4.85005e-05) | 0.011179 ± 6.87047e-05 (W 0.000102315) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n50/b1 [api-inclusive]` | 0.01023 ± 5.22526e-05 (W 8.30921e-05) | 0.01093 ± 0.000145717 (W 0.00010965) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/23x8/b1` | 0.00102 ± 4e-05 (W 3.06301e-05) | 0.00077 ± 1.52753e-05 (W 3.56371e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/23x8/b1 [api-inclusive]` | 0.00157 ± 3.60555e-05 (W 4.61519e-05) | 0.0013 ± 1.52753e-05 (W 4.94975e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1` | 0.00118 ± 3.21455e-05 (W 1.30384e-05) | 0.00092 ± 2.08167e-05 (W 2.07364e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1 [api-inclusive]` | 0.00179 ± 5.7735e-06 (W 4.52769e-05) | 0.0015 ± 1.1547e-05 (W 2.07364e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1` | 0.00324 ± 2.88675e-05 (W 3.70135e-05) | 0.00256 ± 3.60555e-05 (W 3.52165e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1 [api-inclusive]` | 0.00401 ± 9.64365e-05 (W 5.57871e-05) | 0.00335 ± 1e-05 (W 5.12172e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1` | 0.00121 ± 2.51661e-05 (W 2.16795e-05) | 0.00097 ± 5.1316e-05 (W 2.40832e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1 [api-inclusive]` | 0.00185 ± 5.1316e-05 (W 2.48998e-05) | 0.0015 ± 0.000118462 (W 2.68328e-05) | - | 🔴 colmat 1.23× slower than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1` | 0.00426 ± 4.6188e-05 (W 3.77518e-05) | 0.00383 ± 7.2111e-05 (W 1.81659e-05) | 0.00605 ± 7.93725e-05 (W 2.05718e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1 [api-inclusive]` | 0.00507 ± 3.51188e-05 (W 4.63055e-05) | 0.00471 ± 9.2376e-05 (W 7.0705e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1` | 0.00653 ± 0.000118731 (W 2.89016e-05) | 0.00586 ± 7.25282e-05 (W 2.23652e-05) | 0.01429 ± 4.50925e-05 (W 2.4966e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 2.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007409 ± 2.51064e-05 (W 4.71307e-05) | 0.006919 ± 8.48548e-05 (W 8.56866e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1` | 0.00822 ± 6.1101e-05 (W 4.05857e-05) | 0.007819 ± 8.16721e-05 (W 2.09809e-05) | 0.015419 ± 7.2111e-05 (W 6.11662e-05) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1 [api-inclusive]` | 0.009269 ± 0.000130679 (W 3.9119e-05) | 0.00898 ± 0.000121162 (W 4.64898e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1` | 0.00856 ± 4.74377e-05 (W 3.98773e-05) | 0.00821 ± 1.52753e-05 (W 2.48234e-05) | 0.01659 ± 7.50355e-05 (W 5.19259e-05) | · | 🔵 colmat 1.94× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1 [api-inclusive]` | 0.009609 ± 9.66282e-05 (W 4.14765e-05) | 0.00944 ± 6.96443e-05 (W 8.03194e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1` | 0.009179 ± 1.78979e-05 (W 4.04994e-05) | 0.00875 ± 3.78594e-05 (W 2.33944e-05) | 0.018069 ± 2.08167e-05 (W 2.89707e-05) | · | 🔵 colmat 1.97× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1 [api-inclusive]` | 0.010259 ± 5.70117e-05 (W 5.34715e-05) | 0.01015 ± 9.50807e-05 (W 6.78255e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1` | 0.008369 ± 3.55949e-05 (W 7.52881e-05) | 0.007659 ± 8.63153e-05 (W 2.24121e-05) | 0.019449 ± 0.000135758 (W 6.6748e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.32× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1 [api-inclusive]` | 0.00939 ± 8.5773e-05 (W 5.90449e-05) | 0.008689 ± 2.52389e-05 (W 6.29857e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1` | 0.01036 ± 0.00016792 (W 2.48234e-05) | 0.0098 ± 6.69104e-05 (W 1.31643e-05) | 0.020989 ± 0.000148436 (W 6.59257e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1 [api-inclusive]` | 0.01154 ± 6.7159e-05 (W 4.52471e-05) | 0.011219 ± 9.29157e-05 (W 6.85004e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1` | 0.01078 ± 0.000108214 (W 2.58902e-05) | 0.01023 ± 9.2376e-05 (W 1.75585e-05) | 0.02232 ± 0.000124821 (W 4.52018e-05) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1 [api-inclusive]` | 0.01194 ± 0.000149701 (W 4.03646e-05) | 0.01165 ± 0.000126083 (W 8.50782e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1` | 0.011389 ± 7.84241e-05 (W 5.83464e-05) | 0.011 ± 0.00014095 (W 2.5948e-05) | 0.023919 ± 0.000111355 (W 8.45766e-05) | · | 🔵 colmat 2.10× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1 [api-inclusive]` | 0.01265 ± 0.00010602 (W 5.99024e-05) | 0.01234 ± 0.00013027 (W 6.81418e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1` | 0.01023 ± 6.245e-05 (W 6.94644e-05) | 0.00937 ± 0.000109697 (W 2.70185e-05) | 0.025999 ± 3.10966e-05 (W 0.000136328) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.54× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1 [api-inclusive]` | 0.01131 ± 0.000112398 (W 7.67743e-05) | 0.01064 ± 0.00017673 (W 2.59654e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1` | 0.01255 ± 7.03586e-05 (W 3.88754e-05) | 0.012009 ± 0.000163127 (W 1.83112e-05) | 0.027739 ± 1.52753e-05 (W 6.85565e-05) | · | 🔵 colmat 2.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1 [api-inclusive]` | 0.01363 ± 9.83379e-05 (W 3.63497e-05) | 0.01326 ± 0.000109697 (W 0.00010115) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1` | 0.013169 ± 6.60328e-05 (W 4.749e-05) | 0.012609 ± 7.64875e-05 (W 2.23674e-05) | 0.029679 ± 0.000174356 (W 4.32435e-05) | · | 🔵 colmat 2.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1 [api-inclusive]` | 0.014359 ± 0.000165772 (W 6.8799e-05) | 0.01411 ± 6.65833e-05 (W 9.32057e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1` | 0.01403 ± 0.000111505 (W 5.16362e-05) | 0.0135 ± 3.05014e-05 (W 1.71843e-05) | 0.031149 ± 5e-05 (W 8.12404e-05) | · | 🔵 colmat 2.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1 [api-inclusive]` | 0.01521 ± 7.0946e-05 (W 2.45418e-05) | 0.014809 ± 0.000244199 (W 0.000105391) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1` | 0.01271 ± 6.64605e-05 (W 4.73529e-05) | 0.01188 ± 0.000196977 (W 2.5026e-05) | 0.033759 ± 0.000195192 (W 0.000133304) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 2.66× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1 [api-inclusive]` | 0.01368 ± 0.000102144 (W 4.69287e-05) | 0.01309 ± 7.89958e-05 (W 7.00735e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1` | 0.015239 ± 0.00012779 (W 4.90846e-05) | 0.01477 ± 0.000104548 (W 4.10402e-05) | 0.035898 ± 0.00010208 (W 7.88746e-05) | · | 🔵 colmat 2.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1 [api-inclusive]` | 0.016619 ± 0.000121698 (W 8.09463e-05) | 0.01629 ± 0.000165198 (W 8.33085e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1` | 0.01586 ± 0.000150467 (W 6.1954e-05) | 0.01531 ± 6.37992e-05 (W 5.06192e-05) | 0.037519 ± 0.000261554 (W 0.000166142) | · | 🔵 colmat 2.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1 [api-inclusive]` | 0.017179 ± 2.13776e-05 (W 6.87117e-05) | 0.017069 ± 3.05505e-05 (W 8.65754e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1` | 0.01669 ± 8.66045e-05 (W 5.66154e-05) | 0.01616 ± 4.3589e-05 (W 3.07295e-05) | 0.040518 ± 0.000137914 (W 0.000201944) | · | 🔵 colmat 2.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1 [api-inclusive]` | 0.017999 ± 5.34821e-05 (W 8.88442e-05) | 0.017699 ± 0.000166494 (W 0.000107113) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1` | 0.018869 ± 0.000200716 (W 3.51184e-05) | 0.018649 ± 0.00356815 (W 2.54028e-05) | 0.047448 ± 0.000136077 (W 0.000219265) | · | 🔵 colmat 2.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1 [api-inclusive]` | 0.020229 ± 3.55012e-05 (W 6.01107e-05) | 0.020189 ± 0.000512602 (W 8.1782e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/23x8`, `full_piv_lu/38x8`, `full_piv_lu/39x16`, `full_piv_lu/39x8`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n23/b1` | 0.00259 ± 2.08167e-05 (W 2.68328e-05) | 0.00264 ± 5.7735e-06 (W 3.71484e-05) | 0.00292 ± 5.7735e-06 (W 3.91152e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n23/b1 [api-inclusive]` | 0.00347 ± 2.51661e-05 (W 2.73861e-05) | 0.0035 ± 5.56776e-05 (W 5.15092e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1` | 0.00419 ± 3.05505e-05 (W 2.77489e-05) | 0.00423 ± 3.05505e-05 (W 2.54951e-05) | 0.004859 ± 1.00167e-05 (W 2.23875e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0052 ± 3.25115e-05 (W 4.33036e-05) | 0.00523 ± 2.64575e-05 (W 2.15221e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n33/b1` | 0.004909 ± 4.33628e-05 (W 2.30217e-05) | 0.00461 ± 1.73205e-05 (W 3.39441e-05) | 0.0054 ± 7.84241e-05 (W 4.4891e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n33/b1 [api-inclusive]` | 0.005969 ± 3.5171e-05 (W 3.31693e-05) | 0.005759 ± 1.00167e-05 (W 4.29209e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n34/b1` | 0.00515 ± 5.7735e-06 (W 3.67423e-05) | 0.00508 ± 4.6188e-05 (W 2.65932e-05) | 0.00554 ± 2.08167e-05 (W 2.50998e-05) | · | 🔵 colmat 1.08× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n34/b1 [api-inclusive]` | 0.00623 ± 2.3094e-05 (W 3.85513e-05) | 0.006209 ± 6.02246e-05 (W 4.6219e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n35/b1` | 0.00528 ± 5.7735e-06 (W 2.66308e-05) | 0.005279 ± 2.62742e-05 (W 3.26986e-05) | 0.00601 ± 1.1547e-05 (W 3.91178e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n35/b1 [api-inclusive]` | 0.00642 ± 4.72582e-05 (W 3.3752e-05) | 0.00645 ± 0.000105357 (W 5.61088e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n36/b1` | 0.00544 ± 1.73205e-05 (W 3.16733e-05) | 0.00543 ± 2e-05 (W 6.61906e-05) | 0.006299 ± 3.19427e-05 (W 6.17511e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n36/b1 [api-inclusive]` | 0.00651 ± 3.60555e-05 (W 2.84991e-05) | 0.006609 ± 3.06649e-05 (W 5.5292e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n37/b1` | 0.005749 ± 2.51064e-05 (W 3.41497e-05) | 0.00566 ± 0.000113725 (W 3.70702e-05) | 0.00694 ± 7.03586e-05 (W 3.83562e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n37/b1 [api-inclusive]` | 0.00682 ± 6.80686e-05 (W 3.5975e-05) | 0.00691 ± 3.78594e-05 (W 5.59661e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n38/b1` | 0.00578 ± 3.21455e-05 (W 4.73624e-05) | 0.00597 ± 5.1316e-05 (W 4.47571e-05) | 0.00668 ± 3.15753e-05 (W 3.1372e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n38/b1 [api-inclusive]` | 0.00703 ± 2.64575e-05 (W 6.83169e-05) | 0.00717 ± 2.64575e-05 (W 2.42528e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n39/b1` | 0.00596 ± 3.51188e-05 (W 2.93632e-05) | 0.006149 ± 7.91854e-05 (W 4.08069e-05) | 0.00742 ± 4.3589e-05 (W 4.00275e-05) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n39/b1 [api-inclusive]` | 0.00719 ± 5.45008e-05 (W 2.81105e-05) | 0.00738 ± 9.07377e-05 (W 7.40891e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n40/b1` | 0.0061 ± 4e-05 (W 6.24516e-05) | 0.00614 ± 7.93725e-05 (W 2.40666e-05) | 0.00742 ± 2.08167e-05 (W 5.5975e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n40/b1 [api-inclusive]` | 0.007199 ± 1.53948e-05 (W 4.1944e-05) | 0.00742 ± 2.08167e-05 (W 5.10216e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n41/b1` | 0.00696 ± 2.3094e-05 (W 4.63702e-05) | 0.00707 ± 9.55353e-05 (W 2.79857e-05) | 0.00816 ± 3.51188e-05 (W 4.17289e-05) | · | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n41/b1 [api-inclusive]` | 0.00813 ± 3.82143e-05 (W 4.06473e-05) | 0.00815 ± 3.21455e-05 (W 4.20737e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n42/b1` | 0.00716 ± 5.74195e-05 (W 5.14995e-05) | 0.007069 ± 5.05008e-05 (W 3.30938e-05) | 0.008149 ± 5.50485e-05 (W 4.35006e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n42/b1 [api-inclusive]` | 0.008419 ± 6.50922e-05 (W 6.77289e-05) | 0.008329 ± 0.000121821 (W 5.7925e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n43/b1` | 0.00739 ± 2.08167e-05 (W 3.63346e-05) | 0.00752 ± 4.72582e-05 (W 5.83035e-05) | 0.00889 ± 8.96289e-05 (W 3.53582e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n43/b1 [api-inclusive]` | 0.008709 ± 3.56417e-05 (W 6.73142e-05) | 0.008649 ± 3.09892e-05 (W 6.26674e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n44/b1` | 0.007829 ± 4.03361e-05 (W 3.90551e-05) | 0.00733 ± 5.2915e-05 (W 3.51881e-05) | 0.00882 ± 2.12211e-05 (W 4.50589e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n44/b1 [api-inclusive]` | 0.0089 ± 6.4291e-05 (W 6.45771e-05) | 0.00878 ± 2.51661e-05 (W 8.06424e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n45/b1` | 0.00813 ± 4.68722e-05 (W 4.81373e-05) | 0.00794 ± 5.19615e-06 (W 2.65556e-05) | 0.00975 ± 3.99625e-05 (W 5.07563e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n45/b1 [api-inclusive]` | 0.009329 ± 0.000110395 (W 4.59053e-05) | 0.00921 ± 5e-05 (W 7.52682e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n46/b1` | 0.008209 ± 1.21244e-05 (W 3.85902e-05) | 0.00819 ± 0.00012 (W 2.63287e-05) | 0.0094 ± 7.0946e-05 (W 5.87367e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n46/b1 [api-inclusive]` | 0.009519 ± 8.17333e-05 (W 6.43296e-05) | 0.00962 ± 7.97517e-05 (W 8.007e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n47/b1` | 0.00859 ± 1.52753e-05 (W 4.94894e-05) | 0.00856 ± 7.57188e-05 (W 3.35887e-05) | 0.01027 ± 0.000121244 (W 6.13946e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n47/b1 [api-inclusive]` | 0.00982 ± 4.59384e-05 (W 3.81733e-05) | 0.00991 ± 3.60555e-05 (W 0.000102817) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n50/b1` | 0.00944 ± 3.25115e-05 (W 4.82307e-05) | 0.0098 ± 3.76431e-05 (W 2.78604e-05) | 0.01095 ± 1.18462e-05 (W 5.05104e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n50/b1 [api-inclusive]` | 0.011 ± 4.09512e-05 (W 5.60642e-05) | 0.01123 ± 8.32666e-05 (W 7.08188e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-1t --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes target --threads 1 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-1t-r3-j10278 --job-id 10278 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-1t/20261231T001957Z-p378.1-516-before-1t-r3-j10278/`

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
  - 1T: min 2963111 kHz, mean 2972661.119 kHz, median 2973382.5 kHz; max 36 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1088 sample(s))
</details>

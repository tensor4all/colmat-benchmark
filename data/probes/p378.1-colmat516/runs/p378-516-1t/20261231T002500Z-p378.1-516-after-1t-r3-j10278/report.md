# `p378-516-1t` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T00:29:56.033801Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.53%, worst 15.08% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 17 of 306 engine cells exceed 5% and carry `!`; median within-process relative SD 0.75%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/23x8/b1` | 0.00044 ± 1e-05 (W 1.67332e-05) | 0.00064 ± 2.08167e-05 (W 2.38747e-05) | 0.00057 ± 5.7735e-06 (W 2.38747e-05) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/23x8/b1 [api-inclusive]` | 0.00082 ± 1.73205e-05 (W 4.71169e-05) | 0.001 ± 3.51188e-05 (W 2.42734e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1` | 0.00059 ± 2e-05 (W 4.15933e-05) | 0.00084 ± 3.60555e-05 (W 2e-05) | 0.00063 ± 9.50438e-06 (W 1.92146e-05) | 🔵 colmat 1.42× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1 [api-inclusive]` | 0.00102 ± 6.08276e-05 (W 7.1624e-05) | 0.00118 ± 5.2915e-05 (W 3.76829e-05) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1` | 0.00146 ± 1.73205e-05 (W 3.71484e-05) | 0.00221 ± 3.51188e-05 (W 5.6588e-05) | 0.0017 ± 5.50757e-05 (W 6.81909e-05) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1 [api-inclusive]` | 0.00227 ± 4.6694e-05 (W 4.08656e-05) | 0.00282 ± 2.64575e-05 (W 8.18975e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1` | 0.00061 ± 3.51188e-05 (W 4.30116e-05) | 0.00098 ± 3.21455e-05 (W 2.03273e-05) | 0.00064 ± 1.52753e-05 (W 2.19089e-05) | 🔵 colmat 1.61× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1 [api-inclusive]` | 0.001 ± 1.52753e-05 (W 2.30217e-05) | 0.00127 ± 1.1547e-05 (W 4.20714e-05) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n23/b1` | 0.00203 ± 2.08167e-05 (W 2.66308e-05) | 0.00232 ± 1.52753e-05 (W 4.60435e-05) | 0.00273 ± 3.05505e-05 (W 6.30079e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n23/b1 [api-inclusive]` | 0.00289 ± 1.18462e-05 (W 7.76672e-05) | 0.00304 ± 1.52753e-05 (W 4.17876e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1` | 0.0035 ± 2.64575e-05 (W 6.14003e-05) | 0.00392 ± 5.7735e-06 (W 1.48324e-05) | 0.00474 ± 3.60555e-05 (W 6.9282e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00446 ± 1.58219e-05 (W 8.68286e-05) | 0.00486 ± 4.04145e-05 (W 4.41271e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n33/b1` | 0.004 ± 4e-05 (W 6.29142e-05) | 0.00422 ± 6.76782e-05 (W 6.26099e-05) | 0.00539 ± 2.64575e-05 (W 7.13526e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n33/b1 [api-inclusive]` | 0.00516 ± 3.05505e-05 (W 9.60479e-05) | 0.00538 ± 0.000140119 (W 0.00010849) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n34/b1` | 0.00441 ± 5.80259e-05 (W 5.41867e-05) | 0.004679 ± 4.33628e-05 (W 4.23934e-05) | 0.00548 ± 8.73689e-05 (W 3.81733e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n34/b1 [api-inclusive]` | 0.005539 ± 5.55908e-05 (W 9.93942e-05) | 0.00583 ± 8.14453e-05 (W 5.86276e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n35/b1` | 0.00482 ± 8e-05 (W 9.1815e-05) | 0.00488 ± 6.02771e-05 (W 5.02991e-05) | 0.00601 ± 6.02771e-05 (W 8.59895e-05) | · | 🔵 colmat 1.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n35/b1 [api-inclusive]` | 0.00585 ± 6.75056e-05 (W 5.22705e-05) | 0.006069 ± 2.70247e-05 (W 8.9695e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n36/b1` | 0.00469 ± 5.50485e-05 (W 7.71635e-05) | 0.00495 ± 5.2915e-05 (W 4.68423e-05) | 0.00609 ± 4.04145e-05 (W 6.18886e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n36/b1 [api-inclusive]` | 0.00586 ± 3.60555e-05 (W 7.31314e-05) | 0.00618 ± 7.76745e-05 (W 4.78247e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n37/b1` | 0.00484 ± 6.89952e-05 (W 5.64021e-05) | 0.00533 ± 3.00056e-05 (W 3.41497e-05) | 0.006909 ± 8.46778e-05 (W 0.000106458) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n37/b1 [api-inclusive]` | 0.00607 ± 5.56776e-05 (W 8.35296e-05) | 0.006559 ± 5.57704e-05 (W 7.10014e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n38/b1` | 0.0052 ± 3.60555e-05 (W 4.96991e-05) | 0.00558 ± 7.63763e-05 (W 3.72854e-05) | 0.00681 ± 4.99032e-05 (W 6.98011e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n38/b1 [api-inclusive]` | 0.00644 ± 4.50925e-05 (W 5.4765e-05) | 0.006939 ± 3.04467e-05 (W 7.71829e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n39/b1` | 0.00536 ± 2.08167e-05 (W 0.000105134) | 0.00564 ± 2.51661e-05 (W 5.68173e-05) | 0.00746 ± 3.72872e-05 (W 6.14182e-05) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n39/b1 [api-inclusive]` | 0.006539 ± 3.60555e-05 (W 8.52009e-05) | 0.00698 ± 9.53939e-05 (W 7.94619e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n40/b1` | 0.00539 ± 5.1316e-05 (W 9.94746e-05) | 0.006009 ± 6.08276e-06 (W 3.57771e-05) | 0.007449 ± 6.05007e-05 (W 0.000102962) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n40/b1 [api-inclusive]` | 0.00669 ± 4.3589e-05 (W 8.6794e-05) | 0.0072 ± 3e-05 (W 8.09889e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n41/b1` | 0.00608 ± 9.50438e-06 (W 7.46271e-05) | 0.00633 ± 2.08167e-05 (W 5.51289e-05) | 0.008109 ± 3.23574e-05 (W 5.24147e-05) | · | 🔵 colmat 1.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n41/b1 [api-inclusive]` | 0.007429 ± 5.87963e-05 (W 4.61107e-05) | 0.00775 ± 0.000106927 (W 7.3452e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n42/b1` | 0.00639 ± 6.50641e-05 (W 6.32866e-05) | 0.00665 ± 4.0501e-05 (W 3.32596e-05) | 0.00804 ± 7.0406e-05 (W 5.8849e-05) | · | 🔵 colmat 1.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n42/b1 [api-inclusive]` | 0.007709 ± 0.000115443 (W 8.23486e-05) | 0.00807 ± 5e-05 (W 0.000130139) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n43/b1` | 0.0068 ± 6.08276e-05 (W 0.000104701) | 0.00687 ± 1.52753e-05 (W 5.48653e-05) | 0.00875 ± 8.02081e-05 (W 5.31912e-05) | · | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n43/b1 [api-inclusive]` | 0.00803 ± 5.85947e-05 (W 7.47208e-05) | 0.00839 ± 0.000102504 (W 8.39536e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n44/b1` | 0.00694 ± 7.50555e-05 (W 6.73884e-05) | 0.00711 ± 9.33292e-05 (W 4.41384e-05) | 0.008899 ± 1.53948e-05 (W 9.06934e-05) | · | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n44/b1 [api-inclusive]` | 0.00835 ± 6.02522e-05 (W 6.02096e-05) | 0.00868 ± 3.50761e-05 (W 9.88797e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n45/b1` | 0.007229 ± 6.05833e-05 (W 0.0001027) | 0.007269 ± 4.62637e-05 (W 4.20262e-05) | 0.00975 ± 2.08167e-05 (W 9.30983e-05) | · | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n45/b1 [api-inclusive]` | 0.008529 ± 2.85832e-05 (W 0.000106364) | 0.0089 ± 3.51188e-05 (W 9.27001e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n46/b1` | 0.00724 ± 4.16333e-05 (W 9.04002e-05) | 0.007609 ± 0.000151527 (W 4.95903e-05) | 0.009519 ± 5.74485e-05 (W 0.000118669) | · | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n46/b1 [api-inclusive]` | 0.00869 ± 0.000105357 (W 9.43679e-05) | 0.00916 ± 6.35085e-05 (W 9.29634e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n47/b1` | 0.00752 ± 0.000165227 (W 8.53944e-05) | 0.00761 ± 1.18462e-05 (W 5.82091e-05) | 0.01013 ± 0.000100167 (W 6.00025e-05) | · | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n47/b1 [api-inclusive]` | 0.00898 ± 8.14453e-05 (W 0.000123338) | 0.009149 ± 8.98907e-05 (W 0.000120442) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n50/b1` | 0.00848 ± 6.06658e-05 (W 6.51629e-05) | 0.00899 ± 4.90951e-05 (W 0.000106279) | 0.01112 ± 9.96845e-05 (W 5.67027e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n50/b1 [api-inclusive]` | 0.01024 ± 0.000157386 (W 6.78027e-05) | 0.01091 ± 4.50925e-05 (W 8.85342e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/23x8/b1` | 0.00098 ± 3.05505e-05 (W 2.40666e-05) | 0.0008 ± 4.3589e-05 (W 2.19089e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/23x8/b1 [api-inclusive]` | 0.0016 ± 2.3094e-05 (W 2.76984e-05) | 0.00132 ± 3.46458e-05 (W 2.77489e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1` | 0.00116 ± 2.51661e-05 (W 3.57771e-05) | 0.00096 ± 3.4641e-05 (W 2.38747e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1 [api-inclusive]` | 0.00176 ± 2.08167e-05 (W 6.30872e-05) | 0.00154 ± 2.51661e-05 (W 0.000102078) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1` | 0.003149 ± 3.04467e-05 (W 2.54401e-05) | 0.00261 ± 4.04145e-05 (W 2.25655e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1 [api-inclusive]` | 0.00385 ± 2.3094e-05 (W 6.06647e-05) | 0.00335 ± 6.4291e-05 (W 3.54993e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1` | 0.0012 ± 9.89966e-05 (W 2.07894e-05) | 0.00096 ± 5.7735e-06 (W 2.49439e-05) | - | 🔴 colmat 1.25× slower than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1 [api-inclusive]` | 0.0018 ± 4.6188e-05 (W 6.26099e-05) | 0.00157 ± 4.04145e-05 (W 9.50263e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1` | 0.00412 ± 2.46374e-05 (W 3.56371e-05) | 0.00384 ± 4.72582e-05 (W 2.68552e-05) | 0.00604 ± 7.93725e-05 (W 3.04828e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1 [api-inclusive]` | 0.00495 ± 2.51661e-05 (W 4.38178e-05) | 0.00472 ± 7.23418e-05 (W 6.55607e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1` | 0.00641 ± 6.1101e-05 (W 3.68266e-05) | 0.005899 ± 5.08953e-05 (W 3.1372e-05) | 0.014329 ± 0.000100683 (W 4.34316e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00733 ± 4.09919e-05 (W 5.28801e-05) | 0.00689 ± 7.0946e-05 (W 6.56064e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1` | 0.0083 ± 0.000110151 (W 3.78854e-05) | 0.00787 ± 4.16333e-05 (W 2.71146e-05) | 0.015429 ± 0.00014167 (W 5.03915e-05) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 1.86× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1 [api-inclusive]` | 0.0093 ± 7.05715e-05 (W 6.50477e-05) | 0.00898 ± 7.02377e-05 (W 0.00012072) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1` | 0.008549 ± 8.69502e-05 (W 3.04335e-05) | 0.00827 ± 0.000175784 (W 1.9756e-05) | 0.016599 ± 8.69502e-05 (W 4.93285e-05) | · | 🔵 colmat 1.94× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1 [api-inclusive]` | 0.009549 ± 3.15753e-05 (W 4.59913e-05) | 0.00965 ± 0.000193993 (W 6.32945e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1` | 0.00932 ± 6.28517e-05 (W 3.10998e-05) | 0.00891 ± 7e-05 (W 2.56184e-05) | 0.018039 ± 7.6922e-05 (W 4.85211e-05) | · | 🔵 colmat 1.94× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1 [api-inclusive]` | 0.01028 ± 9.50438e-06 (W 6.11743e-05) | 0.01001 ± 7.63763e-05 (W 0.000128869) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1` | 0.00826 ± 4.72582e-05 (W 4.78456e-05) | 0.00776 ± 8.96289e-05 (W 2.86915e-05) | 0.01957 ± 7.26659e-05 (W 5.0013e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1 [api-inclusive]` | 0.00925 ± 0.000117758 (W 5.41322e-05) | 0.00886 ± 7.93725e-05 (W 0.000164451) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1` | 0.0105 ± 0.00015885 (W 3.86562e-05) | 0.01009 ± 0.000421466 (W 4.7119e-05) | 0.020869 ± 0.000211519 (W 4.18127e-05) | · | 🔵 colmat 1.99× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1 [api-inclusive]` | 0.01139 ± 0.000121244 (W 5.06389e-05) | 0.01135 ± 5.17397e-05 (W 0.000150331) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1` | 0.01083 ± 0.000102632 (W 3.72196e-05) | 0.01055 ± 3.60555e-05 (W 3.47174e-05) | 0.022269 ± 3.45977e-05 (W 8.54944e-05) | · | 🔵 colmat 2.06× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1 [api-inclusive]` | 0.01195 ± 0.000161205 (W 7.05209e-05) | 0.011779 ± 0.000113873 (W 0.000103602) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1` | 0.01147 ± 0.000145717 (W 4.04623e-05) | 0.011019 ± 9.48701e-05 (W 2.6987e-05) | 0.023899 ± 0.000159615 (W 4.07946e-05) | · | 🔵 colmat 2.08× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1 [api-inclusive]` | 0.012539 ± 0.000220787 (W 7.67027e-05) | 0.01235 ± 9.02053e-05 (W 0.000100759) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1` | 0.010129 ± 6.6335e-05 (W 5.49845e-05) | 0.00957 ± 0.000132591 (W 3.76205e-05) | 0.025999 ± 2.95014e-05 (W 5.98189e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1 [api-inclusive]` | 0.011129 ± 7.99396e-05 (W 8.00637e-05) | 0.01074 ± 0.00022053 (W 0.000168152) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1` | 0.01276 ± 0.000149332 (W 3.91318e-05) | 0.012409 ± 0.000141892 (W 2.55402e-05) | 0.02757 ± 0.000219105 (W 5.4582e-05) | · | 🔵 colmat 2.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1 [api-inclusive]` | 0.01381 ± 0.000176721 (W 6.62669e-05) | 0.013719 ± 0.000141799 (W 6.57898e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1` | 0.01305 ± 0.000146482 (W 4.75531e-05) | 0.013089 ± 0.00012741 (W 5.48844e-05) | 0.029389 ± 9.86577e-05 (W 7.42967e-05) | · | 🔵 colmat 2.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1 [api-inclusive]` | 0.01451 ± 0.000191051 (W 5.7064e-05) | 0.014329 ± 2.04206e-05 (W 7.83026e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1` | 0.01398 ± 0.000211732 (W 4.06485e-05) | 0.0137 ± 8.0829e-05 (W 2.61591e-05) | 0.031519 ± 0.000365923 (W 6.02495e-05) | · | 🔵 colmat 2.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1 [api-inclusive]` | 0.015209 ± 0.000134536 (W 5.48753e-05) | 0.015189 ± 1.18462e-05 (W 6.9723e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1` | 0.012549 ± 7.02163e-05 (W 3.26083e-05) | 0.01185 ± 5.7735e-05 (W 3.11962e-05) | 0.033809 ± 0.000183576 (W 6.89202e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.69× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1 [api-inclusive]` | 0.013729 ± 0.000135769 (W 5.99441e-05) | 0.01305 ± 2.25167e-05 (W 6.20669e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1` | 0.015259 ± 3.05014e-05 (W 4.06485e-05) | 0.01511 ± 6.60328e-05 (W 0.000815084) | 0.036019 ± 0.000216333 (W 6.24276e-05) | · | 🔵 colmat 2.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1 [api-inclusive]` | 0.01656 ± 0.000231085 (W 6.29627e-05) | 0.016489 ± 0.000177858 (W 0.000143702) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1` | 0.015889 ± 7.20208e-05 (W 6.09779e-05) | 0.015749 ± 0.000155146 (W 4.47023e-05) | 0.037599 ± 0.000470567 (W 0.00023076) | · | 🔵 colmat 2.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1 [api-inclusive]` | 0.01737 ± 6.30106e-05 (W 4.98528e-05) | 0.017289 ± 0.00016547 (W 0.000102622) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1` | 0.016919 ± 0.000185608 (W 3.8682e-05) | 0.01647 ± 9.96009e-05 (W 3.24854e-05) | 0.040619 ± 0.000105057 (W 9.2845e-05) | · | 🔵 colmat 2.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1 [api-inclusive]` | 0.01839 ± 9.61787e-05 (W 6.63197e-05) | 0.01814 ± 0.000266327 (W 8.1045e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1` | 0.018879 ± 9.97848e-05 (W 3.23311e-05) | 0.0188 ± 0.00011756 (W 3.93103e-05) | 0.047449 ± 0.000205832 (W 0.00089359) | · | 🔵 colmat 2.51× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1 [api-inclusive]` | 0.02049 ± 6.02246e-05 (W 6.57366e-05) | 0.020589 ± 3.72872e-05 (W 6.91325e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/23x8`, `full_piv_lu/38x8`, `full_piv_lu/39x16`, `full_piv_lu/39x8`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n23/b1` | 0.00264 ± 2.08167e-05 (W 3.76829e-05) | 0.00259 ± 2.3094e-05 (W 2.28035e-05) | 0.00286 ± 1.52753e-05 (W 3.98397e-05) | · | 🔵 colmat 1.08× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n23/b1 [api-inclusive]` | 0.00349 ± 9.50438e-06 (W 4.12311e-05) | 0.00338 ± 4.3589e-05 (W 4.65833e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1` | 0.00422 ± 2.64575e-05 (W 2.58844e-05) | 0.00417 ± 1.52753e-05 (W 1.34164e-05) | 0.00483 ± 2.64575e-05 (W 3.50599e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00525 ± 1.52753e-05 (W 4.02765e-05) | 0.00518 ± 6.65833e-05 (W 9.32909e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n33/b1` | 0.00477 ± 3.51188e-05 (W 5.2983e-05) | 0.00461 ± 4e-05 (W 4.12456e-05) | 0.0055 ± 4.04145e-05 (W 3.8304e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n33/b1 [api-inclusive]` | 0.00587 ± 3.05505e-05 (W 3.07604e-05) | 0.00573 ± 6.05007e-05 (W 5.98013e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n34/b1` | 0.00505 ± 2.08167e-05 (W 3.79763e-05) | 0.00501 ± 2.82902e-05 (W 2.3816e-05) | 0.00547 ± 3.51188e-05 (W 3.14038e-05) | · | 🔵 colmat 1.08× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n34/b1 [api-inclusive]` | 0.006199 ± 4.90951e-05 (W 3.17836e-05) | 0.00615 ± 4.04145e-05 (W 8.91639e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n35/b1` | 0.00523 ± 2.64575e-05 (W 2.52626e-05) | 0.0052 ± 5.7735e-05 (W 2.40832e-05) | 0.006 ± 5.08953e-05 (W 3.83693e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n35/b1 [api-inclusive]` | 0.00641 ± 4.72582e-05 (W 6.88418e-05) | 0.00636 ± 4.58258e-05 (W 3.39735e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n36/b1` | 0.00543 ± 3.09892e-05 (W 5.17513e-05) | 0.0053 ± 5.68624e-05 (W 3.03315e-05) | 0.006189 ± 2.66521e-05 (W 8.13277e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n36/b1 [api-inclusive]` | 0.00652 ± 2e-05 (W 4.84995e-05) | 0.0065 ± 9.81495e-05 (W 8.13339e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n37/b1` | 0.00576 ± 5.52298e-05 (W 3.47736e-05) | 0.00562 ± 1.52753e-05 (W 3.02523e-05) | 0.00691 ± 4.04145e-05 (W 5.60196e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n37/b1 [api-inclusive]` | 0.00686 ± 1.58219e-05 (W 4.16917e-05) | 0.006859 ± 6.5041e-05 (W 4.31995e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n38/b1` | 0.00583 ± 1.73205e-05 (W 3.1132e-05) | 0.00578 ± 5.1316e-05 (W 3.09871e-05) | 0.006679 ± 5.19615e-06 (W 5.61712e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n38/b1 [api-inclusive]` | 0.00704 ± 4.6188e-05 (W 4.41735e-05) | 0.00707 ± 6.5041e-05 (W 5.9508e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n39/b1` | 0.006089 ± 1.00167e-05 (W 3.39441e-05) | 0.006039 ± 5.50757e-06 (W 3.84474e-05) | 0.00734 ± 1.52753e-05 (W 3.7486e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n39/b1 [api-inclusive]` | 0.00726 ± 3.51188e-05 (W 3.06464e-05) | 0.007239 ± 7.64875e-05 (W 0.0001195) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n40/b1` | 0.006029 ± 7.59408e-05 (W 3.76324e-05) | 0.00596 ± 0.000103346 (W 3.01364e-05) | 0.00741 ± 3.00056e-05 (W 3.64033e-05) | · | 🔵 colmat 1.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n40/b1 [api-inclusive]` | 0.00733 ± 2.13776e-05 (W 6.03175e-05) | 0.007319 ± 4.59384e-05 (W 0.000103861) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n41/b1` | 0.00687 ± 5.85947e-05 (W 4.30952e-05) | 0.00694 ± 1.73205e-05 (W 1.81439e-05) | 0.00818 ± 4.98029e-05 (W 6.2219e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n41/b1 [api-inclusive]` | 0.0081 ± 4.95681e-05 (W 4.27937e-05) | 0.00801 ± 0.000124231 (W 7.33505e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n42/b1` | 0.00703 ± 6.245e-05 (W 0.000135141) | 0.00695 ± 3.9879e-05 (W 4.59587e-05) | 0.00811 ± 3.751e-05 (W 4.83042e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n42/b1 [api-inclusive]` | 0.008329 ± 5.87963e-05 (W 3.88999e-05) | 0.00823 ± 8.08723e-05 (W 4.91447e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n43/b1` | 0.007299 ± 3.61985e-05 (W 2.22081e-05) | 0.00739 ± 2e-05 (W 3.39897e-05) | 0.00885 ± 1.95021e-05 (W 5.63844e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n43/b1 [api-inclusive]` | 0.008669 ± 7.16961e-05 (W 3.41204e-05) | 0.008529 ± 0.000130679 (W 5.81231e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n44/b1` | 0.0077 ± 5.7735e-06 (W 2.55186e-05) | 0.00724 ± 4.93288e-05 (W 3.81864e-05) | 0.00871 ± 0.000109576 (W 8.30554e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n44/b1 [api-inclusive]` | 0.008829 ± 8.17333e-05 (W 4.28626e-05) | 0.008659 ± 0.00018155 (W 8.11677e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n45/b1` | 0.00813 ± 9.50438e-06 (W 2.44193e-05) | 0.007809 ± 3.50761e-05 (W 4.69287e-05) | 0.009709 ± 2.85832e-05 (W 3.39441e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n45/b1 [api-inclusive]` | 0.00923 ± 2.00083e-05 (W 4.39682e-05) | 0.00908 ± 8.46778e-05 (W 5.10127e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n46/b1` | 0.008219 ± 2.51064e-05 (W 2.59654e-05) | 0.00799 ± 0.000168226 (W 3.60305e-05) | 0.009489 ± 0.000151163 (W 4.90031e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n46/b1 [api-inclusive]` | 0.00939 ± 4.14769e-05 (W 4.28626e-05) | 0.00953 ± 0.000144777 (W 6.80463e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n47/b1` | 0.00861 ± 0.000181596 (W 3.9714e-05) | 0.00852 ± 5.50757e-05 (W 2.97187e-05) | 0.010139 ± 7.55006e-05 (W 5.96934e-05) | · | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n47/b1 [api-inclusive]` | 0.00978 ± 3.09892e-05 (W 6.48012e-05) | 0.00981 ± 4.67654e-05 (W 4.18485e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n50/b1` | 0.00924 ± 6.245e-05 (W 6.84493e-05) | 0.009619 ± 2.09841e-05 (W 4.03757e-05) | 0.011019 ± 7.9689e-05 (W 3.84474e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n50/b1 [api-inclusive]` | 0.01069 ± 3.05505e-05 (W 3.48755e-05) | 0.01117 ± 9.33292e-05 (W 8.42336e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-1t --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes target --threads 1 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-1t-r3-j10278 --job-id 10278 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-1t/20261231T002500Z-p378.1-516-after-1t-r3-j10278/`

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
  - 1T: min 2962807 kHz, mean 2970894.509 kHz, median 2970001.0 kHz; max 35.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1089 sample(s))
</details>

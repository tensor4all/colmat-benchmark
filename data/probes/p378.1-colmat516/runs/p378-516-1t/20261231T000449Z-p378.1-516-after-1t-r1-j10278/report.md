# `p378-516-1t` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T00:09:45.101296Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.60%, worst 46.63% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 20 of 306 engine cells exceed 5% and carry `!`; median within-process relative SD 0.74%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/23x8/b1` | 0.00044 ± 2.08167e-05 (W 3.03315e-05) | 0.00064 ± 2e-05 (W 2.70185e-05) | 0.00059 ± 2.3094e-05 (W 3.29272e-05) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/23x8/b1 [api-inclusive]` | 0.00081 ± 4.58258e-05 (W 4.18712e-05) | 0.001 ± 5.68624e-05 (W 3.70135e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1` | 0.0006 ± 2.5632e-05 (W 3.22211e-05) | 0.00083 ± 5.7735e-06 (W 3.39116e-05) | 0.00062 ± 1.1547e-05 (W 2.38747e-05) | 🔵 colmat 1.38× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1 [api-inclusive]` | 0.00098 ± 4e-05 (W 3.11448e-05) | 0.00127 ± 3.05505e-05 (W 2.86356e-05) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1` | 0.00147 ± 1.52753e-05 (W 5.77062e-05) | 0.00213 ± 6e-05 (W 2.44949e-05) | 0.0017 ± 3e-05 (W 5.81997e-05) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1 [api-inclusive]` | 0.00231 ± 4.3589e-05 (W 5.13537e-05) | 0.00275 ± 6.50641e-05 (W 3.49285e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1` | 0.00058 ± 1.73205e-05 (W 4.54973e-05) | 0.00094 ± 5.7735e-06 (W 2.60768e-05) | 0.00064 ± 5.7735e-06 (W 1.81659e-05) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` (marginal: spread 0.76 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1 [api-inclusive]` | 0.001 ± 2.08167e-05 (W 4.60435e-05) | 0.00128 ± 5.50757e-05 (W 5.31977e-05) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n23/b1` | 0.00202 ± 3e-05 (W 4.5607e-05) | 0.00232 ± 2e-05 (W 4.43847e-05) | 0.00274 ± 5.7735e-06 (W 4.76445e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n23/b1 [api-inclusive]` | 0.00285 ± 3.4641e-05 (W 6.245e-05) | 0.00306 ± 3.60555e-05 (W 3.32145e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1` | 0.00354 ± 3.51188e-05 (W 2.70037e-05) | 0.00391 ± 3.51188e-05 (W 1.92354e-05) | 0.00482 ± 7.2111e-05 (W 0.000109681) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00446 ± 4.50925e-05 (W 9.17235e-05) | 0.00485 ± 2.0502e-05 (W 6.35862e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n33/b1` | 0.00398 ± 3.78594e-05 (W 6.29222e-05) | 0.00419 ± 2.51661e-05 (W 4.55544e-05) | 0.00545 ± 0 (W 9.80163e-05) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n33/b1 [api-inclusive]` | 0.00516 ± 0.000112385 (W 8.2645e-05) | 0.00525 ± 7.13933e-05 (W 8.76356e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n34/b1` | 0.00442 ± 2.02567e-05 (W 2.86356e-05) | 0.00461 ± 1.1547e-05 (W 2.31344e-05) | 0.00535 ± 3.60555e-05 (W 4.82203e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n34/b1 [api-inclusive]` | 0.00543 ± 9.07377e-05 (W 4.38885e-05) | 0.00586 ± 0.000113578 (W 7.79179e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n35/b1` | 0.00466 ± 5.2915e-05 (W 8.19707e-05) | 0.00489 ± 3e-05 (W 4.11849e-05) | 0.00597 ± 4.04145e-05 (W 7.173e-05) | · | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n35/b1 [api-inclusive]` | 0.0058 ± 2.95014e-05 (W 6.90159e-05) | 0.006069 ± 7.59408e-05 (W 8.28505e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n36/b1` | 0.00456 ± 4.3589e-05 (W 7.01156e-05) | 0.00493 ± 2.64575e-05 (W 3.92836e-05) | 0.00603 ± 7.81025e-05 (W 5.08547e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n36/b1 [api-inclusive]` | 0.005759 ± 5.87963e-05 (W 9.045e-05) | 0.00608 ± 0.000172541 (W 4.78665e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n37/b1` | 0.00491 ± 3.60555e-05 (W 6.81909e-05) | 0.005269 ± 4.20357e-05 (W 3.14356e-05) | 0.00698 ± 9.53939e-05 (W 7.23616e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n37/b1 [api-inclusive]` | 0.00604 ± 1.52753e-05 (W 5.18479e-05) | 0.00652 ± 5.50757e-05 (W 8.84941e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n38/b1` | 0.00515 ± 6.02522e-05 (W 5.15286e-05) | 0.00554 ± 4.3589e-05 (W 4.40023e-05) | 0.00686 ± 0.000140096 (W 9.70732e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n38/b1 [api-inclusive]` | 0.00642 ± 2.51661e-05 (W 0.000108066) | 0.00687 ± 9.81495e-05 (W 7.08957e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n39/b1` | 0.00535 ± 1.21244e-05 (W 7.65911e-05) | 0.005619 ± 4.51331e-05 (W 4.3188e-05) | 0.00753 ± 6.97639e-05 (W 8.71906e-05) | · | 🔵 colmat 1.41× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n39/b1 [api-inclusive]` | 0.006519 ± 4.52806e-05 (W 0.000103625) | 0.00686 ± 4.04145e-05 (W 7.86842e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n40/b1` | 0.00536 ± 4.72582e-05 (W 5.09902e-05) | 0.00599 ± 3.56417e-05 (W 6.72622e-05) | 0.007549 ± 5.63057e-05 (W 5.532e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n40/b1 [api-inclusive]` | 0.00663 ± 8.17945e-05 (W 8.43101e-05) | 0.00704 ± 9.57096e-05 (W 8.9695e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n41/b1` | 0.00619 ± 5.7735e-06 (W 0.000101657) | 0.00632 ± 0.000130767 (W 4.84768e-05) | 0.00822 ± 4.08697e-05 (W 6.32076e-05) | · | 🔵 colmat 1.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n41/b1 [api-inclusive]` | 0.007339 ± 6.96443e-05 (W 7.97822e-05) | 0.007729 ± 9.43416e-05 (W 7.1199e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n42/b1` | 0.006369 ± 4.95681e-05 (W 6.29301e-05) | 0.00661 ± 6.65833e-05 (W 3.60028e-05) | 0.007999 ± 4.50592e-05 (W 7.93297e-05) | · | 🔵 colmat 1.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n42/b1 [api-inclusive]` | 0.007719 ± 4.62637e-05 (W 8.18493e-05) | 0.00806 ± 0.000132478 (W 9.95198e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n43/b1` | 0.006689 ± 4.14769e-05 (W 0.000105954) | 0.00688 ± 0.000104403 (W 6.36647e-05) | 0.0087 ± 0.00010504 (W 5.36395e-05) | · | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n43/b1 [api-inclusive]` | 0.007979 ± 6.82422e-05 (W 6.76698e-05) | 0.00839 ± 0.000109576 (W 9.39957e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n44/b1` | 0.00691 ± 6.65833e-05 (W 5.23851e-05) | 0.00706 ± 3.05505e-05 (W 2.97355e-05) | 0.00888 ± 7.55006e-05 (W 6.56757e-05) | · | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n44/b1 [api-inclusive]` | 0.008429 ± 0.000118196 (W 8.33625e-05) | 0.00856 ± 8.97051e-05 (W 7.87985e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n45/b1` | 0.00712 ± 6.51178e-05 (W 6.21064e-05) | 0.00733 ± 2.3388e-05 (W 4.42516e-05) | 0.00972 ± 1.57162e-05 (W 3.4252e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n45/b1 [api-inclusive]` | 0.00847 ± 0.000100898 (W 0.000119529) | 0.00884 ± 4.6694e-05 (W 7.59355e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n46/b1` | 0.00723 ± 2.09841e-05 (W 5.23479e-05) | 0.00759 ± 5.32948e-05 (W 4.28637e-05) | 0.009429 ± 7.0406e-05 (W 7.00443e-05) | · | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n46/b1 [api-inclusive]` | 0.00866 ± 7.05006e-05 (W 7.7738e-05) | 0.00927 ± 2.64575e-05 (W 9.50647e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n47/b1` | 0.007459 ± 6.20511e-05 (W 8.05121e-05) | 0.0076 ± 4.6694e-05 (W 4.39113e-05) | 0.01005 ± 8.18535e-05 (W 9.13575e-05) | · | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n47/b1 [api-inclusive]` | 0.008939 ± 8.50314e-05 (W 9.65521e-05) | 0.00927 ± 9.2376e-05 (W 9.73458e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n50/b1` | 0.008569 ± 6.22923e-05 (W 4.43982e-05) | 0.00892 ± 4.16333e-05 (W 5.31253e-05) | 0.011 ± 6.02246e-05 (W 6.11498e-05) | · | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n50/b1 [api-inclusive]` | 0.0101 ± 6e-05 (W 0.000130626) | 0.010829 ± 2.66521e-05 (W 0.000161069) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/23x8/b1` | 0.00098 ± 1.52753e-05 (W 1.92354e-05) | 0.00076 ± 1.73205e-05 (W 2.16795e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/23x8/b1 [api-inclusive]` | 0.00158 ± 1e-05 (W 2.16795e-05) | 0.0013 ± 2.3094e-05 (W 3.1305e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1` | 0.00118 ± 2.08167e-05 (W 3.70135e-05) | 0.00092 ± 1.1547e-05 (W 1.30384e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1 [api-inclusive]` | 0.00175 ± 1.1547e-05 (W 4.74342e-05) | 0.00153 ± 1.95021e-05 (W 6.1059e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1` | 0.00348 ± 0.000237228 (W 2.47225e-05) | 0.00265 ± 3.78594e-05 (W 1.34164e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1 [api-inclusive]` | 0.0039 ± 7.26659e-05 (W 6.39312e-05) | 0.00337 ± 4.50925e-05 (W 4.30604e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1` | 0.001179 ± 2.09841e-05 (W 2.32422e-05) | 0.00096 ± 2.51661e-05 (W 2.16795e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1 [api-inclusive]` | 0.00181 ± 5.50757e-05 (W 3.7339e-05) | 0.00157 ± 1.1547e-05 (W 4.1833e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1` | 0.00415 ± 2.13776e-05 (W 3.06627e-05) | 0.00382 ± 4.50592e-05 (W 2.55969e-05) | 0.00593 ± 4.6188e-05 (W 3.40617e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1 [api-inclusive]` | 0.00491 ± 4.16333e-05 (W 4.05611e-05) | 0.00466 ± 3.21455e-05 (W 7.56307e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1` | 0.00639 ± 2.64575e-05 (W 3.39735e-05) | 0.00596 ± 1.95021e-05 (W 3.64445e-05) | 0.01438 ± 8.0829e-05 (W 3.83314e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007269 ± 5.55908e-05 (W 8.72365e-05) | 0.00697 ± 6.80686e-05 (W 9.98859e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1` | 0.00823 ± 4.09512e-05 (W 3.43103e-05) | 0.00795 ± 0.000188237 (W 2.2742e-05) | 0.01552 ± 0.000107751 (W 4.82628e-05) | · | 🔵 colmat 1.89× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1 [api-inclusive]` | 0.009219 ± 7.47685e-05 (W 7.3738e-05) | 0.00906 ± 0.000298664 (W 5.48288e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1` | 0.00852 ± 2e-05 (W 1.68612e-05) | 0.008359 ± 0.000132855 (W 3.26696e-05) | 0.016589 ± 6.55744e-05 (W 7.33573e-05) | · | 🔵 colmat 1.95× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1 [api-inclusive]` | 0.00962 ± 9.50438e-06 (W 0.000194662) | 0.009519 ± 0.000135463 (W 7.41977e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1` | 0.00923 ± 0.000100664 (W 2.94483e-05) | 0.009039 ± 0.000142011 (W 2.71348e-05) | 0.01796 ± 5.25389e-05 (W 4.6522e-05) | · | 🔵 colmat 1.95× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1 [api-inclusive]` | 0.010199 ± 6.12127e-05 (W 5.37801e-05) | 0.01021 ± 9.86577e-05 (W 0.000132119) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1` | 0.00819 ± 7.02377e-05 (W 4.86128e-05) | 0.00766 ± 6.65833e-05 (W 2.46008e-05) | 0.019489 ± 0.00012454 (W 6.32479e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 2.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1 [api-inclusive]` | 0.00925 ± 9.48174e-05 (W 4.57078e-05) | 0.008879 ± 0.00237338 (W 0.000104083) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1` | 0.01044 ± 0.00019486 (W 3.18324e-05) | 0.00999 ± 0.00011185 (W 4.0351e-05) | 0.02108 ± 0.000163707 (W 0.000114783) | · | 🔵 colmat 2.02× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1 [api-inclusive]` | 0.011319 ± 0.000150699 (W 5.28517e-05) | 0.011489 ± 0.00172946 (W 9.48752e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1` | 0.01075 ± 0.00013593 (W 4.41056e-05) | 0.010409 ± 0.000135832 (W 2.30716e-05) | 0.022219 ± 0.000166533 (W 2.43557e-05) | · | 🔵 colmat 2.07× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1 [api-inclusive]` | 0.01194 ± 0.000138337 (W 4.83146e-05) | 0.01176 ± 3.23574e-05 (W 9.35698e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1` | 0.01152 ± 0.000117898 (W 5.08458e-05) | 0.011049 ± 3.00056e-05 (W 3.85266e-05) | 0.023979 ± 0.000145029 (W 4.25229e-05) | · | 🔵 colmat 2.08× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1 [api-inclusive]` | 0.01265 ± 0.0001249 (W 4.6285e-05) | 0.012319 ± 3.15753e-05 (W 7.30226e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1` | 0.01012 ± 0.000126623 (W 5.88498e-05) | 0.009579 ± 0.000256711 (W 3.32746e-05) | 0.025979 ± 6.50641e-05 (W 4.0351e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.92 of the difference) | 🔵 colmat 2.57× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1 [api-inclusive]` | 0.01117 ± 0.000225019 (W 7.0401e-05) | 0.010699 ± 4.87545e-05 (W 0.000132948) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1` | 0.012629 ± 4.59384e-05 (W 3.38718e-05) | 0.012529 ± 0.000200666 (W 0.000775727) | 0.027699 ± 0.000110151 (W 9.02286e-05) | · | 🔵 colmat 2.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1 [api-inclusive]` | 0.01377 ± 0.000129152 (W 5.50663e-05) | 0.013799 ± 0.000330192 (W 8.21359e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1` | 0.01313 ± 0.000264595 (W 5.1549e-05) | 0.01284 ± 0.000320052 (W 3.87079e-05) | 0.029339 ± 1.95021e-05 (W 8.75785e-05) | · | 🔵 colmat 2.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1 [api-inclusive]` | 0.0143 ± 0.000209841 (W 4.16569e-05) | 0.01426 ± 0.000382266 (W 0.000120707) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1` | 0.013889 ± 9.31504e-05 (W 2.04768e-05) | 0.013749 ± 8.16721e-05 (W 3.32009e-05) | 0.03119 ± 0.000109911 (W 5.63028e-05) | · | 🔵 colmat 2.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1 [api-inclusive]` | 0.01518 ± 0.00016885 (W 6.73446e-05) | 0.0153 ± 0.000157386 (W 7.96009e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1` | 0.01254 ± 5.19615e-06 (W 3.3441e-05) | 0.01185 ± 0.000126361 (W 3.74593e-05) | 0.033919 ± 0.000111355 (W 7.79102e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.70× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1 [api-inclusive]` | 0.01366 ± 5.23482e-05 (W 4.96417e-05) | 0.013039 ± 8.50706e-05 (W 3.91829e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1` | 0.015269 ± 0.000176976 (W 5.23574e-05) | 0.014799 ± 6.51178e-05 (W 3.55148e-05) | 0.035838 ± 0.000309511 (W 9.28978e-05) | · | 🔵 colmat 2.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1 [api-inclusive]` | 0.01656 ± 4.33628e-05 (W 7.85003e-05) | 0.01642 ± 8.69502e-05 (W 6.23883e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1` | 0.015919 ± 0.000303096 (W 4.67579e-05) | 0.015639 ± 9.17624e-05 (W 2.56184e-05) | 0.037358 ± 0.000365213 (W 0.000106659) | · | 🔵 colmat 2.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1 [api-inclusive]` | 0.017319 ± 0.000150932 (W 7.82068e-05) | 0.017189 ± 0.000237557 (W 0.000103857) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1` | 0.01695 ± 6.46555e-05 (W 4.57854e-05) | 0.01672 ± 7.42765e-05 (W 4.5081e-05) | 0.040789 ± 1.95021e-05 (W 0.000191435) | · | 🔵 colmat 2.41× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1 [api-inclusive]` | 0.01829 ± 0.000264387 (W 8.79392e-05) | 0.01823 ± 0.00260947 (W 0.000118204) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1` | 0.01888 ± 0.000236855 (W 3.29742e-05) | 0.01875 ± 0.000133593 (W 3.05336e-05) | 0.047179 ± 0.000425218 (W 0.000136137) | · | 🔵 colmat 2.50× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1 [api-inclusive]` | 0.02045 ± 0.000211069 (W 6.90456e-05) | 0.020489 ± 0.000140275 (W 8.41386e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/23x8`, `full_piv_lu/38x8`, `full_piv_lu/39x16`, `full_piv_lu/39x8`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n23/b1` | 0.00261 ± 2.88675e-05 (W 1.87083e-05) | 0.0026 ± 4.72582e-05 (W 1.81659e-05) | 0.00294 ± 2.08167e-05 (W 2.28035e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n23/b1 [api-inclusive]` | 0.0035 ± 2.08167e-05 (W 4.32435e-05) | 0.0035 ± 6.97639e-05 (W 8.03691e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1` | 0.00421 ± 4.58258e-05 (W 2.16795e-05) | 0.00418 ± 2.88675e-05 (W 2.50998e-05) | 0.00481 ± 9.07377e-05 (W 7.18415e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00527 ± 2.08167e-05 (W 3.41789e-05) | 0.00516 ± 3.78594e-05 (W 3.91152e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n33/b1` | 0.00481 ± 4.09512e-05 (W 3.04007e-05) | 0.00461 ± 5.61278e-05 (W 2.955e-05) | 0.005439 ± 7.55006e-05 (W 5.81653e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n33/b1 [api-inclusive]` | 0.00588 ± 8.66622e-05 (W 6.07141e-05) | 0.00568 ± 2.08167e-05 (W 4.95601e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n34/b1` | 0.00504 ± 5.7735e-06 (W 1.87083e-05) | 0.00501 ± 4.04145e-05 (W 2.28736e-05) | 0.00551 ± 5.7735e-06 (W 3.70837e-05) | · | 🔵 colmat 1.09× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n34/b1 [api-inclusive]` | 0.00615 ± 3.05505e-05 (W 2.81105e-05) | 0.00612 ± 6.02771e-05 (W 3.42053e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n35/b1` | 0.00524 ± 3.51188e-05 (W 2.10523e-05) | 0.00516 ± 4e-05 (W 6.02495e-05) | 0.00592 ± 4.96689e-05 (W 6.35075e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n35/b1 [api-inclusive]` | 0.00637 ± 2.08167e-05 (W 3.02192e-05) | 0.00633 ± 5.52298e-05 (W 4.12335e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n36/b1` | 0.00549 ± 3.52184e-05 (W 3.71376e-05) | 0.00528 ± 4.50925e-05 (W 3.03018e-05) | 0.00615 ± 4.50592e-05 (W 5.70806e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n36/b1 [api-inclusive]` | 0.00651 ± 4.0501e-05 (W 4.60022e-05) | 0.00652 ± 6.245e-05 (W 4.43193e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n37/b1` | 0.00578 ± 1.52753e-05 (W 5.39833e-05) | 0.005649 ± 3.99625e-05 (W 3.71106e-05) | 0.00687 ± 0.000133167 (W 4.34074e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n37/b1 [api-inclusive]` | 0.00692 ± 4.3589e-05 (W 3.68673e-05) | 0.00686 ± 6.95006e-05 (W 4.86847e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n38/b1` | 0.005809 ± 5.87963e-05 (W 4.67354e-05) | 0.00581 ± 7.91854e-05 (W 3.55978e-05) | 0.00667 ± 2.51661e-05 (W 5.77062e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n38/b1 [api-inclusive]` | 0.00709 ± 4.72582e-05 (W 4.23828e-05) | 0.007169 ± 4.95008e-05 (W 5.55266e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n39/b1` | 0.00608 ± 6e-05 (W 2.2742e-05) | 0.006069 ± 4.0129e-05 (W 3.12122e-05) | 0.00737 ± 6.10765e-05 (W 8.51011e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n39/b1 [api-inclusive]` | 0.00721 ± 5e-05 (W 4.53233e-05) | 0.007279 ± 0.000151659 (W 7.4968e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n40/b1` | 0.00605 ± 3.25115e-05 (W 2.45194e-05) | 0.00606 ± 3.00056e-05 (W 3.10838e-05) | 0.00734 ± 1.52753e-05 (W 4.84066e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n40/b1 [api-inclusive]` | 0.00728 ± 6.55744e-05 (W 4.11971e-05) | 0.00728 ± 8.73689e-05 (W 8.2379e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n41/b1` | 0.00683 ± 9.50438e-06 (W 2.15917e-05) | 0.00697 ± 6.55744e-05 (W 4.05611e-05) | 0.008139 ± 4.08697e-05 (W 4.69596e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n41/b1 [api-inclusive]` | 0.00805 ± 2.0502e-05 (W 3.57253e-05) | 0.00804 ± 0.000100583 (W 4.93781e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n42/b1` | 0.00704 ± 3.60555e-05 (W 0.000127758) | 0.00687 ± 8.27063e-05 (W 4.1427e-05) | 0.00809 ± 6.50641e-05 (W 4.49366e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n42/b1 [api-inclusive]` | 0.008439 ± 0.000153646 (W 8.53299e-05) | 0.00827 ± 8.14453e-05 (W 6.92907e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n43/b1` | 0.00734 ± 5.19615e-06 (W 2.40271e-05) | 0.00739 ± 3.51188e-05 (W 3.32746e-05) | 0.00881 ± 3.05505e-05 (W 5.34528e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n43/b1 [api-inclusive]` | 0.00864 ± 6.245e-05 (W 7.29397e-05) | 0.00847 ± 3.25115e-05 (W 8.08468e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n44/b1` | 0.00771 ± 3.05505e-05 (W 2.52052e-05) | 0.00725 ± 5.68624e-05 (W 3.07766e-05) | 0.008839 ± 0.00010065 (W 3.92212e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n44/b1 [api-inclusive]` | 0.00884 ± 6.6335e-05 (W 5.56974e-05) | 0.00865 ± 7.02377e-05 (W 8.41558e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n45/b1` | 0.00813 ± 3.84318e-05 (W 5.08252e-05) | 0.00778 ± 3.21455e-05 (W 6.45074e-05) | 0.009649 ± 5.87963e-05 (W 7.07616e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n45/b1 [api-inclusive]` | 0.00926 ± 2.02567e-05 (W 4.61433e-05) | 0.00914 ± 9.53432e-05 (W 3.74339e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n46/b1` | 0.0082 ± 1.1547e-05 (W 4.1282e-05) | 0.008019 ± 4.99032e-05 (W 3.83953e-05) | 0.009389 ± 0.000105057 (W 3.49457e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n46/b1 [api-inclusive]` | 0.00942 ± 3.4641e-05 (W 3.95626e-05) | 0.00943 ± 6.08276e-05 (W 0.000102324) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n47/b1` | 0.00853 ± 3.60555e-05 (W 2.42322e-05) | 0.00845 ± 3.4641e-05 (W 1.68582e-05) | 0.01008 ± 4.09512e-05 (W 5.87639e-05) | · | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n47/b1 [api-inclusive]` | 0.00973 ± 2.04206e-05 (W 3.15785e-05) | 0.00977 ± 8.96679e-05 (W 0.000108573) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n50/b1` | 0.00929 ± 0.000106927 (W 5.79767e-05) | 0.0096 ± 3.76431e-05 (W 3.31557e-05) | 0.01091 ± 6.65833e-05 (W 5.56444e-05) | · | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n50/b1 [api-inclusive]` | 0.01079 ± 8.02081e-05 (W 6.17916e-05) | 0.011239 ± 4.04145e-05 (W 8.85906e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-1t --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes target --threads 1 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-1t-r1-j10278 --job-id 10278 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-1t/20261231T000449Z-p378.1-516-after-1t-r1-j10278/`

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
  - 1T: min 2959227 kHz, mean 2974309.657 kHz, median 2974205.0 kHz; max 39 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1089 sample(s))
</details>

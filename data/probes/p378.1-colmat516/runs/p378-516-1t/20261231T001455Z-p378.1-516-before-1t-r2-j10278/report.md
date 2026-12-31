# `p378-516-1t` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T00:19:50.537027Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.32%, worst 12.85% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 14 of 306 engine cells exceed 5% and carry `!`; median within-process relative SD 0.71%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/23x8/b1` | 0.00049 ± 1e-05 (W 2.28035e-05) | 0.00067 ± 0 (W 8.94427e-06) | 0.00056 ± 1.52753e-05 (W 2.68328e-05) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/23x8/b1 [api-inclusive]` | 0.00082 ± 3.05505e-05 (W 2.58844e-05) | 0.00106 ± 5.7735e-06 (W 3.70135e-05) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1` | 0.00055 ± 1.52753e-05 (W 1.92354e-05) | 0.00086 ± 1.1547e-05 (W 2.94958e-05) | 0.00065 ± 1.52753e-05 (W 2.58844e-05) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/38x8/b1 [api-inclusive]` | 0.00092 ± 3.60555e-05 (W 1.81439e-05) | 0.00122 ± 1.52753e-05 (W 3.76829e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x16/b1` | 0.00141 ± 1.1547e-05 (W 1.81659e-05) | 0.00224 ± 4.16333e-05 (W 3.63318e-05) | 0.00171 ± 9.50438e-06 (W 7.1624e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/39x16/b1 [api-inclusive]` | 0.0021 ± 1.1547e-05 (W 4.39318e-05) | 0.00289 ± 5.2915e-05 (W 3.98271e-05) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1` | 0.00053 ± 5.7735e-06 (W 2.16795e-05) | 0.00095 ± 3.21455e-05 (W 3.34664e-05) | 0.00062 ± 1e-05 (W 1.73205e-05) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/39x8/b1 [api-inclusive]` | 0.00093 ± 3.17857e-05 (W 2.38998e-05) | 0.00134 ± 4.3589e-05 (W 4.74342e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n23/b1` | 0.0021 ± 6.08276e-06 (W 2.80393e-05) | 0.0024 ± 3.51188e-05 (W 3.63318e-05) | 0.00272 ± 4.04145e-05 (W 4.32342e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n23/b1 [api-inclusive]` | 0.00287 ± 8.32666e-05 (W 5.25852e-05) | 0.0031 ± 1.52753e-05 (W 6.90159e-05) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1` | 0.0036 ± 2.51661e-05 (W 4.13908e-05) | 0.00398 ± 2.46374e-05 (W 1.80887e-05) | 0.004789 ± 1.70392e-05 (W 5.11586e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0045 ± 7.44782e-05 (W 4.32574e-05) | 0.00486 ± 4.58258e-05 (W 3.98146e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n33/b1` | 0.00408 ± 3.05505e-05 (W 5.4037e-05) | 0.004209 ± 4.89932e-05 (W 7.32612e-05) | 0.0054 ± 8.02081e-05 (W 5.28413e-05) | · | 🔵 colmat 1.32× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n33/b1 [api-inclusive]` | 0.00517 ± 1.18462e-05 (W 6.8273e-05) | 0.0053 ± 1e-05 (W 8.9276e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n34/b1` | 0.00447 ± 3.05505e-05 (W 5.63028e-05) | 0.0047 ± 1e-05 (W 3.92326e-05) | 0.00536 ± 3.84318e-05 (W 7.00728e-05) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n34/b1 [api-inclusive]` | 0.00556 ± 2.64575e-05 (W 4.83653e-05) | 0.005819 ± 3.06649e-05 (W 3.67423e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n35/b1` | 0.00479 ± 4.04145e-05 (W 7.4027e-05) | 0.00494 ± 1.1547e-05 (W 2.87958e-05) | 0.00594 ± 3.72872e-05 (W 6.67323e-05) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n35/b1 [api-inclusive]` | 0.00588 ± 4.20357e-05 (W 6.45693e-05) | 0.0061 ± 1e-05 (W 6.24676e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n36/b1` | 0.00473 ± 4.45758e-05 (W 5.54076e-05) | 0.00506 ± 1.1547e-05 (W 4.35109e-05) | 0.00609 ± 3.60555e-05 (W 0.000861982) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` (marginal: spread 0.63 of the difference) | dispatch-dominated (row under 20 us) |
| `lu/n36/b1 [api-inclusive]` | 0.005859 ± 2.95014e-05 (W 6.72176e-05) | 0.006189 ± 4.62637e-05 (W 7.65911e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n37/b1` | 0.00499 ± 4.89932e-05 (W 5.27257e-05) | 0.00532 ± 3.21455e-05 (W 2.10523e-05) | 0.00693 ± 0.000107858 (W 7.94053e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n37/b1 [api-inclusive]` | 0.00607 ± 1.73205e-05 (W 8.64303e-05) | 0.00648 ± 3.21455e-05 (W 8.28142e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n38/b1` | 0.00528 ± 3.06649e-05 (W 4.50355e-05) | 0.005629 ± 3.00056e-05 (W 3.27109e-05) | 0.00693 ± 0.000105832 (W 5.0321e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n38/b1 [api-inclusive]` | 0.00645 ± 3.01164e-05 (W 5.4637e-05) | 0.006799 ± 6.10765e-05 (W 3.27292e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n39/b1` | 0.00533 ± 6.05007e-05 (W 0.000100399) | 0.00575 ± 5.52298e-05 (W 4.66176e-05) | 0.00744 ± 5.80259e-05 (W 6.2716e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n39/b1 [api-inclusive]` | 0.00645 ± 3.05505e-05 (W 9.67326e-05) | 0.00685 ± 5.89661e-05 (W 6.11817e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n40/b1` | 0.00544 ± 2.08167e-05 (W 7.60671e-05) | 0.006 ± 6.08276e-06 (W 5.21076e-05) | 0.00755 ± 8.10987e-05 (W 7.50413e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n40/b1 [api-inclusive]` | 0.00675 ± 2.88675e-05 (W 5.92216e-05) | 0.00723 ± 2.88675e-05 (W 7.8187e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n41/b1` | 0.00624 ± 1.73205e-05 (W 8.64303e-05) | 0.00643 ± 5.50757e-05 (W 3.30787e-05) | 0.00817 ± 4.39356e-05 (W 5.93144e-05) | · | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n41/b1 [api-inclusive]` | 0.0076 ± 0.000115326 (W 8.46245e-05) | 0.007769 ± 4.57202e-05 (W 5.02424e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n42/b1` | 0.006519 ± 3.04467e-05 (W 8.16529e-05) | 0.006739 ± 5.31068e-05 (W 4.17876e-05) | 0.00811 ± 0.000105987 (W 8.8172e-05) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n42/b1 [api-inclusive]` | 0.007849 ± 5.27289e-05 (W 6.86455e-05) | 0.00813 ± 6.35085e-06 (W 5.61266e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n43/b1` | 0.00687 ± 3.751e-05 (W 8.98571e-05) | 0.007059 ± 5.27289e-05 (W 3.86549e-05) | 0.0087 ± 6.9282e-05 (W 6.74181e-05) | · | 🔵 colmat 1.27× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n43/b1 [api-inclusive]` | 0.008149 ± 3.76431e-05 (W 6.25875e-05) | 0.00851 ± 8.7178e-05 (W 9.41233e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n44/b1` | 0.00692 ± 5.03322e-05 (W 8.28324e-05) | 0.007239 ± 5.48361e-05 (W 5.77598e-05) | 0.00884 ± 6.245e-05 (W 4.06473e-05) | · | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n44/b1 [api-inclusive]` | 0.00833 ± 2.95014e-05 (W 7.92414e-05) | 0.00872 ± 2.3388e-05 (W 7.18832e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n45/b1` | 0.00716 ± 9.29157e-05 (W 6.494e-05) | 0.00741 ± 5.68624e-05 (W 3.31994e-05) | 0.00979 ± 0.000113315 (W 6.33664e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n45/b1 [api-inclusive]` | 0.00863 ± 2.08167e-05 (W 0.000133706) | 0.00893 ± 4.39356e-05 (W 5.79155e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n46/b1` | 0.007329 ± 2.09841e-05 (W 7.43458e-05) | 0.00769 ± 0.000181934 (W 4.58716e-05) | 0.009359 ± 2.51064e-05 (W 4.73001e-05) | · | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n46/b1 [api-inclusive]` | 0.008679 ± 7.08543e-05 (W 6.40726e-05) | 0.009249 ± 6.61085e-05 (W 9.96353e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n47/b1` | 0.00752 ± 5.0797e-05 (W 7.25479e-05) | 0.0078 ± 1.52753e-05 (W 3.8304e-05) | 0.01007 ± 0.000114893 (W 0.000107403) | · | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n47/b1 [api-inclusive]` | 0.008979 ± 4.32474e-05 (W 8.86014e-05) | 0.00935 ± 5.05008e-05 (W 6.79801e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n50/b1` | 0.00862 ± 3.4356e-05 (W 7.13246e-05) | 0.00913 ± 7e-05 (W 9.78121e-05) | 0.01113 ± 7.57188e-05 (W 6.40804e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n50/b1 [api-inclusive]` | 0.010199 ± 4.38216e-05 (W 0.000125902) | 0.010999 ± 8.63153e-05 (W 0.000111307) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/23x8/b1` | 0.00099 ± 4.04145e-05 (W 2.54951e-05) | 0.00075 ± 0 (W 2.48636e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/23x8/b1 [api-inclusive]` | 0.001569 ± 4.7085e-05 (W 4.96991e-05) | 0.00128 ± 5.7735e-06 (W 2.48998e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1` | 0.00115 ± 1.1547e-05 (W 3.64692e-05) | 0.00092 ± 9.86577e-05 (W 2.28035e-05) | - | 🔴 colmat 1.25× slower than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/38x8/b1 [api-inclusive]` | 0.00178 ± 2.08167e-05 (W 2.88097e-05) | 0.00154 ± 9.07377e-05 (W 2.94958e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1` | 0.00319 ± 0.000226053 (W 3.03018e-05) | 0.00255 ± 3.21455e-05 (W 2.04939e-05) | - | 🔴 colmat 1.25× slower than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x16/b1 [api-inclusive]` | 0.00393 ± 2.51661e-05 (W 3.36155e-05) | 0.00337 ± 4.04145e-05 (W 4.94186e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1` | 0.00119 ± 0 (W 2.77489e-05) | 0.00092 ± 1.1547e-05 (W 1.92354e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/39x8/b1 [api-inclusive]` | 0.00184 ± 4.58258e-05 (W 2.73861e-05) | 0.00152 ± 1e-05 (W 3.39116e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1` | 0.004189 ± 4.41626e-05 (W 2.8674e-05) | 0.00379 ± 2.51661e-05 (W 1.91364e-05) | 0.005939 ± 4.95681e-05 (W 2.79142e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n23/b1 [api-inclusive]` | 0.00506 ± 5.61278e-05 (W 4.43193e-05) | 0.00463 ± 5.85947e-05 (W 2.76622e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1` | 0.00651 ± 0.000122882 (W 4.43419e-05) | 0.005999 ± 7.35323e-05 (W 0.00138738) | 0.014379 ± 0.000165227 (W 2.25233e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00744 ± 7.2111e-05 (W 2.94992e-05) | 0.00687 ± 5.50757e-05 (W 6.9118e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1` | 0.008239 ± 3.5171e-05 (W 3.35887e-05) | 0.0078 ± 6.28517e-05 (W 1.02567e-05) | 0.015249 ± 0.000245514 (W 4.42301e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.85× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n33/b1 [api-inclusive]` | 0.00926 ± 9.50438e-06 (W 6.72845e-05) | 0.009019 ± 9.70069e-05 (W 7.49753e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1` | 0.00861 ± 8.96289e-05 (W 2.94483e-05) | 0.00816 ± 2.64575e-05 (W 2.32207e-05) | 0.0166 ± 9.96845e-05 (W 3.98158e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n34/b1 [api-inclusive]` | 0.00965 ± 8.32666e-05 (W 4.41169e-05) | 0.009339 ± 2.0664e-05 (W 8.85449e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1` | 0.00938 ± 5.03322e-05 (W 4.08069e-05) | 0.00875 ± 8.5049e-05 (W 3.29575e-05) | 0.018189 ± 0.000115803 (W 0.000730095) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n35/b1 [api-inclusive]` | 0.01041 ± 0.000238761 (W 4.24064e-05) | 0.00998 ± 8.18535e-05 (W 8.90747e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1` | 0.00831 ± 1.52753e-05 (W 4.42289e-05) | 0.00768 ± 0.000228692 (W 3.16907e-05) | 0.019579 ± 0.000143643 (W 4.57635e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 2.36× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n36/b1 [api-inclusive]` | 0.00928 ± 3.21455e-05 (W 5.59035e-05) | 0.008759 ± 0.000196554 (W 7.33771e-05) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1` | 0.01038 ± 4.78226e-05 (W 4.3992e-05) | 0.00985 ± 6.5041e-05 (W 2.19613e-05) | 0.020909 ± 0.000126808 (W 7.26581e-05) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n37/b1 [api-inclusive]` | 0.011439 ± 4.59021e-05 (W 4.74268e-05) | 0.011129 ± 0.000214593 (W 6.84273e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1` | 0.010719 ± 2.0664e-05 (W 3.5865e-05) | 0.01021 ± 4.16333e-05 (W 2.08878e-05) | 0.022169 ± 0.000168622 (W 0.000116731) | · | 🔵 colmat 2.07× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n38/b1 [api-inclusive]` | 0.01185 ± 0.000132288 (W 4.4624e-05) | 0.01165 ± 9.76746e-05 (W 6.77591e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1` | 0.0115 ± 7.80833e-05 (W 3.37535e-05) | 0.010889 ± 0.000160614 (W 1.95013e-05) | 0.024049 ± 0.000112117 (W 4.95399e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n39/b1 [api-inclusive]` | 0.012559 ± 0.000138673 (W 5.04411e-05) | 0.01231 ± 8.08723e-05 (W 6.03598e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1` | 0.010169 ± 5.32948e-05 (W 2.93462e-05) | 0.00943 ± 3.72872e-05 (W 2.69481e-05) | 0.025899 ± 7.05715e-05 (W 3.67178e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 2.55× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n40/b1 [api-inclusive]` | 0.01127 ± 0.000113578 (W 6.80169e-05) | 0.01055 ± 0.000179536 (W 5.64739e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1` | 0.01261 ± 2.0664e-05 (W 2.82188e-05) | 0.0121 ± 0.000226378 (W 2.14079e-05) | 0.027619 ± 0.000238607 (W 4.96991e-05) | · | 🔵 colmat 2.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n41/b1 [api-inclusive]` | 0.013779 ± 7.02377e-05 (W 5.63054e-05) | 0.01348 ± 8.84892e-05 (W 7.05074e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1` | 0.013199 ± 8.0829e-05 (W 3.59486e-05) | 0.01257 ± 0.000195722 (W 5.75526e-05) | 0.0294 ± 2.09841e-05 (W 5.89915e-05) | · | 🔵 colmat 2.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n42/b1 [api-inclusive]` | 0.0144 ± 4.90951e-05 (W 8.84607e-05) | 0.01417 ± 0.00015 (W 8.49959e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1` | 0.013819 ± 0.00024023 (W 4.81487e-05) | 0.013389 ± 0.000284148 (W 1.89789e-05) | 0.031279 ± 0.000121655 (W 5.26308e-05) | · | 🔵 colmat 2.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n43/b1 [api-inclusive]` | 0.015189 ± 0.00012079 (W 4.23356e-05) | 0.014699 ± 2.12211e-05 (W 4.05376e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1` | 0.01252 ± 0.000175215 (W 4.48475e-05) | 0.011779 ± 2.00083e-05 (W 1.84472e-05) | 0.033869 ± 2.88675e-05 (W 4.5607e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.71× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n44/b1 [api-inclusive]` | 0.01359 ± 8.68159e-05 (W 5.97771e-05) | 0.01288 ± 0.000167661 (W 4.886e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1` | 0.015219 ± 4.50925e-05 (W 5.38637e-05) | 0.014749 ± 0.00012356 (W 3.46309e-05) | 0.035879 ± 9.29157e-05 (W 4.01024e-05) | · | 🔵 colmat 2.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n45/b1 [api-inclusive]` | 0.016529 ± 6.02246e-05 (W 0.000106753) | 0.016189 ± 7.60723e-05 (W 6.55995e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1` | 0.01582 ± 3.61985e-05 (W 6.50254e-05) | 0.015599 ± 0.000375509 (W 2.57934e-05) | 0.037749 ± 0.00058 (W 0.000861034) | · | 🔵 colmat 2.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n46/b1 [api-inclusive]` | 0.01725 ± 0.000196554 (W 8.29596e-05) | 0.016919 ± 0.000113315 (W 9.97762e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1` | 0.01668 ± 1.1547e-05 (W 5.56624e-05) | 0.016309 ± 7.84241e-05 (W 3.89012e-05) | 0.040409 ± 5.34821e-05 (W 0.00023421) | · | 🔵 colmat 2.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n47/b1 [api-inclusive]` | 0.018099 ± 0.000178429 (W 6.51713e-05) | 0.01782 ± 5.52298e-05 (W 7.94814e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1` | 0.018459 ± 0.000174738 (W 6.72183e-05) | 0.018539 ± 0.000234458 (W 2.20295e-05) | 0.047489 ± 0.000173494 (W 0.000271117) | · | 🔵 colmat 2.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n50/b1 [api-inclusive]` | 0.02004 ± 0.000305942 (W 7.88879e-05) | 0.020539 ± 0.000287918 (W 9.31032e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/23x8`, `full_piv_lu/38x8`, `full_piv_lu/39x16`, `full_piv_lu/39x8`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, target

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n23/b1` | 0.00261 ± 2.64575e-05 (W 2.34521e-05) | 0.002669 ± 5.50757e-06 (W 2.60998e-05) | 0.00294 ± 2.51661e-05 (W 4.01273e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n23/b1 [api-inclusive]` | 0.00349 ± 5.03322e-05 (W 2.64991e-05) | 0.00346 ± 1.73205e-05 (W 3.34993e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1` | 0.00416 ± 3.9879e-05 (W 3.49457e-05) | 0.00424 ± 4.16333e-05 (W 1.34164e-05) | 0.00484 ± 8.14453e-05 (W 3.59472e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00515 ± 1e-05 (W 3.4641e-05) | 0.005219 ± 4.51331e-05 (W 7.40351e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n33/b1` | 0.00483 ± 1.18462e-05 (W 1.50732e-05) | 0.00464 ± 5.7735e-06 (W 1.81659e-05) | 0.00537 ± 8.3865e-05 (W 4.96508e-05) | · | 🔵 colmat 1.11× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n33/b1 [api-inclusive]` | 0.00595 ± 5.2915e-05 (W 3.3124e-05) | 0.00574 ± 1.18462e-05 (W 6.68521e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n34/b1` | 0.00512 ± 3.51188e-05 (W 2.97691e-05) | 0.00503 ± 1.73205e-05 (W 3.50029e-05) | 0.00553 ± 5e-05 (W 3.88999e-05) | · | 🔵 colmat 1.08× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n34/b1 [api-inclusive]` | 0.00624 ± 3.56417e-05 (W 3.81077e-05) | 0.00622 ± 4.20357e-05 (W 7.15066e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n35/b1` | 0.00529 ± 3.50761e-05 (W 2.20952e-05) | 0.00529 ± 2.88675e-05 (W 2.41909e-05) | 0.005969 ± 4.74377e-05 (W 5.61177e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n35/b1 [api-inclusive]` | 0.00638 ± 2.64575e-05 (W 7.08675e-05) | 0.00641 ± 3.51188e-05 (W 8.52713e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n36/b1` | 0.0054 ± 5.7735e-06 (W 4.94975e-05) | 0.005379 ± 1.53948e-05 (W 2.87785e-05) | 0.006179 ± 2.3094e-05 (W 4.15476e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n36/b1 [api-inclusive]` | 0.00651 ± 2.95014e-05 (W 3.1148e-05) | 0.00654 ± 6.97639e-05 (W 3.6677e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n37/b1` | 0.005669 ± 3.80832e-05 (W 3.67178e-05) | 0.005689 ± 1.53948e-05 (W 0.00140811) | 0.00694 ± 6.07481e-05 (W 3.27292e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n37/b1 [api-inclusive]` | 0.00682 ± 8.11193e-05 (W 3.17364e-05) | 0.00685 ± 4.33628e-05 (W 6.02594e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n38/b1` | 0.00582 ± 2.3094e-05 (W 3.49285e-05) | 0.005899 ± 3.84318e-05 (W 2.4025e-05) | 0.00673 ± 5.50757e-05 (W 4.41837e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n38/b1 [api-inclusive]` | 0.007 ± 4.58258e-05 (W 3.1372e-05) | 0.007179 ± 1.12694e-05 (W 3.12298e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n39/b1` | 0.00597 ± 2.08167e-05 (W 4.28159e-05) | 0.00618 ± 6.02771e-05 (W 3.08901e-05) | 0.0074 ± 4.64794e-05 (W 3.76736e-05) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n39/b1 [api-inclusive]` | 0.00718 ± 2.08167e-05 (W 2.90207e-05) | 0.00745 ± 6.20511e-05 (W 7.43317e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n40/b1` | 0.006009 ± 9.50438e-06 (W 3.56959e-05) | 0.006139 ± 5.04017e-05 (W 3.15785e-05) | 0.007359 ± 2.0664e-05 (W 3.27292e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n40/b1 [api-inclusive]` | 0.007209 ± 4.38216e-05 (W 3.50756e-05) | 0.007349 ± 1.53948e-05 (W 6.99729e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n41/b1` | 0.00697 ± 5.2915e-05 (W 3.36036e-05) | 0.00708 ± 5.50757e-05 (W 1.14018e-05) | 0.00826 ± 9.49228e-05 (W 3.56959e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n41/b1 [api-inclusive]` | 0.0082 ± 4.53909e-05 (W 4.69808e-05) | 0.00815 ± 5.1449e-05 (W 5.86029e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n42/b1` | 0.00712 ± 5.50757e-05 (W 4.89612e-05) | 0.007039 ± 4.04145e-05 (W 2.58128e-05) | 0.00806 ± 8.99463e-05 (W 5.43985e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n42/b1 [api-inclusive]` | 0.008419 ± 1.51767e-05 (W 4.26169e-05) | 0.00835 ± 5.7735e-07 (W 4.56202e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n43/b1` | 0.00738 ± 2.13776e-05 (W 5.63578e-05) | 0.00758 ± 7.20208e-05 (W 2.80589e-05) | 0.008849 ± 4.74377e-05 (W 3.80697e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n43/b1 [api-inclusive]` | 0.008759 ± 1.53948e-05 (W 4.81799e-05) | 0.00872 ± 8e-05 (W 8.28987e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n44/b1` | 0.00781 ± 5.1316e-05 (W 2.98714e-05) | 0.007249 ± 9.46942e-05 (W 2.89344e-05) | 0.00876 ± 6.48614e-05 (W 5.82769e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n44/b1 [api-inclusive]` | 0.00892 ± 7.0946e-05 (W 3.5457e-05) | 0.008789 ± 6.22923e-05 (W 4.89316e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n45/b1` | 0.0081 ± 3.05505e-05 (W 4.72673e-05) | 0.00796 ± 1.53948e-05 (W 4.15235e-05) | 0.00973 ± 1.52753e-05 (W 4.7373e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n45/b1 [api-inclusive]` | 0.009319 ± 2.82902e-05 (W 0.000149226) | 0.00929 ± 6.45781e-05 (W 7.63033e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n46/b1` | 0.00825 ± 3.05505e-05 (W 4.7172e-05) | 0.00813 ± 5.68624e-05 (W 2.50839e-05) | 0.00939 ± 2.64575e-05 (W 5.05688e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n46/b1 [api-inclusive]` | 0.009509 ± 2.04206e-05 (W 8.73344e-05) | 0.00964 ± 4.41626e-05 (W 7.36974e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n47/b1` | 0.00857 ± 0.000187172 (W 3.95639e-05) | 0.00864 ± 1.1547e-05 (W 3.76736e-05) | 0.010159 ± 3.80832e-05 (W 4.56103e-05) | · | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n47/b1 [api-inclusive]` | 0.00978 ± 5e-05 (W 7.16464e-05) | 0.00995 ± 4.99032e-05 (W 4.89724e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n50/b1` | 0.009509 ± 4.98029e-05 (W 2.96193e-05) | 0.00976 ± 4.3589e-05 (W 3.2345e-05) | 0.010889 ± 0.000121327 (W 6.13042e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n50/b1 [api-inclusive]` | 0.01105 ± 2.82902e-05 (W 3.46598e-05) | 0.01127 ± 5.08953e-05 (W 5.37801e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-1t --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes target --threads 1 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-1t-r2-j10278 --job-id 10278 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-1t/20261231T001455Z-p378.1-516-before-1t-r2-j10278/`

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
  - 1T: min 2963261 kHz, mean 2975140.392 kHz, median 2974950.0 kHz; max 36.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1088 sample(s))
</details>

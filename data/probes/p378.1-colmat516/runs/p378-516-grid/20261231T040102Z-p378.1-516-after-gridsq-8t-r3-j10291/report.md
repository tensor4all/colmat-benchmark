# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T04:11:45.778871Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.95%, worst 31.13% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 22 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.60%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049818 ± 0.000315013 (W 0.000258568) | 0.069808 ± 0.00080575 (W 0.000637236) | 0.078597 ± 0.000367723 (W 0.000167067) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.056348 ± 9.60902e-05 (W 0.000333593) | 0.078117 ± 0.000550288 (W 0.000517288) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.175545 ± 0.000595189 (W 0.0012185) | 0.385847 ± 0.0159842 (W 0.0180371) | 0.214983 ± 0.0010151 (W 0.00163382) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.370518 ± 0.00229502 (W 0.00374175) | 0.396947 ± 0.00554726 (W 0.0136608) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00356 ± 4.93288e-05 (W 6.41872e-05) | 0.00392 ± 1.1547e-05 (W 3.50599e-05) | 0.00484 ± 3.84318e-05 (W 8.4854e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00463 ± 3.66106e-05 (W 7.26443e-05) | 0.00482 ± 4.16333e-05 (W 2.94992e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.646449 ± 0.00211714 (W 0.00271671) | 1.77937 ± 0.0277551 (W 0.0327804) | 0.836324 ± 0.001592 (W 0.00519886) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.42701 ± 0.00375109 (W 0.0035661) | 1.85986 ± 0.0282226 (W 0.0397855) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01401 ± 0.000196588 (W 0.000122316) | 0.016169 ± 0.000193822 (W 0.000181332) | 0.01838 ± 0.000124231 (W 0.000118107) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016379 ± 3.21455e-05 (W 8.8878e-05) | 0.019259 ± 0.000124231 (W 0.000223918) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027079 ± 0.000155027 (W 0.000201792) | 0.037759 ± 0.000106927 (W 0.00025206) | 0.040639 ± 2.08167e-05 (W 0.000126366) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031899 ± 0.00015308 (W 0.000198167) | 0.047759 ± 0.000150444 (W 0.00156389) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.191064 ± 0.0101713 (W 0.00133796) | 0.200474 ± 0.000785131 (W 0.00124378) | 0.898011 ± 0.0042615 (W 0.00285365) | · | 🔵 colmat 4.70× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.214373 ± 0.00089131 (W 0.00104042) | 0.190234 ± 0.000911501 (W 0.000992788) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.700897 ± 0.0060551 (W 0.00230353) | 1.85906 ± 0.0167931 (W 0.00537649) | 9.64255 ± 0.00910347 (W 0.00757543) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 13.76× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.853013 ± 0.0055842 (W 0.00183537) | 1.7386 ± 0.00260635 (W 0.00432011) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00649 ± 3.9879e-05 (W 2.64424e-05) | 0.00592 ± 0.000222785 (W 7.00942e-05) | 0.014279 ± 3.40637e-05 (W 4.21343e-05) | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.70 of the difference) | 🔵 colmat 2.20× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00747 ± 1.73205e-05 (W 6.54164e-05) | 0.00694 ± 4.3589e-05 (W 0.00010319) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.47798 ± 0.025917 (W 0.00666742) | 9.70111 ± 0.0139473 (W 0.00995502) | 281.638 ± 1.06606 (W 0.0900138) | 🔵 colmat 3.91× faster than `faer` | 🔵 colmat 113.66× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.09498 ± 0.0113285 (W 0.00291719) | 9.38215 ± 0.0376781 (W 0.0165964) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029479 ± 0.000314802 (W 6.49615e-05) | 0.028449 ± 0.000242143 (W 0.00010139) | 0.095837 ± 0.000241109 (W 0.000576235) | · | 🔵 colmat 3.25× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031639 ± 0.000115036 (W 7.4027e-05) | 0.030079 ± 0.00033828 (W 0.000188229) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100267 ± 0.000486929 (W 0.000380321) | 0.084987 ± 0.000268576 (W 0.00013014) | 0.309251 ± 0.000934897 (W 0.00114552) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 3.08× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.111597 ± 0.00119819 (W 0.00104054) | 0.087568 ± 0.000300067 (W 0.00150925) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051729 ± 0.000147751 (W 0.000279251) | 0.067638 ± 0.000488774 (W 0.00031905) | 0.088468 ± 0.000760954 (W 0.00162696) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057378 ± 0.000362905 (W 0.000258564) | 0.074428 ± 0.000404508 (W 0.000497766) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.165415 ± 0.000674487 (W 0.00100516) | 0.31353 ± 0.00268353 (W 0.014673) | 0.232872 ± 0.00119721 (W 0.00179756) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.198344 ± 0.000825088 (W 0.00184346) | 0.372678 ± 0.0128141 (W 0.0159814) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00441 ± 3.60555e-05 (W 3e-05) | 0.00424 ± 1.52753e-05 (W 2.60998e-05) | 0.00482 ± 5.80259e-05 (W 4.08191e-05) | · | 🔵 colmat 1.09× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00543 ± 7.81025e-05 (W 6.37275e-05) | 0.005139 ± 0.000104245 (W 6.94982e-05) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.599851 ± 0.000681934 (W 0.00183585) | 1.45489 ± 0.0163713 (W 0.0496112) | 0.832464 ± 0.0010551 (W 0.00486284) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 0.730827 ± 0.00258183 (W 0.00240715) | 1.61461 ± 0.0162904 (W 0.0565946) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.015069 ± 5.19615e-05 (W 8.53305e-05) | 0.01644 ± 0.000104739 (W 0.000234864) | 0.017839 ± 0.000157259 (W 3.95259e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017339 ± 0.000149901 (W 0.000104973) | 0.019209 ± 0.000140475 (W 0.000289755) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029189 ± 0.000190875 (W 0.000196036) | 0.036009 ± 0.00017 (W 0.000204499) | 0.040629 ± 0.000153731 (W 9.40223e-05) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.034019 ± 6.65833e-05 (W 0.000232809) | 0.045788 ± 0.00020502 (W 0.00143875) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077237 ± 0.00139507 (W 0.00104965) | 0.178084 ± 0.0018152 (W 0.00180503) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.069848 ± 7.2111e-05 (W 0.000331441) | 0.091147 ± 0.000574143 (W 0.00162353) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.191404 ± 0.00133989 (W 0.0016275) | 1.52726 ± 0.001404 (W 0.0217452) | - | 🔵 colmat 7.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.423407 ± 0.00234769 (W 0.00413211) | 0.496824 ± 0.0284925 (W 0.00709931) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00456 ± 5.25389e-05 (W 4.54973e-05) | 0.005189 ± 3.76431e-05 (W 4.00899e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00566 ± 1.52753e-05 (W 9.69856e-05) | 0.0049 ± 4.16333e-05 (W 6.76919e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.742527 ± 0.00186202 (W 0.00232737) | 8.51884 ± 0.0279662 (W 0.135735) | - | 🔵 colmat 11.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.65845 ± 0.0492972 (W 0.0125867) | 3.92366 ± 0.0402081 (W 0.0373598) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.01727 ± 8.55005e-05 (W 0.000270186) | 0.023899 ± 0.000306649 (W 0.000152132) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01977 ± 0.000100947 (W 0.000133455) | 0.019789 ± 0.000325991 (W 0.000169635) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042788 ± 0.000525624 (W 0.000590982) | 0.058768 ± 0.000361829 (W 0.000352458) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040239 ± 0.000245153 (W 0.00012305) | 0.049038 ± 0.000104644 (W 0.000647873) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.186414 ± 0.00218875 (W 0.001762) | 0.204613 ± 0.000248261 (W 0.000588709) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.230822 ± 0.00137461 (W 0.000900011) | 0.205383 ± 0.000401232 (W 0.0013984) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.720306 ± 0.00225185 (W 0.00220361) | 2.05666 ± 0.00439883 (W 0.00329722) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.908892 ± 0.00411007 (W 0.00412526) | 1.83501 ± 0.0191752 (W 0.00647801) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006809 ± 4.52806e-05 (W 3.05827e-05) | 0.00597 ± 3e-05 (W 3.31089e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00856 ± 3.05505e-05 (W 6.04252e-05) | 0.007079 ± 3.50761e-05 (W 8.74197e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.38194 ± 0.00405978 (W 0.00322092) | 11.5384 ± 0.0130417 (W 0.0131053) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.35047 ± 0.00774572 (W 0.0158858) | 11.346 ± 0.841169 (W 0.0277989) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.030439 ± 0.000332466 (W 0.000751765) | 0.028749 ± 5.85947e-05 (W 7.01085e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035879 ± 0.000181475 (W 7.94431e-05) | 0.031039 ± 0.000265141 (W 0.000232099) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100217 ± 0.000485695 (W 0.000436497) | 0.085297 ± 7.86787e-05 (W 8.11431e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.119296 ± 0.000610825 (W 0.00119069) | 0.088847 ± 5.50757e-05 (W 0.00153603) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.060968 ± 0.000612726 (W 0.000666086) | 0.141745 ± 0.000160998 (W 0.00079809) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071148 ± 0.00021 (W 0.000560039) | 0.090167 ± 0.000670622 (W 0.000774761) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.196654 ± 0.000578389 (W 0.00226404) | 1.11125 ± 0.0104103 (W 0.0183576) | - | 🔵 colmat 5.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.252632 ± 0.000975038 (W 0.00166528) | 0.462616 ± 0.0144007 (W 0.0136614) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00484 ± 4.3589e-05 (W 3.37817e-05) | 0.005579 ± 2.00083e-05 (W 6.15159e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00669 ± 1.58219e-05 (W 4.25699e-05) | 0.00539 ± 4.7648e-05 (W 9.27912e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.687659 ± 0.00098307 (W 0.00200692) | 7.17371 ± 0.0488577 (W 0.07799) | - | 🔵 colmat 10.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.93754 ± 0.00304196 (W 0.00148622) | 3.61445 ± 0.0100899 (W 0.0445924) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.017099 ± 0.00036652 (W 0.00031281) | 0.024769 ± 0.000104083 (W 0.000173003) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021659 ± 8.08723e-05 (W 6.11825e-05) | 0.01984 ± 5.52298e-05 (W 0.000159888) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034169 ± 0.000515396 (W 0.000368702) | 0.055728 ± 0.000332916 (W 0.000269073) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042408 ± 0.000340392 (W 0.000103943) | 0.046998 ± 8.13654e-05 (W 0.00159846) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.107157 ± 0.000287664 (W 0.000401442) | 0.138396 ± 0.000337313 (W 0.000854073) | 0.122697 ± 0.000499717 (W 0.00130938) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.200613 ± 0.00067951 (W 0.00156485) | 0.150175 ± 0.000189297 (W 0.000417422) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.392048 ± 0.00132593 (W 0.00124209) | 0.694528 ± 0.00372201 (W 0.010229) | 0.445776 ± 0.00506639 (W 0.00195298) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.796665 ± 0.0119094 (W 0.00316596) | 0.749546 ± 0.00774806 (W 0.00951545) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.008559 ± 3.00056e-05 (W 3.22211e-05) | 0.00636 ± 2.6839e-05 (W 4.0289e-05) | 0.00677 ± 4.3589e-05 (W 7.13947e-05) | 🔴 colmat 1.35× slower than `faer` | 🔴 colmat 1.26× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01 ± 3.25115e-05 (W 5.21373e-05) | 0.007569 ± 2.82902e-05 (W 6.32708e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.44787 ± 0.00280501 (W 0.00862881) | 2.44411 ± 0.00208567 (W 0.020778) | 1.37185 ± 0.00961868 (W 0.00564265) | 🔵 colmat 1.69× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 2.9818 ± 0.00787407 (W 0.00335659) | 2.63953 ± 0.00474733 (W 0.0234861) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.031789 ± 0.000123423 (W 0.000140641) | 0.02632 ± 0.000177764 (W 7.41303e-05) | 0.029849 ± 6.55744e-05 (W 8.21584e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `lu/n64/b1 [api-inclusive]` | 0.035459 ± 0.000193132 (W 0.000376929) | 0.029479 ± 5.68624e-05 (W 5.54076e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061928 ± 0.000408085 (W 0.000376032) | 0.069157 ± 7.50355e-05 (W 0.000869269) | 0.076838 ± 0.000121244 (W 0.000103205) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.111667 ± 0.000955226 (W 0.00109836) | 0.075847 ± 0.000633475 (W 0.0011799) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.282061 ± 0.00607635 (W 0.00142159) | 0.482954 ± 0.00349677 (W 0.00370586) | 13.7421 ± 0.00681136 (W 0.0180213) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 48.72× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.359679 ± 0.0033625 (W 0.00168536) | 0.485455 ± 0.00115397 (W 0.00398952) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.94762 ± 0.00178292 (W 0.00107043) | 3.86577 ± 0.0312662 (W 0.0111638) | 109.728 ± 0.308133 (W 0.0506785) | 🔵 colmat 4.08× faster than `faer` | 🔵 colmat 115.79× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.33071 ± 0.012023 (W 0.00688716) | 3.87382 ± 0.0125337 (W 0.00685126) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01028 ± 3.82143e-05 (W 5.18671e-05) | 0.00922 ± 2.51661e-05 (W 5.36116e-05) | 0.080828 ± 0.00021133 (W 5.35192e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 7.86× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011829 ± 0.000117886 (W 0.000117483) | 0.01043 ± 5.68624e-05 (W 7.00514e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.14773 ± 0.00878315 (W 0.0131692) | 15.5811 ± 0.314707 (W 0.0155085) | 901.551 ± 1.9751 (W 1.44524) | 🔵 colmat 3.76× faster than `faer` | 🔵 colmat 217.36× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.52569 ± 0.0174588 (W 0.00856421) | 14.641 ± 0.0309983 (W 0.01127) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.067888 ± 0.00037581 (W 0.000299159) | 0.056378 ± 0.000236348 (W 0.000224912) | 1.67629 ± 0.00109567 (W 0.00231202) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 24.69× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.072048 ± 0.000164348 (W 0.000381742) | 0.058899 ± 0.000324464 (W 0.00013476) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.170795 ± 0.00171083 (W 0.000981721) | 0.170255 ± 0.000219864 (W 0.00214558) | 5.71523 ± 0.00344075 (W 0.00407949) | · | 🔵 colmat 33.46× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.215863 ± 0.00202609 (W 0.00213085) | 0.173125 ± 8.13654e-05 (W 0.000668213) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.104887 ± 0.000532666 (W 0.000418998) | 0.129496 ± 0.000752684 (W 0.000267862) | 0.121906 ± 0.000316596 (W 0.00117151) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.197494 ± 0.00374128 (W 0.00129215) | 0.143655 ± 0.000866301 (W 0.000792257) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.374028 ± 0.00198461 (W 0.00182528) | 0.602131 ± 0.0095344 (W 0.00812243) | 0.428207 ± 0.00132555 (W 0.00253176) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.791815 ± 0.00157667 (W 0.00330412) | 0.65692 ± 0.00475034 (W 0.00417851) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00937 ± 8.56757e-05 (W 7.18491e-05) | 0.00691 ± 2.51661e-05 (W 1.51063e-05) | 0.007649 ± 3.51188e-05 (W 3.20656e-05) | 🔴 colmat 1.36× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01078 ± 3.21455e-05 (W 7.34384e-05) | 0.008259 ± 1.51767e-05 (W 8.33505e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.40926 ± 0.0016485 (W 0.00278147) | 2.30166 ± 0.0106408 (W 0.0243449) | 1.36104 ± 0.00213317 (W 0.00372454) | 🔵 colmat 1.63× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.91835 ± 0.0166031 (W 0.00357497) | 2.46499 ± 0.0175155 (W 0.017626) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032949 ± 0.000285715 (W 0.000165015) | 0.027889 ± 1e-05 (W 3.50714e-05) | 0.032549 ± 0.000104403 (W 7.36206e-05) | 🔴 colmat 1.18× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035939 ± 0.000231805 (W 0.000226725) | 0.030679 ± 7.81025e-05 (W 4.84768e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062758 ± 0.000335012 (W 0.000213939) | 0.072268 ± 0.000179258 (W 0.00085519) | 0.082017 ± 0.000138924 (W 0.000123812) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.069957 ± 0.000313938 (W 0.000279613) | 0.078107 ± 0.000424158 (W 0.000413884) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.133486 ± 0.00031225 (W 0.00122471) | 0.360298 ± 0.00168006 (W 0.00216544) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.215553 ± 0.00149468 (W 0.00169282) | 0.170655 ± 0.00140194 (W 0.00134152) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.433587 ± 0.00264371 (W 0.00262155) | 2.7231 ± 0.026619 (W 0.00768465) | - | 🔵 colmat 6.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.863622 ± 0.00356418 (W 0.00230326) | 1.01941 ± 0.0995377 (W 0.00794596) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.009479 ± 4.03361e-05 (W 6.71662e-05) | 0.00702 ± 0.000132035 (W 2.31128e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.011149 ± 7.54983e-05 (W 7.19944e-05) | 0.00752 ± 5.19615e-05 (W 9.11493e-05) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.57545 ± 0.0024763 (W 0.00397646) | 9.18414 ± 0.0132219 (W 0.123698) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.27935 ± 0.0248971 (W 0.00590674) | 4.48216 ± 0.0145238 (W 0.0172752) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.037558 ± 0.000511215 (W 0.00032979) | 0.032069 ± 1.52753e-05 (W 9.23038e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038839 ± 0.000166233 (W 0.000144662) | 0.030609 ± 9.86577e-05 (W 0.000106395) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.082358 ± 0.000407358 (W 0.000559045) | 0.079507 ± 0.000566745 (W 0.000340723) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119516 ± 0.000613379 (W 0.00101702) | 0.078428 ± 0.000234159 (W 0.000278791) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.270511 ± 0.00218893 (W 0.000940699) | 0.521464 ± 0.00483252 (W 0.00408683) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.376888 ± 0.00239436 (W 0.00224003) | 0.506224 ± 0.00188364 (W 0.00308664) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.975739 ± 0.00252827 (W 0.00223522) | 4.22855 ± 0.02704 (W 0.00623237) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.38978 ± 0.00523861 (W 0.00383792) | 4.09963 ± 0.00774723 (W 0.00404703) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.009949 ± 7.22519e-05 (W 3.38851e-05) | 0.00921 ± 2.02567e-05 (W 4.1907e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.012899 ± 2.60832e-05 (W 6.61158e-05) | 0.01037 ± 6.9282e-05 (W 9.07651e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.11778 ± 0.0078866 (W 0.0114169) | 17.1146 ± 0.0817767 (W 0.0130533) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.80318 ± 0.011474 (W 0.013059) | 16.6463 ± 0.679501 (W 0.021576) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.066718 ± 0.000280951 (W 0.000268365) | 0.056548 ± 5.7735e-05 (W 0.000265568) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076988 ± 0.000270512 (W 0.00024679) | 0.060388 ± 8.96289e-05 (W 0.000220749) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.167015 ± 0.00153307 (W 0.00131212) | 0.170414 ± 0.000455709 (W 0.000964565) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.226842 ± 0.000756486 (W 0.00111949) | 0.174904 ± 0.000325628 (W 0.00103427) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.110707 ± 0.00064181 (W 0.000366953) | 0.243493 ± 0.0007498 (W 0.00235163) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.136166 ± 0.000274895 (W 0.000649025) | 0.165215 ± 0.0010929 (W 0.00133341) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.421897 ± 0.00143035 (W 0.00136116) | 2.11016 ± 0.00312483 (W 0.013333) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.509054 ± 0.00339694 (W 0.00180525) | 1.03083 ± 0.160476 (W 0.00941908) | - | 🔵 colmat 2.02× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00966 ± 1.52753e-05 (W 2.77345e-05) | 0.00763 ± 6.50641e-05 (W 3.10838e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.012239 ± 4.95008e-05 (W 8.29717e-05) | 0.00828 ± 4.3589e-05 (W 0.000106161) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.52776 ± 0.00129574 (W 0.00261284) | 7.45517 ± 0.323163 (W 0.0732399) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.32937 ± 0.00924465 (W 0.0141158) | 4.31799 ± 0.0112019 (W 0.0188925) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.033569 ± 9.29157e-05 (W 0.000253673) | 0.032859 ± 0.00071143 (W 9.88433e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040268 ± 8.02517e-05 (W 0.000238238) | 0.031839 ± 7.57188e-05 (W 0.000156748) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.071268 ± 0.000257941 (W 0.000557064) | 0.082537 ± 0.000263122 (W 0.000584784) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079358 ± 0.000315331 (W 0.000290605) | 0.079628 ± 0.000575292 (W 0.000919784) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039398 ± 0.000305533 (W 0.000164731) | 0.064038 ± 0.000387427 (W 0.000544215) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043599 ± 0.000367791 (W 0.000278355) | 0.070408 ± 0.000349619 (W 0.000800961) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.127116 ± 0.000653172 (W 0.000848145) | 0.281331 ± 0.00917073 (W 0.00863927) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.222843 ± 0.00232184 (W 0.0017159) | 0.3103 ± 0.00202397 (W 0.00439229) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00328 ± 3.21455e-05 (W 2.58844e-05) | 0.00358 ± 1.73205e-05 (W 3.07604e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00412 ± 5.19615e-05 (W 5.70088e-05) | 0.00443 ± 3e-05 (W 6.30872e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.456795 ± 0.00105231 (W 0.00356469) | 1.21935 ± 0.0498183 (W 0.0740971) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.852803 ± 0.0118425 (W 0.00362586) | 1.30135 ± 0.012359 (W 0.0663786) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.011419 ± 4.74377e-05 (W 0.000154636) | 0.01416 ± 0.000186173 (W 0.000205269) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01302 ± 0.000138854 (W 0.000148557) | 0.016339 ± 4.72582e-05 (W 0.000167264) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023739 ± 0.000195192 (W 0.000235387) | 0.035649 ± 0.000157162 (W 0.000239205) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026469 ± 6.02771e-05 (W 0.000241438) | 0.038779 ± 0.000189834 (W 0.000598882) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137156 ± 0.000845941 (W 0.000607714) | 0.122906 ± 0.000593549 (W 0.000786556) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.142595 ± 0.00273198 (W 0.00095464) | 0.129146 ± 0.00143807 (W 0.000437001) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.551832 ± 0.003755 (W 0.00299066) | 0.817864 ± 0.0016432 (W 0.00549002) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.6212 ± 0.00658511 (W 0.00208247) | 0.772565 ± 0.00103732 (W 0.00306335) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00639 ± 1.1547e-05 (W 4.56202e-05) | 0.00559 ± 2.47049e-05 (W 4.48353e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0073 ± 7.76745e-05 (W 3.19719e-05) | 0.00651 ± 5.50757e-05 (W 3.28207e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.84771 ± 0.00849467 (W 0.0103068) | 5.58634 ± 0.0363923 (W 0.0267036) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.16679 ± 0.0147704 (W 0.0112421) | 5.41018 ± 0.0201278 (W 0.00660556) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024349 ± 4.55741e-05 (W 4.82411e-05) | 0.02323 ± 0.000180777 (W 3.37964e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025779 ± 0.000282767 (W 8.67882e-05) | 0.024749 ± 4.56107e-05 (W 5.36954e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059168 ± 0.000222336 (W 0.000970711) | 0.057758 ± 0.000113725 (W 6.78764e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061898 ± 0.000326241 (W 0.000342872) | 0.060728 ± 0.000330051 (W 0.000455853) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040929 ± 0.000553022 (W 0.000404793) | 0.060948 ± 0.000366652 (W 0.00048298) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044878 ± 0.0002605 (W 0.000391755) | 0.068438 ± 0.00106674 (W 0.000385902) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.130746 ± 0.000695869 (W 0.000873052) | 0.275231 ± 0.00577999 (W 0.00877543) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.219353 ± 0.00339121 (W 0.00194737) | 0.294601 ± 0.00352719 (W 0.00321465) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004289 ± 2.0664e-05 (W 3.11448e-05) | 0.00395 ± 5.7735e-07 (W 2.18906e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00516 ± 2.3388e-05 (W 3.36482e-05) | 0.00489 ± 6.245e-05 (W 3.44413e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.426157 ± 0.00254296 (W 0.00201912) | 1.13041 ± 0.0637643 (W 0.0747051) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.841994 ± 0.00073452 (W 0.00271927) | 1.23822 ± 0.00798773 (W 0.0680613) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.012199 ± 0.000105406 (W 8.1273e-05) | 0.01466 ± 0.000144915 (W 0.000189911) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01386 ± 0.000110151 (W 4.4881e-05) | 0.01677 ± 0.00013631 (W 0.000193544) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02495 ± 0.000129642 (W 0.000122675) | 0.033449 ± 0.000391535 (W 0.000382845) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027849 ± 0.000189033 (W 0.000148223) | 0.037069 ± 0.000153948 (W 0.00050536) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056768 ± 0.00109152 (W 0.00152971) | 0.114926 ± 0.00115379 (W 0.00131731) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059438 ± 0.000130512 (W 0.000339897) | 0.074528 ± 0.000290844 (W 0.000553474) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.152585 ± 0.00142584 (W 0.000895908) | 0.976079 ± 0.0118611 (W 0.0114104) | - | 🔵 colmat 6.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.291591 ± 0.000807279 (W 0.0014672) | 0.378958 ± 0.00262315 (W 0.00856384) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00421 ± 2.08167e-05 (W 3.937e-05) | 0.00509 ± 5.45924e-05 (W 4.48018e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005539 ± 2.6839e-05 (W 4.26169e-05) | 0.004789 ± 1.58219e-05 (W 5.24404e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.530133 ± 0.00110685 (W 0.00364609) | 4.87026 ± 0.0227809 (W 0.0975138) | - | 🔵 colmat 9.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13674 ± 0.00123581 (W 0.00168507) | 1.99531 ± 0.0389828 (W 0.0585898) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01305 ± 0.000125367 (W 4.0377e-05) | 0.023169 ± 0.000150997 (W 0.000202307) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.0172 ± 9.29157e-05 (W 0.000124961) | 0.01722 ± 0.000130615 (W 0.000154597) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035139 ± 0.000454459 (W 0.000543111) | 0.059159 ± 0.000210072 (W 0.00050032) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036459 ± 0.000117898 (W 0.000186288) | 0.040808 ± 4.38216e-05 (W 0.000303661) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134396 ± 0.000276104 (W 0.000483894) | 0.123266 ± 0.00120981 (W 0.000456646) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.159735 ± 0.000749022 (W 0.000627718) | 0.132885 ± 0.000890186 (W 0.000415753) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.577522 ± 0.00192454 (W 0.0030929) | 0.862663 ± 0.00209562 (W 0.00771601) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.687748 ± 0.00578124 (W 0.00231709) | 0.838024 ± 0.000688026 (W 0.00450274) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00703 ± 5.80259e-05 (W 3.36927e-05) | 0.00556 ± 2.08167e-05 (W 3.87066e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008539 ± 9e-05 (W 3.12122e-05) | 0.00669 ± 2.0502e-05 (W 0.000137685) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.84563 ± 0.0128188 (W 0.00967201) | 6.50482 ± 0.0151638 (W 0.0117478) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.4624 ± 0.0190152 (W 0.00744431) | 6.02956 ± 0.0425468 (W 0.0140379) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.025639 ± 0.000192959 (W 5.44445e-05) | 0.023049 ± 0.000136504 (W 3.82923e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030249 ± 9.07377e-05 (W 0.000139159) | 0.025629 ± 0.00012108 (W 4.80021e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062909 ± 0.000622533 (W 9.88939e-05) | 0.057959 ± 0.000188945 (W 0.000874062) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071158 ± 0.00049366 (W 0.00012972) | 0.061908 ± 0.000167033 (W 0.000419667) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045469 ± 0.000429927 (W 0.000588854) | 0.106966 ± 0.000744372 (W 0.000712501) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062398 ± 0.00040104 (W 0.000335157) | 0.072898 ± 0.000670709 (W 0.000705115) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.151505 ± 0.000811439 (W 0.00110602) | 0.700498 ± 0.0024598 (W 0.00834828) | - | 🔵 colmat 4.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.211803 ± 0.00131804 (W 0.00122608) | 0.361828 ± 0.00173613 (W 0.00906353) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00494 ± 5.50757e-05 (W 2.61572e-05) | 0.0055 ± 2.88675e-05 (W 3.48597e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00654 ± 5.71577e-05 (W 4.0202e-05) | 0.00533 ± 0.000236291 (W 0.000112833) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.516143 ± 0.00152142 (W 0.00241142) | 3.84404 ± 0.0360123 (W 0.0927645) | - | 🔵 colmat 7.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.776416 ± 0.00175122 (W 0.0031324) | 1.90065 ± 0.232775 (W 0.0640657) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.013 ± 0.000226937 (W 7.4002e-05) | 0.023909 ± 0.000428291 (W 0.000189677) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018379 ± 5.70117e-05 (W 8.69097e-05) | 0.017559 ± 0.000171407 (W 0.000273076) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029619 ± 7.93725e-05 (W 0.000489826) | 0.056778 ± 0.000253837 (W 0.000264394) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037899 ± 0.000255799 (W 0.000293074) | 0.039249 ± 0.000297507 (W 0.000442472) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073417 ± 0.000263382 (W 0.000392306) | 0.093307 ± 0.000175214 (W 0.000833894) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.082088 ± 0.000160157 (W 0.000371932) | 0.103716 ± 0.000372734 (W 0.000750333) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.263682 ± 9.66971e-05 (W 0.00158095) | 0.420776 ± 0.0144693 (W 0.0110128) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.458365 ± 0.00192521 (W 0.00241853) | 0.480465 ± 0.0169682 (W 0.0153083) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00612 ± 7.59408e-05 (W 3.84474e-05) | 0.00536 ± 3.4641e-05 (W 3.34664e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.007059 ± 3.04467e-05 (W 6.65673e-05) | 0.00629 ± 5.03322e-05 (W 7.62312e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.0086 ± 0.00204276 (W 0.0017785) | 1.79627 ± 0.0139815 (W 0.0298291) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.80836 ± 0.00713627 (W 0.00679578) | 1.90477 ± 0.021346 (W 0.0365256) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.02162 ± 0.000255344 (W 0.00010934) | 0.022139 ± 5.55908e-05 (W 0.00013453) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02402 ± 9.27739e-05 (W 0.000189122) | 0.024949 ± 0.000121244 (W 0.000296973) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044648 ± 0.000151438 (W 0.000769265) | 0.050968 ± 0.00021 (W 0.000322923) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048578 ± 0.000272213 (W 0.000231914) | 0.061748 ± 0.000257747 (W 0.00158919) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.211953 ± 0.000965013 (W 0.000960032) | 0.231442 ± 0.000707043 (W 0.00108088) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.241253 ± 0.000435098 (W 0.001975) | 0.236273 ± 0.000665154 (W 0.0014459) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.779405 ± 0.00886677 (W 0.00366298) | 2.06905 ± 0.0057508 (W 0.00978338) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.9423 ± 0.00278238 (W 0.00217583) | 2.06775 ± 0.0087692 (W 0.00494722) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00831 ± 8.7178e-05 (W 1.95243e-05) | 0.007 ± 4.93288e-05 (W 3.4641e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009469 ± 5.27289e-05 (W 5.83027e-05) | 0.00798 ± 2.6839e-05 (W 6.51859e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.74252 ± 0.0113218 (W 0.00579558) | 10.5178 ± 0.0666271 (W 0.0175959) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.51046 ± 0.0297049 (W 0.00731609) | 10.3207 ± 0.12547 (W 0.0129491) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037819 ± 6.9282e-05 (W 8.47833e-05) | 0.034909 ± 8.0829e-05 (W 4.67889e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040148 ± 0.000258374 (W 8.62102e-05) | 0.036838 ± 2.04206e-05 (W 5.45637e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.118566 ± 0.000400375 (W 0.000715034) | 0.100887 ± 0.00018735 (W 6.83374e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.130115 ± 0.00124089 (W 0.00135117) | 0.107366 ± 0.000271011 (W 0.000120616) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.076688 ± 0.000672971 (W 0.000400723) | 0.093678 ± 0.000231424 (W 0.00154393) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.081927 ± 0.000528082 (W 0.000347576) | 0.101047 ± 0.000140607 (W 0.000545422) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.250192 ± 0.00113 (W 0.000774061) | 0.399647 ± 0.0124344 (W 0.0155079) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.285651 ± 0.00101073 (W 0.00155104) | 0.414197 ± 0.0163962 (W 0.0119202) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00682 ± 3.45977e-05 (W 2.63287e-05) | 0.00599 ± 3.04467e-05 (W 6.36647e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.007969 ± 3.04467e-05 (W 4.65854e-05) | 0.00708 ± 1.52753e-05 (W 5.13731e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.925241 ± 0.0029877 (W 0.00266808) | 1.48533 ± 0.0209741 (W 0.0440728) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.76635 ± 0.00528444 (W 0.00482098) | 1.69054 ± 0.0171984 (W 0.0365406) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.02278 ± 0.000189518 (W 0.000111841) | 0.022859 ± 0.000132288 (W 0.000403255) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025279 ± 0.000141387 (W 0.000141532) | 0.02601 ± 0.000143063 (W 0.000151212) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.044958 ± 0.000198369 (W 0.000230504) | 0.050758 ± 0.000189297 (W 0.00034748) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057208 ± 0.000133717 (W 0.00164593) | 0.061448 ± 0.000141539 (W 0.00168083) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103517 ± 0.000940018 (W 0.00142974) | 0.194264 ± 0.000487476 (W 0.00159755) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.101257 ± 0.000988551 (W 0.000488254) | 0.116936 ± 0.000926984 (W 0.000585864) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.304371 ± 0.00132316 (W 0.00168483) | 1.55952 ± 0.00275649 (W 0.0299955) | - | 🔵 colmat 5.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.535392 ± 0.0126788 (W 0.00306314) | 0.573121 ± 0.0178603 (W 0.0136871) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00696 ± 5.50757e-05 (W 6.63325e-05) | 0.00672 ± 2e-05 (W 2.9382e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008469 ± 5.91636e-05 (W 6.31609e-05) | 0.006469 ± 7.64875e-05 (W 0.000103596) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.13627 ± 0.00177096 (W 0.00240519) | 8.47911 ± 0.0446778 (W 0.0487614) | - | 🔵 colmat 7.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.17203 ± 0.00626527 (W 0.0042318) | 3.91648 ± 0.00644613 (W 0.0265509) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.029019 ± 0.000292632 (W 0.000685697) | 0.030269 ± 0.000190351 (W 0.000178045) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029259 ± 7.57188e-05 (W 0.00019352) | 0.026189 ± 0.000115327 (W 0.000165831) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062378 ± 0.000855239 (W 0.000954201) | 0.074027 ± 0.000364774 (W 0.00101375) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.060489 ± 0.000239952 (W 0.000213715) | 0.063238 ± 0.000272213 (W 0.00159581) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.204354 ± 0.00438343 (W 0.000875778) | 0.234183 ± 0.00117818 (W 0.00165906) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.263352 ± 0.00155414 (W 0.00123545) | 0.251781 ± 0.00063092 (W 0.00176373) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.798074 ± 0.00473306 (W 0.00206787) | 2.25716 ± 0.00492769 (W 0.00811515) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.02198 ± 0.00264955 (W 0.00254229) | 2.16637 ± 0.0104944 (W 0.00336028) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.008159 ± 7.16961e-05 (W 2.93479e-05) | 0.00705 ± 3.23574e-05 (W 6.27471e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01072 ± 2e-05 (W 7.18763e-05) | 0.00833 ± 0.000174356 (W 4.65425e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.79175 ± 0.0112377 (W 0.00641045) | 12.1726 ± 0.066727 (W 0.0360971) | - | 🔵 colmat 4.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.8298 ± 0.0102288 (W 0.00582605) | 12.3282 ± 0.0597891 (W 0.00894881) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037218 ± 0.000202897 (W 0.000854854) | 0.034819 ± 0.000114544 (W 2.34521e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045629 ± 0.000319338 (W 0.000144344) | 0.037659 ± 4.93288e-05 (W 5.34995e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.115456 ± 0.000479938 (W 0.000595241) | 0.100977 ± 0.000158935 (W 6.85945e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.140886 ± 0.000314659 (W 0.00151504) | 0.108436 ± 0.000226584 (W 0.00148694) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.089348 ± 0.000285757 (W 0.000934806) | 0.158475 ± 0.000923093 (W 0.00109922) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.101807 ± 0.00101569 (W 0.000513972) | 0.116446 ± 0.000731596 (W 0.00176353) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.289791 ± 0.00147041 (W 0.00122272) | 1.16845 ± 0.0072158 (W 0.0210456) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.362999 ± 0.000484583 (W 0.00138505) | 0.526973 ± 0.0103319 (W 0.015187) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00792 ± 2.88675e-05 (W 0.000139432) | 0.00726 ± 2.08167e-05 (W 4.01896e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00952 ± 1.18462e-05 (W 8.15365e-05) | 0.00735 ± 1.00167e-05 (W 7.36634e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.02946 ± 0.00203268 (W 0.00264583) | 7.00682 ± 0.107276 (W 0.0613963) | - | 🔵 colmat 6.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.40923 ± 0.00167933 (W 0.00234748) | 3.71522 ± 0.054441 (W 0.0379337) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.028649 ± 0.000289367 (W 0.000507464) | 0.031599 ± 0.000160416 (W 0.000128957) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030819 ± 5.1316e-05 (W 0.000130576) | 0.026709 ± 0.000124527 (W 0.000155677) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.056458 ± 0.000560777 (W 0.000596758) | 0.071938 ± 7e-05 (W 0.000417513) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.069168 ± 0.00141577 (W 0.00162241) | 0.062468 ± 0.000283608 (W 0.0017017) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridsq-8t-r3-j10291 --job-id 10291 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T040102Z-p378.1-516-after-gridsq-8t-r3-j10291/`

**What was measured**

The `colmat-rs#516 lu/full_piv_lu/solve 4T/8T declared grid, order f and c, four native dtypes, ABBA 3 rounds` workload, declared in `benchmarks/suites/p378-516-grid.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2927936.476 kHz, median 2968297.0 kHz; max 43 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2389 sample(s))  **WARNING: run0-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (230 sample(s) across 3 cell(s); recorded; run kept).**
</details>

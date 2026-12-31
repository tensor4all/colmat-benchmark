# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T03:02:42.214462Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.98%, worst 31.09% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 21 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.60%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050068 ± 0.000527162 (W 0.000627624) | 0.070298 ± 0.000179853 (W 0.00098759) | 0.078577 ± 0.000310559 (W 0.000217383) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057108 ± 0.000160104 (W 0.000288379) | 0.078928 ± 0.000767072 (W 0.000703695) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.174915 ± 0.000303244 (W 0.0019885) | 0.388658 ± 0.0121382 (W 0.0150441) | 0.213683 ± 0.00161367 (W 0.000962975) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.370979 ± 0.00206535 (W 0.00203673) | 0.400697 ± 0.0144952 (W 0.012229) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00371 ± 5.03322e-05 (W 2.54951e-05) | 0.00396 ± 5.7735e-06 (W 2.80571e-05) | 0.004819 ± 5.16753e-05 (W 7.87413e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00468 ± 2.64575e-05 (W 8.0661e-05) | 0.00482 ± 2.08167e-05 (W 4.89612e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.64507 ± 0.00201788 (W 0.00222792) | 1.78278 ± 0.0217576 (W 0.0333676) | 0.832525 ± 0.00208985 (W 0.00307147) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.42983 ± 0.00537078 (W 0.00307699) | 1.85704 ± 0.0181114 (W 0.0379377) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.014239 ± 8.84892e-05 (W 0.000126583) | 0.01641 ± 0.000109697 (W 0.000214143) | 0.018179 ± 0.000107503 (W 6.91252e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01656 ± 0.000153396 (W 0.000118888) | 0.01947 ± 0.000210713 (W 0.000257308) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027439 ± 0.000237557 (W 0.000163732) | 0.037908 ± 1.12694e-05 (W 0.00023606) | 0.040589 ± 4.58258e-05 (W 9.64484e-05) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032229 ± 0.000195192 (W 0.000122882) | 0.047918 ± 0.000543259 (W 0.0013541) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.188924 ± 0.00064574 (W 0.000938829) | 0.198594 ± 0.00131046 (W 0.000771471) | 0.907102 ± 0.006616 (W 0.00228121) | · | 🔵 colmat 4.80× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.215544 ± 4.09919e-05 (W 0.0023579) | 0.191025 ± 0.00100204 (W 0.00152048) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.69562 ± 0.00257454 (W 0.00255875) | 1.85278 ± 0.00398356 (W 0.00526132) | 9.65141 ± 0.00624157 (W 0.0106424) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 13.87× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.851615 ± 0.0046331 (W 0.0034035) | 1.73992 ± 0.00128428 (W 0.00608713) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00644 ± 2.95014e-05 (W 4.77619e-05) | 0.00589 ± 4.62637e-05 (W 1.98293e-05) | 0.01427 ± 1.18462e-05 (W 3.42096e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007449 ± 0.0001155 (W 4.33151e-05) | 0.00696 ± 3.21455e-05 (W 8.95667e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.43354 ± 0.0291605 (W 0.0052754) | 9.86853 ± 0.0579206 (W 0.0267154) | 282.632 ± 1.64246 (W 0.0689092) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 116.14× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.1076 ± 0.0157089 (W 0.00495758) | 9.39395 ± 0.0866338 (W 0.0100622) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029659 ± 0.000138132 (W 6.8775e-05) | 0.028639 ± 8.14453e-05 (W 5.79068e-05) | 0.096297 ± 0.00060136 (W 0.000914757) | · | 🔵 colmat 3.25× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031779 ± 0.000236432 (W 0.000140606) | 0.030399 ± 0.000328684 (W 0.000108858) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100567 ± 0.000618897 (W 0.000326696) | 0.085017 ± 0.000574192 (W 5.35836e-05) | 0.309011 ± 0.000514374 (W 0.00137295) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 3.07× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.110477 ± 0.00060136 (W 0.00145071) | 0.087317 ± 0.000210738 (W 0.001532) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051698 ± 0.000123843 (W 0.000254533) | 0.067688 ± 0.000616468 (W 0.000621876) | 0.089287 ± 0.000413562 (W 0.000652472) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057338 ± 0.000166433 (W 0.000138305) | 0.075037 ± 0.000445781 (W 0.000599018) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.165165 ± 0.00137747 (W 0.00145318) | 0.31339 ± 0.0103346 (W 0.00305986) | 0.232963 ± 0.00126094 (W 0.00197716) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.198494 ± 0.000738196 (W 0.00118591) | 0.353589 ± 0.0142153 (W 0.0161591) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00433 ± 3.78594e-05 (W 4.27785e-05) | 0.004249 ± 2.51064e-05 (W 3.59054e-05) | 0.004889 ± 1.58219e-05 (W 4.44545e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0054 ± 2.08167e-05 (W 6.14508e-05) | 0.00527 ± 5.7735e-06 (W 3.61552e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.596501 ± 0.00224059 (W 0.00311155) | 1.46386 ± 0.0174098 (W 0.0363864) | 0.828194 ± 0.00562771 (W 0.00726782) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 0.726697 ± 0.000849824 (W 0.00352098) | 1.62771 ± 0.0118419 (W 0.0330619) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01508 ± 0.000113578 (W 0.000101323) | 0.01659 ± 5.56776e-05 (W 0.000161757) | 0.01781 ± 0.000236348 (W 4.24771e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01761 ± 6.4291e-05 (W 0.00012219) | 0.019199 ± 0.000260064 (W 0.000159998) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02947 ± 0.000120168 (W 0.000176862) | 0.035799 ± 0.000136504 (W 0.000181318) | 0.040509 ± 0.000104403 (W 8.72026e-05) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.034089 ± 0.000212211 (W 0.00011393) | 0.045979 ± 8.6122e-05 (W 0.00163507) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077407 ± 0.00115884 (W 0.0013454) | 0.176684 ± 0.00131858 (W 0.00133552) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070238 ± 0.00124532 (W 0.000475748) | 0.092297 ± 0.00053426 (W 0.000848243) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.192335 ± 0.000280072 (W 0.00179971) | 1.50375 ± 0.00348953 (W 0.0225737) | - | 🔵 colmat 7.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.422546 ± 0.00519563 (W 0.00201186) | 0.494955 ± 0.0149565 (W 0.0125654) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00463 ± 2.64575e-05 (W 5.45894e-05) | 0.00522 ± 2.47049e-05 (W 2.30217e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00576 ± 3.51188e-05 (W 5.70368e-05) | 0.00488 ± 0.000188008 (W 0.000127837) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.743998 ± 0.00152896 (W 0.00340038) | 8.58223 ± 0.274034 (W 0.174302) | - | 🔵 colmat 11.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.69742 ± 0.0513433 (W 0.00999759) | 3.88716 ± 0.0288735 (W 0.0386187) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.017709 ± 0.000166533 (W 0.00035247) | 0.023999 ± 6.65833e-05 (W 0.00015896) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.02016 ± 5.74485e-05 (W 0.00012997) | 0.02001 ± 4.58258e-05 (W 0.000230734) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042509 ± 0.000454093 (W 0.000836817) | 0.059948 ± 0.000555068 (W 0.000345235) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040439 ± 4e-05 (W 0.000186615) | 0.049238 ± 0.00019218 (W 0.00143459) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.186244 ± 0.00427336 (W 0.000671194) | 0.204073 ± 0.000745433 (W 0.00204081) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.230483 ± 0.000848705 (W 0.00160951) | 0.206404 ± 0.000246516 (W 0.00145621) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.727997 ± 0.00402523 (W 0.00406477) | 2.04354 ± 0.00272612 (W 0.00704801) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.91309 ± 0.000805762 (W 0.00308938) | 1.83151 ± 0.0176115 (W 0.00463215) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006559 ± 0.000142818 (W 5.83112e-05) | 0.00593 ± 3.51188e-05 (W 3.36779e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00866 ± 0.00016553 (W 8.47892e-05) | 0.007139 ± 5.45924e-05 (W 8.33859e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.38797 ± 0.0101775 (W 0.00361663) | 11.5648 ± 0.046726 (W 0.0227623) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.36618 ± 0.0217649 (W 0.0112891) | 12.5022 ± 0.66968 (W 0.00918321) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.030159 ± 0.000160728 (W 9.70062e-05) | 0.028569 ± 0.000281603 (W 3.57771e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035639 ± 0.00025658 (W 9.35211e-05) | 0.030709 ± 0.000212211 (W 6.17673e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100577 ± 0.000559187 (W 0.000411278) | 0.085227 ± 0.000495217 (W 8.97569e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.120447 ± 0.000732992 (W 0.00151568) | 0.088557 ± 0.000362777 (W 0.00150755) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.061298 ± 0.000291947 (W 0.000882967) | 0.143386 ± 0.000481259 (W 0.0013469) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.070958 ± 0.000201495 (W 0.000317314) | 0.089667 ± 0.000591016 (W 0.000730913) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.197914 ± 0.000706069 (W 0.00164273) | 1.09549 ± 0.00389539 (W 0.0170779) | - | 🔵 colmat 5.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.253032 ± 0.00445084 (W 0.000893984) | 0.449106 ± 0.0148444 (W 0.0149728) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00492 ± 0.000147422 (W 1.85257e-05) | 0.00562 ± 2e-05 (W 3.38851e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006679 ± 5.50757e-06 (W 3.994e-05) | 0.00553 ± 1.47309e-05 (W 3.17679e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.681858 ± 0.00737108 (W 0.00235132) | 7.16423 ± 0.0617253 (W 0.0613764) | - | 🔵 colmat 10.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.939281 ± 0.00276659 (W 0.00794539) | 3.62432 ± 0.0125273 (W 0.0410172) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01725 ± 4.16333e-05 (W 0.000296412) | 0.025179 ± 2.88675e-05 (W 0.000141743) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021589 ± 0.000102632 (W 0.00014082) | 0.020409 ± 8.45596e-05 (W 0.000197763) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034709 ± 0.000235867 (W 0.000278352) | 0.056149 ± 1.51767e-05 (W 0.000223408) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042249 ± 0.000117189 (W 8.11123e-05) | 0.046888 ± 0.000319197 (W 0.00140546) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104046 ± 0.000925558 (W 0.000600292) | 0.139285 ± 0.0010246 (W 0.00153951) | 0.122716 ± 0.0008455 (W 0.00175677) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.196514 ± 0.000494551 (W 0.00169711) | 0.151145 ± 0.000439356 (W 0.000996618) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.378698 ± 0.00071861 (W 0.00130904) | 0.697098 ± 0.00211298 (W 0.0081115) | 0.440157 ± 0.00375377 (W 0.00273396) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.781896 ± 0.00202928 (W 0.00278973) | 0.742727 ± 0.000755667 (W 0.00703193) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.008179 ± 6.62596e-05 (W 5.49209e-05) | 0.00675 ± 2.58908e-05 (W 5.97177e-05) | 0.00684 ± 7.63763e-05 (W 4.84582e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009669 ± 8.90524e-05 (W 8.55582e-05) | 0.008 ± 6.60076e-05 (W 6.17033e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.41109 ± 0.00842586 (W 0.00285907) | 2.45854 ± 0.00527661 (W 0.0182077) | 1.36455 ± 0.00871311 (W 0.00358396) | 🔵 colmat 1.74× faster than `faer` | · |  |
| `lu/n512/b1 [api-inclusive]` | 2.95281 ± 0.0104501 (W 0.00683882) | 2.71086 ± 0.0432373 (W 0.0155041) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.030929 ± 0.000130128 (W 0.000225677) | 0.026849 ± 5.68624e-05 (W 0.000230994) | 0.029879 ± 6.50641e-05 (W 7.4027e-05) | 🔴 colmat 1.15× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034319 ± 7.60723e-05 (W 0.000180624) | 0.030009 ± 0.00011 (W 0.000169027) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060428 ± 0.000393743 (W 0.000410061) | 0.070678 ± 0.000278747 (W 0.000586029) | 0.076727 ± 0.000193521 (W 0.000127021) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.106737 ± 0.0010416 (W 0.000899478) | 0.076688 ± 7.50555e-05 (W 0.000356407) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.275942 ± 0.00335036 (W 0.00140553) | 0.484355 ± 0.00223786 (W 0.00318869) | 13.7384 ± 0.0196498 (W 0.0167882) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 49.79× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.359989 ± 0.00209759 (W 0.00208217) | 0.488204 ± 0.00532479 (W 0.00369404) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.95029 ± 0.0141307 (W 0.00245553) | 3.88527 ± 0.0258854 (W 0.0039007) | 109.648 ± 0.318039 (W 0.0521859) | 🔵 colmat 4.09× faster than `faer` | 🔵 colmat 115.38× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.35072 ± 0.0181451 (W 0.0054091) | 3.84459 ± 0.00118943 (W 0.00802035) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01033 ± 0.000112694 (W 6.6598e-05) | 0.00926 ± 8.36082e-05 (W 4.305e-05) | 0.080768 ± 0.000530792 (W 4.45343e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 7.82× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01167 ± 1.00167e-05 (W 5.90102e-05) | 0.01047 ± 7.01926e-05 (W 5.38442e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.11424 ± 0.0064927 (W 0.00494422) | 15.4577 ± 0.0282264 (W 0.0274138) | 906.028 ± 23.7234 (W 0.196924) | 🔵 colmat 3.76× faster than `faer` | 🔵 colmat 220.22× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.52966 ± 0.0152143 (W 0.00639794) | 14.9407 ± 0.121297 (W 0.0498542) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.068188 ± 0.000483977 (W 0.000220998) | 0.056498 ± 9.66454e-05 (W 0.000237317) | 1.67409 ± 0.00103008 (W 0.00290869) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 24.55× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.072268 ± 0.000523259 (W 0.000302822) | 0.059188 ± 0.000231805 (W 0.00039188) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.172275 ± 0.00210386 (W 0.000838811) | 0.170595 ± 0.000391957 (W 0.000691976) | 5.72143 ± 0.00131727 (W 0.00607747) | · | 🔵 colmat 33.21× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.215693 ± 0.000494099 (W 0.00121109) | 0.173705 ± 0.000140275 (W 0.0010515) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.101207 ± 0.000162194 (W 0.000471172) | 0.130936 ± 6.02771e-05 (W 0.00120316) | 0.121936 ± 0.00087155 (W 0.00145202) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.194524 ± 0.000860291 (W 0.00143687) | 0.143135 ± 0.000822847 (W 0.00119352) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.359458 ± 0.000380158 (W 0.00199405) | 0.613381 ± 0.00369146 (W 0.00810455) | 0.427166 ± 0.00185298 (W 0.00203035) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.779245 ± 0.00459055 (W 0.0027794) | 0.65838 ± 0.00609517 (W 0.0112284) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.0089 ± 6.05558e-05 (W 3.78312e-05) | 0.007139 ± 1.53948e-05 (W 4.39318e-05) | 0.007609 ± 2.52389e-05 (W 3.6169e-05) | 🔴 colmat 1.25× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01041 ± 6.50641e-05 (W 6.01606e-05) | 0.00861 ± 5.74195e-05 (W 4.52692e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.37917 ± 0.0076246 (W 0.00299792) | 2.32602 ± 0.0126005 (W 0.0150541) | 1.36153 ± 0.0104231 (W 0.00382321) | 🔵 colmat 1.69× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.8704 ± 0.00534916 (W 0.00469572) | 2.51115 ± 0.0121167 (W 0.0148442) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.031739 ± 0.000145717 (W 0.00024135) | 0.028479 ± 9.07377e-05 (W 0.00012834) | 0.032519 ± 0.000110151 (W 6.22093e-05) | 🔴 colmat 1.11× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035259 ± 0.000168028 (W 0.000151236) | 0.031309 ± 2.64575e-05 (W 6.72309e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.060788 ± 0.000293087 (W 0.000301447) | 0.073158 ± 0.000272213 (W 0.000660848) | 0.082018 ± 0.0001395 (W 6.61007e-05) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.068538 ± 0.000323002 (W 0.000378945) | 0.078967 ± 0.000151163 (W 0.000810243) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.129076 ± 0.000586202 (W 0.00111159) | 0.361809 ± 0.000274651 (W 0.00262593) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.218753 ± 0.000517977 (W 0.0023902) | 0.172685 ± 0.000594105 (W 0.00159906) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.420286 ± 0.00359833 (W 0.00225767) | 2.71888 ± 0.0275683 (W 0.0200063) | - | 🔵 colmat 6.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.857513 ± 0.00249866 (W 0.00307236) | 1.02935 ± 0.0147208 (W 0.00455997) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.009299 ± 0.000147582 (W 5.82082e-05) | 0.00724 ± 9.01499e-05 (W 0.000175907) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010909 ± 7.38941e-05 (W 4.85417e-05) | 0.0079 ± 9.50438e-06 (W 0.000717255) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.5502 ± 0.000957406 (W 0.00335278) | 9.204 ± 0.0835675 (W 0.14623) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.272 ± 0.0147252 (W 0.00795256) | 4.52339 ± 0.100193 (W 0.0165575) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.037529 ± 0.000690724 (W 0.000476705) | 0.032759 ± 0.000175784 (W 0.000419249) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038939 ± 7.05715e-05 (W 0.000296963) | 0.031149 ± 3.05505e-05 (W 0.000342713) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.080517 ± 0.000429108 (W 0.000733739) | 0.081987 ± 0.000582065 (W 0.00083171) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119427 ± 0.00114152 (W 0.000788889) | 0.079148 ± 7.3146e-05 (W 0.000401126) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.269802 ± 0.00271677 (W 0.000985616) | 0.516473 ± 0.00343683 (W 0.00444039) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.378728 ± 0.00161731 (W 0.00217594) | 0.511454 ± 0.00225567 (W 0.00527741) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.992069 ± 0.00507668 (W 0.00174686) | 4.21126 ± 0.011806 (W 0.012188) | - | 🔵 colmat 4.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.41966 ± 0.00443423 (W 0.00359746) | 4.39132 ± 0.0482615 (W 0.00514366) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.010059 ± 0.000111355 (W 3.97152e-05) | 0.00926 ± 3.51188e-05 (W 3.06627e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01314 ± 3.78594e-05 (W 6.74485e-05) | 0.010809 ± 0.000220061 (W 8.88836e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.11784 ± 0.0126754 (W 0.00556169) | 17.0633 ± 0.198967 (W 0.0277527) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.8738 ± 0.0191528 (W 0.00862228) | 16.9043 ± 0.616626 (W 0.0196003) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.066548 ± 0.000358097 (W 0.000409649) | 0.056608 ± 0.000169214 (W 0.000162869) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077788 ± 0.000150444 (W 0.000379561) | 0.060468 ± 0.00032377 (W 0.000222864) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.166394 ± 0.0014189 (W 0.000769804) | 0.170664 ± 0.000256925 (W 0.000313431) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.229542 ± 0.00336176 (W 0.00208396) | 0.176084 ± 0.000313752 (W 0.000336509) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.106666 ± 0.000566745 (W 0.000455554) | 0.247682 ± 0.000916897 (W 0.0021852) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.134676 ± 0.000381095 (W 0.00042087) | 0.166355 ± 0.0017294 (W 0.00176759) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.409217 ± 0.000427707 (W 0.00157038) | 2.09301 ± 0.015629 (W 0.0140433) | - | 🔵 colmat 5.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.507674 ± 0.0016398 (W 0.0018925) | 0.923682 ± 0.160144 (W 0.0115635) | - | 🔵 colmat 1.82× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00947 ± 2.64575e-05 (W 7.0804e-05) | 0.00803 ± 0.000179862 (W 0.000114417) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011949 ± 8.01686e-05 (W 8.4518e-05) | 0.00866 ± 5.7735e-06 (W 4.50799e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.49514 ± 0.000741822 (W 0.00466913) | 7.79649 ± 0.0854326 (W 0.0589127) | - | 🔵 colmat 5.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.24115 ± 0.0338157 (W 0.0676517) | 4.3678 ± 0.465989 (W 0.00807422) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.032899 ± 0.000245832 (W 0.000219613) | 0.033819 ± 0.000279702 (W 0.000388953) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040058 ± 0.000195244 (W 0.000267313) | 0.032479 ± 9e-05 (W 0.000119038) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.069378 ± 0.000449333 (W 0.000615345) | 0.084087 ± 0.000275058 (W 0.00066718) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079218 ± 0.00025056 (W 0.000454398) | 0.080407 ± 0.000426509 (W 0.000407352) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039859 ± 0.000445725 (W 0.00049425) | 0.064038 ± 0.000268514 (W 0.00112646) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043939 ± 0.000255799 (W 0.000367154) | 0.071528 ± 0.000580259 (W 0.0010427) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.127356 ± 0.000762693 (W 0.000962149) | 0.293251 ± 0.00121377 (W 0.00566543) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222493 ± 0.00140716 (W 0.00167951) | 0.31305 ± 0.002811 (W 0.00608958) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00338 ± 2.08167e-05 (W 2.28035e-05) | 0.00365 ± 4.72582e-05 (W 3.64692e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00435 ± 5.68624e-05 (W 6.67083e-05) | 0.00447 ± 0.000132591 (W 9.07315e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.457646 ± 0.000325167 (W 0.00253381) | 1.21432 ± 0.00550946 (W 0.0572842) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.852563 ± 0.00128148 (W 0.00179138) | 1.3693 ± 0.0534289 (W 0.0583764) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.011499 ± 0.0001195 (W 0.000146138) | 0.01436 ± 6.1403e-05 (W 0.000229718) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01304 ± 0.00010504 (W 0.000187852) | 0.016539 ± 0.000181348 (W 0.000176761) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023919 ± 0.000193236 (W 0.000237216) | 0.035718 ± 0.00019713 (W 0.00053328) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026579 ± 6.65833e-05 (W 0.000163897) | 0.038759 ± 0.000220303 (W 0.000461815) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.138415 ± 0.0135471 (W 0.000686413) | 0.123407 ± 0.000195986 (W 0.000797684) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.143136 ± 0.000717201 (W 0.000453394) | 0.126736 ± 0.000759759 (W 0.000151391) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.552142 ± 0.00507434 (W 0.00229444) | 0.813345 ± 0.00476502 (W 0.00309184) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.62035 ± 0.00169869 (W 0.00265421) | 0.771666 ± 0.00151996 (W 0.00324867) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006389 ± 3.00056e-05 (W 1.91364e-05) | 0.00559 ± 5e-05 (W 2.86217e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007289 ± 4.38216e-05 (W 6.40796e-05) | 0.00635 ± 6.245e-05 (W 8.97619e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.84658 ± 0.00460139 (W 0.00736608) | 5.55936 ± 0.00724153 (W 0.0107115) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.14809 ± 0.00572272 (W 0.00368699) | 5.41343 ± 0.0103586 (W 0.0186842) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024049 ± 0.000109697 (W 3.44848e-05) | 0.0226 ± 6.78994e-05 (W 1.44637e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025629 ± 0.000108167 (W 6.62888e-05) | 0.024359 ± 0.000145741 (W 8.91359e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059628 ± 0.000231294 (W 0.00115953) | 0.057088 ± 0.000222029 (W 0.000119617) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061468 ± 0.000179258 (W 9.02774e-05) | 0.058818 ± 8.0829e-05 (W 9.5374e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040758 ± 0.000436979 (W 0.000301009) | 0.060918 ± 0.000675056 (W 0.000617434) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045368 ± 0.000307799 (W 0.000344589) | 0.067438 ± 0.000322594 (W 0.000782158) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.128935 ± 0.000243422 (W 0.00107946) | 0.277611 ± 0.000396752 (W 0.00513881) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.221901 ± 0.00121339 (W 0.00174718) | 0.293401 ± 0.00361915 (W 0.00329905) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00431 ± 2e-05 (W 1.67332e-05) | 0.00399 ± 2.64575e-05 (W 3.71484e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00523 ± 3.21455e-05 (W 4.46229e-05) | 0.00509 ± 1.73205e-05 (W 6.80441e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.423596 ± 0.00119142 (W 0.00189855) | 1.10915 ± 0.00574591 (W 0.0282171) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.841446 ± 0.00348611 (W 0.00402921) | 1.21877 ± 0.0121198 (W 0.0629511) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01211 ± 7.0946e-05 (W 8.52543e-05) | 0.014729 ± 0.000170098 (W 0.000150244) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01365 ± 3.51188e-05 (W 6.42907e-05) | 0.016649 ± 0.000248154 (W 0.000128527) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02471 ± 0.000245439 (W 0.0001039) | 0.033809 ± 0.000228108 (W 0.000400535) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027829 ± 3.51188e-05 (W 0.000174316) | 0.037509 ± 0.000452106 (W 0.00032874) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056648 ± 0.000212211 (W 0.0014211) | 0.113567 ± 0.000483694 (W 0.000794526) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.060108 ± 0.0006105 (W 0.000526839) | 0.074298 ± 0.000715984 (W 0.000794174) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.153756 ± 0.000347952 (W 0.00103073) | 0.96032 ± 0.0103191 (W 0.0157493) | - | 🔵 colmat 6.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.286701 ± 0.00154496 (W 0.00157144) | 0.373548 ± 0.00257092 (W 0.00557491) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00425 ± 4.3589e-05 (W 2.64045e-05) | 0.00507 ± 1e-05 (W 3.52449e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0056 ± 6.80686e-05 (W 7.81102e-05) | 0.004609 ± 3.80832e-05 (W 0.000140802) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.531984 ± 0.00157203 (W 0.0022762) | 4.78686 ± 0.0812079 (W 0.0884448) | - | 🔵 colmat 9.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13594 ± 0.00693782 (W 0.00371087) | 2.02003 ± 0.164591 (W 0.0697223) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.013049 ± 5.03322e-05 (W 4.8076e-05) | 0.023409 ± 0.000106927 (W 0.000211353) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01716 ± 0.000100002 (W 0.000135182) | 0.01762 ± 0.000100167 (W 0.000259922) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035729 ± 0.000678982 (W 0.0020491) | 0.059298 ± 0.00037899 (W 0.000353596) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036328 ± 0.000184518 (W 0.000202369) | 0.041129 ± 0.000282902 (W 0.000479305) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136416 ± 0.00134032 (W 0.00054624) | 0.122926 ± 0.000175214 (W 0.000700236) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.161025 ± 0.00121903 (W 0.000439113) | 0.132365 ± 0.000562741 (W 0.000208272) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.583552 ± 0.00457301 (W 0.00268937) | 0.862493 ± 0.0055608 (W 0.00994782) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.698078 ± 0.00738943 (W 0.00177332) | 0.838404 ± 0.00578956 (W 0.00688168) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006899 ± 2.09841e-05 (W 3.00533e-05) | 0.00551 ± 2.64575e-05 (W 3.16417e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00851 ± 0.000190211 (W 7.42644e-05) | 0.0066 ± 3.60555e-05 (W 4.70447e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.85713 ± 0.0159653 (W 0.00500814) | 6.49842 ± 0.0301189 (W 0.00917757) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.44563 ± 0.00435296 (W 0.0110775) | 5.97823 ± 0.0539167 (W 0.0181934) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.025829 ± 0.000345336 (W 6.04152e-05) | 0.02276 ± 6.6335e-05 (W 2.89016e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.029889 ± 6.50641e-05 (W 9.2358e-05) | 0.025119 ± 0.0001195 (W 0.00014747) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062908 ± 0.000319531 (W 0.000796241) | 0.057388 ± 7.37111e-05 (W 0.000142612) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.070917 ± 0.000257294 (W 0.000143956) | 0.060388 ± 7.97517e-05 (W 0.000103977) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046359 ± 0.000204647 (W 0.000678651) | 0.108725 ± 0.00208276 (W 0.000922021) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063058 ± 0.000166433 (W 0.00028) | 0.073918 ± 0.000222037 (W 0.00051053) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.151104 ± 0.000401547 (W 0.000439124) | 0.708341 ± 0.015083 (W 0.0103072) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.209554 ± 0.000160979 (W 0.00134568) | 0.355665 ± 0.00702173 (W 0.0093336) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00492 ± 1e-05 (W 3.73256e-05) | 0.00559 ± 2.0502e-05 (W 2.19089e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006629 ± 7.54343e-05 (W 3.81864e-05) | 0.00549 ± 7.23418e-05 (W 8.64708e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.515479 ± 0.00197204 (W 0.00263284) | 3.89493 ± 0.0498326 (W 0.0889704) | - | 🔵 colmat 7.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.770319 ± 0.00196095 (W 0.002262) | 2.1429 ± 0.0397652 (W 0.0728798) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01295 ± 7.23418e-05 (W 4.26767e-05) | 0.024189 ± 6.05007e-05 (W 0.00031296) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01826 ± 5.17397e-05 (W 8.89567e-05) | 0.017979 ± 3.56417e-05 (W 0.000235043) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029169 ± 0.000276225 (W 0.000493902) | 0.057148 ± 0.00124677 (W 0.000248636) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037609 ± 0.000138924 (W 0.00013646) | 0.039388 ± 0.000567274 (W 0.000343148) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074988 ± 0.000446923 (W 0.000497992) | 0.094557 ± 0.000408583 (W 0.000484328) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.082447 ± 0.00038977 (W 0.000306492) | 0.104817 ± 0.000185008 (W 0.000985) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.267041 ± 0.00205738 (W 0.00151975) | 0.424397 ± 0.00185005 (W 0.00643427) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.460451 ± 0.00368704 (W 0.00228274) | 0.4874 ± 0.0154059 (W 0.0136375) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.006309 ± 1.70392e-05 (W 8.81601e-05) | 0.0054 ± 1.48436e-05 (W 3.41497e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00727 ± 8.544e-05 (W 8.8726e-05) | 0.00634 ± 2e-05 (W 4.01398e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.01199 ± 0.00266551 (W 0.00164492) | 1.82102 ± 0.0107976 (W 0.033567) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.8097 ± 0.0125418 (W 0.00595671) | 1.89187 ± 0.0185225 (W 0.0290368) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.021909 ± 4.72582e-05 (W 0.000194602) | 0.021999 ± 0.000194526 (W 0.000174858) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.024179 ± 0.000117205 (W 0.000150732) | 0.02523 ± 0.000313555 (W 0.000183118) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044838 ± 9.31504e-05 (W 0.000317473) | 0.051478 ± 0.000372335 (W 0.000386612) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048829 ± 0.000331286 (W 0.000241423) | 0.061718 ± 0.000396094 (W 0.000654108) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.209324 ± 0.00205718 (W 0.0015237) | 0.230911 ± 0.00052363 (W 0.00138621) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.240122 ± 0.00146743 (W 0.00084479) | 0.235983 ± 0.000771832 (W 0.00102528) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.757949 ± 0.00851811 (W 0.00188229) | 2.05933 ± 0.00260235 (W 0.00647437) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.924962 ± 0.00868261 (W 0.00251777) | 2.05846 ± 0.00608129 (W 0.00648478) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00831 ± 7.51465e-05 (W 2.71146e-05) | 0.00707 ± 2.64575e-05 (W 2.73532e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009449 ± 4.41626e-05 (W 4.43982e-05) | 0.00805 ± 7.93725e-05 (W 4.28404e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.7205 ± 0.00937735 (W 0.0036277) | 10.4387 ± 0.0623002 (W 0.0116823) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.47805 ± 0.0160402 (W 0.00415546) | 10.3001 ± 0.0162573 (W 0.0186035) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037668 ± 7.55667e-05 (W 0.000695915) | 0.034728 ± 5.53203e-05 (W 6.46475e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040279 ± 0.000240583 (W 8.96393e-05) | 0.036849 ± 8.59089e-05 (W 7.83275e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.118656 ± 0.000741171 (W 0.00128985) | 0.101067 ± 0.000469692 (W 9.10121e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.128866 ± 0.00110689 (W 0.00144138) | 0.107395 ± 0.000122153 (W 0.00145064) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.076228 ± 0.000379302 (W 0.000388701) | 0.094617 ± 0.000154675 (W 0.00105144) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.082177 ± 0.000505767 (W 0.000381631) | 0.102627 ± 0.000532015 (W 0.000531026) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.252392 ± 0.00142196 (W 0.00109999) | 0.386799 ± 0.000216288 (W 0.0158699) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.287602 ± 0.000850575 (W 0.000920532) | 0.425677 ± 0.00240411 (W 0.0134492) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00711 ± 3.78594e-05 (W 3.02357e-05) | 0.00599 ± 2.6839e-05 (W 2.32422e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.008149 ± 3.84318e-05 (W 5.14908e-05) | 0.00701 ± 5.2915e-05 (W 3.40764e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.924141 ± 0.00359451 (W 0.00215825) | 1.54347 ± 0.0185917 (W 0.0298614) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.77344 ± 0.011613 (W 0.0117987) | 1.69774 ± 0.0367876 (W 0.0320146) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.022979 ± 8.14453e-05 (W 0.000107843) | 0.022879 ± 4.16333e-05 (W 0.000138816) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025409 ± 5.1316e-05 (W 0.00011371) | 0.025859 ± 6.08276e-06 (W 0.000528233) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045488 ± 0.000221133 (W 0.000203623) | 0.051397 ± 0.000103928 (W 0.000263519) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.058658 ± 0.001065 (W 0.00148918) | 0.061868 ± 0.000365158 (W 0.00174484) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100047 ± 0.000971617 (W 0.0008098) | 0.194844 ± 0.000482868 (W 0.00154306) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099447 ± 0.000456257 (W 0.000354937) | 0.118335 ± 0.00039379 (W 0.00112757) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.304498 ± 0.00140681 (W 0.00184681) | 1.52533 ± 0.0188144 (W 0.0197321) | - | 🔵 colmat 5.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.529188 ± 0.00163007 (W 0.00313625) | 0.581702 ± 0.0143091 (W 0.0127171) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.007169 ± 4.14769e-05 (W 0.000114286) | 0.00671 ± 3e-05 (W 3.33796e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00855 ± 5.68624e-05 (W 5.03806e-05) | 0.006429 ± 3.82143e-05 (W 4.0917e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.1307 ± 0.000707581 (W 0.00252843) | 8.48337 ± 0.0265478 (W 0.0782906) | - | 🔵 colmat 7.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.1306 ± 0.00371905 (W 0.00296471) | 3.92769 ± 0.0212213 (W 0.0278204) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.028529 ± 0.000696156 (W 0.000395486) | 0.030459 ± 4.16333e-05 (W 0.000167891) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028909 ± 0.000104403 (W 0.000149933) | 0.025899 ± 0.000225906 (W 0.000249828) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062387 ± 0.000715919 (W 0.000916471) | 0.073867 ± 0.000209572 (W 0.000754552) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.059408 ± 0.000130512 (W 0.000236462) | 0.063998 ± 0.00028863 (W 0.000733737) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.203313 ± 0.0014051 (W 0.00112953) | 0.232933 ± 0.0009005 (W 0.00094491) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.258212 ± 0.00190104 (W 0.000863811) | 0.251882 ± 0.000874269 (W 0.000893389) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.784618 ± 0.000529265 (W 0.00211219) | 2.24985 ± 0.00354128 (W 0.00699078) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.993799 ± 0.00774499 (W 0.00194002) | 2.16389 ± 0.00675753 (W 0.00395771) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00825 ± 6.65833e-05 (W 3.22211e-05) | 0.00709 ± 9.50438e-06 (W 5.74996e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01082 ± 6.08276e-06 (W 5.75439e-05) | 0.00828 ± 5.19615e-06 (W 4.47348e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.73487 ± 0.00932234 (W 0.00894602) | 12.1148 ± 0.0835063 (W 0.0149142) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.76912 ± 0.00790299 (W 0.0122278) | 12.3651 ± 0.734324 (W 0.0128603) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.037229 ± 6.50641e-05 (W 0.000101298) | 0.034819 ± 0.000265419 (W 0.000829329) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044829 ± 8.36082e-05 (W 0.000164561) | 0.037689 ± 0.000186815 (W 8.52074e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.114707 ± 0.000394069 (W 0.000906759) | 0.100737 ± 0.000140215 (W 7.10296e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.140466 ± 0.000889652 (W 0.000553406) | 0.108437 ± 0.000176627 (W 0.001499) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.086257 ± 0.000133167 (W 0.000660344) | 0.160184 ± 0.00146421 (W 0.00112394) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.099987 ± 0.000117205 (W 0.000320542) | 0.117836 ± 0.000355051 (W 0.000620715) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.287551 ± 0.00297225 (W 0.0021244) | 1.17125 ± 0.0159914 (W 0.0185864) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.357318 ± 0.00153588 (W 0.00109716) | 0.524254 ± 0.0181645 (W 0.0174262) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00787 ± 4.16333e-05 (W 5.63498e-05) | 0.00739 ± 8.0829e-05 (W 2.93462e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009569 ± 2.62742e-05 (W 0.000110812) | 0.00731 ± 5.50757e-05 (W 9.61369e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.02389 ± 0.00320157 (W 0.00802796) | 6.79437 ± 0.106984 (W 0.0605215) | - | 🔵 colmat 6.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.38231 ± 0.0076599 (W 0.00315082) | 3.72686 ± 0.0299792 (W 0.0421621) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.027419 ± 0.000368538 (W 0.000374605) | 0.031488 ± 0.000184356 (W 0.000340029) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030569 ± 0.00011576 (W 0.00014775) | 0.026929 ± 0.000113578 (W 0.000220726) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.054668 ± 0.000295691 (W 0.000530547) | 0.072098 ± 0.000205938 (W 0.000312204) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068208 ± 0.00136314 (W 0.00137569) | 0.063138 ± 0.000263122 (W 0.000210903) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `88b0cb4b5113b998a7ff22fe98bfb0a15584790388db971692d3c73061d654d3`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridsq-8t-r3-j10281 --job-id 10281 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T025159Z-p378.1-516-before-gridsq-8t-r3-j10281/`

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
  - 8T: min 2000000 kHz, mean 2933857.872 kHz, median 2968317.0 kHz; max 43.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2388 sample(s))  **WARNING: run0-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (196 sample(s) across 3 cell(s); recorded; run kept).**
</details>

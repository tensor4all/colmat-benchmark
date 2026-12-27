# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T09:06:44.638411Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `aocl` 5.2.0, linked shared, kernel `blis=zen5, flame=avx512`, openmp threading, config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.99%, worst 89.16% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 124 of 2136 engine cells exceed 5% and carry `!`; median within-process relative SD 0.55%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00447 ± 3.55949e-05 (W 3.89897e-05) | 0.00525 ± 8.97051e-05 (W 3.92836e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00561 ± 6e-05 (W 7.79115e-05) | 0.00493 ± 4.3589e-05 (W 3.59333e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01936 ± 0.0001355 (W 0.000340047) | 0.023579 ± 0.000101489 (W 0.00018603) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01952 ± 0.000155275 (W 0.000742415) | 0.01968 ± 0.000148224 (W 0.000796487) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042438 ± 0.000320188 (W 0.000542588) | 0.058388 ± 0.000105357 (W 0.000545922) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.046399 ± 0.000286182 (W 0.00146825) | 0.049588 ± 0.000200176 (W 0.00148666) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.079458 ± 7.75263e-05 (W 0.000856889) | 0.175835 ± 0.0012924 (W 0.00160554) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.067018 ± 0.000196723 (W 0.000476124) | 0.092607 ± 0.000665056 (W 0.00141886) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.195634 ± 0.0008747 (W 0.00163789) | 1.48094 ± 0.0177613 (W 0.0163014) | - | 🔵 colmat 7.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.413787 ± 0.00224865 (W 0.00221292) | 0.512154 ± 0.0142572 (W 0.0143686) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.732157 ± 0.00273039 (W 0.00321422) | 8.58071 ± 0.161804 (W 0.0594797) | - | 🔵 colmat 11.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.69355 ± 0.00558029 (W 0.00485663) | 3.88222 ± 0.00269141 (W 0.0411739) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00841 ± 0.000196588 (W 6.00433e-05) | 0.00625 ± 2.95014e-05 (W 2.76803e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01072 ± 0.000118899 (W 6.12479e-05) | 0.00729 ± 2.12211e-05 (W 8.75111e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.033419 ± 0.000349333 (W 7.98749e-05) | 0.028139 ± 5.03322e-05 (W 4.47214e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040728 ± 0.000217371 (W 8.75574e-05) | 0.031019 ± 0.000240069 (W 0.00011371) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.092697 ± 0.00582268 (W 0.000753571) | 0.080188 ± 0.000261586 (W 0.00010304) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.112136 ± 0.00127113 (W 0.00140822) | 0.089037 ± 0.000787803 (W 0.00148937) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.168525 ± 0.00596257 (W 0.00114125) | 0.208753 ± 0.00100354 (W 0.000908007) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.180705 ± 0.00309953 (W 0.00156727) | 0.206814 ± 0.000757503 (W 0.00139479) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.603691 ± 0.0052764 (W 0.00256624) | 2.0721 ± 0.029056 (W 0.00402071) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.830363 ± 0.00660911 (W 0.00459459) | 1.82681 ± 0.00209499 (W 0.00396418) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.24971 ± 0.0197214 (W 0.00550983) | 11.573 ± 0.0641951 (W 0.0133952) | - | 🔵 colmat 5.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.24707 ± 0.0452596 (W 0.00934582) | 12.6448 ± 0.781142 (W 0.0195674) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00209 ± 0.000120968 (W 1.51658e-05) | 0.00267 ± 5.7735e-06 (W 2.50998e-05) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00214 ± 2.88675e-05 (W 3.36155e-05) | 0.00236 ± 1e-05 (W 3.78153e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00722 ± 0.000309892 (W 5.2898e-05) | 0.019199 ± 9.55528e-05 (W 9.28978e-06) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00764 ± 5.85947e-05 (W 4.20024e-05) | 0.011379 ± 0.000755818 (W 4.43757e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01721 ± 0.000480725 (W 0.000118778) | 0.032529 ± 9.86577e-05 (W 0.000248857) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017969 ± 0.000118773 (W 0.000151266) | 0.024739 ± 0.000797935 (W 0.000408649) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02854 ± 0.000255891 (W 0.000215801) | 0.063828 ± 0.000895116 (W 0.000962876) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034219 ± 0.00036 (W 0.00028208) | 0.043868 ± 0.00141711 (W 0.00013473) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.102297 ± 0.000409793 (W 0.00131739) | 0.356569 ± 0.00295398 (W 0.0395288) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.125376 ± 0.00068252 (W 0.000593675) | 0.224733 ± 0.00703666 (W 0.0154122) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.510654 ± 0.00115529 (W 0.00242969) | 1.28568 ± 0.00850818 (W 0.032695) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.453956 ± 0.0169589 (W 0.00177093) | 1.43358 ± 0.00775954 (W 0.0207616) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 1.1547e-05 (W 1.64317e-05) | 0.00046 ± 5.7735e-07 (W 1.66793e-05) | 0.00063 ± 0 (W 2.38747e-05) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00115 ± 3e-05 (W 2.30217e-05) | 0.00099 ± 1.52753e-05 (W 2.04939e-05) | 0.0012 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.16× slower than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00193 ± 5.7735e-06 (W 2e-05) | 0.00174 ± 2.64575e-05 (W 1.41421e-05) | 0.00181 ± 1e-05 (W 2.38747e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.003 ± 3.95011e-05 (W 2.58844e-05) | 0.00271 ± 2.51661e-05 (W 2.35839e-05) | 0.00241 ± 1.52753e-05 (W 2.77489e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.007769 ± 5.70117e-05 (W 6.73892e-05) | 0.00811 ± 0.000210792 (W 5.63045e-05) | 0.00538 ± 2.08167e-05 (W 2.77705e-05) | · | 🔴 colmat 1.44× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.017759 ± 0.000126057 (W 0.000115868) | 0.019459 ± 0.000127017 (W 0.000150719) | 0.019919 ± 0.000485695 (W 0.000285125) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0047 ± 2.64575e-05 (W 3.35142e-05) | 0.00555 ± 3e-05 (W 3.61414e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00648 ± 4.93288e-05 (W 3.29575e-05) | 0.00543 ± 3.51188e-05 (W 2.72617e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01753 ± 0.00035419 (W 0.000249083) | 0.02446 ± 0.000289194 (W 0.000148285) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.020859 ± 0.000115902 (W 0.00012682) | 0.02017 ± 0.000133368 (W 0.000329348) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034809 ± 0.000319922 (W 0.000431363) | 0.055158 ± 0.000680088 (W 0.000245194) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048338 ± 0.000364358 (W 0.00159365) | 0.047309 ± 0.000242982 (W 0.00137514) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.059438 ± 0.000484183 (W 0.000453839) | 0.136926 ± 0.00160157 (W 0.00109566) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.068048 ± 0.000313209 (W 0.000365854) | 0.091027 ± 0.000193477 (W 0.000997147) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.192854 ± 0.000940059 (W 0.00151879) | 1.10146 ± 0.00585143 (W 0.0212603) | - | 🔵 colmat 5.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.246862 ± 0.0023799 (W 0.00103948) | 0.459795 ± 0.0104175 (W 0.0154538) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.701838 ± 0.00251145 (W 0.00210653) | 6.75461 ± 0.152482 (W 0.0897023) | - | 🔵 colmat 9.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.992838 ± 0.00457484 (W 0.00371246) | 3.60769 ± 0.0116486 (W 0.0436393) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01264 ± 2.51064e-05 (W 8.21176e-05) | 0.033139 ± 0.000489524 (W 0.000614996) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026469 ± 7.62911e-05 (W 0.000104131) | 0.161565 ± 0.00226708 (W 0.00218107) | - | 🔵 colmat 6.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.059858 ± 0.000243311 (W 0.000247245) | 0.32865 ± 0.00164248 (W 0.00227611) | - | 🔵 colmat 5.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.116757 ± 0.00042113 (W 0.000212208) | 0.541783 ± 0.0034702 (W 0.00295249) | - | 🔵 colmat 4.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.401218 ± 0.000854313 (W 0.00188617) | 2.22095 ± 0.0121508 (W 0.0129604) | - | 🔵 colmat 5.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.23406 ± 0.00260435 (W 0.00271561) | 12.6085 ± 0.122159 (W 0.0279657) | - | 🔵 colmat 10.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.020609 ± 6.50641e-05 (W 9.45161e-05) | 0.041699 ± 0.000517713 (W 0.000703295) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01396 ± 9.59184e-05 (W 5.63321e-05) | 0.035918 ± 0.000395357 (W 0.000426577) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.051938 ± 2.51661e-05 (W 0.000520051) | 0.187304 ± 0.00170845 (W 0.00150165) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046129 ± 0.000425006 (W 0.000336053) | 0.150925 ± 0.00170854 (W 0.00193777) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.107447 ± 0.000350428 (W 0.000914616) | 0.377158 ± 0.00137219 (W 0.00256713) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.121886 ± 0.000609289 (W 0.00134858) | 0.322619 ± 0.001429 (W 0.00208862) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.196314 ± 0.0020746 (W 0.00241546) | 0.62969 ± 0.0020929 (W 0.00249544) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.240143 ± 0.000850086 (W 0.00167663) | 0.503304 ± 0.00106026 (W 0.00253139) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.530213 ± 0.00281156 (W 0.00188306) | 2.45778 ± 0.018403 (W 0.0155584) | - | 🔵 colmat 4.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.865953 ± 0.00584344 (W 0.00553413) | 1.41903 ± 0.0132451 (W 0.0136595) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.2042 ± 0.0160577 (W 0.00609532) | 13.9438 ± 0.0663329 (W 0.0541439) | - | 🔵 colmat 6.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.24422 ± 0.0105098 (W 0.00939934) | 6.31505 ± 0.163219 (W 0.0350028) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039719 ± 0.000305827 (W 7.64997e-05) | 0.093247 ± 0.000245832 (W 0.000187297) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040238 ± 0.00050028 (W 5.39648e-05) | 0.093547 ± 0.000161658 (W 0.000870649) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148915 ± 0.000480035 (W 0.000392865) | 0.348219 ± 0.000734763 (W 0.000950726) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143136 ± 0.00121076 (W 0.000731955) | 0.34412 ± 0.00105155 (W 0.00166406) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.357299 ± 0.00157814 (W 0.0017427) | 0.788185 ± 0.00287021 (W 0.00104854) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.356969 ± 0.000611583 (W 0.00130245) | 0.791905 ± 0.00223196 (W 0.00112463) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.679289 ± 0.00289466 (W 0.00258368) | 1.44783 ± 0.000966592 (W 0.00215987) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.680158 ± 0.00441156 (W 0.00246129) | 1.44751 ± 0.00194014 (W 0.00375415) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.63511 ± 0.00890324 (W 0.0050379) | 6.96453 ± 0.00608502 (W 0.00984033) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.6367 ± 0.00366511 (W 0.00588573) | 6.94787 ± 0.0152511 (W 0.0100911) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.0021 ± 0.0347143 (W 0.0127153) | 29.2435 ± 1.25202 (W 0.0446455) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 12.0166 ± 0.0150893 (W 0.0154664) | 29.326 ± 0.0428815 (W 0.0358111) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104497 ± 0.000556732 (W 0.000134941) | 0.121346 ± 0.00032075 (W 0.000118145) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104647 ± 0.0013047 (W 0.00101092) | 0.122086 ± 0.0008747 (W 0.000930504) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.357519 ± 0.00685939 (W 0.00169192) | 0.6044 ± 0.000668967 (W 0.00226953) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.357459 ± 0.00210102 (W 0.0015041) | 0.603971 ± 0.000614356 (W 0.00152093) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.732117 ± 0.00240776 (W 0.00188911) | 1.40034 ± 0.00123168 (W 0.00169729) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.733166 ± 0.00231885 (W 0.00179078) | 1.40091 ± 0.00236543 (W 0.00396329) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.27889 ± 0.00491962 (W 0.00281797) | 1.84799 ± 0.00362098 (W 0.00529649) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.29036 ± 0.0112437 (W 0.00299783) | 1.85178 ± 0.00832502 (W 0.00395223) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.65546 ± 0.00837206 (W 0.00603824) | 8.56645 ± 0.0145217 (W 0.0147922) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.66401 ± 0.00428139 (W 0.00586116) | 8.66861 ± 0.0855579 (W 0.0368731) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 19.7256 ± 0.724809 (W 0.0131206) | 35.8435 ± 0.0864914 (W 0.0835306) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 19.7571 ± 0.763205 (W 0.0281166) | 36.0953 ± 0.0947132 (W 0.715992) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.040399 ± 0.000150444 (W 0.000238752) | 0.074897 ± 0.000143643 (W 0.000131424) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.040618 ± 0.000226893 (W 0.000152624) | 0.075468 ± 0.00015885 (W 0.00100432) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102657 ± 0.000911274 (W 0.00134997) | 0.32145 ± 0.000999016 (W 0.000966582) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.111366 ± 0.00167856 (W 0.00180325) | 0.32101 ± 0.000272213 (W 0.000967848) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.204994 ± 0.000642106 (W 0.00148113) | 0.759386 ± 0.00143451 (W 0.00249361) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.206134 ± 0.000621718 (W 0.00150553) | 0.758006 ± 0.00150978 (W 0.0018913) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.338819 ± 0.00197535 (W 0.00136611) | 1.44795 ± 0.00414857 (W 0.0016404) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.341669 ± 0.0021238 (W 0.00159434) | 1.45039 ± 0.0021552 (W 0.00249066) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.16523 ± 0.00284678 (W 0.00340593) | 4.39066 ± 0.0117475 (W 0.0153372) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.16264 ± 0.00864298 (W 0.00157438) | 4.40697 ± 0.0166672 (W 0.0125145) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.57898 ± 0.0232708 (W 0.00641903) | 15.3308 ± 0.0548196 (W 0.0141523) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.58164 ± 0.0299526 (W 0.00727681) | 15.3528 ± 0.13369 (W 0.0589944) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.277971 ± 0.000244664 (W 0.000979704) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 1.51071 ± 0.0352705 (W 0.00115486) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.3373 ± 0.0232388 (W 0.00778043) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.57996 ± 0.00808435 (W 0.00711836) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.9442 ± 0.047306 (W 0.0205392) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 155.327 ± 1.30843 (W 0.459585) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0038 ± 4.64794e-05 (W 0.000119203) | 0.00452 ± 2.08167e-05 (W 7.72658e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00379 ± 0.000133717 (W 0.000105519) | 0.00455 ± 2.5697e-05 (W 3.92326e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01058 ± 0.000105987 (W 0.000206182) | 0.012989 ± 0.000138529 (W 0.00031079) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0091 ± 4.2194e-05 (W 0.000168684) | 0.013039 ± 0.00011185 (W 0.000240463) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.020529 ± 0.000249721 (W 0.000542841) | 0.033869 ± 0.000392301 (W 0.000708167) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.019349 ± 0.00043257 (W 0.000259365) | 0.034239 ± 7.23418e-05 (W 0.000603509) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.035809 ± 0.000277849 (W 0.000974192) | 0.055568 ± 0.000259744 (W 0.000946934) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.035478 ± 0.000801786 (W 0.000692009) | 0.055889 ± 0.000543222 (W 0.000975208) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.143585 ± 0.000800694 (W 0.00179302) | 0.218783 ± 0.00277436 (W 0.00664493) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.145975 ± 0.00132455 (W 0.00176479) | 0.220313 ± 0.000588932 (W 0.00747048) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.05084 ± 0.00492629 (W 0.00681943) | 1.29248 ± 0.0880393 (W 0.137634) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.04155 ± 0.00736739 (W 0.00407898) | 1.35258 ± 0.150889 (W 0.144104) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0036 ± 4.04145e-05 (W 3.02026e-05) | 0.003919 ± 5.50757e-06 (W 3.86161e-05) | 0.00278 ± 3.78594e-05 (W 4.41588e-05) | 🔵 colmat 1.09× faster than `faer` | 🔴 colmat 1.29× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00455 ± 9.0185e-05 (W 5.63489e-05) | 0.00476 ± 1e-05 (W 2.32852e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01375 ± 0.000188725 (W 0.000145919) | 0.016519 ± 0.000244562 (W 0.000252931) | 0.01811 ± 8.02081e-05 (W 5.35565e-05) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.015959 ± 9.43416e-05 (W 0.000133395) | 0.01927 ± 0.000288497 (W 0.000331832) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02508 ± 0.00019468 (W 0.000299564) | 0.036969 ± 0.000100135 (W 0.000338051) | 0.046378 ± 0.00203431 (W 0.000203866) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.037669 ± 0.000110604 (W 0.000187059) | 0.047908 ± 0.000303085 (W 0.00123878) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.046458 ± 0.000379746 (W 0.000276142) | 0.069508 ± 0.000501232 (W 0.00091873) | 0.082057 ± 0.000371663 (W 0.000564283) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.053668 ± 0.000138924 (W 0.000638425) | 0.079338 ± 0.00042 (W 0.00110335) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.165175 ± 0.00104854 (W 0.000757384) | 0.395777 ± 0.0116005 (W 0.0135846) | 0.210504 ± 0.000658299 (W 0.00206586) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.354758 ± 0.00080433 (W 0.00218998) | 0.418447 ± 0.0148158 (W 0.0151221) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.63471 ± 0.000937923 (W 0.00237445) | 1.76793 ± 0.0179479 (W 0.0292367) | 1.61593 ± 0.0100453 (W 0.00465405) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.41084 ± 0.00772388 (W 0.00355111) | 1.85463 ± 0.00561576 (W 0.0258899) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00883 ± 0.000160469 (W 5.59929e-05) | 0.006129 ± 4.57202e-05 (W 4.50022e-05) | 0.02294 ± 8.90524e-05 (W 0.000145648) | 🔴 colmat 1.44× slower than `faer` | 🔵 colmat 2.60× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00969 ± 5.55908e-05 (W 4.08571e-05) | 0.0071 ± 3e-05 (W 3.64719e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.034309 ± 0.000135031 (W 0.000112793) | 0.028249 ± 0.000186815 (W 4.96991e-05) | 0.155565 ± 0.0010451 (W 0.00119825) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 4.53× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036509 ± 0.000497896 (W 0.000667148) | 0.030499 ± 0.000305996 (W 6.30079e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.092217 ± 0.000527857 (W 0.00038991) | 0.080227 ± 0.000502882 (W 0.000111961) | 0.502224 ± 0.000779975 (W 0.000986271) | 🔴 colmat 1.15× slower than `faer` | 🔵 colmat 5.45× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.103437 ± 0.00107974 (W 0.000822603) | 0.087487 ± 0.000235443 (W 0.000115062) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.160315 ± 0.00475895 (W 0.00143377) | 0.202604 ± 0.000812486 (W 0.00110243) | 1.18182 ± 0.00526844 (W 0.00154586) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 7.37× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.165135 ± 0.000654243 (W 0.000902962) | 0.189954 ± 0.000531256 (W 0.0014762) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.594001 ± 0.00835215 (W 0.00200505) | 1.87241 ± 0.00572378 (W 0.00783898) | 10.1793 ± 0.0244795 (W 0.0106502) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 17.14× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.763586 ± 0.00498318 (W 0.00488579) | 1.74726 ± 0.0133049 (W 0.0069385) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.28218 ± 0.0226182 (W 0.00515766) | 9.80295 ± 0.053624 (W 0.00857408) | 275.055 ± 5.25939 (W 0.768853) | 🔵 colmat 4.30× faster than `faer` | 🔵 colmat 120.52× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.95986 ± 0.00971248 (W 0.00947581) | 9.37508 ± 0.0721707 (W 0.0129287) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00166 ± 2.51661e-05 (W 1.29692e-05) | 0.00172 ± 0.000113578 (W 1.78885e-05) | 0.00173 ± 0.00010116 (W 6.14003e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00213 ± 1.1547e-05 (W 2.77489e-05) | 0.00211 ± 0.000111505 (W 3.50714e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00617 ± 5.7735e-06 (W 2.1822e-05) | 0.00885 ± 0.000698594 (W 1.75585e-05) | 0.008849 ± 0.00452699 (W 7.0847e-05) | 🔵 colmat 1.43× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00756 ± 4.3589e-05 (W 4.51021e-05) | 0.00988 ± 0.000770201 (W 3.05336e-05) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01488 ± 0.000400375 (W 0.000107095) | 0.021349 ± 0.000322082 (W 0.000117857) | 0.016919 ± 0.000272556 (W 8.67427e-05) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017459 ± 0.000124821 (W 7.18143e-05) | 0.024489 ± 0.000313209 (W 0.000295502) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02528 ± 0.000120666 (W 0.000130687) | 0.035169 ± 0.00134955 (W 0.000367029) | 0.030079 ± 0.00041065 (W 0.000484995) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.03022 ± 0.00016547 (W 0.000220567) | 0.039739 ± 0.00130401 (W 0.000566296) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.081037 ± 0.00049048 (W 0.000715294) | 0.161675 ± 0.000640495 (W 0.0141819) | 0.096747 ± 0.00122202 (W 0.00194452) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.102467 ± 0.000273716 (W 0.000423864) | 0.177145 ± 0.00222192 (W 0.0153514) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.305261 ± 0.00423851 (W 0.00324795) | 0.555972 ± 0.0133152 (W 0.0271628) | 0.365168 ± 0.00241235 (W 0.00270698) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.368378 ± 0.00211736 (W 0.00144617) | 0.626091 ± 0.00980258 (W 0.0154769) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0006 ± 5.7735e-06 (W 1.81659e-05) | 0.00051 ± 0 (W 1.30384e-05) | 0.00053 ± 5.7735e-06 (W 2.59654e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00131 ± 1.73205e-05 (W 1.30843e-05) | 0.00115 ± 5.7735e-06 (W 9.75705e-06) | 0.00096 ± 1e-05 (W 3.04959e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00214 ± 1.1547e-05 (W 2.70185e-05) | 0.00192 ± 1.1547e-05 (W 2.48998e-05) | 0.00143 ± 1.73205e-05 (W 2.16795e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.50× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0033 ± 6.50641e-05 (W 4.03733e-05) | 0.00305 ± 1.73205e-05 (W 2.74809e-05) | 0.00196 ± 5.7735e-06 (W 2.53417e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.68× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.009739 ± 3.751e-05 (W 0.00014733) | 0.009929 ± 3.61985e-05 (W 3.22382e-05) | 0.00448 ± 1.1547e-05 (W 2.50998e-05) | · | 🔴 colmat 2.17× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02263 ± 0.000233582 (W 0.000254822) | 0.022719 ± 9.45163e-05 (W 0.00014144) | 0.017519 ± 0.00121583 (W 0.000130236) | · | 🔴 colmat 1.29× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00417 ± 2.58908e-05 (W 3.22056e-05) | 0.00421 ± 1.73205e-05 (W 3.16733e-05) | 0.0032 ± 0.000103923 (W 2.30217e-05) | · | 🔴 colmat 1.30× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00527 ± 3.00056e-05 (W 3.25761e-05) | 0.005169 ± 3.76431e-05 (W 3.11448e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.014699 ± 8.56757e-05 (W 8.5798e-05) | 0.01643 ± 0.000103184 (W 0.000172735) | 0.016929 ± 0.00029829 (W 4.886e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01693 ± 0.0001367 (W 0.000109336) | 0.018999 ± 0.000180666 (W 0.00020868) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.027339 ± 0.000262742 (W 0.000185796) | 0.035159 ± 0.0001249 (W 0.000187681) | 0.042849 ± 0.00012 (W 0.000205152) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040229 ± 0.0012554 (W 0.000416167) | 0.045838 ± 0.000399538 (W 0.00184475) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047358 ± 0.000534821 (W 0.000272441) | 0.067288 ± 0.000231805 (W 0.000335936) | 0.069908 ± 0.000493187 (W 0.000614591) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.054049 ± 0.000204769 (W 0.000472327) | 0.074698 ± 0.000337095 (W 0.000696067) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.156425 ± 0.000584509 (W 0.00139132) | 0.3132 ± 0.00161658 (W 0.0126798) | 0.170524 ± 0.00114262 (W 0.00283128) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.192494 ± 0.000681493 (W 0.00147768) | 0.360768 ± 0.0105486 (W 0.0164656) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.602761 ± 0.00154193 (W 0.00377716) | 1.53661 ± 0.0152748 (W 0.0323109) | 0.715157 ± 0.00636778 (W 0.00462369) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 0.731347 ± 0.00165712 (W 0.00757691) | 1.6241 ± 0.018883 (W 0.0295788) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005879 ± 8.08723e-05 (W 5.45271e-05) | 0.026389 ± 0.000518684 (W 0.000575707) | 0.00476 ± 1.52753e-05 (W 3.34664e-05) | 🔵 colmat 4.49× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02058 ± 0.000149132 (W 5.43535e-05) | 0.121576 ± 0.00416626 (W 0.00108926) | 0.025539 ± 0.000607701 (W 8.05866e-05) | 🔵 colmat 5.91× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.052088 ± 0.00018679 (W 0.00133831) | 0.243302 ± 0.0022579 (W 0.00273973) | 0.076438 ± 0.000207727 (W 0.000236905) | 🔵 colmat 4.67× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107137 ± 0.000543722 (W 0.00053389) | 0.347249 ± 0.00925219 (W 0.00354012) | 0.168075 ± 0.0142164 (W 0.00310781) | 🔵 colmat 3.24× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.377168 ± 0.00603581 (W 0.00237972) | 1.01404 ± 0.00580345 (W 0.00553651) | 0.499164 ± 0.00766514 (W 0.00763774) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 1.13033 ± 0.00260265 (W 0.00333217) | 2.86723 ± 0.0320061 (W 0.00722286) | 1.91324 ± 0.00372403 (W 0.0151902) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011399 ± 6.56531e-05 (W 6.96585e-05) | 0.034059 ± 0.000174738 (W 0.000504113) | 0.01148 ± 6.02522e-05 (W 5.29651e-05) | 🔵 colmat 2.99× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.0128 ± 0.000140096 (W 3.74072e-05) | 0.035889 ± 0.000452364 (W 0.000294709) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.038819 ± 0.00107895 (W 0.000262867) | 0.144945 ± 0.0012406 (W 0.00106191) | 0.129915 ± 0.00113561 (W 0.00286168) | 🔵 colmat 3.73× faster than `faer` | 🔵 colmat 3.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.042609 ± 0.00112545 (W 0.000299321) | 0.148675 ± 0.000541498 (W 0.00107219) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.083247 ± 0.000262806 (W 0.000850746) | 0.286381 ± 0.00467623 (W 0.00243191) | 0.257312 ± 0.00512602 (W 0.00837023) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 3.09× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.113787 ± 0.000780532 (W 0.000828155) | 0.32118 ± 0.00609262 (W 0.00337185) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.156965 ± 0.000835484 (W 0.000447739) | 0.423576 ± 0.00786325 (W 0.00336649) | 0.522994 ± 0.00932742 (W 0.0114792) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.225373 ± 0.000863095 (W 0.00125687) | 0.491174 ± 0.00715642 (W 0.00310164) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.489575 ± 0.00187889 (W 0.00204425) | 1.25316 ± 0.00200132 (W 0.00813484) | 1.8743 ± 0.00396474 (W 0.0163279) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 3.83× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.805235 ± 0.00343871 (W 0.00433896) | 1.30439 ± 0.00212111 (W 0.0135831) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.77673 ± 0.00494951 (W 0.00338902) | 4.09403 ± 0.0325168 (W 0.016797) | 10.2373 ± 0.0229985 (W 0.0411243) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 5.76× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.00256 ± 0.00668683 (W 0.00427387) | 4.27898 ± 0.211777 (W 0.348796) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039468 ± 0.000184609 (W 7.79314e-05) | 0.094597 ± 0.000270617 (W 0.000185068) | 0.079568 ± 0.000147309 (W 4.31891e-05) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039879 ± 0.000175756 (W 9.27863e-05) | 0.094937 ± 0.00023516 (W 0.000777612) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150525 ± 0.00620111 (W 0.000156109) | 0.361428 ± 0.000663172 (W 0.00131017) | 0.144765 ± 0.00127666 (W 0.00102974) | 🔵 colmat 2.40× faster than `faer` | · | `!` between-start range over 5% |
| `svd_values/n64/b1 [api-inclusive]` | 0.145486 ± 0.000713045 (W 0.000181756) | 0.357538 ± 0.00112095 (W 0.00171934) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.364088 ± 0.00230336 (W 0.00136369) | 0.792335 ± 0.00264955 (W 0.00152674) | 0.343269 ± 0.00101737 (W 0.0013737) | 🔵 colmat 2.18× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.362988 ± 0.00196327 (W 0.00134808) | 0.796025 ± 0.00459548 (W 0.00103716) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.662179 ± 0.00294308 (W 0.00260453) | 1.40331 ± 0.00290067 (W 0.00384434) | 0.722748 ± 0.00184308 (W 0.00231623) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.662039 ± 0.00185516 (W 0.00186091) | 1.40082 ± 0.0017975 (W 0.00421402) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.56247 ± 0.00539733 (W 0.00391925) | 6.85337 ± 0.00518524 (W 0.0152049) | 3.97903 ± 0.0337788 (W 0.00531708) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.56135 ± 0.0135259 (W 0.00319728) | 6.83135 ± 0.00722194 (W 0.0066437) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 10.0156 ± 0.0102982 (W 0.0115213) | 27.3018 ± 0.53346 (W 0.0272922) | 31.8305 ± 0.100055 (W 0.0401751) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 10.0319 ± 0.0305965 (W 0.0145914) | 27.3764 ± 0.0279781 (W 0.0477363) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.105566 ± 0.000143493 (W 0.000137253) | 0.123177 ± 0.000470156 (W 0.00066571) | 0.112786 ± 0.000689486 (W 6.98019e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.106026 ± 0.000496367 (W 0.000277718) | 0.123136 ± 0.000220076 (W 0.00108943) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.357749 ± 0.000427552 (W 0.0012852) | 0.63424 ± 0.000515881 (W 0.00142913) | 0.440976 ± 0.00181304 (W 0.00821583) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.358359 ± 0.000636223 (W 0.00129143) | 0.63518 ± 0.000949438 (W 0.00217342) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.741536 ± 0.000189033 (W 0.00123842) | 1.39763 ± 0.00822228 (W 0.00356022) | 0.898782 ± 0.00450779 (W 0.00623958) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.745096 ± 0.00200018 (W 0.00171746) | 1.39799 ± 0.0173747 (W 0.00546009) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.27374 ± 0.00099985 (W 0.00297573) | 1.83141 ± 0.00214852 (W 0.0059816) | 1.62552 ± 0.0122593 (W 0.00864153) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.27824 ± 0.00226232 (W 0.00405617) | 1.83432 ± 0.0010609 (W 0.00414325) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.52684 ± 0.00190589 (W 0.00984651) | 8.49326 ± 0.00669783 (W 0.0098573) | 7.40765 ± 0.0199205 (W 0.0293632) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.5548 ± 0.00762051 (W 0.00895593) | 8.53458 ± 0.0351829 (W 0.0176788) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.6652 ± 0.0335994 (W 0.0152956) | 33.9189 ± 0.43052 (W 0.0374125) | 54.8558 ± 1.71126 (W 0.346089) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 17.7035 ± 0.0397995 (W 0.0229617) | 33.985 ± 0.508234 (W 0.37686) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.040278 ± 0.000392148 (W 0.000198137) | 0.074668 ± 0.000180831 (W 0.000104725) | 0.072127 ± 0.000273094 (W 0.000287408) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.040618 ± 0.000224849 (W 0.000100907) | 0.075348 ± 0.000196419 (W 0.000684599) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103267 ± 0.00108103 (W 0.000337116) | 0.319709 ± 0.00102534 (W 0.0014339) | 0.779385 ± 0.00569091 (W 0.00543677) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 7.55× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.111186 ± 0.00107825 (W 0.000436091) | 0.32101 ± 0.0014198 (W 0.00117152) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.205103 ± 0.00181141 (W 0.0012012) | 0.758636 ± 0.00205826 (W 0.00131459) | 0.668339 ± 0.00612256 (W 0.00853855) | 🔵 colmat 3.70× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.204933 ± 0.00063704 (W 0.00116516) | 0.757306 ± 0.00274578 (W 0.00185335) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.33589 ± 0.00124952 (W 0.000985267) | 1.4444 ± 0.00130331 (W 0.00245701) | 1.1639 ± 0.00563265 (W 0.00889472) | 🔵 colmat 4.30× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.338239 ± 0.00139524 (W 0.00282054) | 1.4476 ± 0.00446581 (W 0.00207951) | - | 🔵 colmat 4.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.13566 ± 0.00176935 (W 0.00203547) | 4.37163 ± 0.00859079 (W 0.0213924) | 4.54753 ± 0.0134876 (W 0.0188212) | 🔵 colmat 3.85× faster than `faer` | 🔵 colmat 4.00× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.13892 ± 0.00841485 (W 0.0027852) | 4.36804 ± 0.00381876 (W 0.0177348) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.48863 ± 0.0289478 (W 0.00821619) | 14.5039 ± 0.0276967 (W 0.0200126) | 22.3799 ± 0.164777 (W 0.0272225) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 4.99× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 4.49822 ± 0.0267996 (W 0.00896834) | 14.6036 ± 0.0533107 (W 0.0195038) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.30388 ± 0.00101528 (W 0.000889573) | - | 0.203863 ± 0.000336482 (W 0.000754289) | - | 🔴 colmat 1.49× slower than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 1.48678 ± 0.0290449 (W 0.00353601) | - | 0.925781 ± 0.00119793 (W 0.00194265) | - | 🔴 colmat 1.61× slower than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.15919 ± 0.00563379 (W 0.00442559) | - | 4.08452 ± 0.0106055 (W 0.00626642) | - | 🔵 colmat 1.29× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.43837 ± 0.0131912 (W 0.00540233) | - | 7.78867 ± 0.0486637 (W 0.0167073) | - | 🔵 colmat 1.43× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 23.3277 ± 0.0631764 (W 0.0191678) | - | 26.9423 ± 0.181361 (W 0.0381415) | - | 🔵 colmat 1.15× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 148.359 ± 0.90967 (W 0.182903) | - | 315.974 ± 2.82131 (W 0.428078) | - | 🔵 colmat 2.13× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00372 ± 5.7735e-06 (W 5.34808e-05) | 0.00449 ± 3.55949e-05 (W 5.36656e-05) | 0.014229 ± 0.000107193 (W 6.28196e-05) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 3.83× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00368 ± 3e-05 (W 7.27956e-05) | 0.00456 ± 2.64575e-05 (W 5.44977e-05) | 0.00669 ± 2.64575e-05 (W 1.84986e-05) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.009109 ± 7.0406e-05 (W 0.000185136) | 0.012129 ± 0.000156205 (W 0.00015723) | 0.048538 ± 0.00114521 (W 0.00239338) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 5.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00905 ± 5.56776e-05 (W 0.000130112) | 0.01228 ± 7.63763e-05 (W 0.00031847) | 0.101566 ± 0.00116315 (W 0.0083206) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 11.22× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018079 ± 0.000277909 (W 0.000307934) | 0.033078 ± 0.000863219 (W 0.000613979) | 0.060758 ± 0.000251496 (W 0.00149224) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.018049 ± 0.000265581 (W 0.000204084) | 0.032209 ± 0.000194251 (W 0.000256963) | 0.181535 ± 0.00177027 (W 0.00599048) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 10.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.031969 ± 0.000205183 (W 0.000246313) | 0.055378 ± 0.000985512 (W 0.000618713) | 0.186934 ± 0.000713933 (W 0.00189948) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 5.85× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.032439 ± 0.000195021 (W 0.00035171) | 0.055758 ± 0.000356978 (W 0.000788999) | 0.352549 ± 0.00354298 (W 0.010668) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 10.87× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.141985 ± 0.00207769 (W 0.00139443) | 0.211894 ± 0.00455179 (W 0.00389698) | 0.895862 ± 0.00210407 (W 0.00420621) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 6.31× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.142575 ± 0.00223396 (W 0.00188147) | 0.215043 ± 0.00426447 (W 0.00494139) | 1.37204 ± 0.0176114 (W 0.0236068) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 9.62× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.03696 ± 0.0104958 (W 0.00363691) | 1.12059 ± 0.101121 (W 0.135452) | 7.30345 ± 0.00866104 (W 0.0161853) | · | 🔵 colmat 7.04× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.03243 ± 0.00417336 (W 0.00438661) | 1.36635 ± 0.145184 (W 0.123719) | 8.35834 ± 0.0504215 (W 0.0153037) | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.76 of the difference) | 🔵 colmat 8.10× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00871 ± 4.93288e-05 (W 6.87837e-05) | 0.007259 ± 5.83981e-05 (W 3.31391e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010229 ± 9.72471e-05 (W 7.89576e-05) | 0.00777 ± 8.14453e-05 (W 5.42605e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.033519 ± 0.00025697 (W 0.000371228) | 0.032459 ± 0.000170392 (W 0.000102592) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.036739 ± 0.000326548 (W 0.000341096) | 0.032139 ± 0.000799812 (W 0.000195908) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.083708 ± 0.000353394 (W 0.00104374) | 0.081357 ± 0.000628517 (W 0.000959975) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.113906 ± 0.000687895 (W 0.00123105) | 0.081868 ± 0.000330767 (W 0.000963428) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.133386 ± 0.000420991 (W 0.000803716) | 0.362008 ± 0.00138536 (W 0.00246909) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.204753 ± 0.00108827 (W 0.00117735) | 0.178615 ± 0.001065 (W 0.00072912) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.421596 ± 0.00110619 (W 0.00231607) | 2.72997 ± 0.0273658 (W 0.0151414) | - | 🔵 colmat 6.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.840664 ± 0.00350477 (W 0.00350881) | 1.00957 ± 0.0466878 (W 0.00590912) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.53796 ± 0.00961316 (W 0.00286286) | 9.28842 ± 0.15359 (W 0.106682) | - | 🔵 colmat 6.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.24383 ± 0.0172177 (W 0.00365362) | 4.56796 ± 0.0135839 (W 0.0118595) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.011839 ± 0.00025036 (W 6.37989e-05) | 0.00925 ± 3.60555e-05 (W 3.31843e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01503 ± 1.0504e-05 (W 4.749e-05) | 0.01045 ± 3.21455e-05 (W 5.78818e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.060138 ± 0.000379781 (W 0.000577867) | 0.056039 ± 0.000175889 (W 0.00014957) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.069708 ± 0.000416333 (W 0.000813849) | 0.060578 ± 0.000152753 (W 0.000278532) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.133135 ± 0.00336369 (W 0.000511709) | 0.170395 ± 0.000466944 (W 0.00108097) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.147906 ± 0.00326839 (W 0.000988215) | 0.175785 ± 0.000501189 (W 0.000884239) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.240272 ± 0.00177456 (W 0.00227428) | 0.520163 ± 0.00341414 (W 0.00422124) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.249012 ± 0.00135537 (W 0.000964225) | 0.510294 ± 0.00311501 (W 0.00411614) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.884742 ± 0.0101012 (W 0.00240603) | 4.20258 ± 0.0216872 (W 0.00974598) | - | 🔵 colmat 4.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.32196 ± 0.00495072 (W 0.00383624) | 4.17008 ± 0.123341 (W 0.009925) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 3.99062 ± 0.00818636 (W 0.00580382) | 17.1077 ± 0.235503 (W 0.0233342) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.69208 ± 0.00337584 (W 0.00905862) | 16.6696 ± 0.331173 (W 0.0233421) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00346 ± 9.07377e-05 (W 1.58114e-05) | 0.00852 ± 3.60555e-05 (W 1.94731e-05) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00357 ± 4.04145e-05 (W 4.04252e-05) | 0.0035 ± 0.00011547 (W 0.000101391) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01736 ± 2.13776e-05 (W 8.9584e-05) | 0.067748 ± 0.000439811 (W 0.000863113) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0181 ± 9.07377e-05 (W 6.62065e-05) | 0.020349 ± 0.000100135 (W 3.59625e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.041609 ± 0.00014405 (W 0.000166689) | 0.103227 ± 0.000106522 (W 0.000611192) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044398 ± 0.000293082 (W 0.00022887) | 0.050558 ± 0.000290057 (W 0.000293546) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.071238 ± 0.000548298 (W 0.000111455) | 0.341979 ± 0.0836761 (W 0.064652) | - | 🔵 colmat 4.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.082998 ± 0.000346458 (W 0.000111478) | 0.098067 ± 0.000510718 (W 0.000786717) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.232983 ± 0.000900221 (W 0.000909064) | 0.905932 ± 0.00682133 (W 0.108729) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.276202 ± 0.00251728 (W 0.00216611) | 0.489245 ± 0.0300197 (W 0.0150068) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.769086 ± 0.00376996 (W 0.00160539) | 2.18739 ± 0.131972 (W 0.115999) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.19307 ± 0.0153302 (W 0.0111566) | 1.88625 ± 0.032329 (W 0.0290163) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00084 ± 5.7735e-06 (W 1.92354e-05) | 0.0007 ± 5.7735e-06 (W 1.92354e-05) | 0.00086 ± 5.7735e-06 (W 2.77489e-05) | 🔴 colmat 1.20× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00198 ± 1.1547e-05 (W 1.87083e-05) | 0.00172 ± 1.1547e-05 (W 1.87083e-05) | 0.0018 ± 2.3094e-05 (W 2.38747e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00353 ± 3.15753e-05 (W 2.74991e-05) | 0.0032 ± 2.08167e-05 (W 2.48998e-05) | 0.00291 ± 5.7735e-06 (W 1.44637e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.005359 ± 2.28108e-05 (W 3.44413e-05) | 0.00481 ± 5.2915e-05 (W 4.67889e-05) | 0.00423 ± 2.3094e-05 (W 1.49399e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01269 ± 3.84318e-05 (W 6.99521e-05) | 0.01521 ± 4.50925e-05 (W 7.38871e-05) | 0.01162 ± 5.23482e-05 (W 5.03716e-05) | 🔵 colmat 1.20× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030889 ± 0.000104403 (W 0.000281278) | 0.038929 ± 0.00101259 (W 0.000277543) | 0.043578 ± 7.25971e-05 (W 0.000209708) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0089 ± 6.245e-05 (W 5.19452e-05) | 0.00794 ± 0.000100167 (W 2.37318e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011179 ± 1.18462e-05 (W 5.87478e-05) | 0.00863 ± 6.02522e-05 (W 6.57282e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032719 ± 0.000126623 (W 0.000198618) | 0.033489 ± 0.00015695 (W 9.69536e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.037859 ± 0.00025452 (W 0.00016908) | 0.033579 ± 0.000159478 (W 0.000102956) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.065608 ± 0.000522717 (W 0.000368714) | 0.082767 ± 0.000757452 (W 0.000483161) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.073407 ± 0.000446923 (W 0.00030788) | 0.083717 ± 0.000152753 (W 0.00070232) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108077 ± 0.000583413 (W 0.000348559) | 0.247332 ± 0.00107351 (W 0.00124048) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.127026 ± 0.00041138 (W 0.000466307) | 0.172614 ± 0.000520535 (W 0.00177158) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.403618 ± 0.000381799 (W 0.00167906) | 2.06645 ± 0.0118461 (W 0.0181221) | - | 🔵 colmat 5.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.484025 ± 0.00402691 (W 0.00139662) | 0.9483 ± 0.0112357 (W 0.0085012) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.4796 ± 0.000971832 (W 0.00250234) | 7.54581 ± 0.0192349 (W 0.0430872) | - | 🔵 colmat 5.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.25327 ± 0.145469 (W 0.0366148) | 4.39908 ± 0.0083274 (W 0.0116908) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02529 ± 0.00070883 (W 0.000571724) | 0.045348 ± 0.000185599 (W 0.00055374) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.059478 ± 0.000615169 (W 0.00014025) | 0.208394 ± 0.00384639 (W 0.00251068) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.167045 ± 0.00327751 (W 0.00157759) | 0.410846 ± 0.00079754 (W 0.00496048) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.261052 ± 0.000800175 (W 0.00180862) | 0.704117 ± 0.00532801 (W 0.00478216) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.826504 ± 0.00271528 (W 0.00200908) | 3.28063 ± 0.0418504 (W 0.0177643) | - | 🔵 colmat 3.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.53148 ± 0.0061635 (W 0.00456933) | 13.0038 ± 0.0897073 (W 0.0542559) | - | 🔵 colmat 5.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.042309 ± 0.000342199 (W 0.000360105) | 0.066347 ± 0.00070157 (W 0.000419349) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024359 ± 0.0001195 (W 8.94215e-05) | 0.060748 ± 0.000549939 (W 0.000658719) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.097707 ± 0.000147309 (W 0.000297204) | 0.269361 ± 0.00242681 (W 0.00307882) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.118417 ± 0.000649415 (W 0.00119658) | 0.240963 ± 0.00413022 (W 0.00267098) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.232293 ± 0.000910293 (W 0.0012124) | 0.513053 ± 0.00466753 (W 0.00501717) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.305241 ± 0.00188951 (W 0.00158784) | 0.480545 ± 0.00664996 (W 0.00319123) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.371169 ± 0.00324028 (W 0.00143036) | 0.886473 ± 0.00931095 (W 0.00413163) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.508105 ± 0.00114877 (W 0.0028486) | 0.794927 ± 0.0164768 (W 0.00430054) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.18068 ± 0.00310294 (W 0.00390426) | 3.83478 ± 0.0270562 (W 0.022558) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.8428 ± 0.0070733 (W 0.00622032) | 2.56427 ± 0.0962523 (W 0.162768) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.99796 ± 0.0339597 (W 0.0095734) | 16.406 ± 0.0823606 (W 0.0600176) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.19452 ± 0.0112358 (W 0.00918012) | 11.1217 ± 0.935353 (W 0.654466) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050558 ± 0.000159427 (W 6.14589e-05) | 0.107767 ± 0.000119304 (W 0.00087887) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.050888 ± 0.000236792 (W 0.000107589) | 0.107166 ± 0.00018037 (W 0.00093082) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.218723 ± 0.000464317 (W 0.000561133) | 0.427187 ± 0.0014741 (W 0.00125233) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.218253 ± 0.000832412 (W 0.00083467) | 0.427876 ± 0.00181287 (W 0.00185145) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.496505 ± 0.00142866 (W 0.00260247) | 0.990179 ± 0.00542513 (W 0.00353847) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.496554 ± 0.00199612 (W 0.00139763) | 0.993909 ± 0.00217362 (W 0.00712731) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.854824 ± 0.00277299 (W 0.002357) | 1.95552 ± 0.00341322 (W 0.0196369) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.857554 ± 0.00550287 (W 0.00297575) | 1.96271 ± 0.00347115 (W 0.00770718) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.99852 ± 0.141283 (W 0.00336975) | 11.0802 ± 0.0121844 (W 0.0792137) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 3.96391 ± 0.00870442 (W 0.00392388) | 11.0273 ± 0.125376 (W 0.049466) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 18.465 ± 0.760338 (W 0.0306354) | 35.7353 ± 0.76896 (W 0.0611989) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 18.3783 ± 0.876893 (W 0.0393052) | 35.4516 ± 0.0344581 (W 0.0891487) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.132456 ± 0.00126116 (W 0.000337594) | 0.156025 ± 0.00122967 (W 0.00120754) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.131836 ± 0.000193667 (W 0.000437085) | 0.156055 ± 0.00112607 (W 0.000720104) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.472355 ± 0.00052653 (W 0.00166165) | 0.736518 ± 0.000215224 (W 0.00200429) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.474706 ± 0.00129 (W 0.00140786) | 0.741108 ± 0.00138225 (W 0.00205157) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.96399 ± 0.00360918 (W 0.00164709) | 1.78881 ± 0.00252454 (W 0.0047966) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.966141 ± 0.00401085 (W 0.00259447) | 1.80022 ± 0.00577104 (W 0.00717149) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.61575 ± 0.00412129 (W 0.00486433) | 2.56237 ± 0.000739474 (W 0.00701485) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.63213 ± 0.00324034 (W 0.00769966) | 2.5683 ± 0.00344479 (W 0.00616349) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.60331 ± 0.0255022 (W 0.0154647) | 13.4545 ± 0.0698046 (W 0.0825459) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.60747 ± 0.158041 (W 0.0129093) | 13.7546 ± 0.0765481 (W 0.141545) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 31.0719 ± 0.758931 (W 0.330499) | 46.4309 ± 0.111623 (W 0.109858) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 31.3361 ± 0.124859 (W 0.0478356) | 47.2779 ± 0.489221 (W 0.401285) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051619 ± 0.00034961 (W 9.507e-05) | 0.093767 ± 5.68624e-05 (W 0.000680184) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.051829 ± 0.000447046 (W 0.00021547) | 0.094187 ± 0.000170978 (W 0.000291484) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.153675 ± 0.000575702 (W 0.000529073) | 0.394638 ± 0.000617441 (W 0.000950579) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.153925 ± 0.000314325 (W 0.000395691) | 0.396847 ± 0.00117577 (W 0.00128955) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.289441 ± 0.00134349 (W 0.00168665) | 0.926262 ± 0.00131141 (W 0.00350508) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.293741 ± 0.000714421 (W 0.000981819) | 0.931141 ± 7.50555e-05 (W 0.00132893) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.489205 ± 0.00227166 (W 0.00157352) | 1.81176 ± 0.0038481 (W 0.00387017) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.497484 ± 0.00248987 (W 0.0013984) | 1.81753 ± 0.0013405 (W 0.00340677) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.84968 ± 0.0109482 (W 0.0102059) | 6.97027 ± 0.0167923 (W 0.0156411) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.87047 ± 0.00124156 (W 0.00210705) | 7.07456 ± 0.0423049 (W 0.00461398) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.63885 ± 0.0322067 (W 0.012669) | 24.3567 ± 0.729973 (W 0.084238) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 8.77731 ± 0.0259631 (W 0.0153341) | 23.7559 ± 0.132202 (W 0.079664) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.408177 ± 0.00159757 (W 0.00101578) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.21967 ± 0.00190686 (W 0.00857976) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.75716 ± 0.00262013 (W 0.0164582) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3746 ± 0.0124732 (W 0.00833603) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 44.4508 ± 0.286932 (W 0.0692673) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 173.424 ± 1.10633 (W 0.199846) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00695 ± 0.000222442 (W 9.11663e-05) | 0.0139 ± 3.99625e-05 (W 4.42854e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00735 ± 8.49725e-05 (W 0.000178161) | 0.01396 ± 2.3094e-05 (W 7.70863e-05) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.022949 ± 0.000162891 (W 0.000194008) | 0.036489 ± 0.000203397 (W 0.00040635) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022249 ± 6.56531e-05 (W 0.000285756) | 0.036659 ± 0.000190875 (W 0.000520238) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.047229 ± 6.02771e-05 (W 0.000421442) | 0.079128 ± 0.000255069 (W 0.000360386) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.047488 ± 0.000320282 (W 0.000443857) | 0.078688 ± 0.000312549 (W 0.000362925) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.098247 ± 0.000615332 (W 0.00100154) | 0.128276 ± 0.0004032 (W 0.0012778) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.097837 ± 0.000101489 (W 0.000765134) | 0.127506 ± 0.000823731 (W 0.00216716) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.425767 ± 0.00270987 (W 0.00195558) | 0.561693 ± 0.00346168 (W 0.0200133) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.428557 ± 0.0019121 (W 0.00224509) | 0.571272 ± 0.0073884 (W 0.0291593) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.7602 ± 0.0107817 (W 0.0061139) | 3.50091 ± 0.389091 (W 0.396101) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.76588 ± 0.032457 (W 0.00844447) | 3.50665 ± 0.4002 (W 0.367038) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00774 ± 3.05505e-05 (W 4.69074e-05) | 0.006719 ± 6.05833e-05 (W 2.63097e-05) | 0.00455 ± 5.03322e-05 (W 3.56371e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.70× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0091 ± 5.34821e-05 (W 4.06608e-05) | 0.00787 ± 4.04145e-05 (W 3.82126e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028169 ± 0.000127671 (W 0.000247742) | 0.027569 ± 3.51188e-05 (W 6.17754e-05) | 0.023229 ± 0.000217945 (W 0.000141263) | · | 🔴 colmat 1.21× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.032749 ± 9e-05 (W 0.000266066) | 0.031009 ± 7.50555e-05 (W 0.000896895) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.057308 ± 0.000314325 (W 0.000359068) | 0.072427 ± 0.000184481 (W 0.00101366) | 0.086847 ± 0.00109768 (W 0.00202806) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.103666 ± 0.000671652 (W 0.000618452) | 0.080958 ± 0.00060909 (W 0.000957054) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.097977 ± 0.000136163 (W 0.000455444) | 0.144236 ± 0.000619508 (W 0.001209) | 0.071098 ± 0.000539593 (W 0.00042494) | 🔵 colmat 1.47× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.189844 ± 0.00244276 (W 0.00130842) | 0.156635 ± 0.000795005 (W 0.000862958) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.373208 ± 0.00128959 (W 0.00241327) | 0.716338 ± 0.00340967 (W 0.0088912) | 0.419586 ± 0.0017722 (W 0.00779398) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.776935 ± 0.00177755 (W 0.00279346) | 0.766935 ± 0.00209969 (W 0.0082819) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.41482 ± 0.00483962 (W 0.00305236) | 2.51839 ± 0.00716306 (W 0.0219479) | 1.65672 ± 0.00063394 (W 0.00781671) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.99398 ± 0.0118513 (W 0.00572245) | 2.70885 ± 0.0189472 (W 0.0128853) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01222 ± 0.000283244 (W 5.22618e-05) | 0.00921 ± 1.95021e-05 (W 3.01048e-05) | 0.109637 ± 0.000815958 (W 7.11428e-05) | 🔴 colmat 1.33× slower than `faer` | 🔵 colmat 8.97× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013519 ± 0.0001795 (W 5.65712e-05) | 0.01047 ± 3.4641e-05 (W 6.14028e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.060688 ± 0.000601027 (W 0.000453409) | 0.056368 ± 0.000181751 (W 0.00013703) | 1.81755 ± 0.00888746 (W 0.00346393) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 29.95× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.066117 ± 0.000354876 (W 0.000568307) | 0.059348 ± 6.65833e-05 (W 0.000252923) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.135775 ± 0.00421852 (W 0.000870679) | 0.171454 ± 0.00051449 (W 0.000793801) | 6.28124 ± 0.0140511 (W 0.0100022) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 46.26× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.180224 ± 0.000626844 (W 0.00261992) | 0.174375 ± 0.000282029 (W 0.000906294) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.225653 ± 0.00162592 (W 0.00148908) | 0.487875 ± 0.00151848 (W 0.00422707) | 14.9579 ± 0.0201328 (W 0.0111993) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 66.29× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.31456 ± 0.00287274 (W 0.00224058) | 0.490525 ± 0.00086904 (W 0.00401467) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.866763 ± 0.00400276 (W 0.00300234) | 3.87371 ± 0.00930492 (W 0.0072168) | 117.855 ± 0.102925 (W 0.168576) | 🔵 colmat 4.47× faster than `faer` | 🔵 colmat 135.97× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.24336 ± 0.0117283 (W 0.00348184) | 3.84811 ± 0.00843679 (W 0.00660802) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.00532 ± 0.0428746 (W 0.00543552) | 15.3178 ± 0.126361 (W 0.0501958) | 984.205 ± 26.109 (W 0.369917) | 🔵 colmat 3.82× faster than `faer` | 🔵 colmat 245.72× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.42674 ± 0.0269824 (W 0.00990336) | 14.6899 ± 0.0575179 (W 0.0243714) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00294 ± 5.74195e-05 (W 1.64317e-05) | 0.003 ± 1.1547e-05 (W 1.30077e-05) | 0.029399 ± 0.000156205 (W 9.20326e-05) | · | 🔵 colmat 10.00× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00363 ± 6.02771e-05 (W 3.67423e-05) | 0.00349 ± 2.08167e-05 (W 2.24767e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01578 ± 4.78226e-05 (W 0.000156308) | 0.01853 ± 6.00028e-05 (W 4.53905e-05) | 0.067988 ± 0.00124163 (W 0.00137519) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 4.31× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01786 ± 0.00012287 (W 8.10142e-05) | 0.020079 ± 8.50706e-05 (W 5.40398e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039119 ± 0.000173494 (W 0.000182744) | 0.045569 ± 0.000487453 (W 0.000296336) | 0.107706 ± 0.00151406 (W 0.00396585) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043959 ± 6.64605e-05 (W 0.000222052) | 0.050278 ± 0.000211266 (W 0.000923205) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067568 ± 0.000233731 (W 0.000196291) | 0.082607 ± 0.000441059 (W 0.000295241) | 0.154625 ± 0.000700726 (W 0.00296615) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.075867 ± 0.000221789 (W 0.000235258) | 0.089867 ± 0.000378083 (W 0.000841523) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.218033 ± 0.000720208 (W 0.00105315) | 0.370258 ± 0.0196616 (W 0.0148126) | 0.394178 ± 0.00388496 (W 0.00515455) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.252892 ± 0.000440492 (W 0.00102293) | 0.404577 ± 0.000985951 (W 0.0137725) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.731417 ± 0.00979954 (W 0.00312821) | 1.06071 ± 0.0277303 (W 0.0340999) | 1.07986 ± 0.00695707 (W 0.00487442) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.00143 ± 0.00181733 (W 0.00558003) | 1.17219 ± 0.0120396 (W 0.0288897) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00084 ± 1e-05 (W 1.92354e-05) | 0.00081 ± 5.7735e-06 (W 1.64317e-05) | 0.00077 ± 0 (W 2.38747e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00202 ± 2.51661e-05 (W 2.70185e-05) | 0.00189 ± 5.7735e-05 (W 1.81659e-05) | 0.00164 ± 1.1547e-05 (W 2.70185e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.77 of the difference) | 🔴 colmat 1.23× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00354 ± 4.6188e-05 (W 2.76442e-05) | 0.00335 ± 9.2376e-05 (W 2.30261e-05) | 0.00279 ± 3.60555e-05 (W 2.02534e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.84 of the difference) | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0057 ± 2.3388e-05 (W 2.30911e-05) | 0.005739 ± 1.70392e-05 (W 1.92925e-05) | 0.004199 ± 2.51064e-05 (W 1.93442e-05) | · | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01437 ± 8.24035e-05 (W 0.000152467) | 0.016629 ± 0.000905704 (W 0.000105855) | 0.01251 ± 0.000187172 (W 8.19652e-05) | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.77 of the difference) | 🔴 colmat 1.15× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.037979 ± 0.00054151 (W 0.000326867) | 0.044529 ± 2.60832e-05 (W 0.000780903) | 0.046689 ± 0.00045299 (W 0.000310052) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00833 ± 6.245e-05 (W 5.16749e-05) | 0.007399 ± 7.51465e-05 (W 3.28055e-05) | 0.00513 ± 0.000744204 (W 0.00016281) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.62× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009909 ± 5.1449e-05 (W 4.03026e-05) | 0.008659 ± 5.80259e-05 (W 4.51807e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030099 ± 6e-05 (W 0.000219135) | 0.029599 ± 9.49228e-05 (W 7.32612e-05) | 0.022309 ± 0.00123175 (W 0.000313007) | · | 🔴 colmat 1.35× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.033569 ± 0.000100664 (W 0.000114931) | 0.032489 ± 0.000208087 (W 6.05805e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.057528 ± 0.000217792 (W 0.000307604) | 0.075548 ± 0.000108583 (W 0.000918046) | 0.082148 ± 0.00115235 (W 0.000614915) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.103277 ± 0.000875837 (W 0.00223114) | 0.081937 ± 0.000142818 (W 0.00115144) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.096997 ± 0.000633193 (W 0.000658825) | 0.136656 ± 0.00035689 (W 0.00176594) | 0.069298 ± 0.000525728 (W 0.000503967) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.188734 ± 0.00123739 (W 0.00224294) | 0.151306 ± 0.000439932 (W 0.00130028) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.360289 ± 0.000466366 (W 0.00112399) | 0.628742 ± 0.00426733 (W 0.00820026) | 0.33269 ± 0.00175355 (W 0.00417845) | 🔵 colmat 1.75× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.419187 ± 0.00206612 (W 0.00224293) | 0.67713 ± 0.00295583 (W 0.00418792) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.29858 ± 0.00589245 (W 0.00263962) | 2.23878 ± 0.014118 (W 0.0200781) | 1.29576 ± 0.00398559 (W 0.00825653) | 🔵 colmat 1.72× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 1.71696 ± 0.0138288 (W 0.00835572) | 2.57323 ± 0.0124416 (W 0.0100065) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.010109 ± 4.95681e-05 (W 2.61209e-05) | 0.036339 ± 0.000871225 (W 0.000519129) | 0.01272 ± 7.19745e-05 (W 4.05869e-05) | 🔵 colmat 3.59× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052379 ± 0.000496045 (W 5.88235e-05) | 0.163315 ± 0.00279864 (W 0.00169099) | 0.060348 ± 0.0003005 (W 0.000142232) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.156475 ± 0.00101412 (W 0.000521292) | 0.323179 ± 0.00450711 (W 0.0017021) | 0.172284 ± 0.00198649 (W 0.000941309) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.243423 ± 0.00272454 (W 0.000866482) | 0.474406 ± 0.00593488 (W 0.00240501) | 0.377119 ± 0.00323444 (W 0.00137048) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.779435 ± 0.00312572 (W 0.00196946) | 1.57882 ± 0.00777953 (W 0.00718498) | 1.94087 ± 0.0169422 (W 0.0199903) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 2.40441 ± 0.010748 (W 0.00713692) | 5.12486 ± 0.00376679 (W 0.0351728) | 7.82373 ± 0.0554386 (W 0.0172154) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021439 ± 0.000423202 (W 3.2912e-05) | 0.057239 ± 0.000616382 (W 0.000533104) | 0.02418 ± 8.63153e-05 (W 4.41158e-05) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.02323 ± 0.000216288 (W 6.8987e-05) | 0.060258 ± 0.00101589 (W 0.000711416) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.085997 ± 0.000395769 (W 0.000294286) | 0.215283 ± 0.000822861 (W 0.00225279) | 0.160575 ± 0.00113368 (W 0.00276641) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.114346 ± 0.000117189 (W 0.00113732) | 0.240482 ± 0.00165227 (W 0.00179879) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.214723 ± 0.00178679 (W 0.000812816) | 0.410227 ± 0.00120674 (W 0.00113229) | 0.334849 ± 0.0032888 (W 0.00640208) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.29818 ± 0.00175243 (W 0.00206776) | 0.481955 ± 0.00234095 (W 0.00255537) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.342959 ± 0.00170146 (W 0.00163029) | 0.640951 ± 0.00607403 (W 0.00145733) | 0.6282 ± 0.0018146 (W 0.00744209) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.491616 ± 0.0053444 (W 0.00158131) | 0.779477 ± 0.00717868 (W 0.00456726) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.1096 ± 0.00351132 (W 0.00414686) | 2.17321 ± 0.0147391 (W 0.0139249) | 2.82076 ± 0.00466364 (W 0.0239698) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.76351 ± 0.00629264 (W 0.00413113) | 2.41763 ± 0.105076 (W 0.172553) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.4265 ± 0.00666061 (W 0.0115807) | 8.26171 ± 0.0336861 (W 0.0347559) | 12.0216 ± 0.0177399 (W 0.0433552) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 6.90079 ± 0.0641381 (W 0.0096807) | 8.52811 ± 0.0483045 (W 0.338802) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.051199 ± 5.57704e-05 (W 8.67081e-05) | 0.106036 ± 0.000495127 (W 0.00143758) | 0.063418 ± 0.000297153 (W 0.00116234) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.051268 ± 0.00125134 (W 8.13468e-05) | 0.106007 ± 0.000263319 (W 0.000160755) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.216693 ± 0.000679877 (W 0.000866672) | 0.409127 ± 0.00182426 (W 0.00131068) | 0.226973 ± 0.00121791 (W 0.00104048) | 🔵 colmat 1.89× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.216683 ± 0.000588473 (W 0.00119883) | 0.411337 ± 0.000459021 (W 0.00130971) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.494545 ± 0.0030094 (W 0.00145745) | 0.971369 ± 0.00115296 (W 0.0011743) | 0.554463 ± 0.00138645 (W 0.00108302) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.498904 ± 0.00386429 (W 0.00082241) | 0.978699 ± 0.0132122 (W 0.00222393) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.843994 ± 0.00284415 (W 0.00190775) | 1.93639 ± 0.00319176 (W 0.00701898) | 1.16397 ± 0.0144905 (W 0.00322811) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.844325 ± 0.00341254 (W 0.0018871) | 1.93428 ± 0.00244361 (W 0.00373198) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.7476 ± 0.0189511 (W 0.00721876) | 10.7393 ± 0.027561 (W 0.0645927) | 6.83038 ± 0.0585894 (W 0.0108043) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.7263 ± 0.00553061 (W 0.00381014) | 10.7364 ± 0.0444726 (W 0.0676392) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 16.5418 ± 0.0137667 (W 0.0160433) | 33.7074 ± 0.169865 (W 0.0682712) | 32.7476 ± 0.161294 (W 0.595307) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 16.5307 ± 0.0327597 (W 0.016328) | 33.7819 ± 0.0512426 (W 0.0528007) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.130386 ± 0.00163012 (W 0.000418306) | 0.154265 ± 0.000286287 (W 0.00103684) | 0.140096 ± 0.000640383 (W 0.00120654) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.129587 ± 0.000152808 (W 0.000779475) | 0.154095 ± 0.000895396 (W 0.000960666) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.467385 ± 0.00142442 (W 0.00229253) | 0.755155 ± 0.00172277 (W 0.00202202) | 0.555253 ± 0.00257427 (W 0.0017188) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.468415 ± 0.00146081 (W 0.00179301) | 0.759256 ± 0.000903346 (W 0.00178252) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.96148 ± 0.00399544 (W 0.0017452) | 1.7607 ± 0.00238737 (W 0.00714208) | 1.34464 ± 0.00994757 (W 0.00810976) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.968111 ± 0.00408982 (W 0.00284559) | 1.77099 ± 0.00364215 (W 0.00279594) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.59122 ± 0.0044834 (W 0.00296485) | 2.55263 ± 0.0112865 (W 0.0080954) | 2.3302 ± 0.0106885 (W 0.00829874) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.60068 ± 0.000406875 (W 0.00248577) | 2.56227 ± 0.005818 (W 0.00959858) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.30185 ± 0.0155189 (W 0.0134551) | 13.1715 ± 0.0716413 (W 0.0713381) | 11.3328 ± 0.0159073 (W 0.0389743) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 6.33494 ± 0.01251 (W 0.0058469) | 13.1929 ± 0.159991 (W 0.0858443) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 28.1016 ± 0.0446811 (W 0.0313826) | 44.6998 ± 0.158811 (W 0.0775073) | 59.2052 ± 2.05085 (W 1.28569) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 28.166 ± 0.0838493 (W 0.0434717) | 45.006 ± 0.641604 (W 0.147057) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051179 ± 0.000289155 (W 0.000153383) | 0.093787 ± 0.000296142 (W 0.000177679) | 0.099416 ± 0.000411801 (W 0.000858854) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.051588 ± 0.000246982 (W 0.000255916) | 0.094087 ± 0.000171561 (W 0.000856276) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.153215 ± 0.00059808 (W 0.000604971) | 0.394487 ± 0.000735192 (W 0.00151285) | 0.431136 ± 0.0015263 (W 0.00253671) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.154385 ± 0.00116122 (W 0.000850412) | 0.398487 ± 0.000923954 (W 0.00248246) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.28956 ± 0.00178153 (W 0.00129558) | 0.928212 ± 0.00124736 (W 0.00130088) | 1.0319 ± 0.00479041 (W 0.00711432) | 🔵 colmat 3.21× faster than `faer` | 🔵 colmat 3.56× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.294161 ± 0.00270613 (W 0.00123781) | 0.931311 ± 0.00122072 (W 0.00358241) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.483105 ± 0.0023853 (W 0.00150181) | 1.80379 ± 0.00136061 (W 0.00276318) | 1.9723 ± 0.0136586 (W 0.00566172) | 🔵 colmat 3.73× faster than `faer` | 🔵 colmat 4.08× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.485815 ± 0.00256521 (W 0.00180693) | 1.81193 ± 0.00143096 (W 0.0030323) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.80797 ± 0.0029764 (W 0.00333168) | 6.90436 ± 0.00708476 (W 0.00739131) | 10.6968 ± 0.0730107 (W 0.0131885) | 🔵 colmat 3.82× faster than `faer` | 🔵 colmat 5.92× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.82116 ± 0.0028031 (W 0.00231531) | 6.92099 ± 0.0320952 (W 0.0169316) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.50713 ± 0.0626396 (W 0.0204504) | 22.8284 ± 0.197123 (W 0.0472304) | 71.71 ± 0.994679 (W 0.0704707) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 8.43× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 8.60389 ± 0.0143782 (W 0.0099958) | 23.0121 ± 0.0567687 (W 0.198865) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.406947 ± 0.00086512 (W 0.00141601) | - | 1.1059 ± 0.00578771 (W 0.0033052) | - | 🔵 colmat 2.72× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.2009 ± 0.00072879 (W 0.00456921) | - | 5.89946 ± 0.0134701 (W 0.00446941) | - | 🔵 colmat 2.68× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.91237 ± 0.0170115 (W 0.0129865) | - | 11.4883 ± 0.0239365 (W 0.0205433) | - | 🔵 colmat 1.94× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.4831 ± 0.00388155 (W 0.0119332) | - | 21.3217 ± 0.0485906 (W 0.0185877) | - | 🔵 colmat 2.03× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 43.6025 ± 0.0387102 (W 0.0320858) | - | 70.6892 ± 1.10423 (W 0.109802) | - | 🔵 colmat 1.62× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 168.635 ± 0.273711 (W 0.0718803) | - | 418.18 ± 2.28935 (W 1.56555) | - | 🔵 colmat 2.48× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00719 ± 5.50757e-05 (W 9.81641e-05) | 0.013829 ± 3.72872e-05 (W 7.11843e-05) | 0.067088 ± 0.000223108 (W 0.00111745) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 9.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.007289 ± 5.67186e-05 (W 0.000114049) | 0.01378 ± 5.19615e-06 (W 3.66101e-05) | 0.01096 ± 3.60555e-05 (W 4.62093e-05) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.022789 ± 0.000134288 (W 7.25948e-05) | 0.036759 ± 0.00013476 (W 0.000269342) | 0.100097 ± 0.000655057 (W 0.00160463) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 4.39× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.02269 ± 0.000210317 (W 0.000232732) | 0.036818 ± 0.000202007 (W 0.000155281) | 0.097866 ± 0.0015527 (W 0.00250147) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 4.31× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.045879 ± 0.000225019 (W 0.000183219) | 0.077867 ± 0.00013308 (W 0.000813357) | 0.130926 ± 0.00239953 (W 0.00165397) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.046069 ± 0.000248154 (W 0.000286027) | 0.077528 ± 0.000652649 (W 0.000294196) | 0.159204 ± 0.000747937 (W 0.00841354) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 3.46× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.095987 ± 0.000944405 (W 0.000767408) | 0.123526 ± 0.00042194 (W 0.00113587) | 0.350828 ± 0.000557764 (W 0.00233456) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.097197 ± 0.000264575 (W 0.000692301) | 0.123876 ± 0.000482276 (W 0.00112145) | 0.250052 ± 0.00218829 (W 0.00425949) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.423686 ± 0.00393575 (W 0.00135878) | 0.563253 ± 0.0242954 (W 0.0277029) | 2.15704 ± 0.0450612 (W 0.00945205) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 5.09× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.425616 ± 0.00124088 (W 0.00212674) | 0.518414 ± 0.00160606 (W 0.0225609) | 0.922891 ± 0.00246794 (W 0.00377241) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.74859 ± 0.0146168 (W 0.00325603) | 3.73034 ± 0.0208395 (W 0.511114) | 9.68692 ± 0.550645 (W 0.0194365) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.75468 ± 0.0110695 (W 0.00632824) | 3.50592 ± 0.121981 (W 0.456582) | 4.23617 ± 0.00600537 (W 0.0210645) | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 1.54× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00438 ± 3.51188e-05 (W 2.7408e-05) | 0.005199 ± 2.6839e-05 (W 2.76442e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00554 ± 7.26659e-05 (W 6.56826e-05) | 0.00476 ± 1.47309e-05 (W 2.58844e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01332 ± 0.000145558 (W 5.1305e-05) | 0.023329 ± 7.93725e-05 (W 0.000165016) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01791 ± 0.000162225 (W 0.0001111) | 0.01743 ± 0.000115154 (W 0.000161274) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042318 ± 0.00107472 (W 0.00162742) | 0.059279 ± 0.000346151 (W 0.00039681) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.037289 ± 0.000162583 (W 0.000330754) | 0.041539 ± 0.000730801 (W 0.000769508) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.064878 ± 0.000798394 (W 0.00149561) | 0.113307 ± 0.00112494 (W 0.000807445) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059258 ± 3.51188e-05 (W 0.000411714) | 0.076208 ± 0.000667081 (W 0.000603743) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.148705 ± 0.000548024 (W 0.000763199) | 0.97152 ± 0.0130634 (W 0.010165) | - | 🔵 colmat 6.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.281251 ± 0.000931146 (W 0.00107648) | 0.378549 ± 0.00432311 (W 0.00431898) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.527583 ± 0.00366516 (W 0.00241834) | 4.78899 ± 0.0616725 (W 0.0726092) | - | 🔵 colmat 9.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.11978 ± 0.001634 (W 0.0032611) | 2.0356 ± 0.0435539 (W 0.0699576) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008649 ± 0.000186566 (W 5.26517e-05) | 0.00568 ± 5.91636e-05 (W 2.70777e-05) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01085 ± 0.000163851 (W 9.98163e-05) | 0.00688 ± 5.85947e-05 (W 6.54767e-05) | - | 🔴 colmat 1.58× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030459 ± 0.00576065 (W 0.000140713) | 0.022969 ± 0.000216049 (W 3.55711e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.037089 ± 0.000641215 (W 0.000328113) | 0.025749 ± 6.9282e-05 (W 4.12698e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.068058 ± 0.000750355 (W 0.000136873) | 0.056528 ± 0.000287924 (W 9.75151e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.082217 ± 0.00174463 (W 0.000232795) | 0.061599 ± 0.000216002 (W 9.39681e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136426 ± 0.00121008 (W 0.000434655) | 0.125816 ± 0.00050895 (W 0.000920136) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.151355 ± 0.000505404 (W 0.000865144) | 0.135376 ± 0.000940605 (W 0.00782676) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.471475 ± 0.00915106 (W 0.00450074) | 0.867753 ± 0.007474 (W 0.00919515) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.596542 ± 0.00676746 (W 0.00486992) | 0.853154 ± 0.0034947 (W 0.00545625) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.67363 ± 0.0058644 (W 0.00649758) | 6.52726 ± 0.00985759 (W 0.0153404) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.29361 ± 0.0210136 (W 0.00235566) | 6.10926 ± 0.233915 (W 0.0105495) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00175 ± 1e-05 (W 1.17132e-05) | 0.00265 ± 1.1547e-05 (W 1.52381e-05) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00172 ± 5.7735e-06 (W 2.40832e-05) | 0.00174 ± 1.52753e-05 (W 5.84808e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00729 ± 3.21455e-05 (W 3.30636e-05) | 0.01907 ± 0.00010504 (W 2.9074e-05) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006649 ± 2.09841e-05 (W 4.40136e-05) | 0.00685 ± 4.45758e-05 (W 3.75659e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01446 ± 9.78621e-05 (W 4.22291e-05) | 0.030659 ± 0.000259679 (W 0.00012518) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013339 ± 7.81025e-05 (W 4.58726e-05) | 0.01758 ± 6.51178e-05 (W 0.000241206) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.022859 ± 0.00148075 (W 0.000121956) | 0.121056 ± 0.037301 (W 0.0292161) | - | 🔵 colmat 5.30× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.02458 ± 0.000165168 (W 0.000606266) | 0.031019 ± 0.000484286 (W 0.000391242) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.084587 ± 0.00256323 (W 0.000574933) | 0.268251 ± 0.0287137 (W 0.0457343) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.105737 ± 0.00103982 (W 0.00124738) | 0.181634 ± 0.00314048 (W 0.00935331) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.340089 ± 0.000242693 (W 0.00292364) | 0.878943 ± 0.0402761 (W 0.0406198) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.35408 ± 0.0012827 (W 0.00180505) | 0.783056 ± 0.0163361 (W 0.0303236) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00055 ± 1.1547e-05 (W 1.51658e-05) | 0.000469 ± 5.50757e-06 (W 1.73205e-05) | 0.00057 ± 0 (W 2.23607e-05) | 🔴 colmat 1.17× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00113 ± 1.1547e-05 (W 2.77489e-05) | 0.00097 ± 5.7735e-06 (W 1.09545e-05) | 0.00108 ± 0 (W 2.07364e-05) | 🔴 colmat 1.16× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00186 ± 3e-05 (W 3.24037e-05) | 0.00165 ± 5.7735e-06 (W 1.37186e-05) | 0.00161 ± 5.7735e-06 (W 2.50998e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00253 ± 4.16333e-05 (W 2.88097e-05) | 0.00219 ± 1e-05 (W 2.60768e-05) | 0.00218 ± 1.1547e-05 (W 2.91548e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00622 ± 5.7735e-07 (W 6.27869e-05) | 0.00565 ± 7.37111e-05 (W 2.63287e-05) | 0.00466 ± 9.50438e-06 (W 2.36685e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01521 ± 4.07063e-05 (W 9.75003e-05) | 0.01439 ± 0.000167033 (W 0.000149994) | 0.011659 ± 3.61985e-05 (W 6.7248e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00486 ± 2.3094e-05 (W 4.67568e-05) | 0.0056 ± 4.72582e-05 (W 2.71698e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00654 ± 0.000180093 (W 2.60615e-05) | 0.00536 ± 2.51661e-05 (W 3.64692e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01307 ± 0.000138684 (W 3.61012e-05) | 0.024389 ± 0.00036439 (W 0.000379613) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01878 ± 0.00018014 (W 7.6989e-05) | 0.018039 ± 0.000180694 (W 0.000133717) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.033099 ± 0.00036756 (W 0.000883782) | 0.057388 ± 0.00138583 (W 0.00109285) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038648 ± 0.000195517 (W 0.000323746) | 0.039868 ± 0.000158547 (W 0.00030425) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047509 ± 0.000470319 (W 0.000909192) | 0.106887 ± 0.000934309 (W 0.000838219) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.060768 ± 0.000346554 (W 0.000358929) | 0.074158 ± 0.000743862 (W 0.000673988) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.148606 ± 0.00132118 (W 0.00113432) | 0.703528 ± 0.00588814 (W 0.00886757) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.202274 ± 0.00134533 (W 0.00118824) | 0.361828 ± 0.00434502 (W 0.00564239) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.504305 ± 0.00330017 (W 0.00282054) | 3.87895 ± 0.0322798 (W 0.0421924) | - | 🔵 colmat 7.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.755787 ± 0.00422123 (W 0.00317131) | 1.90225 ± 0.0121055 (W 0.0656412) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.011749 ± 4.90951e-05 (W 6.26442e-05) | 0.030789 ± 0.000780449 (W 0.000517088) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02371 ± 0.000584055 (W 0.000219898) | 0.155016 ± 0.00146816 (W 0.00197535) | - | 🔵 colmat 6.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.049689 ± 0.000102632 (W 0.000385636) | 0.31552 ± 0.00378659 (W 0.00327821) | - | 🔵 colmat 6.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.089467 ± 0.000314325 (W 0.000401155) | 0.501214 ± 0.00362851 (W 0.00459631) | - | 🔵 colmat 5.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.32809 ± 0.000370145 (W 0.00129624) | 1.72919 ± 0.0165337 (W 0.00932112) | - | 🔵 colmat 5.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 0.969179 ± 0.00462976 (W 0.00262845) | 7.87134 ± 0.0624422 (W 0.0363798) | - | 🔵 colmat 8.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01845 ± 0.000216002 (W 4.7279e-05) | 0.036849 ± 0.000222711 (W 0.00079275) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01399 ± 0.000217332 (W 9.35323e-05) | 0.033109 ± 0.000356791 (W 0.000436715) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.047928 ± 0.000411015 (W 0.000778362) | 0.181585 ± 0.0017818 (W 0.003235) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.044058 ± 0.000373979 (W 0.000338011) | 0.149165 ± 0.000956887 (W 0.00184612) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.094397 ± 0.00193622 (W 0.000969195) | 0.381269 ± 0.00465682 (W 0.00396624) | - | 🔵 colmat 4.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.090077 ± 0.000378726 (W 0.00031738) | 0.29902 ± 0.00597648 (W 0.00168946) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.167385 ± 0.00100015 (W 0.000642645) | 0.63772 ± 0.00688951 (W 0.00424088) | - | 🔵 colmat 3.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.170665 ± 0.00194104 (W 0.0016619) | 0.504634 ± 0.00250042 (W 0.00441934) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.430077 ± 0.00187109 (W 0.00198015) | 1.96069 ± 0.0086075 (W 0.0176849) | - | 🔵 colmat 4.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.609501 ± 0.00309034 (W 0.0018409) | 1.30808 ± 0.00375127 (W 0.00768623) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.399 ± 0.00281017 (W 0.00329977) | 8.67042 ± 0.0230967 (W 0.0584327) | - | 🔵 colmat 6.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.20651 ± 0.00647501 (W 0.00439163) | 4.50165 ± 0.261363 (W 0.110082) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032149 ± 0.000359212 (W 0.000168523) | 0.073548 ± 7.26659e-05 (W 8.04189e-05) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032149 ± 0.000234585 (W 0.000198134) | 0.073918 ± 0.000295127 (W 0.000794954) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.113557 ± 0.000950281 (W 0.000186449) | 0.264862 ± 0.00195998 (W 0.00108599) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.113657 ± 0.000443915 (W 0.00030437) | 0.265662 ± 0.00113074 (W 0.00130186) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.252562 ± 0.000247049 (W 0.000904799) | 0.586051 ± 0.00127245 (W 0.00191115) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.252832 ± 0.00099891 (W 0.00110858) | 0.587071 ± 0.00208311 (W 0.00205319) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.472785 ± 0.000750822 (W 0.00100266) | 0.95201 ± 0.0163111 (W 0.00303489) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.473515 ± 0.00303203 (W 0.00119847) | 0.95086 ± 0.00176978 (W 0.012778) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.95297 ± 0.0110506 (W 0.0058283) | 4.41052 ± 0.00794046 (W 0.0118978) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.9532 ± 0.0130451 (W 0.00407608) | 4.39761 ± 0.00277526 (W 0.0066807) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.61929 ± 0.0191612 (W 0.00580862) | 18.292 ± 0.024425 (W 0.0194509) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.65767 ± 0.044381 (W 0.0158462) | 18.2849 ± 0.0310951 (W 0.0233156) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082857 ± 0.000825094 (W 0.000441189) | 0.090547 ± 0.000328075 (W 0.00119853) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.083498 ± 0.000691867 (W 0.0004961) | 0.091527 ± 0.000245764 (W 0.000211495) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.276911 ± 0.000900167 (W 0.00103035) | 0.357009 ± 0.00165198 (W 0.0023883) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.286231 ± 0.00155602 (W 0.00137517) | 0.361019 ± 0.00174411 (W 0.00137404) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.553123 ± 0.00265513 (W 0.00150559) | 1.03382 ± 0.00316217 (W 0.00465734) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.554602 ± 0.00321648 (W 0.00169408) | 1.03497 ± 0.00103544 (W 0.00353376) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.94677 ± 0.000620725 (W 0.00190019) | 1.29422 ± 0.00236381 (W 0.0141804) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.94791 ± 0.0119156 (W 0.00125286) | 1.28852 ± 0.00249545 (W 0.0120491) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.37198 ± 0.0102306 (W 0.00433302) | 5.61165 ± 0.00422533 (W 0.013697) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.37383 ± 0.00433096 (W 0.00857649) | 5.71418 ± 0.0662377 (W 0.0243346) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 13.1351 ± 0.292503 (W 0.0250901) | 22.5932 ± 0.100913 (W 0.0212095) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 13.1694 ± 0.0369987 (W 0.0206422) | 22.5659 ± 0.429841 (W 0.0953568) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.036349 ± 4.04145e-05 (W 5.34154e-05) | 0.057998 ± 0.000461303 (W 0.000135241) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.036839 ± 0.000286764 (W 0.000180748) | 0.058058 ± 0.000133167 (W 0.000105495) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.096367 ± 0.000725695 (W 0.000350813) | 0.216783 ± 0.00351113 (W 0.00123549) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.097007 ± 0.000664028 (W 0.000432354) | 0.219163 ± 0.00191545 (W 0.00134999) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.197804 ± 0.00185709 (W 0.00125889) | 0.508313 ± 0.00323197 (W 0.00122881) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.208673 ± 0.00372673 (W 0.00270087) | 0.503794 ± 0.0030014 (W 0.0023813) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.308081 ± 0.0021045 (W 0.00159966) | 0.999469 ± 0.000975722 (W 0.0025853) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.30629 ± 0.00245311 (W 0.00135962) | 1.00232 ± 0.00247226 (W 0.0038808) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 0.983929 ± 0.00194397 (W 0.00290494) | 2.7788 ± 0.00404216 (W 0.015886) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 0.989029 ± 0.00780259 (W 0.00261368) | 2.78368 ± 0.00969125 (W 0.0128777) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.67768 ± 0.0200456 (W 0.0115267) | 9.23617 ± 0.0118895 (W 0.0267136) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.68439 ± 0.00643884 (W 0.00843285) | 9.28382 ± 0.0253272 (W 0.0372741) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00403 ± 0.000175024 (W 0.000217291) | 0.004039 ± 2.62742e-05 (W 5.61988e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.004019 ± 0.000185689 (W 0.000273028) | 0.00402 ± 1.57162e-05 (W 3.78153e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00899 ± 0.000220303 (W 0.000395752) | 0.017639 ± 0.000532163 (W 0.000729296) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0081 ± 0.000273008 (W 0.000292206) | 0.017319 ± 0.000813216 (W 0.000566261) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01566 ± 7.47685e-05 (W 0.000527286) | 0.027699 ± 0.000529182 (W 0.000544362) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01593 ± 0.000194706 (W 0.000406162) | 0.027389 ± 0.000565007 (W 0.000676484) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.025039 ± 0.00038553 (W 0.000690279) | 0.042869 ± 0.000600181 (W 0.000608421) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.022579 ± 0.000166374 (W 0.000607253) | 0.043719 ± 0.000559533 (W 0.00101572) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.088357 ± 0.000702759 (W 0.00140698) | 0.170485 ± 0.00377912 (W 0.00493858) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.089737 ± 0.000600583 (W 0.00148009) | 0.170335 ± 0.00536617 (W 0.00564276) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.474946 ± 0.00357482 (W 0.00328095) | 0.688148 ± 0.0307814 (W 0.0663083) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.477534 ± 0.00172119 (W 0.00425132) | 0.711248 ± 0.0156098 (W 0.0640764) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00337 ± 1e-05 (W 2.28035e-05) | 0.00374 ± 5.68624e-05 (W 2.14756e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00421 ± 5.56776e-05 (W 4.21094e-05) | 0.00451 ± 6.65833e-05 (W 4.35109e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01218 ± 0.000185023 (W 0.00016412) | 0.01448 ± 0.000165973 (W 0.000146603) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01365 ± 0.000194679 (W 0.000171421) | 0.01673 ± 0.000171572 (W 0.000193433) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024329 ± 0.000111879 (W 0.000160042) | 0.035299 ± 0.000231589 (W 0.00060789) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.027129 ± 0.000100167 (W 0.000248727) | 0.039229 ± 0.000257941 (W 0.00084368) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.037829 ± 0.000346554 (W 0.000320221) | 0.064008 ± 0.000450148 (W 0.000715877) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043218 ± 0.00077076 (W 0.000479) | 0.071388 ± 0.000621981 (W 0.00101476) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.119896 ± 0.000855239 (W 0.00101761) | 0.294481 ± 0.000947328 (W 0.00533761) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.213743 ± 0.0010806 (W 0.0020111) | 0.31725 ± 0.00325706 (W 0.00906662) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.435327 ± 0.000949077 (W 0.00258815) | 1.21555 ± 0.0805192 (W 0.0727464) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.837353 ± 0.00583287 (W 0.0032969) | 1.33935 ± 0.051857 (W 0.0704277) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0088 ± 3.05505e-05 (W 4.97926e-05) | 0.00561 ± 9.70069e-05 (W 3.2912e-05) | - | 🔴 colmat 1.57× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00975 ± 9.86577e-05 (W 7.30363e-05) | 0.006649 ± 7.45676e-05 (W 6.82657e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030819 ± 0.000285832 (W 6.68581e-05) | 0.02298 ± 0.000124808 (W 4.70234e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032469 ± 0.000200333 (W 8.98332e-05) | 0.024969 ± 0.000213417 (W 0.000120984) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.069618 ± 0.00039879 (W 0.000145342) | 0.055898 ± 8.14453e-05 (W 7.54983e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.072238 ± 0.0002179 (W 0.000144966) | 0.060238 ± 0.000148436 (W 0.000155788) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.127807 ± 0.00183011 (W 0.000649566) | 0.122736 ± 0.000352326 (W 0.000739412) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.133315 ± 0.0004386 (W 0.000602342) | 0.129426 ± 0.000213854 (W 0.00089644) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.452707 ± 0.00841521 (W 0.00356506) | 0.814934 ± 0.00539959 (W 0.00410537) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.542104 ± 0.00457148 (W 0.00239522) | 0.779315 ± 0.00512215 (W 0.00510346) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.66866 ± 0.0119232 (W 0.00394861) | 5.57562 ± 0.00961598 (W 0.0139779) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 1.98706 ± 0.0240181 (W 0.00451676) | 5.45373 ± 0.031818 (W 0.0130517) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00128 ± 0.000121655 (W 1.64317e-05) | 0.0013 ± 5.7735e-06 (W 2.23607e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00168 ± 5.19615e-06 (W 2.38747e-05) | 0.00175 ± 1.52753e-05 (W 4e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00558 ± 0.000748663 (W 1.48054e-05) | 0.00572 ± 5.7735e-06 (W 2.09332e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00663 ± 5.63057e-05 (W 4.01908e-05) | 0.00695 ± 2.88675e-05 (W 4.63487e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.011 ± 0.000902053 (W 4.35236e-05) | 0.014879 ± 4.33628e-05 (W 0.000319536) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01316 ± 8.66622e-05 (W 4.99129e-05) | 0.017779 ± 0.000123423 (W 0.000242399) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019969 ± 0.000102144 (W 0.000113755) | 0.026009 ± 0.000363501 (W 0.000371578) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.024239 ± 4.87545e-05 (W 0.000173018) | 0.031519 ± 0.000151438 (W 0.000480905) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.067537 ± 0.00146033 (W 0.00098579) | 0.140806 ± 0.00120931 (W 0.00383073) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.082198 ± 0.000149332 (W 0.000801733) | 0.161865 ± 0.000910897 (W 0.00284736) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.201794 ± 0.00156905 (W 0.00131729) | 0.451696 ± 0.0480984 (W 0.0385398) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.259062 ± 0.00178979 (W 0.00275972) | 0.548093 ± 0.0376082 (W 0.0340039) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00059 ± 1.1547e-05 (W 2.12132e-05) | 0.00051 ± 0 (W 8.94427e-06) | 0.00051 ± 5.7735e-06 (W 2.70185e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00127 ± 1.1547e-05 (W 2.07364e-05) | 0.00111 ± 5.7735e-06 (W 2.07364e-05) | 0.00093 ± 5.7735e-06 (W 3.28634e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00207 ± 5.7735e-06 (W 3.27109e-05) | 0.00185 ± 1.73205e-05 (W 1.87083e-05) | 0.00134 ± 1e-05 (W 2.48998e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.54× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00285 ± 1.52753e-05 (W 3.20936e-05) | 0.002559 ± 1.00167e-05 (W 1.66793e-05) | 0.00181 ± 1.52753e-05 (W 2.07364e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.57× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00709 ± 4.64794e-05 (W 5.37978e-05) | 0.00654 ± 4.04145e-05 (W 2.26318e-05) | 0.00388 ± 9.50438e-06 (W 2.49239e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.83× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.019449 ± 0.00025501 (W 0.000211554) | 0.018809 ± 8.937e-05 (W 0.000244103) | 0.01017 ± 0.000180103 (W 9.24462e-05) | · | 🔴 colmat 1.91× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0042 ± 9.50438e-06 (W 5.49654e-05) | 0.00402 ± 3.51188e-05 (W 2.67432e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00521 ± 5.45619e-05 (W 6.78469e-05) | 0.005 ± 1.1547e-05 (W 2.91548e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01275 ± 0.000234926 (W 6.18167e-05) | 0.01481 ± 6.1101e-05 (W 0.000129805) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01439 ± 0.000209405 (W 8.44233e-05) | 0.01705 ± 8.66025e-05 (W 0.000164479) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025859 ± 0.000228108 (W 0.00028762) | 0.034249 ± 0.000195533 (W 0.00106579) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028789 ± 0.000320204 (W 0.000204402) | 0.038159 ± 0.000132791 (W 0.000195016) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040399 ± 0.000772161 (W 0.0001923) | 0.061558 ± 0.000427259 (W 0.000412382) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044289 ± 0.000837604 (W 0.000288379) | 0.069188 ± 0.000298385 (W 0.000840583) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.121956 ± 0.000209572 (W 0.00047763) | 0.275002 ± 0.00275337 (W 0.00503668) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.135846 ± 0.000380044 (W 0.0006657) | 0.29891 ± 0.000900811 (W 0.00524148) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.408177 ± 0.00128526 (W 0.00245791) | 1.1403 ± 0.0618509 (W 0.069223) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.480565 ± 0.00313421 (W 0.00243245) | 1.26331 ± 0.0465591 (W 0.058344) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00578 ± 6.9282e-05 (W 3.87195e-05) | 0.02515 ± 0.000328528 (W 0.00055789) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01922 ± 0.000178326 (W 0.000148547) | 0.121746 ± 0.00205683 (W 0.00133506) | - | 🔵 colmat 6.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.043049 ± 0.000188237 (W 0.000319007) | 0.237633 ± 0.00349008 (W 0.00290091) | - | 🔵 colmat 5.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.079607 ± 0.000449592 (W 0.000212965) | 0.360258 ± 0.00566918 (W 0.00374498) | - | 🔵 colmat 4.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.300931 ± 0.000825942 (W 0.00109892) | 0.97092 ± 0.00154724 (W 0.00401696) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 0.872762 ± 0.00275822 (W 0.00189186) | 2.62719 ± 0.00703183 (W 0.0165913) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01179 ± 0.000406358 (W 0.000148551) | 0.031079 ± 0.000341174 (W 0.000369527) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01279 ± 0.000220334 (W 9.10071e-05) | 0.033249 ± 0.00029023 (W 0.000303117) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.037289 ± 0.000141067 (W 0.000331415) | 0.143725 ± 0.00171065 (W 0.0017343) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.039279 ± 0.000461988 (W 0.000202757) | 0.145735 ± 0.00139363 (W 0.00150126) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.076378 ± 0.000230688 (W 0.000393748) | 0.291801 ± 0.00474627 (W 0.00337887) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.080538 ± 0.000475195 (W 0.000319655) | 0.29662 ± 0.00522447 (W 0.00364565) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.126376 ± 0.000563205 (W 0.00041386) | 0.481465 ± 0.00583868 (W 0.00748379) | - | 🔵 colmat 3.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.153745 ± 0.000728583 (W 0.000989963) | 0.494345 ± 0.00819881 (W 0.00337537) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.389958 ± 0.00257319 (W 0.00224258) | 1.18899 ± 0.00832629 (W 0.0086341) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.543363 ± 0.00290664 (W 0.00273263) | 1.24264 ± 0.00927184 (W 0.00703062) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.2693 ± 0.00320773 (W 0.00177286) | 3.44983 ± 0.0226879 (W 0.0192659) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 1.92215 ± 0.00385779 (W 0.00878147) | 3.61682 ± 0.0220155 (W 0.0230367) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032539 ± 0.000147986 (W 0.00016947) | 0.072857 ± 0.000113873 (W 9.80831e-05) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032729 ± 7.57188e-05 (W 0.000111221) | 0.072937 ± 0.000264614 (W 0.000160824) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115976 ± 0.000308599 (W 0.000287448) | 0.265571 ± 0.00116094 (W 0.000987607) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116266 ± 0.000774231 (W 0.000217176) | 0.265971 ± 0.00103171 (W 0.0012326) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.255002 ± 0.00132571 (W 0.00106529) | 0.573102 ± 0.00273545 (W 0.00166289) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.256322 ± 0.000352175 (W 0.000848222) | 0.577872 ± 0.00243056 (W 0.00219778) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.468286 ± 0.00145584 (W 0.00180742) | 0.927271 ± 0.000549909 (W 0.00240573) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.466975 ± 0.000840417 (W 0.00340275) | 0.927781 ± 0.00173491 (W 0.00285813) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.88244 ± 0.00398794 (W 0.00354643) | 4.31086 ± 0.0120927 (W 0.00882404) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.88249 ± 0.00606165 (W 0.00698698) | 4.28888 ± 0.0117155 (W 0.00888259) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.02444 ± 0.00593403 (W 0.00686848) | 17.6457 ± 0.0355213 (W 0.0182924) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.02201 ± 0.0148134 (W 0.00922487) | 17.689 ± 0.0336837 (W 0.0201681) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085887 ± 0.00113848 (W 0.000341279) | 0.096427 ± 0.0018465 (W 0.00104783) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.087767 ± 0.000936643 (W 0.000438902) | 0.097177 ± 0.000243379 (W 0.000829095) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.275601 ± 0.00128259 (W 0.00122525) | 0.360409 ± 0.000539923 (W 0.00124515) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.284531 ± 0.00169997 (W 0.00220422) | 0.360189 ± 0.00659958 (W 0.00168266) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.553332 ± 0.00229077 (W 0.00146675) | 1.02983 ± 0.00346899 (W 0.004706) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.555242 ± 0.00102685 (W 0.00201834) | 1.02928 ± 0.00219723 (W 0.00140714) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.94836 ± 0.000414287 (W 0.00190099) | 1.29698 ± 0.00924654 (W 0.0172884) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.95194 ± 0.00386004 (W 0.00163854) | 1.29933 ± 0.0133642 (W 0.00782183) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.29973 ± 0.0144879 (W 0.00589726) | 5.6194 ± 0.0108031 (W 0.018803) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.29468 ± 0.00748735 (W 0.00441537) | 5.6458 ± 0.0555421 (W 0.0146194) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 12.4982 ± 0.0259079 (W 0.0102525) | 21.9498 ± 0.0687683 (W 0.053387) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 12.534 ± 0.0116877 (W 0.0185074) | 22.0157 ± 0.021331 (W 0.0899208) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.035979 ± 0.000173494 (W 0.000117903) | 0.057638 ± 0.000191398 (W 0.000108397) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.036919 ± 0.000172434 (W 0.000346823) | 0.058138 ± 0.000279702 (W 9.19304e-05) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.096087 ± 0.000393243 (W 0.000399765) | 0.216324 ± 0.000709871 (W 0.00126569) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.096497 ± 0.00026839 (W 0.000277579) | 0.217013 ± 0.00144001 (W 0.00121402) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.197724 ± 0.000582866 (W 0.00171161) | 0.503994 ± 0.00100421 (W 0.00198281) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.206424 ± 0.000675448 (W 0.00197724) | 0.503754 ± 0.00113386 (W 0.00191521) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.30618 ± 0.000242385 (W 0.00192873) | 0.999029 ± 0.00117573 (W 0.00250489) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.30733 ± 0.00108097 (W 0.00136112) | 0.999909 ± 0.00252053 (W 0.00386648) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 0.9619 ± 0.00384563 (W 0.00253173) | 2.77579 ± 0.00536235 (W 0.0245804) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 0.96822 ± 0.00205094 (W 0.00304318) | 2.76803 ± 0.00434158 (W 0.0264487) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.53657 ± 0.0162195 (W 0.00820376) | 8.99894 ± 0.0364447 (W 0.0329644) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.53645 ± 0.0133997 (W 0.0062704) | 9.06693 ± 0.0152527 (W 0.0333908) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00335 ± 2.08167e-05 (W 7.59605e-05) | 0.00442 ± 2.25167e-05 (W 5.56345e-05) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0034 ± 1.73205e-05 (W 8.49706e-05) | 0.004439 ± 3.52184e-05 (W 3.39882e-05) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.007079 ± 0.000254494 (W 0.000252091) | 0.01676 ± 0.000185203 (W 0.000759064) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00707 ± 0.000309559 (W 0.000199843) | 0.016999 ± 0.000296845 (W 0.00108439) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01335 ± 0.000149623 (W 0.000222349) | 0.0256 ± 0.000137987 (W 0.00823494) | - | 🔵 colmat 1.92× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01362 ± 0.000194054 (W 0.000294109) | 0.025509 ± 0.000903346 (W 0.000940984) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.02188 ± 0.000181274 (W 0.000298384) | 0.043109 ± 0.000994037 (W 0.00139952) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.021149 ± 0.000494402 (W 0.000311798) | 0.044098 ± 0.000565665 (W 0.00109377) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.091747 ± 0.00169522 (W 0.000946557) | 0.181114 ± 0.00139556 (W 0.00685156) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.092477 ± 0.000935004 (W 0.00138093) | 0.190344 ± 0.00385182 (W 0.0115072) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.500875 ± 0.00237279 (W 0.00326419) | 0.616811 ± 0.0460072 (W 0.0683801) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.501994 ± 0.00288236 (W 0.00431491) | 0.680459 ± 0.0181821 (W 0.0492753) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00661 ± 5.56776e-05 (W 4.42854e-05) | 0.00657 ± 2.09841e-05 (W 3.08253e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00822 ± 3.05505e-05 (W 7.46405e-05) | 0.006409 ± 0.000109531 (W 7.17649e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.026779 ± 0.000225019 (W 0.000478566) | 0.029619 ± 0.000215484 (W 0.000123491) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.027679 ± 0.00010504 (W 0.000153942) | 0.025879 ± 0.000218251 (W 0.000348702) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062038 ± 0.000755667 (W 0.00133443) | 0.071988 ± 0.000476047 (W 0.000303345) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.065628 ± 0.000297153 (W 0.00165977) | 0.062748 ± 8.02081e-05 (W 0.00117468) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.105727 ± 0.000704367 (W 0.000692847) | 0.193684 ± 0.00135471 (W 0.00187606) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.092867 ± 0.000414862 (W 0.000315467) | 0.116836 ± 0.000796639 (W 0.00162262) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.281631 ± 0.00188794 (W 0.00193087) | 1.54549 ± 0.0223724 (W 0.0210828) | - | 🔵 colmat 5.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.511785 ± 0.000969177 (W 0.00278577) | 0.571853 ± 0.00120003 (W 0.0100243) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.09685 ± 0.00361944 (W 0.00165216) | 8.5405 ± 0.0438696 (W 0.0544835) | - | 🔵 colmat 7.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.1187 ± 0.00752554 (W 0.00578213) | 3.91335 ± 0.0266965 (W 0.0273474) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01038 ± 4.87545e-05 (W 0.000109992) | 0.007429 ± 0.000144627 (W 3.59889e-05) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.012919 ± 1.70392e-05 (W 0.000120288) | 0.008319 ± 0.000105057 (W 7.37645e-05) | - | 🔴 colmat 1.55× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.042809 ± 0.00061095 (W 0.000118466) | 0.035099 ± 0.000123843 (W 4.59696e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.051509 ± 0.000409545 (W 9.34789e-05) | 0.038289 ± 0.000196554 (W 0.000109061) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100637 ± 0.00104921 (W 0.000660943) | 0.101097 ± 0.000277369 (W 0.000824096) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.128746 ± 0.00207563 (W 0.00107472) | 0.110897 ± 0.000626879 (W 0.00155208) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.190994 ± 0.00302269 (W 0.000739559) | 0.236432 ± 0.000530962 (W 0.00128472) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.210884 ± 0.00358275 (W 0.000978183) | 0.257441 ± 0.000410822 (W 0.00202797) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.668049 ± 0.00891003 (W 0.00329359) | 2.25927 ± 0.00274889 (W 0.00711928) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.906221 ± 0.00404065 (W 0.00297578) | 2.19678 ± 0.00845776 (W 0.00673177) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.6382 ± 0.0122454 (W 0.00584144) | 12.0511 ± 0.0182423 (W 0.0165028) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.67931 ± 0.0102465 (W 0.00776223) | 12.4155 ± 0.0303545 (W 0.0250706) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00809 ± 5.7735e-06 (W 4.86344e-05) | 0.00746 ± 5.7735e-06 (W 1.66193e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008129 ± 1.53948e-05 (W 3.60181e-05) | 0.00802 ± 1.67432e-05 (W 5.58766e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.045358 ± 1.47309e-05 (W 9.57669e-05) | 0.058828 ± 6.50641e-05 (W 1e-05) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044629 ± 5.62168e-05 (W 0.000134392) | 0.044468 ± 4.30155e-05 (W 0.000112336) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.068348 ± 6.08276e-05 (W 0.000103746) | 0.086177 ± 0.000300117 (W 0.000663397) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067538 ± 0.000234749 (W 0.000228891) | 0.072098 ± 0.000277237 (W 0.000310313) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.119876 ± 0.000111132 (W 0.000256184) | 0.156336 ± 0.000275137 (W 0.00161721) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120397 ± 0.000224945 (W 0.000267543) | 0.128445 ± 0.000631301 (W 0.00060904) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.339579 ± 0.0011789 (W 0.00120315) | 0.664639 ± 0.0174569 (W 0.0899484) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.34032 ± 0.000609617 (W 0.00107722) | 0.428537 ± 0.00317523 (W 0.011872) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.95918 ± 0.00161367 (W 0.00200879) | 1.85402 ± 0.0786377 (W 0.101695) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.999118 ± 0.00114915 (W 0.0026585) | 1.87044 ± 0.0125713 (W 0.0285654) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00076 ± 1.52753e-05 (W 2.04939e-05) | 0.00062 ± 5.7735e-06 (W 1.78885e-05) | 0.00094 ± 0 (W 2.70185e-05) | 🔴 colmat 1.23× slower than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00171 ± 1.1547e-05 (W 2.50998e-05) | 0.00143 ± 0 (W 1.30384e-05) | 0.00187 ± 5.7735e-06 (W 3.30636e-05) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00292 ± 4.72582e-05 (W 2.75173e-05) | 0.00256 ± 6.35085e-06 (W 1.78885e-05) | 0.00287 ± 1.73205e-05 (W 2.88305e-05) | 🔴 colmat 1.14× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00422 ± 3e-05 (W 3.20811e-05) | 0.00368 ± 1.21244e-05 (W 2.94958e-05) | 0.00405 ± 5.7735e-06 (W 1.67332e-05) | 🔴 colmat 1.15× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00989 ± 3.06649e-05 (W 5.08547e-05) | 0.01007 ± 0.000274651 (W 2.75536e-05) | 0.00962 ± 5.50757e-05 (W 2.59865e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02313 ± 0.000196749 (W 0.000174468) | 0.024259 ± 8.0829e-05 (W 0.00013409) | 0.029559 ± 0.000531162 (W 0.000245596) | · | 🔵 colmat 1.28× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00715 ± 3.09892e-05 (W 7.04713e-05) | 0.00711 ± 0.000103828 (W 3.6636e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00921 ± 4.55741e-05 (W 7.19389e-05) | 0.007459 ± 3.19427e-05 (W 7.04996e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.024649 ± 0.000147309 (W 0.000394473) | 0.030969 ± 0.000205525 (W 0.000200175) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.028889 ± 5.2915e-05 (W 9.30054e-05) | 0.026489 ± 0.000166433 (W 0.000635597) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.052518 ± 0.000191051 (W 0.000379999) | 0.070097 ± 0.000344074 (W 0.000409395) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.066987 ± 0.00124723 (W 0.000569727) | 0.062138 ± 6.02771e-05 (W 0.00101995) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.079798 ± 0.000860027 (W 0.000564745) | 0.155165 ± 0.00132455 (W 0.00110552) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.093307 ± 0.000374477 (W 0.000306921) | 0.115866 ± 0.00186419 (W 0.000724562) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.272341 ± 0.00193066 (W 0.0012477) | 1.15427 ± 0.00948922 (W 0.0178628) | - | 🔵 colmat 4.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.342959 ± 0.00135183 (W 0.00167708) | 0.505544 ± 0.0134835 (W 0.0156173) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.02341 ± 0.00287562 (W 0.00256642) | 6.53749 ± 0.0137114 (W 0.0556183) | - | 🔵 colmat 6.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.37035 ± 0.00119049 (W 0.00173813) | 3.69951 ± 0.0111578 (W 0.0450402) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01911 ± 0.000150489 (W 0.000118828) | 0.037689 ± 0.000484407 (W 0.000641077) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.046369 ± 0.000254775 (W 0.000143235) | 0.182824 ± 0.00123961 (W 0.00428918) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.123316 ± 0.0010047 (W 0.000228364) | 0.358088 ± 0.00446167 (W 0.0027776) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.185164 ± 0.00200809 (W 0.00116405) | 0.568012 ± 0.0013801 (W 0.00533641) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.575522 ± 0.0025269 (W 0.00270949) | 2.19818 ± 0.0237559 (W 0.0119221) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.77115 ± 0.00555339 (W 0.00479177) | 12.1837 ± 0.327121 (W 0.0484526) | - | 🔵 colmat 6.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033299 ± 0.000231805 (W 8.8713e-05) | 0.051258 ± 0.000610492 (W 0.000335896) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024709 ± 0.000199767 (W 4.78665e-05) | 0.048019 ± 0.00108868 (W 0.000353138) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.076088 ± 0.000421466 (W 0.000406046) | 0.225123 ± 0.0047337 (W 0.00363243) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.075818 ± 0.000215019 (W 0.000220575) | 0.184454 ± 0.00263261 (W 0.00152591) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.177765 ± 0.000409598 (W 0.0018936) | 0.433297 ± 0.00315451 (W 0.0044932) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.200324 ± 0.00134318 (W 0.00181461) | 0.371318 ± 0.00561776 (W 0.00311466) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.275162 ± 0.00114317 (W 0.00107876) | 0.708708 ± 0.0077513 (W 0.0095211) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.336709 ± 0.00256592 (W 0.00135399) | 0.599722 ± 0.00787919 (W 0.00274435) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.770386 ± 0.00259545 (W 0.00195697) | 2.56351 ± 0.0170819 (W 0.0169091) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.13318 ± 0.00239249 (W 0.00304643) | 1.74481 ± 0.0502858 (W 0.0708638) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 3.06508 ± 0.0147792 (W 0.0105169) | 14.6594 ± 0.521458 (W 0.0509688) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 4.33192 ± 0.00644837 (W 0.00954153) | 7.73163 ± 0.0335173 (W 0.0349953) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038909 ± 0.00017897 (W 0.000156966) | 0.078428 ± 0.000249493 (W 0.000707405) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039138 ± 0.000310334 (W 0.0001115) | 0.078697 ± 0.00031628 (W 0.00011901) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.151925 ± 0.00113202 (W 0.000221107) | 0.30519 ± 0.000436501 (W 0.00130683) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.146795 ± 0.000102144 (W 0.000376746) | 0.3002 ± 0.000193477 (W 0.00102091) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.354069 ± 0.000193822 (W 0.000786014) | 0.685989 ± 0.00420316 (W 0.000754663) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.353598 ± 0.000870454 (W 0.00113889) | 0.692417 ± 0.00167824 (W 0.00101677) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.64806 ± 0.0002007 (W 0.00265836) | 1.21056 ± 0.00103087 (W 0.00319672) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.65046 ± 0.00448819 (W 0.00327201) | 1.20756 ± 0.00153184 (W 0.00499664) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.59906 ± 0.0148293 (W 0.00561252) | 6.4562 ± 0.0151728 (W 0.0108779) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.61958 ± 0.0142112 (W 0.00599382) | 6.47114 ± 0.0172036 (W 0.011102) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.0055 ± 0.0451237 (W 0.0200904) | 27.6859 ± 1.11504 (W 0.0279453) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 12.0171 ± 0.0311435 (W 0.0170682) | 27.7034 ± 0.0421162 (W 0.0371516) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.102567 ± 0.000517912 (W 9.16799e-05) | 0.112956 ± 0.000462169 (W 0.000173442) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.103837 ± 0.00210123 (W 0.00010033) | 0.113646 ± 9.86425e-05 (W 0.000276042) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.3309 ± 0.00290966 (W 0.00133283) | 0.422906 ± 0.00104202 (W 0.00160031) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33263 ± 0.000277014 (W 0.0016584) | 0.424337 ± 0.00120545 (W 0.0014564) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.687858 ± 0.00123779 (W 0.00295636) | 1.19961 ± 0.00260237 (W 0.00230474) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.693508 ± 0.00429807 (W 0.00345371) | 1.20384 ± 0.00219524 (W 0.0032547) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.20228 ± 0.00293779 (W 0.00262946) | 1.60638 ± 0.000890285 (W 0.00467218) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.20803 ± 0.00394715 (W 0.0044496) | 1.61546 ± 0.00559357 (W 0.00381899) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.43618 ± 0.0105051 (W 0.00842466) | 8.12026 ± 0.0287443 (W 0.0220231) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.4494 ± 0.00446467 (W 0.0062978) | 8.15926 ± 0.0168679 (W 0.0324306) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 19.3146 ± 0.779307 (W 0.023535) | 34.2776 ± 0.0523598 (W 0.0522331) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 19.3923 ± 0.0202309 (W 0.027724) | 34.7313 ± 0.581146 (W 0.165821) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046159 ± 0.000403692 (W 0.000108969) | 0.068448 ± 9.29157e-05 (W 0.000121026) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.046558 ± 0.000170471 (W 0.000797008) | 0.069078 ± 0.000270247 (W 0.000764288) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.126926 ± 0.000825974 (W 0.00040253) | 0.256732 ± 0.00105958 (W 0.00100534) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.126846 ± 0.000446766 (W 0.000351667) | 0.257561 ± 0.000755844 (W 0.000747206) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.257191 ± 0.00142646 (W 0.00107945) | 0.580641 ± 0.000992789 (W 0.00202427) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.258102 ± 0.00272207 (W 0.00111565) | 0.580012 ± 0.00110557 (W 0.00156007) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.411637 ± 0.0029447 (W 0.001598) | 1.1675 ± 0.00111186 (W 0.00350578) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.419327 ± 0.000979572 (W 0.00163541) | 1.17223 ± 0.000373096 (W 0.00269409) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.45723 ± 0.00261075 (W 0.00318437) | 4.11629 ± 0.0276363 (W 0.0102895) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.45138 ± 0.00353568 (W 0.00479873) | 4.13547 ± 0.0113759 (W 0.0157814) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.14231 ± 0.0239315 (W 0.0111067) | 14.7116 ± 0.0853907 (W 0.0340116) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.19294 ± 0.030779 (W 0.0140569) | 14.749 ± 0.0674372 (W 0.0502613) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0051 ± 9.29157e-05 (W 0.000160873) | 0.00936 ± 3.45977e-05 (W 5.4037e-05) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.005019 ± 4.98029e-05 (W 0.000231888) | 0.00927 ± 3.78594e-05 (W 5.21939e-05) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.015199 ± 0.000104213 (W 0.000243106) | 0.02233 ± 6.82422e-05 (W 0.000258289) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.014809 ± 0.000111447 (W 0.000255549) | 0.022419 ± 5.2915e-05 (W 0.000299295) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.031669 ± 9.64365e-05 (W 0.000348812) | 0.054018 ± 0.000304467 (W 0.00064966) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.030969 ± 0.000407308 (W 0.000440874) | 0.054118 ± 0.000785901 (W 0.000623292) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.057528 ± 0.000188336 (W 0.000659771) | 0.084597 ± 0.000345881 (W 0.000816727) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.057229 ± 0.000375087 (W 0.000675552) | 0.085177 ± 7.54983e-05 (W 0.00134551) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.226043 ± 0.00103155 (W 0.000825603) | 0.334289 ± 0.00290404 (W 0.0119915) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.230182 ± 0.00204267 (W 0.00169516) | 0.32247 ± 0.0093392 (W 0.01301) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.50206 ± 0.00174575 (W 0.00630279) | 1.99766 ± 0.0156438 (W 0.23345) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.49941 ± 0.00327851 (W 0.00565861) | 1.96997 ± 0.00409502 (W 0.25087) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00567 ± 3.51188e-05 (W 6.26833e-05) | 0.00525 ± 1.1547e-05 (W 4.50022e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00677 ± 6.9282e-05 (W 7.93171e-05) | 0.00619 ± 1.1547e-05 (W 5.95919e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01964 ± 0.000164743 (W 8.98404e-05) | 0.021879 ± 8.5049e-05 (W 0.000967616) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.022249 ± 0.000277093 (W 0.000145812) | 0.024819 ± 0.000116435 (W 0.000284956) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.040978 ± 0.000252389 (W 0.00022322) | 0.049679 ± 0.000441419 (W 0.000917165) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.054158 ± 0.000140536 (W 0.00145487) | 0.061268 ± 0.000160935 (W 0.000601443) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.066058 ± 0.000479618 (W 0.000356754) | 0.092237 ± 0.000639755 (W 0.000892345) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.074098 ± 0.000223681 (W 0.000498761) | 0.103547 ± 0.000298161 (W 0.00150126) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.242672 ± 0.00110726 (W 0.00174096) | 0.417427 ± 0.000880074 (W 0.0157231) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.433897 ± 0.00177264 (W 0.00223391) | 0.479306 ± 0.0159804 (W 0.0144071) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.975399 ± 0.00285096 (W 0.00324843) | 1.7657 ± 0.0511382 (W 0.0248865) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.76654 ± 0.00222737 (W 0.00368356) | 1.87202 ± 0.00339534 (W 0.0382474) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01075 ± 0.000165802 (W 6.14345e-05) | 0.007269 ± 8.63153e-05 (W 4.42629e-05) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01173 ± 0.000226959 (W 0.000149527) | 0.008129 ± 0.000201619 (W 5.32663e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.044249 ± 6.80686e-05 (W 0.000132659) | 0.035249 ± 6.65833e-05 (W 6.58027e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.046399 ± 0.000573298 (W 0.00124951) | 0.037569 ± 0.000166103 (W 0.000112282) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.106227 ± 0.00219147 (W 0.000717797) | 0.101017 ± 0.000230175 (W 0.0010901) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.118056 ± 0.000542863 (W 0.00181177) | 0.109406 ± 0.00025036 (W 0.00142261) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.180205 ± 0.00207623 (W 0.00131876) | 0.235933 ± 0.000781991 (W 0.00088476) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.184164 ± 0.00153663 (W 0.00131502) | 0.242572 ± 0.00117659 (W 0.00118728) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.64611 ± 0.00782766 (W 0.0027262) | 2.09768 ± 0.00476444 (W 0.0048132) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.827254 ± 0.00517266 (W 0.00283409) | 2.08801 ± 0.0026868 (W 0.00537586) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.6034 ± 0.0141271 (W 0.0043644) | 10.6003 ± 0.0720588 (W 0.0090427) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.35012 ± 0.00518081 (W 0.00837972) | 10.4483 ± 0.0703819 (W 0.00975385) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00762 ± 0 (W 3.24992e-05) | 0.00762 ± 1.58219e-05 (W 4.07701e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00815 ± 1.1547e-05 (W 2.90034e-05) | 0.00804 ± 2e-05 (W 4.60673e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043369 ± 2.64575e-05 (W 0.000103568) | 0.043349 ± 5.80259e-05 (W 9.47117e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044739 ± 0.000168049 (W 0.000124259) | 0.044559 ± 6.32218e-05 (W 0.000648936) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064338 ± 7.50555e-05 (W 0.000184581) | 0.068707 ± 0.000281408 (W 0.000766505) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067578 ± 0.000125831 (W 0.000128024) | 0.072287 ± 0.000290873 (W 0.00028688) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112336 ± 0.000297377 (W 0.000346832) | 0.119077 ± 0.00028815 (W 0.000844352) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117736 ± 0.00030922 (W 0.000220341) | 0.124596 ± 0.000432666 (W 0.000803411) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.287421 ± 0.00062963 (W 0.00139091) | 0.3583 ± 0.00435721 (W 0.0160721) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31101 ± 0.000419425 (W 0.00419488) | 0.383858 ± 0.00265332 (W 0.0150794) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.771606 ± 0.00212708 (W 0.00276145) | 0.9749 ± 0.0113155 (W 0.021015) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.850533 ± 0.00146541 (W 0.00252504) | 1.06991 ± 0.0118984 (W 0.028743) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 1e-05 (W 1.48324e-05) | 0.00075 ± 5.7735e-06 (W 1.09545e-05) | 0.00073 ± 5.7735e-06 (W 2.88097e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00173 ± 5.7735e-06 (W 2.94958e-05) | 0.00166 ± 5.7735e-06 (W 1.30384e-05) | 0.00149 ± 5.7735e-06 (W 3.04959e-05) | · | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00276 ± 1.73205e-05 (W 2.07364e-05) | 0.00268 ± 5.7735e-06 (W 3.11448e-05) | 0.00239 ± 5.7735e-06 (W 2.58844e-05) | · | 🔴 colmat 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00415 ± 6.35085e-06 (W 4.30116e-05) | 0.00406 ± 9.50438e-06 (W 2.88097e-05) | 0.00349 ± 1.1547e-05 (W 2.96648e-05) | · | 🔴 colmat 1.19× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01152 ± 5.1316e-05 (W 6.21474e-05) | 0.01172 ± 1.58219e-05 (W 2.97708e-05) | 0.00962 ± 2.02567e-05 (W 2.88305e-05) | · | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.027039 ± 0.000176163 (W 0.000228797) | 0.028199 ± 0.000112694 (W 0.00031364) | 0.031889 ± 0.000121655 (W 0.000261094) | · | 🔵 colmat 1.18× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00649 ± 3.4641e-05 (W 6.96003e-05) | 0.0058 ± 3.15753e-05 (W 7.13386e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00766 ± 6.65833e-05 (W 9.23212e-05) | 0.007 ± 5e-05 (W 3.91561e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.021359 ± 0.000164257 (W 9.52381e-05) | 0.022699 ± 0.000153731 (W 0.000149162) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.02345 ± 0.000110123 (W 0.000143099) | 0.02531 ± 0.0001552 (W 0.000258496) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.042689 ± 0.000111969 (W 0.000241293) | 0.049838 ± 0.000125779 (W 0.000137449) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.054988 ± 0.000369504 (W 0.00182706) | 0.060918 ± 0.000225906 (W 0.00230344) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.067618 ± 0.000410987 (W 0.000383205) | 0.091987 ± 0.000515219 (W 0.000963901) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.074838 ± 0.00067471 (W 0.000208843) | 0.101437 ± 0.000455379 (W 0.000605762) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.229193 ± 7.50555e-05 (W 0.0010526) | 0.393767 ± 0.0127283 (W 0.0131947) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.266292 ± 0.000365267 (W 0.00129438) | 0.424507 ± 0.0127443 (W 0.0140834) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.895072 ± 0.000421545 (W 0.00179919) | 1.53092 ± 0.0462947 (W 0.0227199) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.04025 ± 0.0151613 (W 0.00905951) | 1.68194 ± 0.0404749 (W 0.0561573) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00936 ± 0.000569316 (W 3.24068e-05) | 0.031089 ± 0.000172434 (W 0.000610107) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040649 ± 0.00202266 (W 5.30019e-05) | 0.135466 ± 0.00160477 (W 0.0010054) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.114946 ± 0.000920163 (W 0.000453591) | 0.273201 ± 0.0029211 (W 0.00183552) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.173765 ± 0.0018616 (W 0.000940415) | 0.393608 ± 0.00311819 (W 0.00185159) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.532974 ± 0.00379569 (W 0.00183573) | 1.23109 ± 0.00704333 (W 0.00720385) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.63167 ± 0.00269881 (W 0.00410158) | 3.73668 ± 0.0460173 (W 0.0270138) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02112 ± 0.00020502 (W 3.08594e-05) | 0.044539 ± 0.000174605 (W 0.000660857) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02337 ± 0.000747877 (W 6.02262e-05) | 0.046798 ± 0.000232509 (W 0.000560113) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.065938 ± 0.000591805 (W 0.00102836) | 0.174185 ± 0.0035221 (W 0.00111609) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.070527 ± 0.000472208 (W 0.000206979) | 0.183485 ± 0.00365485 (W 0.00155305) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.158234 ± 0.000955242 (W 0.000730685) | 0.33585 ± 0.00155786 (W 0.00253264) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.190404 ± 4.16333e-05 (W 0.0018666) | 0.368558 ± 0.000798686 (W 0.00129837) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.242332 ± 0.00266677 (W 0.0015076) | 0.514514 ± 0.000998516 (W 0.00231298) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.31607 ± 0.00305962 (W 0.00208263) | 0.577822 ± 0.000343948 (W 0.0021846) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.729747 ± 0.00237628 (W 0.00215295) | 1.56521 ± 0.00664643 (W 0.0102362) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.05587 ± 0.00869703 (W 0.00300167) | 1.64184 ± 0.0445598 (W 0.0115907) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.76065 ± 0.00707281 (W 0.00632169) | 5.53254 ± 0.0450579 (W 0.0185283) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.99939 ± 0.00584868 (W 0.00547048) | 5.66375 ± 0.0694009 (W 0.0329449) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038959 ± 0.000133593 (W 5.70719e-05) | 0.078238 ± 0.00011537 (W 0.000802429) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039349 ± 8.48548e-05 (W 6.11825e-05) | 0.078568 ± 0.000170392 (W 8.46186e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150926 ± 0.000682291 (W 0.00011342) | 0.30083 ± 0.000494557 (W 0.00109797) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.146025 ± 0.000491664 (W 0.000791088) | 0.296371 ± 0.000882155 (W 0.000828691) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.357559 ± 0.00174054 (W 0.000858788) | 0.684519 ± 0.000759296 (W 0.000917797) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.356429 ± 0.000701498 (W 0.000896661) | 0.689658 ± 0.00269092 (W 0.00143886) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.63753 ± 0.00317324 (W 0.00170497) | 1.19903 ± 0.00257568 (W 0.00339099) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.64055 ± 0.00378481 (W 0.00172378) | 1.19735 ± 0.00316399 (W 0.00403261) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.52597 ± 0.013766 (W 0.00631219) | 6.378 ± 0.0110753 (W 0.0112849) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.54056 ± 0.00158489 (W 0.00414154) | 6.3908 ± 0.0194857 (W 0.0103627) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 10.1005 ± 0.0266477 (W 0.0188539) | 25.6503 ± 0.0514279 (W 0.0150605) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 10.1084 ± 0.0336888 (W 0.0273898) | 25.695 ± 0.0104113 (W 0.0260951) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.103407 ± 0.00120715 (W 0.000152572) | 0.114236 ± 0.000566245 (W 0.000162918) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.103476 ± 0.0003205 (W 0.00108687) | 0.114716 ± 0.000764709 (W 0.00032499) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.330289 ± 0.00672274 (W 0.0012653) | 0.428396 ± 0.00333712 (W 0.000830827) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33131 ± 0.00172199 (W 0.00106214) | 0.430326 ± 0.000639305 (W 0.00149217) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.692228 ± 0.00211481 (W 0.00265619) | 1.21407 ± 0.00192767 (W 0.00130476) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.694228 ± 0.00529758 (W 0.00197246) | 1.21287 ± 0.00260445 (W 0.00309088) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.18989 ± 0.0013603 (W 0.00370335) | 1.58854 ± 0.00305989 (W 0.00926045) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.19461 ± 0.00186937 (W 0.00284948) | 1.59762 ± 0.00526453 (W 0.00303972) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.36489 ± 0.00247608 (W 0.00421292) | 8.02164 ± 0.0134695 (W 0.0153786) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.38807 ± 0.0121204 (W 0.0110412) | 8.1479 ± 0.045648 (W 0.0314854) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.3567 ± 0.021217 (W 0.0209718) | 32.4986 ± 0.0378311 (W 0.0485329) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 17.4369 ± 0.0699831 (W 0.0208589) | 32.7032 ± 0.175987 (W 0.325531) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046178 ± 0.000391204 (W 0.00010252) | 0.068698 ± 0.000260256 (W 8.045e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.046808 ± 0.000357258 (W 0.000208888) | 0.069008 ± 6.45781e-05 (W 0.000116263) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.125545 ± 0.00057139 (W 0.000400712) | 0.255861 ± 0.000545903 (W 0.000880447) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.125806 ± 0.000468757 (W 0.000422646) | 0.257331 ± 0.000472321 (W 0.00128547) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.257871 ± 0.0002418 (W 0.00128509) | 0.578992 ± 0.00173536 (W 0.00164763) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.258712 ± 0.000952128 (W 0.00132166) | 0.580762 ± 0.00160422 (W 0.00180306) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.409867 ± 0.00292857 (W 0.00161092) | 1.16562 ± 0.00257869 (W 0.00168308) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.413427 ± 0.000774978 (W 0.00158692) | 1.17139 ± 0.00144861 (W 0.00288498) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.41575 ± 0.000611474 (W 0.00228937) | 4.07345 ± 0.00764017 (W 0.00663827) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.42464 ± 0.00432238 (W 0.00274125) | 4.11145 ± 0.00325954 (W 0.00601827) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.98338 ± 0.0106937 (W 0.0120216) | 13.9355 ± 0.0379516 (W 0.0404421) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.04821 ± 0.0273195 (W 0.00542348) | 13.9635 ± 0.0583988 (W 0.0477109) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00498 ± 3.21455e-05 (W 6.3539e-05) | 0.009449 ± 5.27289e-05 (W 6.65154e-05) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.005009 ± 6.50922e-05 (W 9.62808e-05) | 0.00948 ± 8.44413e-05 (W 5.31338e-05) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.014739 ± 0.000213589 (W 0.000292551) | 0.021979 ± 3.82143e-05 (W 0.000201416) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.014919 ± 0.000106819 (W 0.000157826) | 0.02199 ± 0.000160126 (W 0.000314975) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.028719 ± 0.00033546 (W 0.000289064) | 0.053138 ± 0.0003995 (W 0.00739695) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.029149 ± 0.000254231 (W 0.000374051) | 0.052618 ± 0.000205994 (W 0.000712016) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.054878 ± 0.000506853 (W 0.000327645) | 0.086047 ± 0.000515694 (W 0.00122177) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.055819 ± 0.000369852 (W 0.000308353) | 0.086658 ± 0.000200973 (W 0.000868905) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.231753 ± 0.00252542 (W 0.00165253) | 0.332059 ± 0.00338653 (W 0.0141229) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.232893 ± 0.000772528 (W 0.00148847) | 0.33465 ± 0.0157191 (W 0.0120902) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.5145 ± 0.00493955 (W 0.00473093) | 2.0261 ± 0.0291884 (W 0.230656) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.51497 ± 0.00337321 (W 0.00573425) | 1.54583 ± 0.259214 (W 0.254292) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- harness commit: `ab39658f140be79f406e1c48cacec6b523c0b233`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `657219a9141d94d4d2b40f1ea8f02451185526016483f8e703d3d39a93bfbb00`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-small-aocl-t8-b --regimes linalg-small,linalg-mid`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T083509Z-p276.2-small-aocl-t8-b/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.2.0; kernel dispatched to `blis=zen5, flame=avx512`; openmp threading; config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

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
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2871786 kHz, mean 2970299.063 kHz, median 2969157.0 kHz; max 48.85 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 8171 sample(s))
</details>

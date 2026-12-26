# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T02:34:38.616021Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.55%, worst 1005.31% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 398 of 2136 engine cells exceed 5% and carry `!`; median within-process relative SD 1.01%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00457 ± 8.3865e-05 (W 2.70185e-05) | 0.00519 ± 0.000106927 (W 4.25699e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00569 ± 5.19615e-05 (W 0.000105424) | 0.0048 ± 4.04145e-05 (W 3.22211e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.020619 ± 0.000265293 (W 0.000505004) | 0.026319 ± 0.00145572 (W 0.00145795) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.019849 ± 0.000146289 (W 9.2235e-05) | 0.022889 ± 0.105072 (W 0.00358471) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.061838 ± 0.0026129 (W 0.00301605) | 0.076888 ± 0.00202371 (W 0.00795228) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.059828 ± 0.000710235 (W 0.000819369) | 0.066838 ± 0.00266553 (W 0.00759244) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.129965 ± 0.00170472 (W 0.00308506) | 0.188864 ± 0.00760505 (W 0.00363439) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.093727 ± 0.00113377 (W 0.00056971) | 0.112506 ± 0.00676468 (W 0.0164215) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.286291 ± 0.00134656 (W 0.00250555) | 1.51816 ± 0.0145477 (W 0.0246815) | - | 🔵 colmat 5.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.537003 ± 0.00425982 (W 0.00355322) | 0.662039 ± 0.00644086 (W 0.0365345) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.00664 ± 0.00596988 (W 0.00352868) | 8.75595 ± 0.24415 (W 0.0220025) | - | 🔵 colmat 8.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.22549 ± 0.00522855 (W 0.0131985) | 4.86425 ± 0.0701637 (W 0.0481008) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00821 ± 0.000265192 (W 6.74559e-05) | 0.006 ± 0.000128012 (W 9.6624e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01073 ± 6.65833e-05 (W 0.000156084) | 0.007179 ± 6.6335e-05 (W 4.0917e-05) | - | 🔴 colmat 1.49× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.033889 ± 0.000140119 (W 0.000608887) | 0.028869 ± 0.000188725 (W 6.59545e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040999 ± 0.000335311 (W 3.82256e-05) | 0.030899 ± 0.000225389 (W 0.00017855) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.109936 ± 0.00203723 (W 0.00122668) | 0.083967 ± 0.000242941 (W 0.000101545) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.133586 ± 0.000900019 (W 0.00151441) | 0.089278 ± 0.000290483 (W 0.00148022) | - | 🔴 colmat 1.50× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.295341 ± 0.00331204 (W 0.0394682) | 0.203823 ± 0.000230652 (W 0.00162996) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.302131 ± 0.0038102 (W 0.00216162) | 0.205644 ± 0.00103273 (W 0.00168467) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.13845 ± 0.00426063 (W 0.00609036) | 2.03531 ± 0.00445374 (W 0.00740389) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.32706 ± 0.00435638 (W 0.0144668) | 1.8313 ± 0.00820677 (W 0.00426137) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.72009 ± 11.2183 (W 0.362576) | 12.8515 ± 0.183136 (W 0.122853) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.56229 ± 0.997195 (W 0.0233921) | 12.6032 ± 0.692769 (W 0.109765) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00213 ± 3.51188e-05 (W 2.16795e-05) | 0.002669 ± 1.53948e-05 (W 2.16795e-05) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00218 ± 4.50925e-05 (W 0.000153232) | 0.00226 ± 1.1547e-05 (W 2.82843e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00764 ± 0.00021997 (W 6.13457e-05) | 0.01919 ± 0.000112829 (W 8.72026e-05) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00766 ± 2e-05 (W 9.59489e-05) | 0.011159 ± 3.19427e-05 (W 0.000140997) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01763 ± 0.000243476 (W 0.000125854) | 0.041569 ± 0.000589896 (W 0.00188619) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01795 ± 0.000128415 (W 9.8551e-05) | 0.032739 ± 0.00194027 (W 0.00190012) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029399 ± 0.000622174 (W 0.00021691) | 0.069508 ± 0.00230576 (W 0.0023548) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.039218 ± 0.000447795 (W 0.000298178) | 0.053558 ± 0.00218898 (W 0.00691877) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.133296 ± 0.000734597 (W 0.00125929) | 0.402328 ± 0.0253699 (W 0.0359064) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.162975 ± 0.000941754 (W 0.00124882) | 0.261072 ± 0.00834932 (W 0.00887637) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.611201 ± 0.00474058 (W 0.00240268) | 1.57295 ± 0.012213 (W 0.032661) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.599031 ± 0.00713379 (W 0.00321395) | 2.35764 ± 0.199963 (W 0.41221) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00055 ± 5.7735e-06 (W 0.000108555) | 0.00045 ± 5.7735e-06 (W 1.92354e-05) | 0.00035 ± 0 (W 2.16795e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.57× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00118 ± 1.1547e-05 (W 0.000192274) | 0.00101 ± 1.1547e-05 (W 1.74986e-05) | 0.00074 ± 1e-05 (W 2.12415e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.59× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00195 ± 3.60555e-05 (W 6.69328e-05) | 0.00173 ± 5.7735e-06 (W 4.02492e-05) | 0.001229 ± 5.50757e-06 (W 1.92354e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.59× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00319 ± 2.64575e-05 (W 0.000122474) | 0.0028 ± 2.64575e-05 (W 3.36155e-05) | 0.00182 ± 5.7735e-06 (W 2.50998e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.75× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00749 ± 7.81025e-05 (W 6.9751e-05) | 0.00759 ± 4.3589e-05 (W 5.78031e-05) | 0.0052 ± 3.21455e-05 (W 2.69852e-05) | · | 🔴 colmat 1.44× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.020759 ± 0.000346987 (W 0.000224756) | 0.022909 ± 0.000423596 (W 0.000370967) | 0.021529 ± 0.000284881 (W 0.000502613) | 🔵 colmat 1.10× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0048 ± 3.05014e-05 (W 5.18382e-05) | 0.005689 ± 0.000124808 (W 3.30787e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00654 ± 4.04145e-05 (W 0.000171255) | 0.005559 ± 0.000162225 (W 3.32746e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01788 ± 0.000121655 (W 0.000385792) | 0.028269 ± 0.00242179 (W 0.00205206) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02089 ± 0.000179556 (W 6.86972e-05) | 0.029209 ± 0.00293546 (W 0.00381986) | - | 🔵 colmat 1.40× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.049828 ± 0.000919348 (W 0.00150853) | 0.061628 ± 0.00434486 (W 0.00245348) | - | 🔵 colmat 1.24× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.065268 ± 0.000576223 (W 0.000633979) | 0.054628 ± 0.00556066 (W 0.00476787) | - | 🔴 colmat 1.19× slower than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.087598 ± 0.00148086 (W 0.00147439) | 0.157755 ± 0.00379795 (W 0.00736997) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.091627 ± 5.2915e-05 (W 0.000656148) | 0.101307 ± 0.0111444 (W 0.00857161) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.274551 ± 0.00129273 (W 0.00169075) | 1.09471 ± 1.61523 (W 0.0412531) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.341579 ± 0.00358795 (W 0.00149794) | 0.559157 ± 0.0254663 (W 0.0231091) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.93861 ± 0.00197842 (W 0.00432618) | 7.03503 ± 0.235997 (W 0.0356446) | - | 🔵 colmat 7.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.28432 ± 0.0835765 (W 0.0324026) | 4.43256 ± 0.019453 (W 0.0581647) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01273 ± 4.39356e-05 (W 0.000112673) | 0.052418 ± 0.00241409 (W 0.00171059) | - | 🔵 colmat 4.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.036749 ± 0.000489524 (W 0.000841326) | 0.289592 ± 0.00700773 (W 0.00453746) | - | 🔵 colmat 7.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.074848 ± 0.00028197 (W 0.000648482) | 0.587501 ± 0.00802211 (W 0.00538713) | - | 🔵 colmat 7.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.131356 ± 0.00111107 (W 0.000772286) | 0.917421 ± 0.0189963 (W 0.0116911) | - | 🔵 colmat 6.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.532903 ± 0.0539858 (W 0.00519703) | 3.36631 ± 0.0262962 (W 0.0300508) | - | 🔵 colmat 6.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 1.59815 ± 0.00766697 (W 0.00543329) | 15.5877 ± 0.334556 (W 0.220668) | - | 🔵 colmat 9.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021099 ± 0.000215144 (W 0.000119659) | 0.063648 ± 0.000407308 (W 0.00160204) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.013839 ± 0.000145775 (W 6.12642e-05) | 0.057628 ± 0.00194021 (W 0.00156507) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.069708 ± 0.00024173 (W 0.000687255) | 0.32566 ± 0.00907298 (W 0.00494376) | - | 🔵 colmat 4.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.058378 ± 0.000330454 (W 0.000294939) | 0.285431 ± 0.00823803 (W 0.00493206) | - | 🔵 colmat 4.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.149505 ± 0.0023029 (W 0.00209659) | 0.701659 ± 0.0187039 (W 0.00649013) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.152425 ± 0.000686027 (W 0.0018555) | 0.61077 ± 0.00883218 (W 0.00790386) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.260941 ± 0.00338329 (W 0.00308039) | 1.09204 ± 0.00549943 (W 0.0140778) | - | 🔵 colmat 4.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.275472 ± 0.00244921 (W 0.00201495) | 0.967929 ± 0.0491813 (W 0.311396) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.674729 ± 0.0157346 (W 0.008967) | 3.81493 ± 0.0129677 (W 0.0224367) | - | 🔵 colmat 5.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.06931 ± 0.00468264 (W 0.00571268) | 3.06355 ± 0.0477894 (W 0.0547956) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.32271 ± 0.0105791 (W 0.00988595) | 18.8008 ± 0.0846308 (W 1.25755) | - | 🔵 colmat 8.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.69224 ± 0.0223169 (W 0.0182107) | 11.0805 ± 0.0683515 (W 0.16093) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040208 ± 8.24035e-05 (W 0.000160469) | 0.093067 ± 0.000288675 (W 0.000222437) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040448 ± 0.000219887 (W 9.91126e-05) | 0.093477 ± 0.000263122 (W 0.000140293) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144446 ± 0.000202806 (W 0.000311858) | 0.341459 ± 0.00253402 (W 0.00127215) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144625 ± 0.000790076 (W 0.000185603) | 0.341559 ± 0.00132456 (W 0.00086189) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.425507 ± 0.000766572 (W 0.00317598) | 0.784436 ± 0.00218088 (W 0.00164674) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.426967 ± 0.000923531 (W 0.00342811) | 0.784086 ± 0.00368292 (W 0.00305487) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.02884 ± 0.00536696 (W 0.00264316) | 1.45203 ± 0.012175 (W 0.00758816) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.02628 ± 0.00706665 (W 0.00351247) | 1.46587 ± 0.00101826 (W 0.00572681) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.64901 ± 0.00833169 (W 0.00630475) | 7.85255 ± 0.0412442 (W 0.079255) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.63377 ± 0.0115361 (W 0.00570397) | 7.95116 ± 0.0321597 (W 0.023472) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.3752 ± 0.393727 (W 1.48813) | 35.4899 ± 0.367863 (W 1.02402) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 14.3519 ± 0.111355 (W 0.032452) | 33.7915 ± 0.154592 (W 0.289113) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104787 ± 0.000673078 (W 0.000253378) | 0.121396 ± 0.00326152 (W 0.000333305) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.105027 ± 0.000543986 (W 0.000263333) | 0.121016 ± 0.000138924 (W 0.000693995) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.404167 ± 0.00635324 (W 0.00184573) | 0.625511 ± 0.00458119 (W 0.00272998) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.407257 ± 0.000959702 (W 0.00160257) | 0.62711 ± 0.00218526 (W 0.00304265) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.897862 ± 0.00551134 (W 0.00419467) | 1.50583 ± 0.00273265 (W 0.00388318) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.899271 ± 0.00118023 (W 0.0017721) | 1.5102 ± 0.00823361 (W 0.00436714) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.76024 ± 0.00369137 (W 0.0111058) | 2.18452 ± 0.0497949 (W 0.0654936) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.76659 ± 0.0102328 (W 0.00531925) | 2.20576 ± 0.0463392 (W 0.0659482) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.33563 ± 13.6239 (W 0.0110344) | 10.3968 ± 0.040273 (W 0.0830648) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 6.34771 ± 0.00821017 (W 0.00930502) | 10.6674 ± 0.230605 (W 0.736306) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.6944 ± 0.707548 (W 1.31205) | 44.4913 ± 0.124304 (W 1.13879) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 23.7378 ± 0.097559 (W 1.1414) | 44.9069 ± 0.381755 (W 1.44515) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.049288 ± 0.000275379 (W 0.000275259) | 0.074308 ± 0.000233582 (W 0.000107272) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.049899 ± 0.000291377 (W 0.000300703) | 0.074878 ± 0.000122882 (W 0.000179987) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.136816 ± 0.000260576 (W 0.000508065) | 0.32737 ± 0.00077 (W 0.0655542) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.150546 ± 0.00119648 (W 0.00155157) | 0.3284 ± 0.000580718 (W 0.00191435) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.278211 ± 0.00106645 (W 0.00263752) | 0.814835 ± 0.193723 (W 0.0032913) | - | 🔵 colmat 2.93× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1 [api-inclusive]` | 0.278551 ± 0.00221572 (W 0.00205487) | 0.811734 ± 0.00593231 (W 0.00369196) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.509464 ± 0.00384812 (W 0.00175879) | 1.53989 ± 0.00976271 (W 0.00631211) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.505624 ± 0.00308239 (W 0.00430818) | 1.54183 ± 0.00638279 (W 0.00948359) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.94679 ± 0.018022 (W 0.00844568) | 4.99624 ± 0.0323067 (W 0.16682) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.93636 ± 0.0101653 (W 0.0112443) | 5.0509 ± 0.0775619 (W 0.186155) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.86426 ± 0.0679416 (W 0.0437461) | 19.864 ± 0.135072 (W 0.209405) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.83235 ± 0.083835 (W 0.0223387) | 19.5738 ± 0.404419 (W 0.759293) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.277421 ± 0.000576628 (W 0.00112805) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 1.54722 ± 0.0155366 (W 0.00465663) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.69364 ± 0.0649617 (W 0.0770564) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 6.24259 ± 0.093171 (W 0.0147868) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 28.528 ± 0.0462795 (W 0.902225) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 175.269 ± 1.91296 (W 1.53179) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00822 ± 9.86425e-05 (W 0.00102197) | 0.00505 ± 0.000366443 (W 0.000175446) | - | 🔴 colmat 1.63× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00734 ± 0.000104403 (W 0.000241634) | 0.00486 ± 0.000403609 (W 0.000544718) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01806 ± 0.000164318 (W 0.000514615) | 0.02088 ± 0.000520903 (W 0.00349624) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01566 ± 0.000265908 (W 0.000410897) | 0.021459 ± 0.000998324 (W 0.00227783) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02722 ± 0.000389616 (W 0.000730908) | 0.060848 ± 0.00104978 (W 0.00585512) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.028339 ± 0.000132288 (W 0.000507376) | 0.061248 ± 0.00215446 (W 0.00426556) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.039808 ± 0.00084658 (W 0.000778353) | 0.098827 ± 0.00228281 (W 0.00647517) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.039849 ± 0.000378321 (W 0.000676905) | 0.095167 ± 0.00662485 (W 0.00610711) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.130616 ± 0.000330051 (W 0.00154911) | 0.469815 ± 0.0216977 (W 0.0280063) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.131785 ± 0.00245566 (W 0.00180596) | 0.503554 ± 0.0134775 (W 0.0407956) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.66048 ± 0.00221796 (W 0.00380426) | 1.68235 ± 0.00858848 (W 0.175227) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.658589 ± 0.0130816 (W 0.00524322) | 1.63605 ± 0.0470475 (W 0.165261) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00366 ± 8.28674e-05 (W 5.22494e-05) | 0.00387 ± 6.80686e-05 (W 0.00015566) | 0.00688 ± 2.58908e-05 (W 7.19528e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.76 of the difference) | 🔵 colmat 1.88× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00461 ± 5.50757e-05 (W 0.000105024) | 0.00466 ± 2.3094e-05 (W 3e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01422 ± 9.07377e-05 (W 0.000148413) | 0.019139 ± 0.000497594 (W 0.00242089) | 0.022589 ± 9.29157e-05 (W 0.000123184) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01627 ± 3.76431e-05 (W 0.000116637) | 0.021669 ± 0.000938494 (W 0.000747222) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.037769 ± 0.000228108 (W 0.000314881) | 0.043419 ± 0.00333589 (W 0.00605062) | 0.050369 ± 0.000349543 (W 0.000136265) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.055399 ± 0.000502385 (W 0.00109867) | 0.058708 ± 0.00366553 (W 0.00788482) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.072888 ± 0.000684855 (W 0.000625431) | 0.089497 ± 0.00440967 (W 0.0140234) | 0.092658 ± 0.000439932 (W 0.000148335) | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.84 of the difference) | 🔵 colmat 1.27× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.086897 ± 0.000405562 (W 0.000835438) | 0.115136 ± 0.00598955 (W 0.0192827) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.257052 ± 0.00180856 (W 0.00236319) | 0.531444 ± 0.0227584 (W 0.0296618) | 0.271901 ± 0.00533716 (W 0.00637866) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.489175 ± 0.00161578 (W 0.00402436) | 0.556552 ± 0.0200407 (W 0.0352031) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.92838 ± 0.00244422 (W 0.00676899) | 2.63037 ± 0.0498077 (W 0.0475151) | 0.94404 ± 0.00582042 (W 0.00968404) | 🔵 colmat 2.83× faster than `faer` | · |  |
| `lu/n512/b1 [api-inclusive]` | 1.87218 ± 0.0998872 (W 0.0226886) | 2.77034 ± 0.0868103 (W 0.062662) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008549 ± 5.04017e-05 (W 5.09931e-05) | 0.006019 ± 8.63153e-05 (W 4.56421e-05) | 0.01658 ± 3.61985e-05 (W 3.58929e-05) | 🔴 colmat 1.42× slower than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00967 ± 9.81495e-05 (W 0.00012691) | 0.00698 ± 3.45977e-05 (W 0.000237426) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.034459 ± 0.000225019 (W 0.000103185) | 0.028949 ± 0.000300056 (W 0.000163805) | 0.128006 ± 0.000320832 (W 0.000748031) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 3.71× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036908 ± 0.000415006 (W 0.000126689) | 0.030339 ± 8.0829e-05 (W 0.000708131) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.110357 ± 0.000947328 (W 0.000971262) | 0.083828 ± 0.000552359 (W 6.71357e-05) | 0.431627 ± 0.00117594 (W 0.00158881) | 🔴 colmat 1.32× slower than `faer` | 🔵 colmat 3.91× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127176 ± 0.000489524 (W 0.00214952) | 0.088037 ± 0.000987132 (W 0.00130318) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.271652 ± 0.00194859 (W 0.00231965) | 0.198424 ± 0.000480312 (W 0.000978231) | 1.03826 ± 0.0044041 (W 0.00222013) | 🔴 colmat 1.37× slower than `faer` | 🔵 colmat 3.82× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.283051 ± 0.0014938 (W 0.00235355) | 0.192064 ± 0.00212455 (W 0.00109839) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.10642 ± 0.0228054 (W 0.00876609) | 1.83718 ± 0.00869025 (W 0.00329385) | 8.8134 ± 0.00996914 (W 0.00807789) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 7.97× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.25942 ± 0.00396777 (W 0.0059861) | 1.73486 ± 0.00557432 (W 0.00502322) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.59242 ± 0.00316344 (W 0.0279354) | 10.9011 ± 0.244874 (W 0.267765) | 70.7445 ± 0.0939676 (W 0.0426736) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 19.69× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.36812 ± 0.199409 (W 0.0173713) | 10.5246 ± 0.124714 (W 0.038852) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00171 ± 1.58219e-05 (W 8.61394e-06) | 0.00183 ± 1.52753e-05 (W 1.73205e-05) | 0.00198 ± 7.76745e-05 (W 5.19615e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00211 ± 1.52753e-05 (W 3.86937e-05) | 0.0022 ± 1.1547e-05 (W 2.91548e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00619 ± 6.245e-05 (W 5.6993e-05) | 0.00986 ± 1.70392e-05 (W 2.5501e-05) | 0.00836 ± 0.000272274 (W 4.55982e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00753 ± 0.00011662 (W 7.89633e-05) | 0.01087 ± 2.88675e-05 (W 3.00217e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01496 ± 0.000341955 (W 8.56289e-05) | 0.027639 ± 0.0012727 (W 0.00177606) | 0.023329 ± 0.000668528 (W 0.000164937) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017729 ± 9.96511e-05 (W 0.000127849) | 0.032559 ± 0.000740023 (W 0.00175971) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.027319 ± 0.000465725 (W 0.00026224) | 0.040338 ± 0.00485224 (W 0.00431219) | 0.056798 ± 0.000890674 (W 0.00140763) | 🔵 colmat 1.48× faster than `faer` (marginal: spread 0.66 of the difference) | 🔵 colmat 2.08× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034898 ± 0.000251536 (W 0.000259288) | 0.050479 ± 0.00368003 (W 0.00666608) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.106177 ± 0.00275306 (W 0.0021599) | 0.188934 ± 0.00610805 (W 0.0061214) | 0.32961 ± 0.0167225 (W 0.0253618) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.138096 ± 0.00120403 (W 0.00185282) | 0.233013 ± 0.0141983 (W 0.0135045) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.364918 ± 0.00392696 (W 0.00445815) | 0.921501 ± 0.00143042 (W 0.0807391) | 0.92962 ± 0.0522224 (W 0.0517914) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.510144 ± 0.00230705 (W 0.00222689) | 1.08776 ± 0.0170698 (W 0.0292715) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00062 ± 1e-05 (W 3.78153e-05) | 0.00052 ± 0 (W 1.78885e-05) | 0.00033 ± 0 (W 2.30217e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.88× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00138 ± 1.52753e-05 (W 0.000114761) | 0.00121 ± 1.52753e-05 (W 1.14018e-05) | 0.00069 ± 1.1547e-05 (W 1.95755e-05) | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.68 of the difference) | 🔴 colmat 2.00× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00213 ± 5.7735e-06 (W 0.000135692) | 0.00188 ± 5.7735e-06 (W 1.88468e-05) | 0.00114 ± 5.7735e-06 (W 1.14018e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00349 ± 2.08167e-05 (W 0.0001196) | 0.00324 ± 2e-05 (W 4.64349e-05) | 0.0017 ± 6.08276e-06 (W 1.22556e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 2.05× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.008899 ± 0.000130564 (W 0.000178494) | 0.008259 ± 8.55005e-05 (W 2.0647e-05) | 0.00497 ± 5.7735e-06 (W 1.48324e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.79× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.025829 ± 5.85947e-05 (W 0.000295524) | 0.026699 ± 0.000107472 (W 0.000341917) | 0.01975 ± 0.000697768 (W 0.000136321) | · | 🔴 colmat 1.31× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00425 ± 1.52753e-05 (W 5.86447e-05) | 0.00419 ± 4.72582e-05 (W 4.66905e-05) | 0.00692 ± 2.64575e-05 (W 9.45579e-05) | · | 🔵 colmat 1.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005389 ± 3.23574e-05 (W 5.58677e-05) | 0.00513 ± 0.000125033 (W 2.68365e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01521 ± 9.29157e-05 (W 7.56789e-05) | 0.018879 ± 0.00201893 (W 0.00167074) | 0.022239 ± 6.51178e-05 (W 0.000112891) | 🔵 colmat 1.24× faster than `faer` (marginal: spread 0.97 of the difference) | 🔵 colmat 1.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01695 ± 0.000105453 (W 9.19146e-05) | 0.02286 ± 0.000308599 (W 0.00292219) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.039199 ± 0.000548847 (W 0.000407842) | 0.046959 ± 0.00106246 (W 0.00395226) | 0.049299 ± 0.000187262 (W 0.000162103) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.057509 ± 0.000388652 (W 0.00073199) | 0.052088 ± 0.00339965 (W 0.00565099) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.070918 ± 0.000343089 (W 0.00111433) | 0.080958 ± 0.00805017 (W 0.00797765) | 0.091757 ± 0.000289194 (W 0.00074763) | · | 🔵 colmat 1.29× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.083518 ± 0.000766092 (W 0.000523452) | 0.103037 ± 0.00658012 (W 0.0144526) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.215243 ± 0.000930252 (W 0.00270245) | 0.414023 ± 0.0153343 (W 0.0146165) | 0.262242 ± 0.000908467 (W 0.00394953) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.300327 ± 0.000250783 (W 0.00200318) | 0.49163 ± 0.0185024 (W 0.0156162) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.72817 ± 0.00645479 (W 0.00448573) | 2.14048 ± 0.0190994 (W 0.0454918) | 0.94768 ± 0.0063029 (W 0.00826712) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.10779 ± 0.0103665 (W 0.102245) | 2.55558 ± 0.0306739 (W 0.0783568) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00583 ± 8.14453e-05 (W 4.07946e-05) | 0.048628 ± 0.00233987 (W 0.00142364) | 0.0071 ± 2.08167e-05 (W 5.39185e-05) | 🔵 colmat 8.34× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020689 ± 5.03322e-05 (W 5.57153e-05) | 0.237593 ± 0.00413016 (W 0.00403544) | 0.035409 ± 0.000313422 (W 9.98609e-05) | 🔵 colmat 11.48× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.052029 ± 0.00014121 (W 0.000118736) | 0.496075 ± 0.00419967 (W 0.00821154) | 0.109046 ± 0.00057714 (W 0.000903634) | 🔵 colmat 9.53× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107817 ± 0.00100451 (W 0.000143448) | 0.708638 ± 0.0145073 (W 0.00678655) | 0.122356 ± 0.13018 (W 0.004419) | 🔵 colmat 6.57× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n256/b1` | 0.467005 ± 0.00519194 (W 0.00240758) | 2.08053 ± 0.0177923 (W 0.0268612) | 0.342299 ± 0.00749121 (W 0.00946683) | 🔵 colmat 4.46× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 1.41759 ± 0.00556071 (W 0.004224) | 5.63561 ± 0.039742 (W 0.0353765) | 1.4694 ± 0.0161456 (W 0.0100847) | 🔵 colmat 3.98× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01131 ± 7.89958e-05 (W 3.71927e-05) | 0.057278 ± 0.000478905 (W 0.00194156) | 0.01398 ± 0.000106927 (W 6.31134e-05) | 🔵 colmat 5.06× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01266 ± 6.4291e-05 (W 7.42516e-05) | 0.056778 ± 0.00174024 (W 0.00152288) | - | 🔵 colmat 4.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.050769 ± 0.000407002 (W 0.000339023) | 0.281011 ± 0.00792852 (W 0.00314379) | 0.060228 ± 0.000542104 (W 0.000604541) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.056738 ± 0.000110274 (W 0.000687821) | 0.281711 ± 0.00107612 (W 0.00645883) | - | 🔵 colmat 4.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.106716 ± 0.000376723 (W 0.0017996) | 0.579842 ± 0.00513666 (W 0.00654205) | 0.151306 ± 0.000841503 (W 0.00129466) | 🔵 colmat 5.43× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.150806 ± 0.000760986 (W 0.00209825) | 0.608442 ± 0.0046864 (W 0.00551156) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.189294 ± 0.000649462 (W 0.00177366) | 0.845006 ± 0.00990055 (W 0.00844379) | 0.187412 ± 0.00322364 (W 0.00330483) | 🔵 colmat 4.46× faster than `faer` | · |  |
| `qr/n128/b1 [api-inclusive]` | 0.276981 ± 0.000249472 (W 0.00227382) | 0.9521 ± 0.00831417 (W 0.00945724) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.614515 ± 0.00373903 (W 0.00346208) | 2.64312 ± 0.0147641 (W 0.0306308) | 0.587145 ± 0.00842606 (W 0.00624197) | 🔵 colmat 4.30× faster than `faer` | · |  |
| `qr/n256/b1 [api-inclusive]` | 1.02525 ± 0.00481619 (W 0.00506142) | 2.96044 ± 0.116387 (W 0.107265) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.95057 ± 0.00553236 (W 0.00933854) | 8.67359 ± 0.172216 (W 0.745553) | 2.75534 ± 0.00900972 (W 0.00792588) | 🔵 colmat 4.45× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.4854 ± 0.0869181 (W 0.0945578) | 9.17593 ± 0.649356 (W 0.120308) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040069 ± 0.000315013 (W 0.000106931) | 0.094337 ± 0.00032532 (W 0.000135167) | 0.037229 ± 7.93725e-05 (W 9.81183e-05) | 🔵 colmat 2.35× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040319 ± 0.000254231 (W 0.000128935) | 0.094017 ± 0.000541695 (W 0.000100349) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146155 ± 0.000535061 (W 0.00033512) | 0.355259 ± 0.000263122 (W 0.0012143) | 0.176964 ± 0.000826705 (W 0.000910834) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146276 ± 0.000599694 (W 0.000131222) | 0.357099 ± 0.000670895 (W 0.00109443) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.435696 ± 0.00132633 (W 0.00312532) | 0.789635 ± 0.00288272 (W 0.00143193) | 0.404438 ± 0.00100214 (W 0.00137666) | 🔵 colmat 1.81× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.433207 ± 0.00784064 (W 0.0036932) | 0.785835 ± 0.00209176 (W 0.000940776) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.02284 ± 0.00851889 (W 0.00514651) | 1.40228 ± 0.00476867 (W 0.00581421) | 0.758786 ± 0.00183442 (W 0.0033801) | 🔵 colmat 1.37× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.02586 ± 0.0055713 (W 0.00354883) | 1.41341 ± 0.00379086 (W 0.00475066) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.5938 ± 0.00974949 (W 0.014416) | 7.81125 ± 0.0441272 (W 0.0154715) | 4.11561 ± 0.00791403 (W 0.0102623) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.60335 ± 0.236611 (W 0.0192266) | 7.87693 ± 0.135708 (W 0.0818985) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 13.0722 ± 0.242599 (W 0.117532) | 33.1918 ± 0.116579 (W 0.444361) | 17.231 ± 0.61608 (W 0.887362) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 12.9185 ± 0.0224566 (W 0.028589) | 32.7317 ± 0.602527 (W 0.748724) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.105567 ± 6.1101e-05 (W 0.000140411) | 0.122336 ± 0.0016007 (W 0.000976199) | 0.138496 ± 0.00146005 (W 0.00164427) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.106067 ± 0.00015308 (W 0.000188951) | 0.122666 ± 0.000752861 (W 0.00074134) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.403668 ± 0.000555008 (W 0.00226889) | 0.6541 ± 0.000712835 (W 0.00171176) | 0.528354 ± 0.00230081 (W 0.00518754) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.409157 ± 0.00724062 (W 0.00203598) | 0.659429 ± 0.000775132 (W 0.00199222) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.900122 ± 0.00337045 (W 0.00279475) | 1.51903 ± 0.00737909 (W 0.00471819) | 1.07213 ± 0.00232682 (W 0.0053925) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.907252 ± 0.00250956 (W 0.00182533) | 1.51654 ± 0.00293246 (W 0.0043554) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.75653 ± 0.00654772 (W 0.00502735) | 2.17957 ± 0.0489239 (W 0.0573405) | 1.95584 ± 0.117431 (W 0.126787) | 🔵 colmat 1.24× faster than `faer` | · | `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.76721 ± 0.00427066 (W 0.0053458) | 2.11878 ± 0.0594288 (W 0.0698495) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.24462 ± 0.114663 (W 0.0103441) | 10.4066 ± 0.0769034 (W 0.0321701) | 8.4631 ± 0.00817635 (W 0.0234327) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 6.27843 ± 0.0290038 (W 0.0121111) | 10.5261 ± 0.0853904 (W 0.118204) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 21.7819 ± 0.0497284 (W 1.1296) | 43.1614 ± 0.950987 (W 1.45022) | 39.1861 ± 0.192765 (W 0.941064) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 21.8212 ± 0.144208 (W 0.444613) | 42.8604 ± 0.222657 (W 1.23126) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.049558 ± 0.0004236 (W 0.000413946) | 0.074378 ± 0.000264614 (W 0.000165104) | 0.078618 ± 0.000195533 (W 0.000422957) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.050209 ± 0.000200866 (W 0.000610509) | 0.074878 ± 0.000443633 (W 0.000714447) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.136506 ± 0.00110148 (W 0.001255) | 0.32682 ± 0.00168669 (W 0.0029531) | 0.197094 ± 0.00501037 (W 0.00346287) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.149436 ± 0.0014205 (W 0.00100715) | 0.32685 ± 0.00125554 (W 0.00133573) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.277851 ± 0.0010155 (W 0.00231306) | 0.813125 ± 0.00650555 (W 0.00447585) | 0.491194 ± 0.00127807 (W 0.00714507) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.277731 ± 0.00223567 (W 0.00204192) | 0.813215 ± 0.00310302 (W 0.00450136) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.502274 ± 0.00600806 (W 0.00461752) | 1.5348 ± 0.00473805 (W 0.0064547) | 0.9298 ± 0.00357801 (W 0.00759356) | 🔵 colmat 3.06× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.502825 ± 0.00820171 (W 0.00317445) | 1.54987 ± 0.219539 (W 0.0103125) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1` | 1.85474 ± 0.00453679 (W 0.010644) | 4.90622 ± 0.0809617 (W 0.124052) | 3.29892 ± 0.0339325 (W 0.0194549) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.85645 ± 0.0191429 (W 0.010931) | 5.1897 ± 0.158202 (W 0.192014) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 6.49978 ± 0.0495411 (W 0.0214811) | 18.3597 ± 0.253138 (W 0.303353) | 11.1319 ± 0.0249691 (W 0.0462215) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 6.62063 ± 0.0160043 (W 0.0222076) | 18.3897 ± 0.107252 (W 0.0936047) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.303131 ± 0.000483942 (W 0.00273742) | - | 0.206003 ± 0.000410496 (W 0.000766282) | - | 🔴 colmat 1.47× slower than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 1.53181 ± 0.0316009 (W 0.00417055) | - | 1.20238 ± 0.00303998 (W 0.00344197) | - | 🔴 colmat 1.27× slower than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.45603 ± 0.00914652 (W 0.0506387) | - | 3.61159 ± 0.00754494 (W 0.00728957) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 6.04651 ± 0.00730003 (W 0.00749021) | - | 7.69948 ± 0.0400913 (W 0.0108686) | - | 🔵 colmat 1.27× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 28.5947 ± 0.0889886 (W 1.77457) | - | 33.4975 ± 0.953754 (W 1.87637) | - | 🔵 colmat 1.17× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `eig/n512/b1` | 167.351 ± 0.876041 (W 1.13262) | - | 332.829 ± 2.70018 (W 1.32892) | - | 🔵 colmat 1.99× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.006789 ± 0.000197315 (W 0.000189608) | 0.005779 ± 0.00277065 (W 0.000669791) | 0.072427 ± 0.000696496 (W 0.00380545) | · | 🔵 colmat 10.67× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.006749 ± 8.66045e-05 (W 0.000126267) | 0.00481 ± 0.000406489 (W 0.000505895) | 0.0078 ± 8.84892e-05 (W 1.36821e-05) | 🔴 colmat 1.40× slower than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01407 ± 0.000217525 (W 0.000482648) | 0.016609 ± 0.00355608 (W 0.00338458) | 0.148235 ± 0.00463507 (W 0.00504399) | · | 🔵 colmat 10.54× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.014019 ± 0.000216796 (W 0.000140122) | 0.0172 ± 0.00188152 (W 0.00345) | 0.026429 ± 0.000958245 (W 0.00159502) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.89× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.022979 ± 0.000146936 (W 0.000329588) | 0.056418 ± 0.00501089 (W 0.0031588) | 0.192904 ± 0.00287632 (W 0.00403788) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 8.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.024489 ± 0.000231157 (W 0.000431891) | 0.059238 ± 0.00261873 (W 0.00462302) | 0.043408 ± 0.00142229 (W 0.00116912) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.033539 ± 0.000176163 (W 0.000500969) | 0.093947 ± 0.00557175 (W 0.00737748) | 0.364928 ± 0.00314388 (W 0.00780426) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 10.88× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.034149 ± 0.000424539 (W 0.00170986) | 0.095307 ± 0.00407998 (W 0.00705135) | 0.067178 ± 0.00863689 (W 0.0012078) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.128396 ± 0.000673226 (W 0.00106833) | 0.468966 ± 0.0495264 (W 0.0442033) | 1.243 ± 0.00483768 (W 0.00917791) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 9.68× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.127376 ± 0.000748755 (W 0.000681117) | 0.488065 ± 0.00667825 (W 0.0278702) | 0.240252 ± 0.0012305 (W 0.00198759) | 🔵 colmat 3.83× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.660669 ± 0.00479902 (W 0.00538231) | 1.53769 ± 0.0397699 (W 0.100857) | 9.25053 ± 0.114949 (W 0.0235975) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 14.00× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.661169 ± 0.00460335 (W 0.00356883) | 1.66307 ± 0.151487 (W 0.374349) | 1.24641 ± 0.00769989 (W 0.0337869) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00868 ± 2.88675e-05 (W 7.53943e-05) | 0.0072 ± 1.52753e-05 (W 0.000102661) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01048 ± 5.47449e-05 (W 8.49953e-05) | 0.00778 ± 6.08276e-05 (W 5.89084e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.053258 ± 0.00076961 (W 0.00156829) | 0.033169 ± 0.000112694 (W 0.000208878) | - | 🔴 colmat 1.61× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.052219 ± 0.000485386 (W 0.000711867) | 0.032129 ± 0.000130128 (W 0.00157205) | - | 🔴 colmat 1.63× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.115596 ± 0.0013555 (W 0.0018559) | 0.100687 ± 0.00990442 (W 0.00867868) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.144085 ± 0.000501159 (W 0.00110988) | 0.086147 ± 0.0161716 (W 0.0164793) | - | 🔴 colmat 1.67× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.208613 ± 0.00893636 (W 0.00259968) | 0.380708 ± 0.0064924 (W 0.011338) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.267472 ± 0.010198 (W 0.00583253) | 0.240942 ± 0.0216286 (W 0.0328668) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.605621 ± 0.0157857 (W 0.00220558) | 2.79891 ± 0.153186 (W 0.0292396) | - | 🔵 colmat 4.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 1.05371 ± 0.00525412 (W 0.0037197) | 1.28962 ± 0.105396 (W 0.0536016) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.95365 ± 0.000492302 (W 0.00536216) | 9.39541 ± 0.220997 (W 0.116108) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.00093 ± 0.0214352 (W 0.0119729) | 5.84469 ± 0.0917987 (W 0.11206) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01183 ± 0.000112117 (W 6.3461e-05) | 0.00915 ± 3.64737e-05 (W 3.07929e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01529 ± 0.000135769 (W 5.55365e-05) | 0.010339 ± 4.78226e-05 (W 8.47956e-05) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.068288 ± 0.000938957 (W 0.000606508) | 0.056719 ± 9.02238e-05 (W 0.00033997) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.083777 ± 0.000587736 (W 0.000674888) | 0.060038 ± 0.000263502 (W 0.00023658) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.238883 ± 0.0036605 (W 0.00174991) | 0.170634 ± 8.18535e-05 (W 0.000777648) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.266831 ± 0.0024152 (W 0.00236555) | 0.175214 ± 0.000446106 (W 0.000994021) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.482265 ± 0.00290676 (W 0.00675756) | 0.523904 ± 0.00210423 (W 0.00408521) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.483175 ± 0.00657455 (W 0.00653312) | 0.512963 ± 0.00311435 (W 0.004004) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.54793 ± 0.0112044 (W 0.00858406) | 4.25535 ± 0.0481609 (W 0.0144583) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.96647 ± 0.0251658 (W 0.0165736) | 4.11071 ± 0.0185066 (W 0.00540535) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.36924 ± 0.142232 (W 0.0151866) | 18.3548 ± 0.239589 (W 0.305637) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.17021 ± 0.100708 (W 0.735251) | 17.9561 ± 0.53308 (W 0.51508) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00342 ± 0.000104403 (W 2.77489e-05) | 0.00851 ± 1.1547e-05 (W 8.73172e-05) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00349 ± 6.55744e-05 (W 4.58258e-05) | 0.00349 ± 2.08167e-05 (W 2.88097e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.017069 ± 0.000150932 (W 0.000134738) | 0.067018 ± 0.000119304 (W 0.00014519) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018089 ± 0.000145317 (W 6.76336e-05) | 0.020179 ± 7.10422e-05 (W 0.000102153) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.046808 ± 0.000260973 (W 0.00021362) | 0.108486 ± 0.000391199 (W 0.00239529) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.048348 ± 0.000540741 (W 0.000362955) | 0.056438 ± 0.00293173 (W 0.00299861) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.082147 ± 0.000796838 (W 0.000556951) | 0.221773 ± 0.0879487 (W 0.0746922) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.094807 ± 0.000981903 (W 0.000585913) | 0.119826 ± 0.00536953 (W 0.00528596) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.287841 ± 0.000404269 (W 0.00152599) | 0.910642 ± 0.0695106 (W 0.0717538) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.363929 ± 0.00198836 (W 0.00374702) | 0.560752 ± 0.0474937 (W 0.0885389) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.848653 ± 0.000111002 (W 0.00245152) | 2.52579 ± 0.0860405 (W 0.0718906) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.36648 ± 0.00303286 (W 0.0103684) | 2.36566 ± 0.0465468 (W 0.0255311) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00087 ± 1.52753e-05 (W 3.34664e-05) | 0.00071 ± 1e-05 (W 2.38747e-05) | 0.00064 ± 0 (W 1.78885e-05) | 🔴 colmat 1.23× slower than `faer` | 🔴 colmat 1.36× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00199 ± 1.52753e-05 (W 4.98618e-05) | 0.00176 ± 0.000121655 (W 2.05475e-05) | 0.00167 ± 5.7735e-06 (W 2.08614e-05) | 🔴 colmat 1.13× slower than `faer` (marginal: spread 0.96 of the difference) | 🔴 colmat 1.19× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00353 ± 1.1547e-05 (W 4.32435e-05) | 0.00319 ± 3.21455e-05 (W 2.73861e-05) | 0.00312 ± 5.7735e-06 (W 1.64317e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00526 ± 2.3094e-05 (W 0.000165306) | 0.00474 ± 1.53948e-05 (W 3.08221e-05) | 0.005039 ± 1.53948e-05 (W 1.62542e-05) | 🔴 colmat 1.11× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.015829 ± 0.000116363 (W 0.000327159) | 0.01518 ± 0.000134537 (W 0.000145118) | 0.01734 ± 8.77515e-05 (W 7.90399e-05) | · | 🔵 colmat 1.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.038189 ± 0.000347035 (W 0.000341687) | 0.042698 ± 0.00113 (W 0.00059959) | 0.063898 ± 0.000336204 (W 0.000197307) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00881 ± 6e-05 (W 3.47448e-05) | 0.0079 ± 4.20357e-05 (W 3.57239e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01131 ± 2.09841e-05 (W 0.00012388) | 0.008649 ± 6.6335e-05 (W 6.56909e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.044139 ± 0.000894968 (W 0.000539291) | 0.033319 ± 0.000451774 (W 0.000127161) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.051198 ± 0.000523412 (W 0.000617335) | 0.033529 ± 0.000130512 (W 0.000740114) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.086388 ± 0.000408938 (W 0.000798464) | 0.102177 ± 0.0112406 (W 0.00926701) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.096157 ± 0.000489932 (W 0.000496398) | 0.087197 ± 0.00162464 (W 0.0120002) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.137716 ± 0.000314325 (W 0.0013045) | 0.258781 ± 0.00522957 (W 0.0127251) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.175704 ± 0.00111932 (W 0.00100282) | 0.178674 ± 0.0360634 (W 0.0102192) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.552403 ± 0.000737195 (W 0.00365894) | 2.11741 ± 0.0278853 (W 0.0220167) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.6439 ± 0.00535585 (W 0.00259482) | 1.24763 ± 0.118588 (W 0.0151623) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.77843 ± 0.00816949 (W 0.00581052) | 8.21862 ± 0.067024 (W 0.0795442) | - | 🔵 colmat 4.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.65807 ± 0.0237075 (W 0.019437) | 5.36215 ± 0.00507855 (W 0.0312549) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.025489 ± 0.000221886 (W 0.000696613) | 0.069697 ± 0.00286717 (W 0.00239244) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.071157 ± 0.0001245 (W 0.00041534) | 0.348889 ± 0.0849053 (W 0.0130029) | - | 🔵 colmat 4.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.224263 ± 0.0135307 (W 0.000953777) | 0.728267 ± 0.261484 (W 0.0195938) | - | 🔵 colmat 3.25× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.340429 ± 0.0022419 (W 0.00264597) | 1.1057 ± 0.017979 (W 0.0151134) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.980129 ± 0.00586629 (W 0.00670881) | 4.55739 ± 0.0943811 (W 0.554559) | - | 🔵 colmat 4.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.96586 ± 0.00465599 (W 0.00426741) | 17.4705 ± 0.582592 (W 1.2415) | - | 🔵 colmat 5.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.043569 ± 0.0003205 (W 0.000594313) | 0.090057 ± 0.00371465 (W 0.00265601) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.024709 ± 0.000251462 (W 6.09934e-05) | 0.084637 ± 0.00361775 (W 0.00159494) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.118566 ± 0.00903784 (W 0.00205603) | 0.411026 ± 0.0206092 (W 0.00801814) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.138106 ± 0.00163968 (W 0.00311203) | 0.376848 ± 0.0533356 (W 0.0104296) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.3277 ± 0.0129052 (W 0.00373075) | 0.872123 ± 0.0151391 (W 0.209323) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.395137 ± 0.0120898 (W 0.00233816) | 0.835684 ± 0.662278 (W 0.00560829) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.499095 ± 0.0164683 (W 0.00367826) | 1.40897 ± 0.00709535 (W 0.100935) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.61778 ± 0.0232831 (W 0.00480642) | 1.29227 ± 0.0104585 (W 0.0106505) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 1.33499 ± 0.00427574 (W 0.00509894) | 5.53251 ± 0.325231 (W 0.750903) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.07374 ± 0.0028516 (W 0.00782035) | 4.58885 ± 0.318379 (W 0.0447842) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.53543 ± 0.0256985 (W 0.00993278) | 22.2516 ± 0.210065 (W 1.75575) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.48398 ± 0.186276 (W 0.42691) | 16.5061 ± 0.0566867 (W 1.37644) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049918 ± 0.000125607 (W 0.000114535) | 0.106736 ± 0.000201991 (W 0.000126176) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.050279 ± 8.98907e-05 (W 0.000265824) | 0.106606 ± 0.000298664 (W 0.000148268) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.248483 ± 0.00326322 (W 0.00202317) | 0.428217 ± 0.00219879 (W 0.00139327) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.247272 ± 0.0011273 (W 0.00162267) | 0.424956 ± 0.000514419 (W 0.00102475) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.854243 ± 0.00338296 (W 0.00258645) | 0.98659 ± 0.00281074 (W 0.00121401) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.855343 ± 0.00223263 (W 0.085741) | 0.98335 ± 0.00626368 (W 0.000592178) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.41467 ± 0.00126952 (W 0.0036323) | 1.96487 ± 0.00822407 (W 0.00806259) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.41803 ± 0.00216787 (W 0.0045259) | 1.96915 ± 0.00718331 (W 0.00309066) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.38244 ± 0.130376 (W 0.0209644) | 12.8404 ± 9.30808 (W 0.86151) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 5.49828 ± 0.22199 (W 0.0156403) | 13.0978 ± 0.124061 (W 0.211008) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 21.8906 ± 0.610553 (W 1.36424) | 39.9622 ± 3.11474 (W 0.821535) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 21.1579 ± 0.566417 (W 0.107972) | 40.8565 ± 0.22267 (W 1.95174) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.131036 ± 0.000668606 (W 0.00025548) | 0.154595 ± 0.000516269 (W 0.00126623) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.131706 ± 3.60555e-05 (W 0.000248455) | 0.156905 ± 0.000565184 (W 0.000414983) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.564823 ± 0.0138286 (W 0.00281349) | 0.770606 ± 0.00463124 (W 0.00427899) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.568481 ± 0.0017535 (W 0.00191733) | 0.779135 ± 0.00215879 (W 0.00615324) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.43237 ± 0.0060542 (W 0.0999055) | 1.94951 ± 0.0177018 (W 0.00511647) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.43665 ± 0.00123954 (W 0.00443234) | 1.96502 ± 0.00862881 (W 0.00852563) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.40339 ± 0.124002 (W 0.00762591) | 2.90237 ± 0.00487931 (W 0.0275342) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 2.41853 ± 0.00740817 (W 0.00549834) | 3.01195 ± 0.0562208 (W 0.0633613) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.98204 ± 0.0899928 (W 0.0351378) | 16.2811 ± 0.159991 (W 0.107374) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 8.79325 ± 0.14027 (W 0.0303091) | 16.6418 ± 0.0906124 (W 0.274012) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 32.3008 ± 0.804585 (W 1.36784) | 55.8283 ± 1.05879 (W 0.594233) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 32.5018 ± 0.0383284 (W 0.20715) | 58.5048 ± 1.20346 (W 1.5956) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.059908 ± 0.00061922 (W 0.00048267) | 0.093657 ± 0.000410163 (W 0.00020204) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.060868 ± 0.000191398 (W 0.000333966) | 0.094167 ± 0.000230072 (W 0.000456476) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.210883 ± 0.00127842 (W 0.00142034) | 0.408527 ± 0.00296027 (W 0.00242474) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.210993 ± 0.00258843 (W 0.000971042) | 0.412357 ± 0.00318114 (W 0.00295501) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.451656 ± 0.00236887 (W 0.00287953) | 1.01232 ± 0.00252966 (W 0.0055665) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.456535 ± 0.00177545 (W 0.00259088) | 1.02416 ± 0.00564361 (W 0.00772549) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.792615 ± 0.00415332 (W 0.00325527) | 1.95949 ± 0.00905515 (W 0.00863335) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.798775 ± 0.00144696 (W 0.00384551) | 1.97279 ± 0.0101098 (W 0.0105178) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.79883 ± 5.63087 (W 0.00743886) | 7.5956 ± 1.78994 (W 0.0793512) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.85834 ± 4.24014 (W 0.0110899) | 7.6109 ± 2.49093 (W 0.164426) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 10.3358 ± 0.308354 (W 0.1482) | 28.0914 ± 0.763714 (W 0.428568) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 10.7928 ± 0.544586 (W 0.972305) | 27.5295 ± 0.344498 (W 0.528856) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.414247 ± 0.00107993 (W 0.00225441) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.30101 ± 0.00319222 (W 0.00440719) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 7.58159 ± 0.192895 (W 0.486254) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 14.207 ± 0.0390309 (W 0.0428727) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 53.1587 ± 0.248303 (W 1.12564) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 208.596 ± 1.69344 (W 1.56734) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.01108 ± 0.000137914 (W 0.000267293) | 0.01443 ± 0.000455448 (W 0.000417037) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.01036 ± 0.00017 (W 0.000164083) | 0.01497 ± 0.000607396 (W 0.000640297) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.028739 ± 0.000520801 (W 0.000822163) | 0.048679 ± 0.00526929 (W 0.00669164) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.027659 ± 0.000302875 (W 0.000273715) | 0.050328 ± 0.00603048 (W 0.00661632) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.053558 ± 0.000445459 (W 0.000975372) | 0.108846 ± 0.00213779 (W 0.0160222) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.052929 ± 0.00011415 (W 0.0208707) | 0.092547 ± 0.01144 (W 0.0106026) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.082868 ± 0.000491508 (W 0.000597381) | 0.167735 ± 0.00423248 (W 0.00573562) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.082207 ± 0.000465468 (W 0.00137607) | 0.166535 ± 0.00155191 (W 0.00454494) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.362198 ± 0.00249401 (W 0.00158199) | 0.758576 ± 0.0282985 (W 0.0469725) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.362469 ± 0.00142043 (W 0.00350859) | 0.780345 ± 0.0064862 (W 0.0520067) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.16789 ± 0.0217301 (W 0.122849) | 2.75383 ± 0.0423778 (W 0.0777448) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.18222 ± 0.0245903 (W 0.0961001) | 2.7534 ± 0.0242133 (W 0.0433786) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00777 ± 2.51661e-05 (W 4.57843e-05) | 0.00676 ± 3.4641e-05 (W 3.82923e-05) | 0.01066 ± 4e-05 (W 5.40768e-05) | 🔴 colmat 1.15× slower than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009179 ± 0.000158219 (W 0.000119726) | 0.00794 ± 4.72582e-05 (W 6.21555e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.041608 ± 0.000255024 (W 0.000785988) | 0.027859 ± 8.96679e-05 (W 2.96648e-05) | 0.052758 ± 0.00015009 (W 0.000162921) | 🔴 colmat 1.49× slower than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.049968 ± 0.00158303 (W 0.000592816) | 0.031109 ± 5.03322e-05 (W 0.000105262) | - | 🔴 colmat 1.61× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.081288 ± 0.000328969 (W 0.000976768) | 0.075048 ± 0.00259843 (W 0.0116695) | 0.133986 ± 0.000168306 (W 0.00108175) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.65× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.134506 ± 0.00103591 (W 0.000765668) | 0.084148 ± 0.0147982 (W 0.0156445) | - | 🔴 colmat 1.60× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.146965 ± 0.00106719 (W 0.00196691) | 0.191214 ± 0.0143052 (W 0.0243439) | 0.286111 ± 0.00103123 (W 0.00119744) | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 1.95× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.255212 ± 0.000903678 (W 0.00178727) | 0.201124 ± 0.0175412 (W 0.015258) | - | 🔴 colmat 1.27× slower than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.512404 ± 0.00127265 (W 0.00414082) | 0.985199 ± 0.0378315 (W 0.0429796) | 0.519904 ± 0.00452463 (W 0.00742865) | 🔵 colmat 1.92× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.988479 ± 0.00433522 (W 0.00467612) | 1.07997 ± 0.0224533 (W 0.159923) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.68503 ± 0.0038094 (W 0.00628536) | 3.82997 ± 0.165777 (W 0.0737284) | 2.28026 ± 0.0120318 (W 0.0606822) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.66871 ± 0.0297945 (W 0.00869005) | 4.34629 ± 0.00599463 (W 0.113695) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0121 ± 0.00020664 (W 5.02912e-05) | 0.00918 ± 7.37111e-05 (W 5.21181e-05) | 0.014739 ± 3.51188e-05 (W 4.84076e-05) | 🔴 colmat 1.32× slower than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01379 ± 0.000250267 (W 0.000129782) | 0.01041 ± 7.54983e-05 (W 7.80846e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.069318 ± 3.05505e-05 (W 0.000564683) | 0.056558 ± 8.0829e-05 (W 0.000215685) | 0.098877 ± 0.000328528 (W 0.000191142) | 🔴 colmat 1.23× slower than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.080768 ± 0.00111665 (W 0.00101436) | 0.059048 ± 0.000140119 (W 0.000139392) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.242663 ± 0.00101032 (W 0.00304162) | 0.170914 ± 0.00084 (W 0.00069757) | 0.3113 ± 0.000446632 (W 0.00103126) | 🔴 colmat 1.42× slower than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.29776 ± 0.00154005 (W 0.0035004) | 0.174084 ± 0.000734938 (W 0.00115789) | - | 🔴 colmat 1.71× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.445156 ± 0.00464376 (W 0.00425888) | 0.488445 ± 0.00136686 (W 0.00642317) | 0.811275 ± 0.00399131 (W 0.00419116) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.533343 ± 0.012767 (W 0.00567967) | 0.489985 ± 0.00375903 (W 0.00454121) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.46197 ± 0.0121213 (W 0.0747902) | 3.86884 ± 0.032971 (W 0.00659438) | 6.66006 ± 0.0342864 (W 0.00840503) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 4.56× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.84341 ± 0.0183543 (W 0.0508301) | 3.84286 ± 0.0229141 (W 0.003434) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.14356 ± 0.0255173 (W 0.106598) | 16.7995 ± 0.234802 (W 0.481506) | 49.6734 ± 0.302516 (W 0.0482707) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 9.66× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 6.64719 ± 0.0615011 (W 0.0165032) | 16.0005 ± 0.164864 (W 0.157552) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00286 ± 9.60902e-05 (W 2.70185e-05) | 0.00304 ± 1.52753e-05 (W 1.95755e-05) | 0.00463 ± 5.85947e-05 (W 3.47448e-05) | · | 🔵 colmat 1.62× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00349 ± 5.68624e-05 (W 0.00011877) | 0.00345 ± 7.05715e-05 (W 3.91152e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015949 ± 0.000120554 (W 0.000139565) | 0.018639 ± 6.40859e-05 (W 0.000579046) | 0.027329 ± 0.000225677 (W 8.10629e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01771 ± 0.000178681 (W 0.000140532) | 0.019949 ± 4.58258e-05 (W 4.24771e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.042749 ± 0.000316544 (W 0.000375817) | 0.047138 ± 0.00184965 (W 0.00201118) | 0.078558 ± 0.000285715 (W 8.99739e-05) | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.78 of the difference) | 🔵 colmat 1.84× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.047809 ± 0.000406571 (W 0.000282024) | 0.057009 ± 0.00301813 (W 0.00293423) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.079587 ± 0.000906591 (W 0.000661907) | 0.096737 ± 0.0087418 (W 0.00704455) | 0.266292 ± 0.00241612 (W 0.00208661) | · | 🔵 colmat 3.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.086888 ± 0.000927919 (W 0.000553932) | 0.107746 ± 0.0119814 (W 0.00470255) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.269082 ± 0.000992371 (W 0.00148538) | 0.401978 ± 0.0115232 (W 0.00572262) | 0.35505 ± 0.00625026 (W 0.0191002) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.326409 ± 0.000951273 (W 0.002032) | 0.481565 ± 0.00799123 (W 0.0228839) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.818795 ± 0.00606398 (W 0.0085806) | 1.47088 ± 0.0508558 (W 0.0424196) | 1.0557 ± 0.0219936 (W 0.0338384) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.20119 ± 0.00777641 (W 0.00733391) | 1.72353 ± 0.204854 (W 0.0292904) | - | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00087 ± 0 (W 3.80789e-05) | 0.00083 ± 5.7735e-06 (W 1.30384e-05) | 0.00064 ± 5.7735e-06 (W 2.16795e-05) | · | 🔴 colmat 1.36× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00203 ± 1.52753e-05 (W 4.03733e-05) | 0.002 ± 5.7735e-06 (W 1.35351e-05) | 0.00165 ± 0 (W 1.94936e-05) | · | 🔴 colmat 1.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.003399 ± 0.000141952 (W 0.000111265) | 0.00332 ± 1.52753e-05 (W 2.26539e-05) | 0.00312 ± 5.7735e-06 (W 1.6947e-05) | · | 🔴 colmat 1.09× slower than `lapack-mkl` (marginal: spread 0.97 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00507 ± 4.52806e-05 (W 0.000143803) | 0.00504 ± 3.84318e-05 (W 2.37529e-05) | 0.005109 ± 1.12694e-05 (W 1.13225e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.017479 ± 0.000372519 (W 0.00020112) | 0.015549 ± 0.000214593 (W 7.20437e-05) | 0.01774 ± 2.5697e-05 (W 3.72867e-05) | 🔴 colmat 1.12× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.046279 ± 0.00138962 (W 0.000346604) | 0.047938 ± 0.000830927 (W 0.00173627) | 0.066338 ± 0.000314325 (W 0.00014025) | · | 🔵 colmat 1.43× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00854 ± 4.58258e-05 (W 2.57915e-05) | 0.00736 ± 3.78594e-05 (W 2.25677e-05) | 0.010599 ± 1.51767e-05 (W 7.6885e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009859 ± 8.02517e-05 (W 0.000188375) | 0.00857 ± 4.3589e-05 (W 9.19848e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.041618 ± 0.000330692 (W 0.000350925) | 0.029569 ± 4.72582e-05 (W 8.84308e-05) | 0.051169 ± 4.72582e-05 (W 0.000121735) | 🔴 colmat 1.41× slower than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.048289 ± 0.000173177 (W 0.000335035) | 0.032239 ± 0.000134288 (W 0.000128776) | - | 🔴 colmat 1.50× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.072347 ± 0.000940229 (W 0.000484488) | 0.076098 ± 0.0139182 (W 0.009593) | 0.129176 ± 0.000438786 (W 0.000846534) | · | 🔵 colmat 1.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.128056 ± 0.000551392 (W 0.00230292) | 0.086377 ± 0.0155217 (W 0.015117) | - | 🔴 colmat 1.48× slower than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.131426 ± 0.00207558 (W 0.00146266) | 0.176914 ± 0.00317273 (W 0.0223148) | 0.277472 ± 0.000563658 (W 0.00125695) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.244162 ± 0.000153461 (W 0.00259519) | 0.186844 ± 0.00929194 (W 0.0222135) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.436086 ± 0.00219651 (W 0.00355217) | 0.752067 ± 0.00736657 (W 0.0339495) | 0.454906 ± 0.00102772 (W 0.00495632) | 🔵 colmat 1.72× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.621261 ± 0.025718 (W 0.0028908) | 0.924762 ± 0.0236037 (W 0.102323) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.41187 ± 0.0102005 (W 0.00318252) | 3.21219 ± 0.0446749 (W 0.066542) | 2.09265 ± 0.0622376 (W 0.0543614) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.32155 ± 0.00572661 (W 0.0427235) | 3.94078 ± 0.0157676 (W 0.0497707) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00998 ± 6.4291e-05 (W 3.87595e-05) | 0.059638 ± 0.00418379 (W 0.00246953) | 0.016909 ± 0.000322041 (W 0.000193756) | 🔵 colmat 5.98× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051919 ± 0.000186388 (W 4.83756e-05) | 0.29473 ± 0.141744 (W 0.0529021) | 0.100747 ± 0.000664028 (W 0.000109179) | · | 🔵 colmat 1.94× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n96/b1` | 0.195574 ± 0.00898156 (W 0.00212564) | 0.577861 ± 0.236935 (W 0.0891476) | 0.30942 ± 0.000173494 (W 0.00120388) | · | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.291971 ± 0.00317286 (W 0.00214127) | 0.815785 ± 0.00352703 (W 0.0103531) | 0.222193 ± 0.000523737 (W 0.00174237) | 🔵 colmat 2.79× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.855374 ± 0.00695913 (W 0.00261094) | 3.37336 ± 0.553856 (W 0.294379) | 0.727887 ± 0.00331019 (W 0.0048596) | 🔵 colmat 3.94× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n512/b1` | 2.62273 ± 0.00605326 (W 0.00544771) | 8.22993 ± 0.0777034 (W 0.157165) | 3.41536 ± 0.0473532 (W 0.0350149) | 🔵 colmat 3.14× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021379 ± 0.000692717 (W 7.39006e-05) | 0.078427 ± 0.00254538 (W 0.00126564) | 0.034388 ± 8.66622e-05 (W 8.38403e-05) | 🔵 colmat 3.67× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.02313 ± 8.17333e-05 (W 6.21305e-05) | 0.081168 ± 0.0175242 (W 0.00215408) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.102187 ± 0.000806722 (W 0.000830015) | 0.364338 ± 0.00555397 (W 0.0168688) | 0.153945 ± 0.00105571 (W 0.00149924) | 🔵 colmat 3.57× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.139545 ± 0.00378154 (W 0.00161507) | 0.391347 ± 0.00135907 (W 0.00824046) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.280861 ± 0.00787737 (W 0.001343) | 0.772665 ± 0.0577592 (W 0.0265027) | 0.441256 ± 0.00307937 (W 0.0018707) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.394197 ± 0.0209684 (W 0.0030567) | 0.847093 ± 0.0569239 (W 0.00796881) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.418028 ± 0.0018471 (W 0.00244787) | 1.12498 ± 0.0126627 (W 0.020217) | 0.393638 ± 0.00351439 (W 0.00417798) | 🔵 colmat 2.69× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.62101 ± 0.00578439 (W 0.00521011) | 1.30202 ± 0.189175 (W 0.0178756) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 1.21868 ± 0.20839 (W 0.00540323) | 3.53619 ± 0.007948 (W 0.0358364) | 1.33101 ± 0.00795918 (W 0.0055157) | 🔵 colmat 2.90× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.00668 ± 0.00732732 (W 0.0125311) | 4.26629 ± 0.019044 (W 0.021801) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.98308 ± 0.0142518 (W 0.0421968) | 13.2035 ± 0.198569 (W 0.145001) | 6.83746 ± 0.0192214 (W 0.0280116) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 7.17254 ± 0.771439 (W 0.854098) | 14.0969 ± 0.152659 (W 1.68472) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050628 ± 0.000468722 (W 0.000119479) | 0.105577 ± 0.000497172 (W 0.00147311) | 0.063828 ± 0.0003177 (W 0.00016778) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050839 ± 0.000203397 (W 0.000195572) | 0.104957 ± 1.73205e-05 (W 0.000803224) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.245502 ± 0.00203925 (W 0.00136384) | 0.413366 ± 0.00146115 (W 0.00197998) | 0.303001 ± 0.000487012 (W 0.00114644) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.247212 ± 0.00169106 (W 0.00177623) | 0.408007 ± 0.000201329 (W 0.00103959) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.854383 ± 0.00473828 (W 0.00194661) | 0.96589 ± 0.00198007 (W 0.000951574) | 0.854993 ± 0.00161332 (W 0.000648273) | 🔵 colmat 1.13× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.853893 ± 0.000509922 (W 0.00485352) | 0.968339 ± 0.00461119 (W 0.00101124) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.41668 ± 0.0573289 (W 0.00471075) | 1.94743 ± 0.00423872 (W 0.00336904) | 1.69058 ± 0.0947527 (W 0.322569) | 🔵 colmat 1.37× faster than `faer` | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `svd_values/n128/b1 [api-inclusive]` | 1.41087 ± 0.24259 (W 0.00426383) | 1.94643 ± 0.00633621 (W 0.00168392) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 5.11371 ± 0.0371402 (W 0.112716) | 12.3881 ± 0.944114 (W 0.0883594) | 7.67705 ± 0.0361607 (W 0.0151746) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 5.12913 ± 0.0659104 (W 0.0631959) | 12.6348 ± 0.0670555 (W 0.401116) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 19.0626 ± 0.0807047 (W 0.0638829) | 39.5784 ± 0.380251 (W 0.597169) | 33.8391 ± 0.795635 (W 1.87897) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 19.4219 ± 0.325418 (W 1.05085) | 39.941 ± 0.385344 (W 0.45822) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.129436 ± 0.000447836 (W 0.000250588) | 0.153975 ± 0.000844553 (W 0.000758056) | 0.191604 ± 0.00172338 (W 0.00178366) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.130436 ± 0.000741822 (W 0.000310677) | 0.153705 ± 0.000327842 (W 0.000584146) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.557112 ± 0.00482375 (W 0.00216198) | 0.788825 ± 0.000865096 (W 0.00490464) | 0.719158 ± 0.00171713 (W 0.00496291) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.562122 ± 0.00242331 (W 0.00201532) | 0.799794 ± 0.00401717 (W 0.00567051) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.42625 ± 0.00224367 (W 0.00534901) | 1.92476 ± 0.0114467 (W 0.00580116) | 1.75619 ± 0.00970089 (W 0.00576294) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 1.43091 ± 0.00393896 (W 0.00410563) | 1.93697 ± 0.00920057 (W 0.00933015) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.39613 ± 0.00807045 (W 0.00421333) | 2.98402 ± 0.112825 (W 0.0481341) | 2.99688 ± 0.201449 (W 0.104134) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 2.41681 ± 0.035373 (W 0.0166279) | 2.94577 ± 0.0337541 (W 0.0547785) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.59998 ± 0.0195766 (W 0.0251446) | 16.3119 ± 0.145246 (W 0.812923) | 12.5607 ± 0.217505 (W 0.0872416) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 8.63192 ± 0.0228349 (W 0.142353) | 16.3223 ± 0.160779 (W 0.148765) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 30.7496 ± 0.0251812 (W 0.114274) | 57.26 ± 1.75198 (W 2.23346) | 60.2029 ± 0.614567 (W 2.14644) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 31.0467 ± 0.185314 (W 1.38967) | 55.1748 ± 0.861852 (W 1.00769) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.060768 ± 0.000600777 (W 0.000672399) | 0.094268 ± 0.000590246 (W 0.000139929) | 0.108576 ± 0.00134299 (W 0.000696148) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.060398 ± 0.000316596 (W 0.000430675) | 0.093807 ± 0.000315389 (W 0.00018864) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.209373 ± 0.00162145 (W 0.00202422) | 0.407196 ± 0.0027746 (W 0.00223259) | 0.391458 ± 0.00112146 (W 0.00640662) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.212983 ± 0.00166644 (W 0.00160853) | 0.414747 ± 0.00239226 (W 0.0037573) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.450276 ± 0.0015368 (W 0.00399344) | 1.00629 ± 0.00497874 (W 0.00821743) | 0.893952 ± 0.00660782 (W 0.0127202) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.452625 ± 0.00193285 (W 0.0026774) | 1.01142 ± 0.00585 (W 0.00395518) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.767456 ± 0.00201656 (W 0.00495092) | 1.97002 ± 0.435837 (W 0.0128151) | 1.42958 ± 0.914244 (W 0.0130278) | 🔵 colmat 2.57× faster than `faer` (marginal: spread 0.64 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n128/b1 [api-inclusive]` | 0.768145 ± 0.00508805 (W 0.00444371) | 2.06896 ± 1.72492 (W 0.123779) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1` | 2.73552 ± 0.0409465 (W 0.0113185) | 7.48543 ± 0.014665 (W 0.0360618) | 5.89958 ± 0.491939 (W 0.124447) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.77374 ± 0.00574012 (W 0.0125838) | 7.58925 ± 0.218621 (W 0.0665383) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 9.71572 ± 0.0696582 (W 0.0263157) | 26.9955 ± 0.324344 (W 0.33468) | 23.4873 ± 0.0838646 (W 0.141688) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 9.85045 ± 0.0114502 (W 1.02688) | 26.7725 ± 0.0604748 (W 0.219047) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.415067 ± 0.000665833 (W 0.00171798) | - | 0.663949 ± 0.000880049 (W 0.00213794) | - | 🔵 colmat 1.60× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.28644 ± 0.00141166 (W 0.00290331) | - | 3.62233 ± 0.0310141 (W 0.0111917) | - | 🔵 colmat 1.58× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 7.76068 ± 0.191482 (W 0.407364) | - | 9.69738 ± 0.0318862 (W 0.0269996) | - | 🔵 colmat 1.25× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 14.3817 ± 0.0310644 (W 1.27491) | - | 18.4173 ± 0.0812757 (W 0.107652) | - | 🔵 colmat 1.28× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 53.2391 ± 0.597856 (W 0.944516) | - | 70.9873 ± 0.296602 (W 1.70134) | - | 🔵 colmat 1.33× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 203.27 ± 0.113293 (W 0.807397) | - | 438.604 ± 1.62277 (W 1.5809) | - | 🔵 colmat 2.16× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.009679 ± 5e-05 (W 0.000190623) | 0.01383 ± 0.000524309 (W 0.00052654) | 0.02033 ± 0.000495924 (W 0.00208379) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009739 ± 0.000270069 (W 0.000259377) | 0.01389 ± 0.000453332 (W 0.00060481) | 0.021319 ± 0.000151461 (W 2.05256e-05) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.025819 ± 0.000250067 (W 0.000264213) | 0.048939 ± 0.00483983 (W 0.00527285) | 0.091088 ± 0.0010198 (W 0.00139834) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 3.53× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.026199 ± 0.000280238 (W 0.000490167) | 0.051718 ± 0.00125984 (W 0.00484283) | 0.046939 ± 0.000210215 (W 0.000979315) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.048858 ± 0.000421118 (W 0.000381518) | 0.100927 ± 0.00863598 (W 0.0107991) | 0.226293 ± 0.00265514 (W 0.00452285) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 4.63× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.048879 ± 0.000224678 (W 0.000285207) | 0.088727 ± 0.0127429 (W 0.0093405) | 0.115336 ± 0.00128061 (W 0.00153722) | 🔵 colmat 1.82× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.078148 ± 0.00072465 (W 0.00134735) | 0.168895 ± 0.00543525 (W 0.0071331) | 0.541893 ± 3.14435 (W 0.0112534) | 🔵 colmat 2.16× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.076558 ± 0.00188188 (W 0.00114836) | 0.166275 ± 0.00328186 (W 0.00943074) | 0.155245 ± 0.000283244 (W 0.00113517) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.366488 ± 0.00442274 (W 0.00365194) | 0.723007 ± 0.00384442 (W 0.0359961) | 2.19438 ± 0.0251369 (W 0.00940353) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 5.99× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.355349 ± 0.0012761 (W 0.00217062) | 0.720317 ± 0.00872217 (W 0.0386382) | 0.593481 ± 0.00657379 (W 0.00388612) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.14205 ± 0.138667 (W 0.132741) | 2.71658 ± 0.00975546 (W 0.0843437) | 11.2226 ± 1.04523 (W 0.533983) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 5.24× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.14291 ± 0.275448 (W 0.0533869) | 2.74038 ± 0.199618 (W 0.0527969) | 3.60122 ± 0.0191463 (W 0.0187631) | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.82 of the difference) | 🔵 colmat 1.68× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00424 ± 1e-05 (W 3.6169e-05) | 0.00506 ± 3.78594e-05 (W 0.000121644) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0055 ± 7.54983e-05 (W 0.000100956) | 0.00457 ± 0.000149701 (W 7.98749e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013199 ± 4.12351e-05 (W 7.46478e-05) | 0.026559 ± 0.000432782 (W 0.000943845) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01731 ± 0.000146401 (W 0.000150984) | 0.020039 ± 0.000645012 (W 0.00330472) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.040929 ± 0.000874315 (W 0.00145437) | 0.078677 ± 0.00384095 (W 0.00370409) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.036369 ± 0.000342101 (W 0.000217518) | 0.057308 ± 0.00314333 (W 0.00255884) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.106037 ± 0.00168745 (W 0.00233113) | 0.146916 ± 0.00493279 (W 0.00649556) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.075198 ± 0.000283608 (W 0.000650111) | 0.107256 ± 0.00380795 (W 0.013556) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.199423 ± 0.000869521 (W 0.0019598) | 1.14192 ± 0.00654128 (W 0.0217685) | - | 🔵 colmat 5.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.352669 ± 0.00456742 (W 0.00247269) | 0.530214 ± 0.0167457 (W 0.0237632) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.698358 ± 0.0032546 (W 0.00317761) | 5.80369 ± 0.205968 (W 0.110959) | - | 🔵 colmat 8.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.41695 ± 0.0239202 (W 0.0163051) | 2.81913 ± 0.105308 (W 0.0685065) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008319 ± 6.56531e-05 (W 4.29907e-05) | 0.00565 ± 9.29157e-05 (W 8.73625e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011 ± 3.95011e-05 (W 7.85952e-05) | 0.00675 ± 2.5632e-05 (W 4.63487e-05) | - | 🔴 colmat 1.63× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029929 ± 0.00056003 (W 8.47349e-05) | 0.023229 ± 0.000240375 (W 4.10634e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.037289 ± 0.000347035 (W 0.000164561) | 0.02571 ± 0.000300561 (W 0.000144718) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.066858 ± 0.000544181 (W 0.000247128) | 0.058038 ± 0.000200749 (W 0.000104169) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.082267 ± 7.83603e-05 (W 0.000163781) | 0.061128 ± 0.000409186 (W 0.00117593) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.151615 ± 0.00139096 (W 0.000798702) | 0.125976 ± 0.00112988 (W 0.000456476) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.154835 ± 0.000642806 (W 0.000755438) | 0.132866 ± 0.000596518 (W 0.000664703) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.903411 ± 0.0137719 (W 0.00819847) | 0.874693 ± 0.00133626 (W 0.0131852) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.01385 ± 0.0098722 (W 0.0190518) | 0.838564 ± 0.00356726 (W 0.00604285) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.99913 ± 0.154964 (W 0.0228013) | 7.62576 ± 0.0114355 (W 0.183299) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.46058 ± 0.00874917 (W 0.0100938) | 7.11716 ± 0.0362742 (W 0.0560705) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.001779 ± 5.50757e-06 (W 2.73861e-05) | 0.00265 ± 2.08167e-05 (W 8.84308e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00177 ± 5.7735e-06 (W 4.58607e-05) | 0.00166 ± 1e-05 (W 5.95416e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00754 ± 1.52753e-05 (W 1.96774e-05) | 0.01896 ± 5.67186e-05 (W 2.25455e-05) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00675 ± 5.7735e-06 (W 4.50688e-05) | 0.006659 ± 5.50485e-05 (W 6.45926e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01479 ± 0.000115902 (W 9.56886e-05) | 0.042449 ± 0.00296729 (W 0.0365658) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01343 ± 0.000103346 (W 0.000131671) | 0.026649 ± 0.00207888 (W 0.00225764) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025719 ± 4.93288e-05 (W 0.000150971) | 0.074547 ± 0.000982689 (W 0.00341018) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.025129 ± 0.00012822 (W 0.000232876) | 0.045328 ± 0.00337317 (W 0.00280684) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.094118 ± 0.00075399 (W 0.00123879) | 0.30885 ± 0.00877346 (W 0.02908) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.121306 ± 0.000460579 (W 0.00260515) | 0.254032 ± 0.00534001 (W 0.010725) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.375928 ± 0.00633429 (W 0.00260722) | 1.41231 ± 0.0460272 (W 0.0493986) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.428936 ± 0.00129034 (W 0.00158634) | 1.37253 ± 0.0594881 (W 0.0349971) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 1.73205e-05 (W 0.000132212) | 0.00047 ± 0 (W 2.40832e-05) | 0.00031 ± 0 (W 2.94958e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.81× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00116 ± 1.1547e-05 (W 6.3806e-05) | 0.00098 ± 5.7735e-06 (W 1.92354e-05) | 0.0006 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.93× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00187 ± 5.7735e-06 (W 0.00010695) | 0.00166 ± 2.51661e-05 (W 3.70135e-05) | 0.00093 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 2.01× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00255 ± 1.73205e-05 (W 5.33854e-05) | 0.00226 ± 2.08167e-05 (W 2.26539e-05) | 0.00132 ± 5.19615e-06 (W 2.50998e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.93× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00665 ± 3.45977e-05 (W 6.57891e-05) | 0.00596 ± 3.05505e-05 (W 0.000274906) | 0.00336 ± 0 (W 2.68328e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.98× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01688 ± 0.000250054 (W 0.000199916) | 0.01628 ± 0.000390167 (W 0.000390569) | 0.010339 ± 5.50757e-05 (W 7.38932e-05) | · | 🔴 colmat 1.63× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00478 ± 5.7735e-06 (W 5.56345e-05) | 0.005619 ± 2.51064e-05 (W 4.07456e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00641 ± 5.1316e-05 (W 0.000100066) | 0.005469 ± 0.000112429 (W 9.08196e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012859 ± 0.000132842 (W 4.76477e-05) | 0.027839 ± 0.00227429 (W 0.00153585) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01843 ± 0.000110002 (W 0.000105732) | 0.021 ± 0.00255998 (W 0.00262561) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.033509 ± 0.00072242 (W 0.0010614) | 0.069098 ± 0.00320431 (W 0.00369181) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.038059 ± 0.000251661 (W 0.000271185) | 0.057618 ± 0.00403301 (W 0.00325241) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.068538 ± 0.000791539 (W 0.00146875) | 0.137706 ± 0.00507551 (W 0.00596347) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.080668 ± 0.000685152 (W 0.000775152) | 0.104687 ± 0.00702467 (W 0.00672992) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.211484 ± 0.000857671 (W 0.00273358) | 0.826624 ± 0.0103741 (W 0.0142707) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.266591 ± 0.00196213 (W 0.00180504) | 0.526344 ± 0.0184287 (W 0.0174246) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.64498 ± 0.00105228 (W 0.00603131) | 4.66753 ± 0.0593938 (W 0.0428226) | - | 🔵 colmat 7.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.95132 ± 0.0284263 (W 0.0135438) | 2.73781 ± 0.0539184 (W 0.0384638) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01189 ± 4.14769e-05 (W 0.000105415) | 0.052378 ± 0.0022256 (W 0.00151818) | - | 🔵 colmat 4.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.033089 ± 0.000531068 (W 0.000320047) | 0.282161 ± 0.00168378 (W 0.00186265) | - | 🔵 colmat 8.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.065198 ± 0.000597578 (W 0.000660325) | 0.576892 ± 0.039234 (W 0.0128536) | - | 🔵 colmat 8.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.105047 ± 0.000507379 (W 0.000770863) | 0.95718 ± 0.0205281 (W 0.0136977) | - | 🔵 colmat 9.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.433266 ± 0.00232373 (W 0.00254844) | 2.94297 ± 0.0197879 (W 0.0348239) | - | 🔵 colmat 6.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.23779 ± 0.0438371 (W 0.00497416) | 11.565 ± 0.0832807 (W 0.109216) | - | 🔵 colmat 9.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01856 ± 0.000108076 (W 7.91094e-05) | 0.059848 ± 0.000586884 (W 0.00187436) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01381 ± 0.000256379 (W 0.000103209) | 0.055098 ± 0.00161091 (W 0.00158517) | - | 🔵 colmat 3.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.056108 ± 0.000529371 (W 0.000640714) | 0.327899 ± 0.00711919 (W 0.00703757) | - | 🔵 colmat 5.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.044819 ± 0.000412064 (W 0.00021986) | 0.286371 ± 0.00377011 (W 0.00554194) | - | 🔵 colmat 6.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.139925 ± 0.00274495 (W 0.00315448) | 0.721106 ± 0.0273828 (W 0.00930413) | - | 🔵 colmat 5.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.110996 ± 0.00125063 (W 0.000786518) | 0.631889 ± 0.0165808 (W 0.00974779) | - | 🔵 colmat 5.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.223973 ± 0.00161233 (W 0.00257425) | 1.22622 ± 0.0325492 (W 0.0163873) | - | 🔵 colmat 5.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.204324 ± 0.00109531 (W 0.00222959) | 1.07625 ± 0.0183203 (W 0.0117818) | - | 🔵 colmat 5.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.542253 ± 0.0195313 (W 0.00506179) | 3.47627 ± 0.0231514 (W 0.0402978) | - | 🔵 colmat 6.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 0.771236 ± 0.171732 (W 0.184027) | 2.73351 ± 0.0357304 (W 0.0243834) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.75787 ± 0.0023179 (W 0.0162196) | 13.6795 ± 0.124758 (W 0.126509) | - | 🔵 colmat 7.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.57034 ± 0.0106173 (W 0.00776371) | 8.7499 ± 0.429836 (W 0.139489) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032889 ± 5.56776e-05 (W 0.000106514) | 0.073178 ± 0.000226893 (W 0.000233269) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033219 ± 4.93288e-05 (W 0.000137405) | 0.073458 ± 0.000154791 (W 9.45315e-05) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115966 ± 0.000497293 (W 0.000314336) | 0.266362 ± 0.00184869 (W 0.00074868) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116676 ± 0.000130679 (W 0.00022644) | 0.266172 ± 0.000243968 (W 0.00134437) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.258341 ± 0.000594682 (W 0.00083092) | 0.586331 ± 0.00341993 (W 0.00214664) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.258032 ± 0.000844354 (W 0.000935486) | 0.587142 ± 0.0020579 (W 0.000995587) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.530544 ± 0.00240924 (W 0.00269171) | 0.958761 ± 0.00278089 (W 0.00186519) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.533884 ± 0.00575692 (W 0.00204105) | 0.95976 ± 0.00104234 (W 0.00177668) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.43054 ± 0.0122348 (W 0.0871675) | 4.93454 ± 0.0410497 (W 0.0129554) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.42381 ± 0.0140369 (W 0.00624223) | 4.93174 ± 0.0107032 (W 0.0120973) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 9.47749 ± 0.109122 (W 0.158849) | 21.5335 ± 0.186183 (W 1.01099) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 9.49444 ± 0.031437 (W 0.0187347) | 22.1346 ± 0.0954365 (W 0.308892) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085008 ± 0.004662 (W 0.000353313) | 0.092527 ± 0.00111554 (W 0.000923326) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.084357 ± 0.000607009 (W 0.000401616) | 0.090667 ± 0.0014609 (W 0.000126646) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.292081 ± 0.000210713 (W 0.00124847) | 0.399347 ± 0.00456272 (W 0.00378414) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.3079 ± 0.0381623 (W 0.0072009) | 0.400177 ± 0.00235858 (W 0.0032709) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.641189 ± 0.00247772 (W 0.00263622) | 1.19431 ± 0.0107292 (W 0.00911232) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.648499 ± 0.00578071 (W 0.0048337) | 1.19331 ± 0.00893315 (W 0.00726678) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.1326 ± 0.00753719 (W 0.0030916) | 1.73139 ± 0.0332239 (W 0.0196687) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13878 ± 0.00530351 (W 0.00345083) | 1.71532 ± 0.00702039 (W 0.0229132) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.1058 ± 0.0118782 (W 0.00814569) | 7.02446 ± 0.0194381 (W 0.0439851) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.11047 ± 0.083812 (W 0.092725) | 7.06522 ± 0.159807 (W 0.0360057) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 16.7711 ± 0.118778 (W 0.301069) | 28.3493 ± 0.283462 (W 0.684079) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 16.5745 ± 0.0538123 (W 0.258933) | 28.6766 ± 0.245092 (W 1.13453) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.043988 ± 0.000432605 (W 0.000346542) | 0.057598 ± 0.000243379 (W 0.0001911) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.044658 ± 0.000239521 (W 0.000173494) | 0.058288 ± 0.000159478 (W 0.000158541) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.113346 ± 0.000717607 (W 0.000705771) | 0.232623 ± 0.0017182 (W 0.00219756) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.112587 ± 0.000875072 (W 0.000472181) | 0.235962 ± 0.00209923 (W 0.00249964) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.24762 ± 0.00119125 (W 0.00109024) | 0.588481 ± 0.00254411 (W 0.00625986) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.2571 ± 0.00168627 (W 0.00443953) | 0.596646 ± 0.00748822 (W 0.00658552) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.373238 ± 0.00307132 (W 0.00740122) | 1.1785 ± 0.0162756 (W 0.00865483) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.377599 ± 0.0010323 (W 0.002303) | 1.18541 ± 0.00358838 (W 0.00667627) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.46196 ± 0.000767065 (W 0.00560109) | 3.36501 ± 0.0755829 (W 0.051497) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.46984 ± 0.0364405 (W 0.0213958) | 3.32466 ± 0.0107258 (W 0.100676) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.62714 ± 0.0202079 (W 0.0206034) | 12.8218 ± 0.332832 (W 0.133121) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 5.61378 ± 0.0128397 (W 0.0174026) | 12.5442 ± 0.158447 (W 0.182613) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004179 ± 0.000186968 (W 0.000203249) | 0.00409 ± 0.0001249 (W 0.000298044) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00424 ± 0.000150444 (W 0.000295469) | 0.00428 ± 0.000210317 (W 0.000285873) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01449 ± 0.00040346 (W 0.000531128) | 0.040798 ± 0.00298987 (W 0.00181496) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01334 ± 0.000293207 (W 0.000685158) | 0.039669 ± 0.00209462 (W 0.0025731) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02458 ± 0.000643421 (W 0.000795488) | 0.048549 ± 0.00329562 (W 0.00376274) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.023169 ± 0.000230072 (W 0.000996643) | 0.051928 ± 0.00390847 (W 0.00401862) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.034779 ± 0.000285832 (W 0.00124176) | 0.078338 ± 0.000543314 (W 0.00717413) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.033629 ± 0.000286182 (W 0.000483354) | 0.080848 ± 0.00564662 (W 0.00603141) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.089997 ± 0.000289736 (W 0.00129603) | 0.377069 ± 0.00749578 (W 0.0145981) | - | 🔵 colmat 4.19× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.089877 ± 0.00079703 (W 0.00107759) | 0.387778 ± 0.00215327 (W 0.016841) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.354369 ± 0.00193837 (W 0.00342233) | 1.26074 ± 0.0440166 (W 0.0530823) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.35036 ± 0.00249422 (W 0.0266664) | 1.26581 ± 0.0519598 (W 0.0740822) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0033 ± 4.58258e-05 (W 5.44977e-05) | 0.00365 ± 3.4641e-05 (W 0.000101952) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00419 ± 2.64575e-05 (W 8.74643e-05) | 0.00447 ± 1e-05 (W 8.00262e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01152 ± 0.000186361 (W 0.000102442) | 0.017669 ± 0.00182046 (W 0.00131109) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013059 ± 0.000108307 (W 0.000102285) | 0.01965 ± 0.0914175 (W 0.00204722) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024059 ± 5.1316e-05 (W 0.000247166) | 0.052168 ± 0.00379824 (W 0.00472189) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.026699 ± 0.000240069 (W 0.000220779) | 0.054369 ± 0.00514202 (W 0.0024183) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.053158 ± 0.000564269 (W 0.000635876) | 0.098227 ± 0.00367706 (W 0.00826431) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.058568 ± 0.00192938 (W 0.0010355) | 0.100427 ± 0.00889281 (W 0.0123315) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.175575 ± 0.00130276 (W 0.00155711) | 0.445266 ± 0.0116753 (W 0.0245131) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.290061 ± 0.000326548 (W 0.00255209) | 0.505685 ± 0.0265865 (W 0.0219348) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.610911 ± 0.00110177 (W 0.00286498) | 2.00916 ± 0.0549103 (W 0.097176) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.09327 ± 0.0053438 (W 0.00305591) | 2.2493 ± 0.139307 (W 0.316837) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008529 ± 4.95681e-05 (W 7.29466e-05) | 0.00569 ± 4.72582e-05 (W 4.38201e-05) | - | 🔴 colmat 1.50× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009659 ± 0.000201537 (W 0.000123735) | 0.00652 ± 3e-05 (W 6.63641e-05) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030659 ± 0.000148436 (W 5.76194e-05) | 0.02356 ± 0.000227156 (W 0.000173434) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032189 ± 0.000465725 (W 8.08084e-05) | 0.024769 ± 0.000297153 (W 9.7853e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.070538 ± 0.00131443 (W 0.000107006) | 0.058108 ± 0.000362418 (W 0.000134796) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.072168 ± 0.000810759 (W 0.000163705) | 0.059918 ± 0.00024379 (W 0.000307701) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.132136 ± 0.0010874 (W 0.000394838) | 0.123706 ± 0.000617117 (W 0.000885682) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.137466 ± 0.00105565 (W 0.000746863) | 0.127166 ± 0.000618088 (W 0.000220522) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.857284 ± 0.0262995 (W 0.00413115) | 0.825134 ± 0.00218904 (W 0.00322381) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.93478 ± 0.00917773 (W 0.077111) | 0.771615 ± 0.00432042 (W 0.00453722) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.89391 ± 0.0171298 (W 0.0212432) | 6.70483 ± 0.0194748 (W 0.0910296) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.18481 ± 0.026037 (W 0.0244418) | 6.3469 ± 0.166888 (W 0.143834) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00131 ± 1.52753e-05 (W 1.09545e-05) | 0.00126 ± 5.7735e-06 (W 2.94958e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00171 ± 2.6839e-05 (W 5.19615e-05) | 0.00159 ± 2e-05 (W 4.47214e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0056 ± 5.7735e-06 (W 1.91885e-05) | 0.005589 ± 1.70392e-05 (W 3.64692e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00667 ± 1e-05 (W 5.6993e-05) | 0.00646 ± 1e-05 (W 6.12144e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.011139 ± 0.000776104 (W 2.81833e-05) | 0.022159 ± 0.00174383 (W 0.00175796) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.0133 ± 9.92321e-05 (W 8.1678e-05) | 0.022329 ± 0.00452176 (W 0.00169972) | - | 🔵 colmat 1.68× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02025 ± 4.98029e-05 (W 0.00018742) | 0.040759 ± 0.000270463 (W 0.00194489) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024429 ± 8.32666e-05 (W 0.000103379) | 0.042469 ± 0.00443392 (W 0.00167536) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.086597 ± 0.00478377 (W 0.00416328) | 0.205974 ± 0.00409987 (W 0.0121595) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.098146 ± 0.0013327 (W 0.00159182) | 0.234013 ± 0.00673288 (W 0.018157) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.251022 ± 0.00115581 (W 0.00538155) | 0.899142 ± 0.0400735 (W 0.0685578) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.32932 ± 0.00247804 (W 0.00195643) | 1.0327 ± 0.0274129 (W 0.0368393) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00058 ± 1.1547e-05 (W 4.16437e-05) | 0.00052 ± 5.7735e-06 (W 3.53553e-05) | 0.00031 ± 1.1547e-05 (W 2.50998e-05) | 🔴 colmat 1.12× slower than `faer` (marginal: spread 0.69 of the difference) | 🔴 colmat 1.87× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00131 ± 1.1547e-05 (W 5.85662e-05) | 0.00113 ± 1.1547e-05 (W 2.50998e-05) | 0.00057 ± 0 (W 2.48998e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 2.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00194 ± 1.1547e-05 (W 3.64692e-05) | 0.00173 ± 2.3094e-05 (W 4.15933e-05) | 0.00088 ± 1.1547e-05 (W 2.88097e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 2.20× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.003 ± 5.7735e-06 (W 4.25112e-05) | 0.00269 ± 4.6188e-05 (W 3.11448e-05) | 0.00124 ± 2.08167e-05 (W 2.16795e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 2.42× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0076 ± 1.73205e-05 (W 7.76486e-05) | 0.00703 ± 6.35085e-06 (W 5.1305e-05) | 0.00318 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 2.39× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.020559 ± 8.06866e-05 (W 0.000276216) | 0.021339 ± 0.000181935 (W 0.000360768) | 0.00985 ± 3.56417e-05 (W 5.40389e-05) | · | 🔴 colmat 2.09× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0041 ± 3.05014e-05 (W 4.72567e-05) | 0.00402 ± 8.32666e-05 (W 6.6106e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00508 ± 2.85832e-05 (W 4.93072e-05) | 0.00492 ± 4.09512e-05 (W 9.956e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012229 ± 0.000158368 (W 9.19418e-05) | 0.01765 ± 9.95004e-05 (W 0.00116758) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.013889 ± 0.000144523 (W 0.00013437) | 0.020329 ± 0.000227156 (W 0.00186397) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025159 ± 0.000218953 (W 0.000233799) | 0.049739 ± 0.0028316 (W 0.00303015) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.027909 ± 0.000116762 (W 0.000211538) | 0.054828 ± 0.00178051 (W 0.00593972) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.054619 ± 0.000788315 (W 0.000925884) | 0.094367 ± 0.00197399 (W 0.00668548) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.060948 ± 0.000361432 (W 0.000493462) | 0.109346 ± 0.00323988 (W 0.00722366) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.178824 ± 0.000590675 (W 0.00156483) | 0.428756 ± 0.017627 (W 0.010785) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.210464 ± 0.00168083 (W 0.00180013) | 0.471046 ± 0.0188185 (W 0.0176416) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.503075 ± 0.00211203 (W 0.00288288) | 1.88285 ± 0.0257964 (W 0.0692505) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.711348 ± 0.00211299 (W 0.00366046) | 2.15196 ± 0.047137 (W 0.0824503) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00582 ± 1e-05 (W 3.496e-05) | 0.047538 ± 0.000414741 (W 0.00126295) | - | 🔵 colmat 8.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.019149 ± 0.000185599 (W 9.91731e-05) | 0.248382 ± 0.0047435 (W 0.00486981) | - | 🔵 colmat 12.97× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.043128 ± 0.000612454 (W 0.000278588) | 0.482815 ± 0.03292 (W 0.00786957) | - | 🔵 colmat 11.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.079958 ± 0.00068525 (W 0.000382437) | 0.759667 ± 0.0104067 (W 0.00815694) | - | 🔵 colmat 9.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.393728 ± 0.00134797 (W 0.00145424) | 1.99859 ± 0.0448165 (W 0.0156022) | - | 🔵 colmat 5.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.09017 ± 0.0016912 (W 0.00321653) | 5.79829 ± 0.320757 (W 0.571554) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01118 ± 0.00010583 (W 5.13731e-05) | 0.052678 ± 0.00124181 (W 0.00227241) | - | 🔵 colmat 4.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012489 ± 0.000101573 (W 0.000169016) | 0.054588 ± 0.00154201 (W 0.000722804) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.037639 ± 6.50641e-05 (W 0.000155329) | 0.28953 ± 0.00280132 (W 0.00379155) | - | 🔵 colmat 7.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.040428 ± 0.000150489 (W 0.00020917) | 0.29589 ± 0.00600931 (W 0.00518219) | - | 🔵 colmat 7.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.096917 ± 0.000858545 (W 0.000651652) | 0.61749 ± 0.00635555 (W 0.00833134) | - | 🔵 colmat 6.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.104036 ± 0.000528422 (W 0.000869894) | 0.636239 ± 0.0123927 (W 0.00816924) | - | 🔵 colmat 6.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.158326 ± 0.00195207 (W 0.0011842) | 1.04172 ± 0.0114804 (W 0.0103683) | - | 🔵 colmat 6.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.193814 ± 0.00105616 (W 0.00329504) | 1.07907 ± 0.0215832 (W 0.00935997) | - | 🔵 colmat 5.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.492595 ± 0.00696564 (W 0.0337874) | 2.61001 ± 0.0268814 (W 0.0886977) | - | 🔵 colmat 5.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.709968 ± 0.00288244 (W 0.00204028) | 2.69717 ± 0.329407 (W 0.0320361) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.47359 ± 0.00546166 (W 0.00552922) | 7.75423 ± 0.0649149 (W 0.475071) | - | 🔵 colmat 5.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.31013 ± 0.0382888 (W 0.00614752) | 7.9993 ± 0.191141 (W 0.0641036) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033279 ± 0.000288675 (W 0.000104499) | 0.072347 ± 0.000142244 (W 0.000320689) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033639 ± 3.51188e-05 (W 0.000107796) | 0.072798 ± 0.000367741 (W 7.84685e-05) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.118177 ± 0.000536386 (W 0.000389021) | 0.266392 ± 0.00207636 (W 0.00115219) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.119296 ± 0.000391574 (W 0.000305282) | 0.267211 ± 0.00173321 (W 0.000849409) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.261141 ± 0.00133938 (W 0.00100072) | 0.577151 ± 0.00182268 (W 0.00134341) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.261622 ± 0.000973297 (W 0.00156142) | 0.577422 ± 0.00127025 (W 0.000989698) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.531873 ± 0.00351999 (W 0.00213479) | 0.936871 ± 0.0021711 (W 0.00257614) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.527894 ± 0.00253342 (W 0.00235522) | 0.940011 ± 0.000385721 (W 0.00266422) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.3637 ± 0.00565209 (W 0.00496187) | 4.81507 ± 0.0260317 (W 0.00877336) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.37586 ± 0.00552618 (W 0.0166402) | 4.8376 ± 0.029754 (W 0.0112359) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 9.0072 ± 0.0622036 (W 0.0689927) | 21.0136 ± 0.0956774 (W 1.07197) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 9.01857 ± 0.0409719 (W 0.103417) | 21.4286 ± 0.121031 (W 0.151155) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.089607 ± 0.0011695 (W 0.000227755) | 0.096577 ± 0.000193132 (W 0.000945421) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.089467 ± 0.000743931 (W 0.001297) | 0.096617 ± 0.000195244 (W 0.00011393) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.290241 ± 0.06003 (W 0.00196503) | 0.399877 ± 0.0104179 (W 0.00396944) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.309219 ± 0.00318598 (W 0.00348025) | 0.400018 ± 0.00442988 (W 0.00390599) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.647034 ± 0.00752382 (W 0.00275562) | 1.18416 ± 0.0129072 (W 0.00825443) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.647969 ± 0.000471747 (W 0.00260304) | 1.17917 ± 0.0056364 (W 0.00859472) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.12925 ± 0.00278268 (W 0.00241136) | 1.71597 ± 0.0296387 (W 0.0314902) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13164 ± 0.00714566 (W 0.00299661) | 1.75092 ± 0.0508984 (W 0.0365417) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1` | 4.05287 ± 0.0130115 (W 0.0073009) | 7.01104 ± 0.0421568 (W 0.0478737) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.06656 ± 0.0016824 (W 0.0113352) | 7.13482 ± 0.131402 (W 0.0638682) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 15.9628 ± 0.0237041 (W 0.0428224) | 27.902 ± 0.177487 (W 1.00018) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 15.9486 ± 0.179243 (W 0.731594) | 28.0886 ± 0.11071 (W 0.795478) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.044028 ± 0.000208806 (W 0.00028849) | 0.058048 ± 0.000315753 (W 0.000131621) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.044298 ± 0.000456757 (W 0.000185826) | 0.058268 ± 0.000274518 (W 0.000163003) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112765 ± 0.000576545 (W 0.000736915) | 0.233091 ± 0.000881093 (W 0.00205056) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.112706 ± 0.000427239 (W 0.000665362) | 0.236052 ± 0.00127408 (W 0.00155442) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.244872 ± 0.000469845 (W 0.00211932) | 0.591286 ± 0.00115941 (W 0.00434647) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.257942 ± 0.00130818 (W 0.00392974) | 0.601351 ± 0.00945725 (W 0.0069153) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.372619 ± 0.00498308 (W 0.00141581) | 1.17776 ± 0.00650235 (W 0.00872176) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.374508 ± 0.00384214 (W 0.00208504) | 1.18317 ± 0.00854963 (W 0.0087835) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.47206 ± 0.0262974 (W 0.0903878) | 3.31124 ± 0.0138036 (W 0.0826534) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.45458 ± 0.0713682 (W 0.00966987) | 3.34135 ± 0.0176498 (W 0.102061) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 5.32069 ± 0.0109508 (W 0.0190977) | 12.3294 ± 0.106863 (W 0.178292) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.27884 ± 0.00919983 (W 0.00754809) | 12.4837 ± 0.00903364 (W 0.350858) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00341 ± 5.7735e-06 (W 4.50555e-05) | 0.00521 ± 0.000346554 (W 0.000487319) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00341 ± 0.000100664 (W 8.04984e-05) | 0.00468 ± 0.000317648 (W 0.000408069) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01156 ± 0.000228546 (W 0.000274875) | 0.039449 ± 0.00107007 (W 0.00260565) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.011079 ± 0.000295382 (W 0.000277662) | 0.037139 ± 0.00300973 (W 0.00462115) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01781 ± 0.000117304 (W 0.000407139) | 0.052349 ± 0.000772956 (W 0.00408735) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.0178 ± 0.000255924 (W 0.000232229) | 0.049969 ± 0.00116023 (W 0.00263003) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.02569 ± 7.91854e-05 (W 0.000502017) | 0.081837 ± 0.00215307 (W 0.00583021) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.024429 ± 0.000424617 (W 0.000416569) | 0.078978 ± 0.00247342 (W 0.00424203) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.083968 ± 0.000185203 (W 0.000742377) | 0.369169 ± 0.0107537 (W 0.0372715) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.083458 ± 0.00126216 (W 0.0073245) | 0.365459 ± 0.00523079 (W 0.0186589) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.365389 ± 0.00232226 (W 0.0649716) | 1.26496 ± 0.0234439 (W 0.0335825) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.36034 ± 0.00287855 (W 0.00417819) | 1.27986 ± 0.0468274 (W 0.0639493) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00672 ± 8.68159e-05 (W 6.91028e-05) | 0.0065 ± 4.64794e-05 (W 2.50839e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00817 ± 6.1101e-05 (W 0.000127708) | 0.006219 ± 4.03361e-05 (W 6.46854e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.039659 ± 0.000396779 (W 0.00118266) | 0.034639 ± 0.00240186 (W 0.00273256) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.037629 ± 0.000338575 (W 0.000286041) | 0.028669 ± 0.00399983 (W 0.00484241) | - | 🔴 colmat 1.31× slower than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.081817 ± 0.000832887 (W 0.00225284) | 0.091927 ± 0.00371896 (W 0.00807271) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.081917 ± 0.000367968 (W 0.000894246) | 0.079238 ± 0.00658407 (W 0.00594955) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.165705 ± 0.00460314 (W 0.00401806) | 0.208074 ± 0.00578735 (W 0.00510111) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.124106 ± 0.000685493 (W 0.00068515) | 0.139596 ± 0.00881819 (W 0.0187099) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.391878 ± 0.0090711 (W 0.00200644) | 1.57863 ± 0.0023387 (W 0.025601) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.629881 ± 0.00502372 (W 0.00145127) | 0.708019 ± 0.0351679 (W 0.0605866) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.40837 ± 0.0037351 (W 0.00779777) | 8.70371 ± 0.185745 (W 0.481134) | - | 🔵 colmat 6.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.59505 ± 0.00482277 (W 0.0452238) | 4.69346 ± 0.246582 (W 0.0381074) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010219 ± 7.05006e-05 (W 7.0938e-05) | 0.00713 ± 9.55528e-05 (W 4.74889e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01285 ± 0.000187751 (W 6.41272e-05) | 0.00829 ± 0.000149623 (W 0.000164885) | - | 🔴 colmat 1.55× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.042939 ± 0.000219393 (W 0.000186159) | 0.035349 ± 0.000105406 (W 0.000104135) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.051018 ± 0.000110937 (W 9.16422e-05) | 0.038049 ± 0.00012741 (W 3.82126e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.131475 ± 0.000620508 (W 0.00192946) | 0.100627 ± 0.000308058 (W 0.000136975) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.159025 ± 0.00104625 (W 0.00180219) | 0.109056 ± 0.000270457 (W 0.00134245) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.33379 ± 0.000944793 (W 0.00348148) | 0.234533 ± 0.00133844 (W 0.00260619) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.33325 ± 0.00507592 (W 0.00150168) | 0.251712 ± 0.00120611 (W 0.00113707) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.22155 ± 0.0121725 (W 0.00998879) | 2.24972 ± 0.0187023 (W 0.00610903) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.39844 ± 0.00445965 (W 0.00629247) | 2.17314 ± 0.0214768 (W 0.00285548) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.83567 ± 0.0165014 (W 0.0227197) | 13.3415 ± 0.211742 (W 0.271028) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.7912 ± 0.0467851 (W 0.0183304) | 13.4991 ± 4.34157 (W 0.130181) | - | 🔵 colmat 2.82× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00808 ± 5.25389e-05 (W 3.8629e-05) | 0.00747 ± 2.08167e-05 (W 2.96513e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008119 ± 4.33628e-05 (W 5.56525e-05) | 0.00804 ± 4.58258e-05 (W 4.6639e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.045338 ± 0.000259731 (W 0.000129601) | 0.058818 ± 0.000220742 (W 2.69666e-05) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044829 ± 0.000140678 (W 0.000155857) | 0.044589 ± 0.000190088 (W 0.000165814) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071388 ± 0.00035689 (W 0.00023224) | 0.093348 ± 0.00282056 (W 0.00440439) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.071678 ± 0.000141846 (W 0.000280961) | 0.081317 ± 0.00049977 (W 0.00314966) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122476 ± 0.000196554 (W 0.000531883) | 0.161465 ± 0.0029845 (W 0.00475804) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.125587 ± 0.000241448 (W 0.000471226) | 0.134516 ± 0.00637061 (W 0.00473102) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.364379 ± 0.000864947 (W 0.00149691) | 0.592222 ± 0.0806056 (W 0.0560801) | - | 🔵 colmat 1.63× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.370608 ± 0.00387464 (W 0.0669859) | 0.489585 ± 0.0214673 (W 0.0086558) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.995539 ± 0.0285587 (W 0.00263497) | 2.04565 ± 0.0136467 (W 0.030842) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.10111 ± 0.00704108 (W 0.00576798) | 2.28706 ± 0.301665 (W 0.032928) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00077 ± 1.1547e-05 (W 0.000246272) | 0.00062 ± 1e-05 (W 1.66193e-05) | 0.00069 ± 0 (W 2.94958e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00171 ± 2.51661e-05 (W 3.08221e-05) | 0.00143 ± 1.73205e-05 (W 1.64317e-05) | 0.0015 ± 5.7735e-06 (W 1.94936e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002909 ± 5.50757e-06 (W 0.000157115) | 0.00254 ± 0 (W 2.14523e-05) | 0.00254 ± 1e-05 (W 2.40873e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00422 ± 1.73205e-05 (W 5.77062e-05) | 0.0037 ± 1.73205e-05 (W 5.77858e-05) | 0.003819 ± 2.00083e-05 (W 2.28035e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01221 ± 0.000121244 (W 0.000106119) | 0.009939 ± 7.60723e-05 (W 2.74463e-05) | 0.0111 ± 8.17945e-05 (W 5.5967e-05) | 🔴 colmat 1.23× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030719 ± 0.000112694 (W 0.000333197) | 0.028229 ± 0.000278747 (W 0.00117106) | 0.037359 ± 0.00010116 (W 0.000147716) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00733 ± 1.73205e-05 (W 4.80749e-05) | 0.007149 ± 5.50757e-06 (W 6.09852e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00909 ± 2.13776e-05 (W 7.35955e-05) | 0.00737 ± 3.78594e-05 (W 0.000101381) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033599 ± 0.000400042 (W 0.000524261) | 0.032989 ± 0.00326827 (W 0.00278879) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.037649 ± 0.000295127 (W 0.000444897) | 0.028789 ± 0.000470886 (W 0.00369586) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.069088 ± 0.000658483 (W 0.000795248) | 0.076107 ± 0.00454133 (W 0.00262336) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.086128 ± 0.00193776 (W 0.00180234) | 0.083678 ± 0.154627 (W 0.00848534) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.120707 ± 0.00113323 (W 0.00223473) | 0.173245 ± 0.0078035 (W 0.0127941) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.122526 ± 0.000637132 (W 0.00082734) | 0.140366 ± 0.00970273 (W 0.0134169) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.3701 ± 0.00098903 (W 0.00207186) | 1.16797 ± 0.00708436 (W 0.016158) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.437316 ± 0.000970083 (W 0.00238939) | 0.660962 ± 0.0154134 (W 0.115798) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.22247 ± 0.122051 (W 0.0052755) | 6.87081 ± 0.242773 (W 0.0543896) | - | 🔵 colmat 5.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.68587 ± 0.0609248 (W 0.042389) | 4.51161 ± 0.0708553 (W 0.0479113) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019989 ± 2.85832e-05 (W 7.29061e-05) | 0.058308 ± 0.000938527 (W 0.000355303) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.057428 ± 0.000269629 (W 0.00292076) | 0.31213 ± 0.00940604 (W 0.00467721) | - | 🔵 colmat 5.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.166035 ± 0.00596251 (W 0.0015588) | 0.64242 ± 0.0244805 (W 0.302691) | - | 🔵 colmat 3.87× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.249132 ± 0.00629461 (W 0.0018993) | 1.03195 ± 0.108223 (W 0.188841) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.698091 ± 0.00337538 (W 0.00428898) | 3.67677 ± 0.198962 (W 0.40637) | - | 🔵 colmat 5.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 2.05001 ± 0.00363108 (W 0.00515794) | 15.5017 ± 0.313079 (W 0.362747) | - | 🔵 colmat 7.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033919 ± 9.53939e-05 (W 0.000165922) | 0.075068 ± 0.0016534 (W 0.00106341) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024359 ± 0.000767876 (W 8.53827e-05) | 0.068488 ± 0.00289487 (W 0.00326814) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.098357 ± 0.000650154 (W 0.00048486) | 0.364808 ± 0.00358366 (W 0.00341082) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.090017 ± 0.00135884 (W 0.000911885) | 0.30729 ± 0.00653509 (W 0.0037299) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.258462 ± 0.00110774 (W 0.00165323) | 0.740246 ± 0.0146646 (W 0.0109241) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.258392 ± 0.00147024 (W 0.00213658) | 0.663469 ± 0.0110847 (W 0.00393303) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.385628 ± 0.00632609 (W 0.00337416) | 1.12563 ± 0.0148457 (W 0.00752082) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.415168 ± 0.00415501 (W 0.00430447) | 1.04998 ± 0.0228157 (W 0.0158552) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.928125 ± 0.00540839 (W 0.00299571) | 3.98687 ± 0.0223083 (W 0.0253018) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.3012 ± 0.00388549 (W 0.0063636) | 3.34857 ± 0.137224 (W 0.0222685) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.90271 ± 0.0392061 (W 0.0685882) | 18.0802 ± 0.0572448 (W 0.138767) | - | 🔵 colmat 6.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.47488 ± 0.0192061 (W 0.016651) | 12.8755 ± 1.54244 (W 0.597711) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039679 ± 0.000164652 (W 0.000100485) | 0.079357 ± 0.000639007 (W 5.11693e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039888 ± 0.000272342 (W 0.000108992) | 0.078907 ± 0.000870651 (W 0.000100026) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148995 ± 9.84886e-05 (W 0.000457836) | 0.30253 ± 0.000611583 (W 0.00123506) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.148955 ± 0.00113206 (W 0.00086481) | 0.30238 ± 0.000792107 (W 0.000795547) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.443395 ± 0.00194744 (W 0.00351954) | 0.686988 ± 0.003682 (W 0.00230449) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.439716 ± 0.00299971 (W 0.00226611) | 0.684049 ± 0.00531319 (W 0.00142397) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.0609 ± 0.00538415 (W 0.038844) | 1.2164 ± 0.0035047 (W 0.0050762) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.05797 ± 0.125247 (W 0.00819567) | 1.22394 ± 0.00253635 (W 0.00404198) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 3.79156 ± 0.0043647 (W 0.00934821) | 7.41937 ± 0.159076 (W 0.215113) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.7957 ± 0.035256 (W 0.00960064) | 7.62027 ± 0.109279 (W 0.0501026) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.7799 ± 0.321327 (W 0.0942307) | 32.565 ± 1.58491 (W 1.32854) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 14.7143 ± 0.0293631 (W 1.00216) | 32.604 ± 1.12839 (W 0.939207) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104037 ± 5.27289e-05 (W 0.000164019) | 0.113127 ± 0.000655009 (W 0.00127208) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104426 ± 0.000526783 (W 0.00019734) | 0.114146 ± 0.000655464 (W 0.000197583) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.395798 ± 0.00359763 (W 0.00223331) | 0.445075 ± 0.0070319 (W 0.00216121) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.393948 ± 0.00648629 (W 0.001789) | 0.450016 ± 0.00447362 (W 0.00191964) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.873553 ± 0.00105772 (W 0.00379289) | 1.31697 ± 0.00719606 (W 0.00998897) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.883042 ± 0.00114553 (W 0.00327424) | 1.316 ± 0.00747448 (W 0.00694394) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.73604 ± 6.44444 (W 0.00581751) | 1.84803 ± 0.00907495 (W 0.0175641) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.75087 ± 0.00400861 (W 0.00321634) | 1.85797 ± 0.0272346 (W 0.0168086) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.34937 ± 0.107478 (W 0.137512) | 9.85873 ± 0.0532536 (W 0.180601) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.34305 ± 0.046603 (W 0.012377) | 10.1679 ± 0.0599187 (W 0.0898939) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.8905 ± 0.604855 (W 1.138) | 42.5819 ± 0.300284 (W 1.40576) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 24.1869 ± 0.654897 (W 0.926883) | 42.6429 ± 0.074061 (W 0.602916) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.054698 ± 0.000105987 (W 0.000249942) | 0.068728 ± 6.76782e-05 (W 8.03138e-05) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.055268 ± 0.000624132 (W 0.00102508) | 0.069298 ± 0.000555425 (W 0.000675285) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.164265 ± 0.000606243 (W 0.00069277) | 0.267202 ± 0.000876987 (W 0.00182919) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.165955 ± 0.000652595 (W 0.00185954) | 0.267462 ± 0.000241199 (W 0.0021993) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.348869 ± 0.00365237 (W 0.00125326) | 0.63243 ± 0.00269482 (W 0.00648022) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.353419 ± 0.00465422 (W 0.00308063) | 0.63552 ± 0.00392639 (W 0.00346301) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.599971 ± 0.00699231 (W 0.00268732) | 1.2694 ± 0.00368614 (W 0.00744761) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.602074 ± 0.0028979 (W 0.00540054) | 1.27048 ± 0.00722934 (W 0.00265548) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.4536 ± 0.190202 (W 0.574153) | 4.82744 ± 0.0276023 (W 0.0899729) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.2513 ± 0.00389744 (W 0.00841476) | 4.83305 ± 0.138368 (W 0.0212581) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 7.81719 ± 0.113493 (W 0.0720731) | 18.3313 ± 0.438987 (W 0.187798) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 7.98354 ± 0.214278 (W 0.0189032) | 17.9898 ± 0.0746281 (W 1.01721) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00865 ± 0.000707201 (W 0.000298853) | 0.009559 ± 0.000314399 (W 0.000411393) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00814 ± 0.000166433 (W 0.000317368) | 0.00971 ± 9.06661e-05 (W 0.00030889) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.020919 ± 0.000236616 (W 0.000440661) | 0.028259 ± 0.00321565 (W 0.00447144) | - | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.020749 ± 0.00022942 (W 0.000251871) | 0.028249 ± 0.00373322 (W 0.00360344) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.036488 ± 0.000293746 (W 0.000415922) | 0.077428 ± 0.00248325 (W 0.00432079) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.037829 ± 0.00022745 (W 0.000508977) | 0.081367 ± 0.00203571 (W 0.00664411) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.054138 ± 0.000235867 (W 0.00137116) | 0.124216 ± 0.00198679 (W 0.00735909) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.053828 ± 0.000148436 (W 0.000525214) | 0.122326 ± 0.0057825 (W 0.00609022) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.201654 ± 0.00241366 (W 0.00212075) | 0.591601 ± 0.029135 (W 0.0336656) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.202643 ± 0.000768896 (W 0.00209367) | 0.585122 ± 0.00926314 (W 0.0298956) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.32744 ± 0.0182068 (W 0.208907) | 1.87371 ± 0.057549 (W 0.165313) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.33123 ± 0.118899 (W 0.122899) | 1.82228 ± 0.0391513 (W 0.107688) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00574 ± 1.21244e-05 (W 4.34189e-05) | 0.00523 ± 1.52753e-05 (W 1.51658e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.006739 ± 1.52753e-05 (W 9.41552e-05) | 0.00612 ± 5.03322e-05 (W 4.65317e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029009 ± 0.000317857 (W 0.00023639) | 0.024539 ± 0.00311259 (W 0.00263766) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.032839 ± 0.00146707 (W 0.000261291) | 0.027359 ± 0.00516173 (W 0.00404689) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.058368 ± 0.000260097 (W 0.000931934) | 0.065637 ± 0.00419994 (W 0.00671501) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.074277 ± 0.00120135 (W 0.00169159) | 0.079618 ± 0.00793312 (W 0.0100781) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.096717 ± 0.00107342 (W 0.00112435) | 0.114166 ± 0.00657454 (W 0.0123501) | - | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.112976 ± 0.000970541 (W 0.0012373) | 0.128056 ± 0.0117422 (W 0.00918077) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.34181 ± 0.000482421 (W 0.00198923) | 0.590552 ± 0.00227188 (W 0.0344263) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.575782 ± 0.00467518 (W 0.00280848) | 0.64791 ± 0.0175208 (W 0.0311964) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.22662 ± 0.0055612 (W 0.00449882) | 2.6631 ± 0.0721918 (W 0.0571802) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.17036 ± 0.00446767 (W 0.00533518) | 2.93893 ± 0.0647955 (W 0.122742) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01058 ± 0.000160935 (W 5.23001e-05) | 0.007229 ± 0.000108029 (W 0.00015901) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0117 ± 0.000137477 (W 7.48078e-05) | 0.00809 ± 5.7735e-06 (W 6.29301e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.043759 ± 0.000282596 (W 0.000135168) | 0.034789 ± 0.00025482 (W 6.9857e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.046278 ± 4.12351e-05 (W 0.000169939) | 0.037309 ± 0.000206478 (W 0.000838584) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.134456 ± 0.000998629 (W 0.00102742) | 0.100887 ± 0.000551029 (W 0.00080209) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.146946 ± 0.000420952 (W 0.00224157) | 0.108087 ± 0.000271312 (W 0.00139538) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.306571 ± 0.00261973 (W 0.00248372) | 0.233213 ± 0.00146832 (W 0.00127185) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.31949 ± 0.0856328 (W 0.00563822) | 0.237242 ± 0.00162256 (W 0.000895369) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 1.12782 ± 0.00468339 (W 0.0101425) | 2.08053 ± 0.0114573 (W 0.00620131) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.32156 ± 0.0631453 (W 0.00491596) | 2.08484 ± 0.00970207 (W 0.00706291) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 3.74779 ± 0.00472347 (W 0.0235509) | 11.6832 ± 0.0390131 (W 0.07067) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.44005 ± 0.00767546 (W 0.025581) | 11.5121 ± 0.211386 (W 0.205088) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0077 ± 3.60555e-05 (W 1.95243e-05) | 0.00764 ± 1.12694e-05 (W 5.08252e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00816 ± 3.60555e-05 (W 0.000107504) | 0.008029 ± 3.05505e-05 (W 5.93818e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043738 ± 0.000156387 (W 0.000128768) | 0.043708 ± 0.000132035 (W 7.70669e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044768 ± 6.70099e-05 (W 0.000182911) | 0.044419 ± 0.000230609 (W 0.00014548) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.068107 ± 0.000189869 (W 0.000272098) | 0.076107 ± 0.000689734 (W 0.00295453) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.071168 ± 0.000234379 (W 0.000340554) | 0.079207 ± 0.00185517 (W 0.00312195) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.114577 ± 0.000255754 (W 0.00029305) | 0.130796 ± 0.00486703 (W 0.00502509) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.121787 ± 0.000305353 (W 0.000570528) | 0.138236 ± 0.00130255 (W 0.00431885) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.32458 ± 0.00188696 (W 0.00432926) | 0.388668 ± 0.00418551 (W 0.00811475) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.340209 ± 0.00132476 (W 0.00129267) | 0.436576 ± 0.00887783 (W 0.0143166) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.829154 ± 0.00399027 (W 0.00307733) | 1.29327 ± 0.0387077 (W 0.0171209) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.96666 ± 0.0252333 (W 0.00278601) | 1.50307 ± 0.00569001 (W 0.0259393) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00081 ± 5.7735e-06 (W 3.16733e-05) | 0.00075 ± 0 (W 1.78885e-05) | 0.00063 ± 5.7735e-06 (W 2.82843e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.29× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00183 ± 5.7735e-06 (W 0.000137222) | 0.00174 ± 5.7735e-06 (W 3.4716e-05) | 0.00141 ± 5.7735e-06 (W 3.20936e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00277 ± 1e-05 (W 4.65317e-05) | 0.0027 ± 3.05505e-05 (W 3.13081e-05) | 0.00241 ± 5.7735e-06 (W 2.50998e-05) | · | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00439 ± 1.1547e-05 (W 0.000259402) | 0.00433 ± 5.52298e-05 (W 4.43847e-05) | 0.00366 ± 1.1547e-05 (W 0.000144455) | · | 🔴 colmat 1.20× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.013419 ± 0.000184464 (W 9.05666e-05) | 0.01032 ± 9.53939e-05 (W 7.06491e-05) | 0.0109 ± 3.4641e-05 (W 1.68315e-05) | 🔴 colmat 1.30× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035399 ± 0.000137961 (W 0.000424182) | 0.032698 ± 0.000150602 (W 0.000377912) | 0.037569 ± 0.00012 (W 9.28396e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00643 ± 2.3094e-05 (W 3.4135e-05) | 0.00587 ± 3.21455e-05 (W 9.96755e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00773 ± 4.46132e-05 (W 6.14923e-05) | 0.00687 ± 5.7735e-06 (W 7.59157e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030609 ± 4.16333e-05 (W 0.000392326) | 0.029809 ± 0.00337267 (W 0.00268954) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.033139 ± 0.000405504 (W 0.00047571) | 0.028339 ± 0.000238412 (W 0.00415679) | - | 🔴 colmat 1.17× slower than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.059358 ± 0.000338674 (W 0.000381667) | 0.061118 ± 0.00489582 (W 0.00568206) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.076337 ± 0.000892693 (W 0.00189829) | 0.068528 ± 0.00328256 (W 0.00808322) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.096127 ± 0.000809296 (W 0.00042222) | 0.117747 ± 0.00668579 (W 0.00806181) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.111876 ± 0.0012127 (W 0.00120742) | 0.127716 ± 0.0177066 (W 0.0154002) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.29971 ± 0.0025479 (W 0.00249004) | 0.488335 ± 0.0253449 (W 0.0198569) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.386338 ± 0.00122298 (W 0.00176637) | 0.550305 ± 0.0122732 (W 0.0205487) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.989539 ± 0.00417282 (W 0.00417301) | 2.21207 ± 0.0375583 (W 0.0802992) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.47234 ± 0.0329628 (W 0.681433) | 2.66597 ± 0.022765 (W 0.0535592) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009359 ± 5.74485e-05 (W 3.82662e-05) | 0.052648 ± 0.000967182 (W 0.00159675) | - | 🔵 colmat 5.63× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.041499 ± 0.00147997 (W 5.06685e-05) | 0.254382 ± 0.000818352 (W 0.00441037) | - | 🔵 colmat 6.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.145596 ± 0.00103904 (W 0.0010607) | 0.530833 ± 0.00986704 (W 0.0072145) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.217343 ± 0.00165395 (W 0.00202918) | 0.74256 ± 0.00497801 (W 0.0073042) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.626971 ± 0.00445946 (W 0.00226917) | 2.24267 ± 0.0324105 (W 0.00757616) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.84138 ± 0.0373883 (W 0.0122793) | 6.50458 ± 0.00437498 (W 0.0537199) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021209 ± 0.000178979 (W 2.96699e-05) | 0.067438 ± 0.0193551 (W 0.00228069) | - | 🔵 colmat 3.18× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.022899 ± 0.000411015 (W 0.000132824) | 0.066968 ± 0.000464443 (W 0.00133517) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.078988 ± 0.000821389 (W 0.000569762) | 0.31009 ± 0.00234374 (W 0.00679628) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.088737 ± 0.000810514 (W 0.000306422) | 0.31778 ± 0.0593213 (W 0.00469963) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.215463 ± 0.000938527 (W 0.00244161) | 0.646609 ± 0.0152527 (W 0.00942561) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.259822 ± 0.00201438 (W 0.00246997) | 0.667379 ± 0.00727968 (W 0.00828466) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.305311 ± 0.00257474 (W 0.00225196) | 0.965844 ± 0.290837 (W 0.348354) | - | 🔵 colmat 3.16× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.407859 ± 0.00365069 (W 0.00201242) | 1.03672 ± 0.0199683 (W 0.009784) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.837518 ± 0.00688013 (W 0.00382374) | 2.82751 ± 0.0389319 (W 0.023807) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.24421 ± 0.0212218 (W 0.00544446) | 2.99024 ± 0.0440648 (W 0.082015) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.65723 ± 0.010384 (W 0.00742124) | 9.73849 ± 0.17817 (W 0.107831) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.20901 ± 0.0154167 (W 0.006456) | 10.4853 ± 0.765696 (W 1.43971) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040829 ± 0.000453909 (W 8.26753e-05) | 0.079028 ± 0.000312986 (W 0.000110871) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040949 ± 0.000107364 (W 8.70931e-05) | 0.079058 ± 0.000615549 (W 0.000765135) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.148845 ± 0.000583981 (W 0.000284569) | 0.298281 ± 0.00116477 (W 0.00104194) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.149385 ± 0.000785192 (W 0.000914022) | 0.295721 ± 0.00131286 (W 0.00093793) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.446086 ± 0.00397724 (W 0.00270007) | 0.689098 ± 0.00139453 (W 0.0013985) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.447606 ± 0.00113599 (W 0.00414363) | 0.688927 ± 0.00541534 (W 0.0014859) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.04691 ± 0.0154024 (W 0.00294555) | 1.20785 ± 0.0601078 (W 0.0045816) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n128/b1 [api-inclusive]` | 1.04579 ± 0.000690561 (W 0.00443598) | 1.21796 ± 0.0537822 (W 0.00347026) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 3.77051 ± 0.0562835 (W 0.0254055) | 7.34343 ± 0.00676384 (W 0.0558365) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.75725 ± 0.0905015 (W 0.0138232) | 7.5737 ± 0.137049 (W 0.138731) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.1386 ± 0.44732 (W 0.671575) | 30.7965 ± 0.618427 (W 0.942642) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 13.4689 ± 0.0901046 (W 0.0537174) | 30.2703 ± 0.00865666 (W 0.991764) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.105116 ± 0.000887587 (W 0.000137049) | 0.114736 ± 0.00210497 (W 0.0008187) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.106306 ± 0.000460326 (W 6.85223e-05) | 0.115237 ± 0.0011274 (W 0.000307023) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.393768 ± 0.00169813 (W 0.00158985) | 0.448035 ± 0.00659259 (W 0.00400712) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.392477 ± 0.00180756 (W 0.00203262) | 0.452545 ± 0.00263382 (W 0.00208442) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.877312 ± 0.00448851 (W 0.00400048) | 1.31774 ± 0.0035565 (W 0.00542937) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.880401 ± 0.00557837 (W 0.0024671) | 1.33172 ± 0.0119316 (W 0.0869214) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.73097 ± 0.058017 (W 0.0059526) | 1.85371 ± 0.0173135 (W 0.0186826) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.73794 ± 0.00197844 (W 0.00722777) | 1.86287 ± 0.0144734 (W 0.0138963) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.30832 ± 0.0360721 (W 0.172681) | 9.79859 ± 0.0388165 (W 0.0484679) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.321 ± 0.0414879 (W 0.093867) | 10.0974 ± 0.169913 (W 0.078801) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 21.9808 ± 0.053619 (W 1.07865) | 40.0256 ± 0.431748 (W 1.32664) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 22.0801 ± 0.0925957 (W 0.191465) | 40.6491 ± 0.265743 (W 1.14019) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055019 ± 5.80259e-05 (W 0.000284823) | 0.068958 ± 0.000307896 (W 0.000519885) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.055308 ± 0.000100664 (W 0.000314519) | 0.068677 ± 0.000377651 (W 0.000837053) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.163254 ± 0.000898226 (W 0.000591187) | 0.265762 ± 0.000855679 (W 0.00226315) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.165175 ± 0.00111622 (W 0.000974095) | 0.266822 ± 0.00119576 (W 0.00246287) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.356588 ± 0.00289979 (W 0.00215837) | 0.635959 ± 0.000981207 (W 0.00494229) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.358469 ± 0.005563 (W 0.0024376) | 0.63413 ± 0.00274993 (W 0.00362748) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.606951 ± 0.0041037 (W 0.00332393) | 1.25898 ± 0.00398334 (W 0.00486766) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.601792 ± 0.00265515 (W 0.00365442) | 1.26609 ± 0.00389858 (W 0.00412193) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.19129 ± 0.0208855 (W 0.00703664) | 4.80574 ± 0.147361 (W 0.0653538) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.18368 ± 0.011184 (W 0.0098715) | 4.80502 ± 0.0352459 (W 0.0442921) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 7.55575 ± 0.0928902 (W 0.0271603) | 16.8902 ± 0.203565 (W 0.797413) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 7.7412 ± 0.519709 (W 0.0365855) | 17.273 ± 0.138526 (W 0.158064) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0078 ± 0.000103684 (W 0.000218687) | 0.01 ± 0.000319829 (W 0.000557647) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00745 ± 0.000137961 (W 0.000236136) | 0.00978 ± 0.000179602 (W 0.000544947) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01812 ± 0.000292775 (W 0.000543071) | 0.032249 ± 0.000750355 (W 0.00427751) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.017779 ± 0.000120666 (W 0.000345095) | 0.031359 ± 0.00306354 (W 0.00244505) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.031839 ± 0.000636637 (W 0.000337944) | 0.077938 ± 0.00298002 (W 0.00395965) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.032299 ± 0.000157162 (W 0.000427703) | 0.079657 ± 0.00226697 (W 0.0053654) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.047928 ± 0.000540771 (W 0.000502302) | 0.128336 ± 0.00069515 (W 0.00821913) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.047079 ± 0.000823974 (W 0.000968577) | 0.128305 ± 0.00339748 (W 0.00627511) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.186544 ± 0.00261541 (W 0.000937768) | 0.548883 ± 0.0160441 (W 0.0635236) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.187544 ± 0.00068251 (W 0.00116313) | 0.563123 ± 0.0179164 (W 0.0338282) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.35188 ± 0.228338 (W 0.108777) | 1.72691 ± 0.0437684 (W 0.101231) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.34928 ± 0.00348277 (W 0.00853194) | 1.72928 ± 0.0663389 (W 0.0694541) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-small-mkl-t16-b --regimes linalg-small,linalg-mid`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T015556Z-p276.2-small-mkl-t16-b/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2803644.241 kHz, median 2967686.0 kHz; max 52.375 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 8212 sample(s))  **WARNING: run0-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (1901 sample(s) across 6 cell(s); recorded; run kept).**
</details>

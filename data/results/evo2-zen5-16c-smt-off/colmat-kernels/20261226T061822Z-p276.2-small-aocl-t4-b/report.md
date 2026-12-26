# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T06:50:27.200904Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.84%, worst 103.22% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 89 of 2136 engine cells exceed 5% and carry `!`; median within-process relative SD 0.51%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00448 ± 3.72872e-05 (W 4.57952e-05) | 0.00506 ± 5.7735e-06 (W 3.63318e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00563 ± 6.65833e-05 (W 5.33217e-05) | 0.00496 ± 0.000104083 (W 0.000119537) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.020659 ± 6.64605e-05 (W 0.000383081) | 0.023939 ± 0.000444804 (W 0.000368588) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.01962 ± 0.000120139 (W 0.000115513) | 0.02005 ± 0.000482898 (W 0.000314948) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042648 ± 0.000270217 (W 0.000544853) | 0.058578 ± 0.00190316 (W 0.00109422) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.045149 ± 0.000275379 (W 0.00121481) | 0.047789 ± 0.00104827 (W 0.0023919) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077518 ± 0.00148515 (W 0.000967023) | 0.180824 ± 0.00116065 (W 0.00318753) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.068308 ± 0.00044238 (W 0.000228758) | 0.096287 ± 0.000337244 (W 0.00169801) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.228383 ± 0.00364127 (W 0.00190276) | 1.49434 ± 0.0224879 (W 0.0354506) | - | 🔵 colmat 6.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.430856 ± 0.00130209 (W 0.00259994) | 0.515523 ± 0.0127338 (W 0.0116894) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.958849 ± 0.00191678 (W 0.00331468) | 9.4436 ± 0.286624 (W 0.387453) | - | 🔵 colmat 9.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.81797 ± 0.0050296 (W 0.00779619) | 3.92767 ± 0.0603515 (W 0.0438051) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00841 ± 9.12707e-05 (W 6.65372e-05) | 0.00594 ± 4.08697e-05 (W 3.28634e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010889 ± 0.000129152 (W 7.54871e-05) | 0.00714 ± 4.04145e-05 (W 9.3307e-05) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.034669 ± 0.00023388 (W 0.000127397) | 0.0284 ± 0.000147807 (W 8.00762e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040939 ± 0.0001138 (W 0.000168731) | 0.031039 ± 0.000191398 (W 7.77817e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.090427 ± 0.000523192 (W 0.000993036) | 0.084617 ± 0.000310725 (W 9.0577e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.108477 ± 0.00150951 (W 0.00185145) | 0.089187 ± 0.000181934 (W 0.00142896) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.173544 ± 0.00168867 (W 0.00136426) | 0.203824 ± 0.000398498 (W 0.0021164) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.178085 ± 0.00936635 (W 0.00152673) | 0.206654 ± 0.00132413 (W 0.00172107) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.683948 ± 0.00389324 (W 0.00343741) | 2.04722 ± 0.0060585 (W 0.00398846) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.898151 ± 0.0140968 (W 0.00504694) | 1.83155 ± 0.00403901 (W 0.0039158) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.14858 ± 0.0137319 (W 0.00694252) | 12.2889 ± 0.00908044 (W 0.0215836) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.02851 ± 0.00415523 (W 0.0120391) | 11.9762 ± 0.140798 (W 0.0126606) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0025 ± 7.81025e-05 (W 3.04959e-05) | 0.00506 ± 0.000750622 (W 1.92146e-05) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00213 ± 1e-05 (W 4.39454e-05) | 0.002109 ± 1.53948e-05 (W 3.26986e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008509 ± 3.15753e-05 (W 8.97285e-05) | 0.028019 ± 3.21455e-05 (W 1.58114e-05) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00757 ± 2.70247e-05 (W 5.75352e-05) | 0.0099 ± 1.73205e-05 (W 4.63929e-05) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.019119 ± 0.000366347 (W 9.66038e-05) | 0.044968 ± 0.00278193 (W 0.0238388) | - | 🔵 colmat 2.35× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017789 ± 3.5171e-05 (W 0.000110889) | 0.022739 ± 0.000417892 (W 0.000341293) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02921 ± 0.000104644 (W 0.000167242) | 0.135236 ± 0.00077681 (W 0.0390037) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.033949 ± 0.000168226 (W 0.000119575) | 0.048259 ± 0.00025697 (W 0.00248663) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.101096 ± 0.000700964 (W 0.00104276) | 0.421217 ± 0.0247204 (W 0.0501689) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.126556 ± 0.000222711 (W 0.000248193) | 0.239612 ± 0.0058196 (W 0.0168445) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.566452 ± 0.00268508 (W 0.00228422) | 1.37698 ± 0.0282977 (W 0.0470989) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.515064 ± 0.00849024 (W 0.00143349) | 1.4855 ± 0.384125 (W 0.014289) | - | 🔵 colmat 2.88× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00055 ± 2.08167e-05 (W 2.60768e-05) | 0.00047 ± 0 (W 1.51658e-05) | 0.00063 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00122 ± 1e-05 (W 2.94313e-05) | 0.00104 ± 0 (W 2.28035e-05) | 0.00121 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.17× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00209 ± 2.08167e-05 (W 2.16795e-05) | 0.00183 ± 1.1547e-05 (W 4.54973e-05) | 0.0018 ± 0 (W 2.19089e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00318 ± 2.51661e-05 (W 4.02144e-05) | 0.0028 ± 1.52753e-05 (W 3.50714e-05) | 0.00242 ± 1.1547e-05 (W 1.90578e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00765 ± 5.2915e-05 (W 6.97151e-05) | 0.00764 ± 5.7735e-06 (W 5.32841e-05) | 0.00535 ± 2.88675e-05 (W 1.92354e-05) | · | 🔴 colmat 1.43× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.019819 ± 8.5049e-05 (W 0.000104892) | 0.02151 ± 0.000276225 (W 0.000264195) | 0.01991 ± 0.000250241 (W 0.000235742) | 🔵 colmat 1.09× faster than `faer` | · | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00479 ± 4.16333e-05 (W 3.07278e-05) | 0.00554 ± 1.52753e-05 (W 1.68285e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00647 ± 8.46778e-05 (W 7.11843e-05) | 0.0055 ± 6.65833e-05 (W 9.50274e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.017269 ± 4.10731e-05 (W 0.000376862) | 0.024719 ± 0.000346554 (W 0.000488184) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02101 ± 4.57202e-05 (W 7.43189e-05) | 0.02 ± 4.39356e-05 (W 0.000611117) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.033809 ± 0.000253574 (W 0.000363772) | 0.055798 ± 0.00139077 (W 0.00061305) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048408 ± 0.00112509 (W 0.00162106) | 0.046659 ± 0.000191051 (W 0.00167339) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.056909 ± 0.000396094 (W 0.000574147) | 0.139635 ± 0.00119674 (W 0.00203234) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.069448 ± 0.000415812 (W 0.000221249) | 0.093797 ± 0.00181387 (W 0.00418285) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.227383 ± 0.00163191 (W 0.00152748) | 1.09581 ± 0.013847 (W 0.0255443) | - | 🔵 colmat 4.82× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.256002 ± 0.000432666 (W 0.000744895) | 0.459376 ± 0.00845171 (W 0.00375623) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.893402 ± 0.00841728 (W 0.00186834) | 7.19607 ± 0.104696 (W 0.144895) | - | 🔵 colmat 8.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.10333 ± 0.0299162 (W 0.00220832) | 3.6872 ± 0.0597897 (W 0.0408104) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01271 ± 8.28674e-05 (W 8.18431e-05) | 0.028329 ± 0.000368284 (W 0.000341292) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.0263 ± 0.000140524 (W 6.96003e-05) | 0.135406 ± 0.000546717 (W 0.00112055) | - | 🔵 colmat 5.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.063288 ± 0.000963656 (W 0.000141138) | 0.282291 ± 0.00185608 (W 0.00126699) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.122046 ± 0.000687192 (W 0.000195083) | 0.473915 ± 0.00213614 (W 0.00352716) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.424097 ± 0.00316472 (W 0.0011547) | 2.02893 ± 0.0097763 (W 0.00821624) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.78583 ± 0.005165 (W 0.00319573) | 12.3939 ± 0.556993 (W 0.0530449) | - | 🔵 colmat 6.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.020519 ± 5.50757e-05 (W 6.9414e-05) | 0.035899 ± 0.000206478 (W 0.000443903) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01382 ± 0.00011537 (W 5.81489e-05) | 0.030869 ± 0.000321403 (W 0.00032804) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.045868 ± 0.000216749 (W 0.000271288) | 0.158765 ± 0.000557584 (W 0.00154943) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046098 ± 0.000230717 (W 0.000187689) | 0.121226 ± 0.000547555 (W 0.000511642) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.100427 ± 0.000394775 (W 0.00043931) | 0.32297 ± 0.00104481 (W 0.00154289) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.121126 ± 0.00022745 (W 0.000759497) | 0.260762 ± 0.00103162 (W 0.0016759) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.199154 ± 0.00114145 (W 0.00116037) | 0.559713 ± 0.00169568 (W 0.00230076) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.247322 ± 0.000624286 (W 0.00105752) | 0.420277 ± 0.00111141 (W 0.00213858) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.616891 ± 0.00114255 (W 0.00132178) | 2.20464 ± 0.00722474 (W 0.00994887) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.93216 ± 0.00566966 (W 0.0040103) | 1.40986 ± 0.0166103 (W 0.00437243) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.41301 ± 0.00839806 (W 0.00300589) | 14.1711 ± 0.215542 (W 0.0463162) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.19476 ± 0.00141403 (W 0.00692983) | 6.57041 ± 0.447828 (W 0.0115302) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039988 ± 0.00011537 (W 0.000170218) | 0.092827 ± 0.000295014 (W 0.000183521) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040379 ± 7.45676e-05 (W 8.77109e-05) | 0.093397 ± 3.78594e-05 (W 0.000647248) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144295 ± 0.000770284 (W 0.000724854) | 0.341229 ± 0.000828513 (W 0.00103473) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143826 ± 0.000526391 (W 0.0020499) | 0.341609 ± 0.000707672 (W 0.00754206) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.345729 ± 0.00100317 (W 0.000623923) | 0.782995 ± 0.00102105 (W 0.00152728) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.345539 ± 0.000969141 (W 0.00100433) | 0.788455 ± 0.000842872 (W 0.00143051) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.64112 ± 0.00338533 (W 0.00147803) | 1.43589 ± 0.00138688 (W 0.00168123) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.64595 ± 0.00318773 (W 0.0032727) | 1.4341 ± 0.00272606 (W 0.00293929) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.70287 ± 0.0059791 (W 0.00504599) | 6.8683 ± 0.00813131 (W 0.007856) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.69223 ± 0.00843683 (W 0.00660819) | 6.90217 ± 0.00876633 (W 0.00641508) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.3557 ± 0.0154511 (W 0.0106686) | 30.3285 ± 0.0702463 (W 0.019535) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.4175 ± 0.772813 (W 0.0168701) | 30.4289 ± 0.808162 (W 0.0220753) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.106136 ± 0.00161868 (W 0.000162565) | 0.121066 ± 0.000381615 (W 0.000209929) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104697 ± 0.00737301 (W 0.000144735) | 0.121076 ± 0.00615892 (W 0.000237923) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.356459 ± 0.00722595 (W 0.000812342) | 0.597201 ± 0.00100464 (W 0.00125087) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.357758 ± 0.000671707 (W 0.00115994) | 0.598041 ± 0.00237685 (W 0.00149337) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.731017 ± 0.00286259 (W 0.00238788) | 1.38315 ± 0.0017953 (W 0.00134691) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.733337 ± 0.00485681 (W 0.00145687) | 1.38359 ± 0.000612439 (W 0.00175102) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.28538 ± 0.00534885 (W 0.00519066) | 1.81427 ± 0.00201264 (W 0.00884544) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.29087 ± 0.00548035 (W 0.00357126) | 1.81942 ± 0.00558568 (W 0.00659273) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.97986 ± 0.0168238 (W 0.00650337) | 8.41695 ± 0.00914646 (W 0.0145137) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.99769 ± 0.0294454 (W 0.00671019) | 8.60139 ± 0.120123 (W 0.00972229) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.7912 ± 0.0279011 (W 0.0339591) | 37.043 ± 0.0276973 (W 0.0443377) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 22.8887 ± 0.0177691 (W 0.0231879) | 37.139 ± 0.060086 (W 0.18303) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.040619 ± 0.000299555 (W 0.000135957) | 0.074687 ± 6.89952e-05 (W 0.00022134) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.040689 ± 0.000283038 (W 0.00013276) | 0.075148 ± 8.75043e-05 (W 0.000130875) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.107317 ± 0.000302176 (W 0.00068409) | 0.319249 ± 0.000618806 (W 0.00137084) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.114996 ± 0.000588974 (W 0.00173911) | 0.319679 ± 0.000613284 (W 0.00108186) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.217813 ± 0.00122446 (W 0.00156593) | 0.749246 ± 0.000781558 (W 0.00135303) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.220703 ± 0.0028001 (W 0.00130779) | 0.749577 ± 0.00249492 (W 0.00138014) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.372438 ± 0.00121618 (W 0.0019768) | 1.43517 ± 0.000552286 (W 0.00218906) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.372758 ± 0.00244762 (W 0.0029905) | 1.43722 ± 0.00179767 (W 0.00199721) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.34449 ± 0.00378547 (W 0.00465714) | 4.34705 ± 0.0144286 (W 0.0109393) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.34752 ± 0.00495287 (W 0.00368148) | 4.37661 ± 0.00484125 (W 0.00733467) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.07731 ± 0.0221806 (W 0.00494112) | 16.4639 ± 0.347055 (W 0.0143818) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.06264 ± 0.00770655 (W 0.00715569) | 16.504 ± 0.358931 (W 0.0118616) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.276781 ± 0.00113334 (W 0.000813304) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 1.49354 ± 0.00144543 (W 0.00278745) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.305 ± 0.0122457 (W 0.00878693) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.47897 ± 0.00482727 (W 0.00938751) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.9277 ± 0.0177337 (W 0.0388755) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 153.658 ± 0.179995 (W 0.047463) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004349 ± 0.000172531 (W 0.000119387) | 0.00451 ± 4.93288e-05 (W 3.96232e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00435 ± 0.00012446 (W 0.000201296) | 0.0045 ± 2.88675e-05 (W 4.54973e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.012509 ± 9.45533e-05 (W 0.000225362) | 0.012139 ± 0.000156462 (W 0.000174011) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01254 ± 8.7178e-05 (W 0.0003048) | 0.01251 ± 0.000130128 (W 0.000250859) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.025449 ± 0.000185831 (W 0.000224455) | 0.026109 ± 0.000382558 (W 0.000227062) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02551 ± 0.000315357 (W 0.000282631) | 0.025719 ± 0.00015308 (W 0.000306126) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.043359 ± 0.000236115 (W 0.000188054) | 0.041129 ± 0.000200176 (W 0.000632566) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.044149 ± 0.000629312 (W 0.000389777) | 0.040669 ± 7.62693e-05 (W 0.000282659) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.237972 ± 0.00152155 (W 0.00097457) | 0.240953 ± 0.00182438 (W 0.00220542) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.242163 ± 0.00242735 (W 0.00150169) | 0.240772 ± 0.00342253 (W 0.00357632) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.8934 ± 0.028697 (W 0.00608759) | 1.94097 ± 0.0473956 (W 0.00724804) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.90024 ± 0.0213651 (W 0.00456036) | 1.9279 ± 0.0210666 (W 0.00487764) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00363 ± 3.78594e-05 (W 4.219e-05) | 0.00393 ± 3.78594e-05 (W 3.84708e-05) | 0.00285 ± 4.30155e-05 (W 3.54852e-05) | 🔵 colmat 1.08× faster than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00456 ± 3e-05 (W 4.49444e-05) | 0.0048 ± 3.00056e-05 (W 4.83446e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01392 ± 0.000166934 (W 0.000160135) | 0.01612 ± 8.27063e-05 (W 0.000507992) | 0.018999 ± 0.0006895 (W 0.00086649) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016439 ± 0.000247703 (W 0.000200081) | 0.01905 ± 0.00018014 (W 0.000123289) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02629 ± 0.000151494 (W 0.000306725) | 0.036659 ± 0.000230059 (W 0.000792702) | 0.045478 ± 0.000191547 (W 0.000752993) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037039 ± 0.00015201 (W 0.00141661) | 0.046448 ± 0.000207357 (W 0.00163831) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.047119 ± 0.000425793 (W 0.000320199) | 0.072608 ± 0.00185436 (W 0.00216003) | 0.080797 ± 0.000384474 (W 0.000893246) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.054589 ± 0.000393798 (W 0.000582222) | 0.081378 ± 0.000196359 (W 0.00279492) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.184024 ± 0.00101864 (W 0.00194377) | 0.396457 ± 0.0127068 (W 0.00771564) | 0.271751 ± 0.000519433 (W 0.00111589) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.372068 ± 0.00272317 (W 0.00285345) | 0.404167 ± 0.0092919 (W 0.00844864) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.790504 ± 0.00362179 (W 0.00284218) | 1.83183 ± 0.015547 (W 0.0516055) | 1.98227 ± 0.000104403 (W 0.00745847) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.5773 ± 0.00767162 (W 0.00381364) | 1.89726 ± 0.0285427 (W 0.0458857) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008709 ± 4.00042e-05 (W 5.41683e-05) | 0.00603 ± 1.48436e-05 (W 4.02517e-05) | 0.022989 ± 6.08276e-05 (W 4.81373e-05) | 🔴 colmat 1.44× slower than `faer` | 🔵 colmat 2.64× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009669 ± 4.59384e-05 (W 5.32184e-05) | 0.00701 ± 1.51767e-05 (W 3.69486e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.035169 ± 0.000150111 (W 8.32466e-05) | 0.028859 ± 0.000155027 (W 5.80517e-05) | 0.154585 ± 0.000392263 (W 0.000857605) | 🔴 colmat 1.22× slower than `faer` | 🔵 colmat 4.40× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036948 ± 0.000245785 (W 8.78647e-05) | 0.030739 ± 0.000238118 (W 7.8613e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.091867 ± 0.000345109 (W 0.00081008) | 0.084107 ± 0.000183394 (W 6.93347e-05) | 0.500584 ± 0.00034176 (W 0.000930736) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 5.45× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.101687 ± 0.000933074 (W 0.0014747) | 0.088087 ± 0.000179918 (W 0.00115486) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.160314 ± 0.00633715 (W 0.00112165) | 0.198284 ± 0.000901628 (W 0.00132832) | 1.17805 ± 0.00102519 (W 0.00140955) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 7.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.162545 ± 0.00113423 (W 0.00137759) | 0.191004 ± 0.00170295 (W 0.00156903) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.660539 ± 0.020415 (W 0.00292322) | 1.85329 ± 0.00609686 (W 0.00205741) | 10.1081 ± 0.032203 (W 0.0113693) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 15.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.816534 ± 0.00717502 (W 0.00530419) | 1.73391 ± 0.00509501 (W 0.00525066) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.2661 ± 0.0229653 (W 0.00410231) | 10.3955 ± 0.00975454 (W 0.0120507) | 267.172 ± 3.01751 (W 0.292893) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 81.80× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.79629 ± 0.0131372 (W 0.0106445) | 9.93096 ± 0.0537656 (W 0.00943628) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00169 ± 2.51661e-05 (W 1.81659e-05) | 0.00172 ± 0.000124231 (W 1.78885e-05) | 0.00175 ± 2.3094e-05 (W 3.03315e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0021 ± 3e-05 (W 3.89872e-05) | 0.00208 ± 5.7735e-07 (W 4.3589e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006209 ± 1.58219e-05 (W 3.6417e-05) | 0.00868 ± 7.37111e-05 (W 2.04499e-05) | 0.009029 ± 0.000203299 (W 5.76914e-05) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00746 ± 3.78594e-05 (W 5.69842e-05) | 0.00991 ± 8.84892e-05 (W 5.05895e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01435 ± 0.000272416 (W 8.43048e-05) | 0.01929 ± 6.18897e-05 (W 0.000230196) | 0.017469 ± 4.12351e-05 (W 9.06162e-05) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01679 ± 0.000413872 (W 0.000126642) | 0.022649 ± 0.000183576 (W 0.00027062) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.023709 ± 0.000470142 (W 0.000132617) | 0.038228 ± 0.00010602 (W 0.00136374) | 0.032959 ± 0.00299927 (W 0.000407149) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.029689 ± 0.00013 (W 0.000104183) | 0.044988 ± 0.000938723 (W 0.00123572) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.081417 ± 0.000885042 (W 0.000600483) | 0.168004 ± 0.000582306 (W 0.0142796) | 0.091827 ± 0.00107764 (W 0.00111931) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.103556 ± 0.000591532 (W 0.000234325) | 0.190324 ± 0.00704923 (W 0.00821844) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.349169 ± 0.000766225 (W 0.0018617) | 0.572431 ± 0.0146649 (W 0.0239593) | 0.381458 ± 0.00545645 (W 0.00452501) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.428697 ± 0.000570918 (W 0.00129215) | 0.658749 ± 0.0144416 (W 0.0242468) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00059 ± 6.08276e-06 (W 1.48324e-05) | 0.00051 ± 5.7735e-06 (W 1.41421e-05) | 0.00052 ± 5.7735e-06 (W 1.92354e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00139 ± 5.7735e-07 (W 2.48636e-05) | 0.00122 ± 5.7735e-06 (W 2.07364e-05) | 0.00095 ± 1.1547e-05 (W 2.54951e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.46× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.002419 ± 3.61985e-05 (W 2.59075e-05) | 0.00224 ± 1e-05 (W 3.64692e-05) | 0.00145 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.67× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00352 ± 2.08167e-05 (W 4.08656e-05) | 0.00325 ± 1.52753e-05 (W 2.07364e-05) | 0.00198 ± 1.73205e-05 (W 2e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.78× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00913 ± 4.58258e-05 (W 0.000185101) | 0.0083 ± 6.18897e-05 (W 5.3332e-05) | 0.00447 ± 1.1547e-05 (W 2.30217e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.04× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.025499 ± 0.000200749 (W 0.000232041) | 0.02582 ± 0.000226053 (W 0.000340332) | 0.01935 ± 0.000929516 (W 0.000280407) | · | 🔴 colmat 1.32× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00422 ± 5.2915e-05 (W 3.39116e-05) | 0.00425 ± 9.50438e-06 (W 3.94233e-05) | 0.00322 ± 0 (W 5.06952e-05) | · | 🔴 colmat 1.31× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00522 ± 3.60555e-05 (W 5.26897e-05) | 0.0052 ± 1.73205e-05 (W 3.43511e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.014999 ± 0.000160728 (W 7.37713e-05) | 0.016129 ± 9.50631e-05 (W 0.000513241) | 0.016369 ± 0.0001861 (W 0.000661013) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01714 ± 0.000140144 (W 8.33864e-05) | 0.019249 ± 0.000135769 (W 0.000654596) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028369 ± 0.000170587 (W 0.000184716) | 0.035439 ± 0.000175215 (W 0.000349228) | 0.040579 ± 5.45008e-05 (W 0.000304593) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.039928 ± 0.000422398 (W 0.00181722) | 0.045028 ± 0.000392378 (W 0.00124054) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047319 ± 0.000160935 (W 0.000156969) | 0.068628 ± 0.00283 (W 0.00169262) | 0.069338 ± 5.50757e-05 (W 0.000273733) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.054728 ± 0.000375411 (W 0.000305335) | 0.079007 ± 0.000399387 (W 0.00194195) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.178935 ± 0.00137307 (W 0.00117888) | 0.346929 ± 0.00471094 (W 0.0127569) | 0.191844 ± 0.000811562 (W 0.00132111) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.202704 ± 0.00018921 (W 0.00190651) | 0.365618 ± 0.000310629 (W 0.00384714) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.721847 ± 0.00156596 (W 0.00247314) | 1.49168 ± 0.053228 (W 0.037523) | 0.752546 ± 0.00362317 (W 0.00566324) | 🔵 colmat 2.07× faster than `faer` | · | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.857093 ± 0.000905047 (W 0.00186252) | 1.65986 ± 0.0101124 (W 0.0488318) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005719 ± 5.57704e-05 (W 2.90207e-05) | 0.021349 ± 0.000116477 (W 0.000294851) | 0.00478 ± 1e-05 (W 3.07278e-05) | 🔵 colmat 3.73× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02074 ± 0.000145248 (W 5.53652e-05) | 0.095087 ± 0.000958958 (W 0.000919201) | 0.025439 ± 0.000412351 (W 5.6091e-05) | 🔵 colmat 4.58× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.052018 ± 0.00025062 (W 9.22513e-05) | 0.188954 ± 0.00250265 (W 0.00149233) | 0.078157 ± 0.00133098 (W 0.000145586) | 🔵 colmat 3.63× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107216 ± 0.000785029 (W 0.00014939) | 0.275661 ± 0.00236024 (W 0.00179674) | 0.180924 ± 0.000676486 (W 0.00153314) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.374398 ± 0.000923093 (W 0.0018626) | 0.825393 ± 0.0047399 (W 0.0054791) | 0.65121 ± 0.0025814 (W 0.00491756) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 1.60692 ± 0.00142493 (W 0.00465708) | 2.52826 ± 0.00520663 (W 0.00792943) | 2.91804 ± 0.00219584 (W 0.0101591) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011349 ± 2.08167e-05 (W 5.05994e-05) | 0.028519 ± 0.000106927 (W 0.000925295) | 0.01139 ± 6.37992e-05 (W 0.000614171) | 🔵 colmat 2.51× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01262 ± 8.41843e-05 (W 5.71778e-05) | 0.030119 ± 0.00028 (W 0.000346915) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.038219 ± 0.000310516 (W 0.000171401) | 0.114666 ± 0.000997913 (W 0.000688529) | 0.095367 ± 0.00135249 (W 0.00147356) | 🔵 colmat 3.00× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.042379 ± 0.000332866 (W 0.000215753) | 0.119606 ± 0.000471275 (W 0.00106834) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.084567 ± 0.000417429 (W 0.00021836) | 0.227823 ± 0.00119274 (W 0.00170808) | 0.198904 ± 0.00205463 (W 0.0071691) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.113376 ± 0.000386907 (W 0.0011279) | 0.257382 ± 0.000920344 (W 0.00141118) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.168705 ± 4.0501e-05 (W 0.00133987) | 0.347649 ± 0.000731118 (W 0.00205198) | 0.474215 ± 0.00265569 (W 0.00468523) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.232892 ± 0.000541987 (W 0.0016442) | 0.406217 ± 0.000578734 (W 0.00182781) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.559802 ± 0.00396707 (W 0.00229197) | 1.00657 ± 0.00249904 (W 0.00302539) | 1.8615 ± 0.00275084 (W 0.0116481) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.869383 ± 0.00412303 (W 0.00273507) | 1.31038 ± 0.00941167 (W 0.00291813) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.75508 ± 0.00204897 (W 0.0029559) | 3.6633 ± 0.0104823 (W 0.0084848) | 11.4333 ± 0.087144 (W 0.0232159) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 4.15× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.93914 ± 0.0128803 (W 0.0086472) | 4.5712 ± 0.44521 (W 0.0229814) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039838 ± 9.29157e-05 (W 5.97185e-05) | 0.094097 ± 7.57188e-05 (W 0.000134425) | 0.079468 ± 0.000431876 (W 0.000946041) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040038 ± 0.000191364 (W 7.06059e-05) | 0.094497 ± 0.000218816 (W 0.000200667) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145955 ± 0.000558062 (W 0.000339797) | 0.354468 ± 0.0002997 (W 0.00121154) | 0.145206 ± 0.0028998 (W 0.000951009) | 🔵 colmat 2.43× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.145775 ± 0.00075675 (W 0.000272423) | 0.354909 ± 0.000962566 (W 0.00124273) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.352849 ± 0.000903622 (W 0.00120111) | 0.786075 ± 0.000337194 (W 0.00086801) | 0.348289 ± 5.68624e-05 (W 0.00119586) | 🔵 colmat 2.23× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.353919 ± 0.000634114 (W 0.00139541) | 0.791895 ± 0.00026719 (W 0.00113014) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.63278 ± 0.00347419 (W 0.00110266) | 1.39029 ± 0.00129186 (W 0.00214533) | 0.715607 ± 0.0041488 (W 0.00196382) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.63134 ± 0.00299066 (W 0.00180994) | 1.38822 ± 0.0011854 (W 0.00185896) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.62196 ± 0.00117529 (W 0.00409802) | 6.75535 ± 0.0128376 (W 0.00735245) | 3.92776 ± 0.0198929 (W 0.00527865) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.61763 ± 0.0078002 (W 0.00628545) | 6.78029 ± 0.0262501 (W 0.00489802) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.3247 ± 0.0145906 (W 0.0170936) | 28.3966 ± 0.00574052 (W 0.0402574) | 29.8754 ± 0.544198 (W 0.647108) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 11.3466 ± 0.0323862 (W 0.0106392) | 28.4931 ± 0.0872586 (W 0.0404583) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.105976 ± 0.00650129 (W 0.000837435) | 0.121767 ± 0.00148382 (W 0.000731022) | 0.112806 ± 0.000309317 (W 0.000825407) | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.72 of the difference) | · | `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.106186 ± 0.000470681 (W 0.000743594) | 0.122416 ± 0.000241144 (W 0.00105665) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.356488 ± 0.000355861 (W 0.0012313) | 0.625021 ± 0.000748223 (W 0.00108316) | 0.419927 ± 0.00136332 (W 0.00167032) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.358389 ± 0.000413562 (W 0.00125137) | 0.62745 ± 0.000313369 (W 0.000885355) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.736698 ± 0.000875094 (W 0.00125727) | 1.38006 ± 0.00129611 (W 0.0010267) | 0.861923 ± 0.00332254 (W 0.00530819) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.740147 ± 0.00118522 (W 0.00179717) | 1.37938 ± 0.00209345 (W 0.00117557) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.26478 ± 0.00572752 (W 0.00228601) | 1.79679 ± 0.00155278 (W 0.00678857) | 1.57054 ± 0.00433364 (W 0.00482422) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.27091 ± 0.00210464 (W 0.00219072) | 1.8061 ± 0.00816005 (W 0.00579144) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.88082 ± 0.0102154 (W 0.00690849) | 8.33156 ± 0.0119521 (W 0.00953806) | 7.51798 ± 0.0292317 (W 0.010918) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.91227 ± 0.0118292 (W 0.00801664) | 8.52175 ± 0.12822 (W 0.0109108) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 20.7784 ± 0.0376219 (W 0.0171856) | 35.1094 ± 0.456033 (W 0.0347069) | 54.9186 ± 0.460804 (W 1.7454) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 20.8351 ± 0.0164305 (W 0.0225651) | 35.1886 ± 0.225081 (W 0.129522) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.040329 ± 0.000102632 (W 0.000757138) | 0.074617 ± 5.22526e-05 (W 0.00104227) | 0.072568 ± 0.000226789 (W 0.00022274) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.040669 ± 0.000151327 (W 0.00019277) | 0.075188 ± 0.000295703 (W 0.000119308) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.106917 ± 0.000131149 (W 0.000345724) | 0.31833 ± 0.000325115 (W 0.000748193) | 0.646509 ± 0.00509707 (W 0.0063601) | 🔵 colmat 2.98× faster than `faer` | 🔵 colmat 6.05× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.114976 ± 0.000206478 (W 0.00198444) | 0.31896 ± 0.000357631 (W 0.00124698) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.216803 ± 0.00184633 (W 0.00180371) | 0.751667 ± 0.0094242 (W 0.0011359) | 0.610881 ± 0.00389899 (W 0.00446108) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.218493 ± 0.000698737 (W 0.00103358) | 0.751036 ± 0.00105722 (W 0.00133209) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.364139 ± 0.00171634 (W 0.00195441) | 1.4296 ± 0.00164438 (W 0.0010387) | 1.09549 ± 0.00867392 (W 0.00823701) | 🔵 colmat 3.93× faster than `faer` | 🔵 colmat 3.01× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.368798 ± 0.0048007 (W 0.00154706) | 1.43298 ± 0.00352755 (W 0.00144187) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.31685 ± 0.00371033 (W 0.00303172) | 4.30852 ± 0.0162953 (W 0.0037096) | 4.40924 ± 0.00252478 (W 0.0163315) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 3.35× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.31246 ± 0.00504184 (W 0.00307102) | 4.34639 ± 0.00839846 (W 0.00815004) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.9811 ± 0.0226818 (W 0.00834839) | 15.0527 ± 0.0252934 (W 0.0110636) | 22.7708 ± 0.0798033 (W 0.026643) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 3.81× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 5.9605 ± 0.0310603 (W 0.00474287) | 15.1246 ± 0.0200497 (W 0.0155557) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.30216 ± 0.000316323 (W 0.00127677) | - | 0.198804 ± 0.000218953 (W 0.000967208) | - | 🔴 colmat 1.52× slower than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 1.47269 ± 0.00265668 (W 0.00289901) | - | 0.877352 ± 0.00236252 (W 0.0016722) | - | 🔴 colmat 1.68× slower than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.11032 ± 0.0040313 (W 0.0024709) | - | 4.07185 ± 0.0179666 (W 0.00217224) | - | 🔵 colmat 1.31× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.36109 ± 0.0120515 (W 0.00913148) | - | 7.62346 ± 0.020931 (W 0.00806335) | - | 🔵 colmat 1.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 23.1163 ± 0.0374863 (W 0.0282372) | - | 26.1626 ± 0.00525349 (W 0.0194995) | - | 🔵 colmat 1.13× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 154.974 ± 1.57711 (W 0.0820148) | - | 302.786 ± 0.485586 (W 0.274583) | - | 🔵 colmat 1.95× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00401 ± 3.05505e-05 (W 0.000114775) | 0.00449 ± 6.02771e-05 (W 5.3742e-05) | 0.01433 ± 8.07279e-05 (W 6.30658e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.57× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.004009 ± 9.86425e-05 (W 6.27152e-05) | 0.00456 ± 9.50438e-05 (W 5.38814e-05) | 0.00656 ± 4.2194e-05 (W 2.10523e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01166 ± 0.000197315 (W 0.000138875) | 0.011429 ± 0.000109409 (W 0.000277529) | 0.038389 ± 0.000195021 (W 0.0018136) | · | 🔵 colmat 3.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01199 ± 0.000234962 (W 0.000147194) | 0.011789 ± 0.00012434 (W 0.000137227) | 0.067058 ± 0.00125881 (W 0.00158047) | · | 🔵 colmat 5.59× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02401 ± 0.000250294 (W 0.000195653) | 0.024739 ± 6.245e-05 (W 0.000143698) | 0.050888 ± 0.0012925 (W 0.00143621) | · | 🔵 colmat 2.12× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.023909 ± 0.000156813 (W 0.000248757) | 0.024729 ± 0.00015179 (W 0.000178094) | 0.121016 ± 0.000362873 (W 0.00233929) | · | 🔵 colmat 5.06× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.042639 ± 0.000254847 (W 0.000426976) | 0.041909 ± 0.000239751 (W 0.000274757) | 0.180254 ± 0.000689193 (W 0.00319856) | · | 🔵 colmat 4.23× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.042549 ± 0.000378065 (W 0.000267427) | 0.041759 ± 0.000197569 (W 0.000186164) | 0.299411 ± 0.00217534 (W 0.00417668) | · | 🔵 colmat 7.04× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.237802 ± 0.00228435 (W 0.000750746) | 0.238982 ± 0.00174093 (W 0.00188148) | 0.96916 ± 0.00867757 (W 0.00498644) | · | 🔵 colmat 4.08× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.234402 ± 0.00220517 (W 0.000773104) | 0.239963 ± 0.00232201 (W 0.0020527) | 1.23224 ± 0.00514402 (W 0.00601893) | · | 🔵 colmat 5.26× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.84291 ± 0.0333644 (W 0.00681552) | 1.84814 ± 0.00589453 (W 0.00428141) | 7.88647 ± 0.0760592 (W 0.0136665) | · | 🔵 colmat 4.28× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.84354 ± 0.0307483 (W 0.00345124) | 1.84572 ± 0.0230451 (W 0.0052114) | 8.64594 ± 0.0231488 (W 0.0423601) | · | 🔵 colmat 4.69× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008709 ± 4.78226e-05 (W 7.95506e-05) | 0.00719 ± 3.21455e-05 (W 3.51881e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01043 ± 1e-05 (W 5.57064e-05) | 0.00781 ± 1.1547e-05 (W 6.94996e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.036578 ± 0.000187191 (W 0.00040157) | 0.032649 ± 5.03322e-05 (W 0.000185122) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.037239 ± 0.00028 (W 0.000254445) | 0.032009 ± 6.50641e-05 (W 7.66159e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.077717 ± 0.00060144 (W 0.000786375) | 0.081497 ± 0.00171826 (W 0.000580424) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.115277 ± 0.00101828 (W 0.00118584) | 0.078877 ± 0.00119595 (W 0.00129472) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.127956 ± 0.000764461 (W 0.000709868) | 0.369208 ± 0.00129626 (W 0.00200808) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.214774 ± 0.000794664 (W 0.00155784) | 0.187544 ± 0.00222583 (W 0.00260666) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.487064 ± 0.00117628 (W 0.00178389) | 2.81922 ± 0.0564489 (W 0.0867335) | - | 🔵 colmat 5.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.892832 ± 0.00196274 (W 0.00219515) | 1.08197 ± 0.00343869 (W 0.0136635) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.18171 ± 0.0122828 (W 0.00418457) | 11.1574 ± 0.282316 (W 0.33511) | - | 🔵 colmat 5.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.77605 ± 0.0234825 (W 0.0254198) | 5.12704 ± 0.331408 (W 0.0614785) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.011849 ± 0.00120702 (W 5.73786e-05) | 0.0092 ± 2.95014e-05 (W 2.55206e-05) | - | 🔴 colmat 1.29× slower than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01521 ± 0.000136956 (W 6.1256e-05) | 0.01036 ± 0.000193993 (W 7.96637e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.058048 ± 0.000522717 (W 0.000447316) | 0.055958 ± 0.00015885 (W 0.000177128) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.068578 ± 0.00154215 (W 0.00074397) | 0.060238 ± 0.000298719 (W 0.00115272) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.131246 ± 0.00259669 (W 0.001455) | 0.169955 ± 0.00015659 (W 0.000988279) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.150955 ± 0.00164178 (W 0.00130163) | 0.175195 ± 0.000116663 (W 0.00106411) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.258161 ± 0.00352365 (W 0.00121738) | 0.519914 ± 0.00201832 (W 0.00521805) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.271101 ± 0.00434614 (W 0.00166814) | 0.510324 ± 0.00307056 (W 0.00347812) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.15496 ± 0.0115501 (W 0.0023992) | 4.21164 ± 0.0192685 (W 0.00637702) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.57293 ± 0.0117399 (W 0.00354248) | 4.15277 ± 0.158638 (W 0.0107896) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 6.58787 ± 0.035372 (W 0.0112002) | 18.7203 ± 0.0539423 (W 0.0232591) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.26044 ± 0.0492595 (W 0.0120906) | 19.4869 ± 0.114835 (W 0.0376029) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00382 ± 0.000106927 (W 2.96648e-05) | 0.00601 ± 1.1547e-05 (W 1.747e-05) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00337 ± 8.0829e-05 (W 4.34994e-05) | 0.003479 ± 2.66521e-05 (W 4.16317e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01827 ± 3.49333e-05 (W 9.93947e-05) | 0.046428 ± 0.000116863 (W 0.000120753) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017959 ± 0.0001545 (W 6.23963e-05) | 0.020029 ± 5.5109e-05 (W 5.4427e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.042798 ± 0.000175187 (W 0.000132692) | 0.078938 ± 0.0117803 (W 0.000525907) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.043179 ± 0.000155393 (W 0.000151173) | 0.049678 ± 0.000287924 (W 0.00103629) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.072358 ± 0.000286764 (W 0.000153115) | 0.336349 ± 0.0886832 (W 0.0856826) | - | 🔵 colmat 4.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.083787 ± 0.000664605 (W 0.000450841) | 0.106857 ± 0.000553019 (W 0.00195037) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.263211 ± 0.00154407 (W 0.00152885) | 1.17877 ± 0.00427114 (W 0.073469) | - | 🔵 colmat 4.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.304141 ± 0.00131061 (W 0.00141552) | 0.493535 ± 0.0433716 (W 0.0053039) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.0192 ± 0.00590746 (W 0.00225671) | 2.94692 ± 0.00650845 (W 0.073457) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.40729 ± 0.00336597 (W 0.0197853) | 2.10921 ± 0.0177064 (W 0.0425334) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00086 ± 5.7735e-06 (W 2.70185e-05) | 0.00069 ± 3.21455e-05 (W 2.68328e-05) | 0.00087 ± 5.7735e-06 (W 1.92354e-05) | 🔴 colmat 1.25× slower than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002069 ± 2.0664e-05 (W 2.87785e-05) | 0.00176 ± 5.7735e-06 (W 2.38747e-05) | 0.00183 ± 1.52753e-05 (W 1.76409e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00361 ± 5.7735e-06 (W 3.70432e-05) | 0.00319 ± 2.08167e-05 (W 2.68738e-05) | 0.00304 ± 1.52753e-05 (W 1.81659e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00538 ± 4.04145e-05 (W 3.08577e-05) | 0.00477 ± 4.10731e-05 (W 3.04007e-05) | 0.0045 ± 2.3094e-05 (W 1.26174e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.013569 ± 0.000249273 (W 0.000775918) | 0.01569 ± 0.000303991 (W 6.93563e-05) | 0.013129 ± 2.62742e-05 (W 6.9794e-05) | 🔵 colmat 1.16× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035419 ± 0.000460326 (W 0.000459489) | 0.041028 ± 0.00090263 (W 0.000643326) | 0.046969 ± 0.000822091 (W 0.0011625) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00887 ± 3.51188e-05 (W 7.87604e-05) | 0.00804 ± 0.000101489 (W 4.32805e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011609 ± 3.55012e-05 (W 0.000113579) | 0.00872 ± 5.62168e-05 (W 2.91084e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031829 ± 0.000207926 (W 0.000216979) | 0.033738 ± 0.000135832 (W 6.8775e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.039179 ± 0.000109697 (W 0.000134433) | 0.033659 ± 4.72582e-05 (W 9.41807e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.064528 ± 0.00010583 (W 0.000336231) | 0.083257 ± 0.000785188 (W 0.00104305) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.077457 ± 0.000300633 (W 0.000270474) | 0.081588 ± 0.00182603 (W 0.00146328) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.107937 ± 0.00088394 (W 0.000639356) | 0.259082 ± 0.00106402 (W 0.00450248) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.135885 ± 0.00022643 (W 0.000606012) | 0.180814 ± 0.00191936 (W 0.00309362) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.470565 ± 0.000993024 (W 0.00136214) | 2.17544 ± 0.0179178 (W 0.037092) | - | 🔵 colmat 4.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.550893 ± 0.00324859 (W 0.00217412) | 0.990799 ± 0.0282045 (W 0.00652404) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 2.11149 ± 0.01461 (W 0.0192563) | 8.57832 ± 0.126987 (W 0.194678) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.7499 ± 0.00657739 (W 0.0269292) | 4.93968 ± 0.0286928 (W 0.0454305) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.023849 ± 0.000378946 (W 0.000509341) | 0.039349 ± 0.000141539 (W 0.000410204) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.060029 ± 0.000217249 (W 0.000201047) | 0.184924 ± 0.000971099 (W 0.00104706) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.175375 ± 0.000407452 (W 0.00100543) | 0.365888 ± 0.00176517 (W 0.00177682) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.283441 ± 0.000450814 (W 0.00125546) | 0.64776 ± 0.00321002 (W 0.00186054) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.899361 ± 0.00432254 (W 0.00258982) | 3.23703 ± 0.0775633 (W 0.0092182) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.25426 ± 0.0026837 (W 0.00578472) | 13.4017 ± 0.0501729 (W 0.0397026) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.041168 ± 7.5368e-05 (W 0.000439551) | 0.060498 ± 0.000347328 (W 0.000428696) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02463 ± 0.000187751 (W 4.9952e-05) | 0.054018 ± 0.000202073 (W 0.000346182) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.096647 ± 0.000396056 (W 0.00136043) | 0.247652 ± 0.0007493 (W 0.00154636) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.115996 ± 0.00117987 (W 0.00164605) | 0.211923 ± 0.000342685 (W 0.00165761) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.254142 ± 0.000807733 (W 0.000881572) | 0.467925 ± 0.00140344 (W 0.00158293) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.32297 ± 0.00216081 (W 0.00169572) | 0.428957 ± 0.00103392 (W 0.0022678) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.433966 ± 0.00170269 (W 0.00190159) | 0.826184 ± 0.0035609 (W 0.00366915) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.561553 ± 0.000462623 (W 0.0017559) | 0.730346 ± 0.000710226 (W 0.00293214) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.52277 ± 0.00516253 (W 0.00471181) | 3.84253 ± 0.071321 (W 0.0106468) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.15848 ± 0.00709208 (W 0.00421787) | 2.98813 ± 0.0201124 (W 0.00533326) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.97885 ± 0.286109 (W 0.00899005) | 18.3531 ± 0.0574022 (W 0.0417142) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.5525 ± 0.0115081 (W 0.0151473) | 13.4822 ± 0.0558154 (W 0.0604721) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049329 ± 0.000304894 (W 0.000114583) | 0.106397 ± 0.000132791 (W 0.000838226) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049418 ± 1.70392e-05 (W 0.000107454) | 0.106587 ± 0.000110937 (W 0.000756759) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.206063 ± 0.000395517 (W 0.00102616) | 0.426877 ± 0.000341483 (W 0.00100376) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.206433 ± 0.00045246 (W 0.00154501) | 0.427187 ± 0.00132231 (W 0.00117101) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.475655 ± 0.00240721 (W 0.00182443) | 0.98797 ± 0.000754701 (W 0.000555349) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.474666 ± 0.00176983 (W 0.00285035) | 0.989238 ± 0.000651123 (W 0.00107725) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.839493 ± 0.00562546 (W 0.00594548) | 1.94632 ± 0.00158793 (W 0.00332598) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.832104 ± 0.00184266 (W 0.00265359) | 1.95215 ± 0.00358695 (W 0.00206295) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.3905 ± 0.128997 (W 0.0497728) | 10.82 ± 0.0357583 (W 0.0168365) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 4.17326 ± 0.1477 (W 0.0312157) | 10.9269 ± 0.0596313 (W 0.0158053) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 23.5512 ± 0.116567 (W 0.192342) | 41.5332 ± 0.236987 (W 0.0325899) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 23.5166 ± 0.0643602 (W 0.148229) | 40.5926 ± 1.22538 (W 0.357122) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.130186 ± 0.000261024 (W 0.00030895) | 0.154845 ± 0.00119499 (W 0.000995464) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.132675 ± 0.0118334 (W 0.000314889) | 0.155475 ± 0.00570703 (W 0.000702118) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.467595 ± 0.00181393 (W 0.00213731) | 0.734236 ± 0.000695802 (W 0.00104321) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.471795 ± 0.00105235 (W 0.00232992) | 0.738198 ± 0.00123137 (W 0.00116622) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.960261 ± 0.0016411 (W 0.00314413) | 1.77687 ± 0.00162601 (W 0.00094801) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.967289 ± 0.00138712 (W 0.00176718) | 1.78744 ± 0.00138759 (W 0.00171367) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.67489 ± 0.00584704 (W 0.00478121) | 2.54113 ± 0.0102028 (W 0.00705035) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.69356 ± 0.00804793 (W 0.0023813) | 2.54875 ± 0.00483522 (W 0.00765645) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.40327 ± 0.0136825 (W 0.020881) | 13.3621 ± 0.110139 (W 0.0291977) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.42927 ± 0.0348152 (W 0.0242234) | 13.7435 ± 0.0774703 (W 0.0329475) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 38.9918 ± 0.972788 (W 0.0527742) | 53.2859 ± 0.692815 (W 0.576086) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 39.7787 ± 0.0791849 (W 0.141343) | 52.731 ± 0.200852 (W 0.595606) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051458 ± 0.000333467 (W 9.56624e-05) | 0.093147 ± 0.000190308 (W 0.000161707) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.051508 ± 4.39356e-05 (W 9.84342e-05) | 0.093667 ± 0.000298161 (W 0.000663476) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.156595 ± 0.000301054 (W 0.000509474) | 0.394688 ± 0.000316128 (W 0.00113475) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.157045 ± 0.000568888 (W 0.000524313) | 0.395517 ± 0.000621834 (W 0.00096575) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31401 ± 0.00137099 (W 0.00126022) | 0.922812 ± 0.00055508 (W 0.000645715) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31472 ± 0.00147358 (W 0.00104524) | 0.92615 ± 0.00108405 (W 0.00127003) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.563732 ± 0.00271494 (W 0.00208424) | 1.80111 ± 0.000411866 (W 0.00226311) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.568881 ± 0.00189968 (W 0.00175221) | 1.81254 ± 0.00255827 (W 0.0039221) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.41215 ± 0.0041702 (W 0.00890854) | 7.04776 ± 0.0168785 (W 0.00921229) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.4208 ± 0.0046455 (W 0.00609415) | 7.07284 ± 0.00962649 (W 0.017964) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.3822 ± 0.0242767 (W 0.0161883) | 26.8972 ± 0.136246 (W 0.0156539) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 13.4929 ± 0.0636186 (W 0.0390241) | 26.6115 ± 0.267613 (W 0.378523) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.405497 ± 0.000695869 (W 0.00111521) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.20791 ± 0.00375146 (W 0.00222497) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.63228 ± 0.00650267 (W 0.00653524) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1109 ± 0.0264367 (W 0.013691) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 46.308 ± 0.0550419 (W 0.0769103) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 187.16 ± 0.583406 (W 0.195813) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00926 ± 0.000108167 (W 0.000103102) | 0.01378 ± 5.83124e-05 (W 0.00011372) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009369 ± 0.000134536 (W 0.000143591) | 0.01373 ± 2.85832e-05 (W 4.82835e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.035908 ± 0.00022581 (W 0.00034821) | 0.035949 ± 0.000202164 (W 0.000148661) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.035889 ± 0.000145717 (W 0.000189473) | 0.036509 ± 0.000190841 (W 0.000222783) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.076457 ± 0.000410406 (W 0.000453586) | 0.078227 ± 0.000445911 (W 0.000333293) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.076198 ± 0.000145535 (W 0.000666982) | 0.078528 ± 0.000373792 (W 0.000474468) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.123466 ± 0.00134705 (W 0.00113218) | 0.124366 ± 0.000307463 (W 0.00141095) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.123446 ± 0.000727008 (W 0.00100527) | 0.124456 ± 0.000580201 (W 0.00039393) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.771226 ± 0.0043087 (W 0.00340006) | 0.772915 ± 0.00116258 (W 0.00232625) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.758796 ± 0.00491246 (W 0.00386497) | 0.771975 ± 0.0136539 (W 0.00152514) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.26177 ± 0.00688538 (W 0.0056373) | 5.27647 ± 0.00882965 (W 0.00671924) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.30013 ± 0.0276267 (W 0.00749237) | 5.28516 ± 0.00537297 (W 0.00381941) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00779 ± 6.28517e-05 (W 5.92047e-05) | 0.00677 ± 9.59184e-05 (W 6.31364e-05) | 0.00449 ± 3.51188e-05 (W 2.33067e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.73× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009089 ± 8.19776e-05 (W 6.52319e-05) | 0.0079 ± 6.55744e-05 (W 6.05409e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028729 ± 9.12707e-05 (W 0.000230263) | 0.027869 ± 9.29157e-05 (W 4.81664e-05) | 0.022229 ± 0.000131149 (W 0.000231722) | · | 🔴 colmat 1.29× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.032479 ± 0.000409512 (W 0.000151708) | 0.030889 ± 9.71253e-05 (W 9.08361e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.057928 ± 0.000233132 (W 0.000387905) | 0.070958 ± 0.000400666 (W 0.000941022) | 0.050368 ± 8.83195e-05 (W 0.000295498) | 🔵 colmat 1.22× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.104667 ± 0.000825126 (W 0.000983155) | 0.077067 ± 0.00143747 (W 0.00108129) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.105537 ± 0.000355106 (W 0.00068244) | 0.153725 ± 0.00115212 (W 0.00276341) | 0.073077 ± 0.000722842 (W 0.000547491) | 🔵 colmat 1.46× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.195384 ± 0.000245439 (W 0.0014728) | 0.165685 ± 6.86319e-05 (W 0.00252802) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.420807 ± 0.00148171 (W 0.00257533) | 0.739296 ± 0.00727617 (W 0.0117691) | 0.537672 ± 0.000409598 (W 0.0031551) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.817314 ± 0.0019314 (W 0.0019696) | 0.797424 ± 0.00482529 (W 0.00933792) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.95348 ± 0.00595603 (W 0.00903307) | 3.10402 ± 0.0321091 (W 0.0876666) | 3.03515 ± 0.013508 (W 0.00660727) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 3.47871 ± 0.0150015 (W 0.00579582) | 3.28856 ± 0.0198383 (W 0.0645385) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.012129 ± 8.01686e-05 (W 7.84748e-05) | 0.00923 ± 1.0504e-05 (W 5.25861e-05) | 0.110316 ± 0.000747462 (W 0.00141619) | 🔴 colmat 1.31× slower than `faer` | 🔵 colmat 9.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013659 ± 0.000125367 (W 4.62526e-05) | 0.01032 ± 3.64737e-05 (W 6.26594e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.058758 ± 0.000416173 (W 0.00060999) | 0.055828 ± 7.45676e-05 (W 0.000214558) | 1.81581 ± 0.0044951 (W 0.00183759) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 30.90× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.063008 ± 0.000112398 (W 0.000286409) | 0.058918 ± 0.000125527 (W 0.000788832) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.135566 ± 0.000150533 (W 0.000815179) | 0.169975 ± 0.000331286 (W 0.000803448) | 6.25255 ± 0.00958403 (W 0.0124734) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 46.12× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.177824 ± 0.000982985 (W 0.00195752) | 0.173365 ± 0.000120666 (W 0.000190048) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.245032 ± 0.00168761 (W 0.00281973) | 0.485814 ± 0.00374162 (W 0.00560497) | 14.8727 ± 0.0657014 (W 0.0128091) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 60.70× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.3274 ± 0.00164583 (W 0.00139686) | 0.487115 ± 0.000658164 (W 0.00503324) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.11602 ± 0.00609813 (W 0.00187902) | 3.8708 ± 0.0139343 (W 0.00439606) | 117.495 ± 0.435806 (W 0.0449716) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 105.28× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.4988 ± 0.00666041 (W 0.00328338) | 3.86203 ± 0.00655087 (W 0.0149798) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 6.68054 ± 0.014614 (W 0.00886403) | 17.028 ± 0.297469 (W 0.0316596) | 965.631 ± 9.2691 (W 1.14396) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 144.54× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.02541 ± 0.0715964 (W 0.0318634) | 16.3463 ± 0.0926272 (W 0.0122956) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0028 ± 0.00010635 (W 2.60768e-05) | 0.00304 ± 1.52753e-05 (W 2.40832e-05) | 0.029349 ± 8.24035e-05 (W 0.00117354) | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.79 of the difference) | 🔵 colmat 10.48× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00345 ± 8.96679e-05 (W 4.05611e-05) | 0.00346 ± 5.51392e-05 (W 5.49545e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01563 ± 0.000185419 (W 0.000101184) | 0.018529 ± 0.000100201 (W 6.87626e-05) | 0.061108 ± 0.000262107 (W 0.00159926) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.91× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017699 ± 0.000110937 (W 0.000140813) | 0.019809 ± 6.4291e-05 (W 6.42441e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.037999 ± 0.000270062 (W 0.000704276) | 0.044549 ± 0.000226053 (W 0.000239316) | 0.095197 ± 0.000811193 (W 0.00155297) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043469 ± 0.000144338 (W 0.000204194) | 0.049708 ± 0.000406485 (W 0.000889598) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.064878 ± 0.000150444 (W 0.000241309) | 0.089537 ± 0.000606987 (W 0.00236576) | 0.134285 ± 0.00249937 (W 0.00266622) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.075507 ± 0.000221315 (W 0.000136939) | 0.099217 ± 0.00074144 (W 0.00198393) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.235823 ± 0.000764853 (W 0.00155128) | 0.352379 ± 0.00415363 (W 0.00555397) | 0.373968 ± 0.00176029 (W 0.00404057) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.271341 ± 0.00131651 (W 0.000663321) | 0.404217 ± 0.00122729 (W 0.00324136) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.94939 ± 0.00257564 (W 0.00319946) | 1.34151 ± 0.0379783 (W 0.0388348) | 1.2677 ± 0.00751848 (W 0.00841942) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.25707 ± 0.000150965 (W 0.0286223) | 1.47471 ± 0.0472249 (W 0.0578243) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00105 ± 5.7735e-06 (W 2.77489e-05) | 0.00084 ± 1.1547e-05 (W 2.02534e-05) | 0.00079 ± 1.52753e-05 (W 1.94936e-05) | 🔴 colmat 1.25× slower than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00248 ± 4.58258e-05 (W 2.68328e-05) | 0.00206 ± 1.73205e-05 (W 1.92354e-05) | 0.00164 ± 6.08276e-06 (W 1.96774e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.51× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.004269 ± 4.03361e-05 (W 3.94994e-05) | 0.00356 ± 2.88675e-05 (W 3.96232e-05) | 0.00281 ± 1.52753e-05 (W 1.64317e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.52× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00599 ± 0.000252389 (W 4.52681e-05) | 0.00503 ± 3.05505e-05 (W 2.98027e-05) | 0.00422 ± 1e-05 (W 3.20936e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01615 ± 0.000134686 (W 0.000153181) | 0.017199 ± 0.000531068 (W 0.000110753) | 0.01318 ± 0.00016202 (W 9.68881e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.95 of the difference) | 🔴 colmat 1.23× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.042549 ± 0.000713253 (W 0.000828448) | 0.043419 ± 0.000312411 (W 0.000869689) | 0.050789 ± 0.000311481 (W 0.000297424) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00883 ± 5.85947e-05 (W 4.99229e-05) | 0.00734 ± 3.01164e-05 (W 2.27882e-05) | 0.005 ± 0.000293655 (W 5.47193e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.77× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01021 ± 0.000144222 (W 0.000105594) | 0.008559 ± 4.17971e-05 (W 3.67178e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030279 ± 0.000231589 (W 0.000251137) | 0.029249 ± 0.000110151 (W 4.63702e-05) | 0.02152 ± 0.00018791 (W 0.000163426) | · | 🔴 colmat 1.41× slower than `lapack-aocl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.033969 ± 0.000141892 (W 0.000254447) | 0.032479 ± 2.51661e-05 (W 6.41872e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.058448 ± 0.000124231 (W 0.000250938) | 0.074287 ± 0.000822466 (W 0.000719198) | 0.043388 ± 0.000265814 (W 0.000232457) | 🔵 colmat 1.27× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.104607 ± 0.00123198 (W 0.00178789) | 0.081768 ± 0.0002757 (W 0.00129063) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.106397 ± 0.00011682 (W 0.00113816) | 0.149015 ± 0.000807857 (W 0.0027891) | 0.065698 ± 0.00091 (W 0.00037647) | 🔵 colmat 1.40× faster than `faer` | 🔴 colmat 1.62× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.194813 ± 0.000810685 (W 0.00112133) | 0.159655 ± 0.00118191 (W 0.00171381) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.404227 ± 0.000283161 (W 0.00141086) | 0.675949 ± 0.00142128 (W 0.0099803) | 0.360298 ± 0.00186144 (W 0.00207372) | 🔵 colmat 1.67× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.471925 ± 0.00127991 (W 0.00146982) | 0.716767 ± 0.00278769 (W 0.00673938) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.88781 ± 0.00349558 (W 0.00399386) | 2.96127 ± 0.0419228 (W 0.0669517) | 2.10775 ± 0.0106961 (W 0.00534955) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 2.24152 ± 0.0078664 (W 0.0312467) | 3.13706 ± 0.0296092 (W 0.0575473) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00986 ± 1.18462e-05 (W 4.10524e-05) | 0.031289 ± 0.000153948 (W 0.000254853) | 0.012849 ± 7.35323e-05 (W 5.47385e-05) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051408 ± 0.000118955 (W 8.27726e-05) | 0.132876 ± 0.00123576 (W 0.0012294) | 0.061438 ± 0.000285132 (W 0.000688092) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.161525 ± 0.000963967 (W 0.000727654) | 0.269331 ± 0.0018967 (W 0.00234406) | 0.172904 ± 0.000589526 (W 0.000559564) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.261482 ± 0.000804322 (W 0.00133212) | 0.410916 ± 0.00122256 (W 0.00184374) | 0.372708 ± 0.002547 (W 0.001155) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.837393 ± 0.00110195 (W 0.00432542) | 1.44688 ± 0.00728187 (W 0.00320875) | 1.80276 ± 0.0108719 (W 0.00814391) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 4.03872 ± 0.0327262 (W 0.00594263) | 5.2175 ± 0.0216757 (W 0.00689259) | 8.36699 ± 0.0485937 (W 0.0228999) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021209 ± 3.56417e-05 (W 4.68006e-05) | 0.052248 ± 0.000260308 (W 0.000470933) | 0.024399 ± 0.000147412 (W 7.81678e-05) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023399 ± 0.00014 (W 5.98857e-05) | 0.053658 ± 0.000542248 (W 0.000560883) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.089287 ± 0.00088444 (W 0.000176409) | 0.189474 ± 0.000238956 (W 0.00166341) | 0.159235 ± 0.000647328 (W 0.00292285) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.112807 ± 0.000535183 (W 0.00137307) | 0.210993 ± 0.000277849 (W 0.00198005) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.231672 ± 0.00140811 (W 0.0012147) | 0.357099 ± 0.00043359 (W 0.0012302) | 0.344769 ± 0.00170137 (W 0.00333088) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.31161 ± 0.00114346 (W 0.00176948) | 0.428567 ± 0.000215663 (W 0.00187697) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.398137 ± 0.00215371 (W 0.00140094) | 0.571632 ± 0.000933881 (W 0.00432899) | 0.666189 ± 0.00264039 (W 0.00374648) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.542642 ± 0.00204626 (W 0.00262866) | 0.708177 ± 9.29157e-05 (W 0.00273624) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.41799 ± 0.0032036 (W 0.00315954) | 2.03917 ± 0.00543781 (W 0.00337207) | 3.26619 ± 0.0182055 (W 0.0139002) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.06782 ± 0.00617893 (W 0.0123987) | 2.70791 ± 0.00669241 (W 0.00517448) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.86156 ± 0.0106049 (W 0.00625614) | 9.13464 ± 0.0261764 (W 0.0330087) | 15.3227 ± 0.0568861 (W 0.0344092) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 10.2905 ± 0.0342193 (W 0.012505) | 11.6162 ± 0.0227777 (W 0.0118613) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049958 ± 0.000269222 (W 7.4292e-05) | 0.104857 ± 9.96511e-05 (W 0.000116932) | 0.063938 ± 0.000260064 (W 0.000273075) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050288 ± 3.49333e-05 (W 6.19782e-05) | 0.105257 ± 0.000184481 (W 8.82734e-05) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.204833 ± 0.000654064 (W 0.00092719) | 0.409647 ± 0.000367152 (W 0.00110473) | 0.231443 ± 0.00158532 (W 0.000893289) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.205654 ± 0.000439261 (W 0.000689523) | 0.409948 ± 0.00130243 (W 0.00107083) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.470836 ± 0.00376404 (W 0.00169532) | 0.970239 ± 0.000949295 (W 0.00223988) | 0.566572 ± 0.00201638 (W 0.00148916) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.474185 ± 0.00283833 (W 0.00218753) | 0.971389 ± 0.000603822 (W 0.00197115) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.825033 ± 0.00571646 (W 0.00242698) | 1.92523 ± 0.00192915 (W 0.00276195) | 1.14945 ± 0.00322436 (W 0.00171062) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.829323 ± 0.00281083 (W 0.00422984) | 1.92687 ± 0.00281385 (W 0.00330593) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.95107 ± 0.0119021 (W 0.035315) | 10.5369 ± 0.0488429 (W 0.0136485) | 6.77721 ± 0.0558549 (W 0.0113137) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.92709 ± 0.0113186 (W 0.0347972) | 10.5024 ± 0.0271829 (W 0.020398) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 20.5412 ± 0.0721432 (W 0.223903) | 38.257 ± 0.18244 (W 0.0730923) | 33.4367 ± 0.0209063 (W 0.108957) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 20.5395 ± 0.0926251 (W 0.119106) | 37.8346 ± 0.119887 (W 0.210693) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.128946 ± 0.00108849 (W 0.000209445) | 0.153025 ± 3.21455e-05 (W 0.00087741) | 0.137766 ± 0.000315167 (W 0.000295823) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.130706 ± 0.000650641 (W 0.000345861) | 0.153385 ± 0.000168226 (W 0.000390132) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.457485 ± 0.00142001 (W 0.0021184) | 0.753136 ± 0.000911472 (W 0.00129094) | 0.537243 ± 0.00105535 (W 0.00134301) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.462486 ± 0.000627631 (W 0.00271885) | 0.757916 ± 0.000634101 (W 0.00201451) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.96463 ± 0.00102483 (W 0.00271702) | 1.7499 ± 0.000740447 (W 0.00175045) | 1.30262 ± 0.00097005 (W 0.0100357) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.969079 ± 0.00407647 (W 0.00275755) | 1.76097 ± 0.0020321 (W 0.00111059) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.64967 ± 0.00431509 (W 0.00402839) | 2.52865 ± 0.0163983 (W 0.00608402) | 2.3516 ± 0.00727417 (W 0.00622573) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.66886 ± 0.00631177 (W 0.00465851) | 2.5432 ± 0.00270001 (W 0.00603373) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.14792 ± 0.024106 (W 0.0300562) | 13.0167 ± 0.0481329 (W 0.0141746) | 12.2184 ± 0.0723014 (W 0.181163) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 7.18089 ± 0.0176959 (W 0.0250841) | 13.3155 ± 0.0126217 (W 0.0364363) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 36.624 ± 0.171981 (W 0.0723053) | 51.4078 ± 1.32697 (W 0.0352591) | 64.7695 ± 0.225959 (W 0.839054) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 36.7209 ± 0.127942 (W 0.115197) | 51.6151 ± 0.798007 (W 0.256486) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051228 ± 0.000240646 (W 0.000115457) | 0.093297 ± 0.000219621 (W 0.000280927) | 0.097797 ± 0.000746659 (W 0.000174184) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.051439 ± 0.000213589 (W 0.000123512) | 0.093777 ± 0.00021166 (W 0.000824336) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.156695 ± 0.000973704 (W 0.000417947) | 0.394958 ± 0.00062321 (W 0.00137922) | 0.420916 ± 0.0030407 (W 0.00133773) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.157136 ± 0.000765043 (W 0.000561097) | 0.395778 ± 0.00094733 (W 0.00156254) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31414 ± 0.000636773 (W 0.00149311) | 0.921922 ± 0.0004255 (W 0.000966523) | 1.01274 ± 0.00149289 (W 0.00564423) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.3155 ± 0.00187329 (W 0.00133975) | 0.92677 ± 0.000540929 (W 0.00104588) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.552033 ± 0.00331781 (W 0.00204663) | 1.79519 ± 0.000452106 (W 0.00190753) | 1.95077 ± 0.008735 (W 0.00571409) | 🔵 colmat 3.25× faster than `faer` | 🔵 colmat 3.53× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.556062 ± 0.00236932 (W 0.00187778) | 1.8019 ± 0.00153249 (W 0.00169065) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.367 ± 0.00595383 (W 0.00357897) | 6.96444 ± 0.012524 (W 0.0121219) | 10.7624 ± 0.172366 (W 0.011649) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 4.55× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.37517 ± 0.00493592 (W 0.00251284) | 6.95276 ± 0.0255725 (W 0.00939692) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.2387 ± 0.0477991 (W 0.0233102) | 25.8393 ± 0.345903 (W 0.0274945) | 71.3692 ± 0.949282 (W 0.332135) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 5.39× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 13.303 ± 0.0340221 (W 0.0232292) | 25.8822 ± 0.133899 (W 0.228136) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.404367 ± 0.00147507 (W 0.00097449) | - | 1.09113 ± 0.0122323 (W 0.00191266) | - | 🔵 colmat 2.70× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19019 ± 0.00531625 (W 0.00301478) | - | 5.82841 ± 0.0224254 (W 0.00415448) | - | 🔵 colmat 2.66× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.77917 ± 0.0139958 (W 0.00375333) | - | 11.1904 ± 0.0266322 (W 0.0153681) | - | 🔵 colmat 1.94× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1022 ± 0.0378602 (W 0.0163117) | - | 20.8154 ± 0.0214525 (W 0.0138898) | - | 🔵 colmat 2.06× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 45.5678 ± 0.083111 (W 0.0655889) | - | 70.8471 ± 0.421089 (W 0.118785) | - | 🔵 colmat 1.55× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 184.407 ± 0.396478 (W 0.235435) | - | 428.451 ± 3.61388 (W 0.699527) | - | 🔵 colmat 2.32× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00926 ± 0.000143643 (W 6.49638e-05) | 0.013689 ± 5.11892e-05 (W 6.85369e-05) | 0.042748 ± 0.000430361 (W 0.00105746) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 4.62× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009429 ± 5.85947e-05 (W 0.000115131) | 0.0137 ± 2.51064e-05 (W 6.30103e-05) | 0.01117 ± 2.08167e-05 (W 2.13378e-05) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.035929 ± 0.000183576 (W 0.000330379) | 0.035809 ± 0.000353874 (W 0.000507661) | 0.079698 ± 0.000636286 (W 0.00132411) | · | 🔵 colmat 2.22× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.036009 ± 0.000300411 (W 0.000265549) | 0.036559 ± 0.000317648 (W 0.000255245) | 0.094647 ± 0.000181475 (W 0.00101645) | · | 🔵 colmat 2.63× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.074898 ± 0.000110138 (W 0.00064151) | 0.076737 ± 0.000240624 (W 0.000445556) | 0.118957 ± 0.000643087 (W 0.000647986) | · | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.073738 ± 0.00017088 (W 0.000553476) | 0.076758 ± 0.000371124 (W 0.000207575) | 0.168315 ± 0.00237332 (W 0.00213884) | · | 🔵 colmat 2.28× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.120356 ± 0.000150997 (W 0.00067689) | 0.122506 ± 0.000470567 (W 0.000542865) | 0.372188 ± 0.00194839 (W 0.0037132) | · | 🔵 colmat 3.09× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.121547 ± 0.000355697 (W 0.000724555) | 0.122396 ± 0.000235443 (W 0.000472624) | 0.28867 ± 0.00246501 (W 0.00371696) | · | 🔵 colmat 2.37× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.756306 ± 0.00345853 (W 0.00274953) | 0.773936 ± 0.00187087 (W 0.00218435) | 2.3868 ± 0.0439145 (W 0.00339956) | · | 🔵 colmat 3.16× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.758055 ± 0.0101387 (W 0.00272403) | 0.774895 ± 0.00125707 (W 0.00276534) | 1.4245 ± 0.00772982 (W 0.00448945) | · | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.20937 ± 0.00387129 (W 0.00560829) | 5.24265 ± 0.0050014 (W 0.00940164) | 12.0555 ± 0.744224 (W 0.0141927) | · | 🔵 colmat 2.31× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.19806 ± 0.00296929 (W 0.00488215) | 5.241 ± 0.0117504 (W 0.00714573) | 6.97483 ± 0.0486267 (W 0.0192956) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00422 ± 6.50641e-05 (W 2.14523e-05) | 0.00503 ± 6.75056e-05 (W 2.44786e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00543 ± 4.72582e-05 (W 6.9857e-05) | 0.00464 ± 4.58258e-05 (W 5.38628e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013069 ± 0.000102632 (W 6.57214e-05) | 0.02353 ± 0.000435221 (W 0.000364376) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017149 ± 9.68005e-05 (W 0.000173543) | 0.01713 ± 0.0001045 (W 0.000124929) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.033778 ± 0.000301331 (W 0.000699641) | 0.058258 ± 0.000216049 (W 0.00082245) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.035799 ± 0.000150111 (W 0.000166034) | 0.038699 ± 0.000428284 (W 0.000476405) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.059818 ± 0.00128099 (W 0.00107927) | 0.117787 ± 0.000563392 (W 0.00169218) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.057948 ± 0.000406243 (W 0.000331002) | 0.074928 ± 0.00112681 (W 0.00094321) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.179085 ± 0.000434201 (W 0.00170927) | 0.985129 ± 0.00265925 (W 0.0211472) | - | 🔵 colmat 5.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.284981 ± 0.00223242 (W 0.00202616) | 0.374218 ± 0.00443074 (W 0.00483521) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.705597 ± 0.00066456 (W 0.00367635) | 5.16019 ± 0.0449342 (W 0.234007) | - | 🔵 colmat 7.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.20431 ± 0.00109201 (W 0.00222681) | 1.95759 ± 0.0389743 (W 0.0373835) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00826 ± 3.64737e-05 (W 4.96608e-05) | 0.00563 ± 4.04145e-05 (W 3.53553e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01083 ± 0.000249466 (W 8.70988e-05) | 0.00675 ± 7.26659e-05 (W 6.866e-05) | - | 🔴 colmat 1.60× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029869 ± 0.000191572 (W 0.000149566) | 0.023219 ± 0.000120554 (W 6.24123e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036709 ± 0.000113578 (W 0.000192536) | 0.02564 ± 4.89932e-05 (W 8.84828e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.068927 ± 0.00026 (W 0.000172969) | 0.058148 ± 0.000411987 (W 2.58844e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.081297 ± 0.000147422 (W 0.00017462) | 0.061848 ± 0.000645316 (W 0.00111858) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137196 ± 0.000920717 (W 0.00138888) | 0.128036 ± 0.000775973 (W 0.000220975) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.147476 ± 0.00107831 (W 0.000656515) | 0.134175 ± 0.000596096 (W 0.000487079) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.519674 ± 0.00397955 (W 0.00232684) | 0.866453 ± 0.00194671 (W 0.00638241) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.63567 ± 0.00480117 (W 0.00324045) | 0.843623 ± 0.00217116 (W 0.00791127) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.10676 ± 0.0161028 (W 0.00401347) | 6.83125 ± 0.00563916 (W 0.0093943) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.656 ± 0.00881985 (W 0.0102063) | 6.34006 ± 0.0275656 (W 0.0112571) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00219 ± 1.52753e-05 (W 2.47022e-05) | 0.00369 ± 6.37992e-05 (W 1.31985e-05) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00173 ± 5.7735e-07 (W 4.34994e-05) | 0.00173 ± 0.000132791 (W 4.27785e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.009119 ± 0.000789171 (W 2.0401e-05) | 0.028089 ± 2.3094e-05 (W 1.47716e-05) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00682 ± 5.50757e-05 (W 4.34994e-05) | 0.00689 ± 4.55741e-05 (W 3.63621e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.016799 ± 0.000131036 (W 5.945e-05) | 0.050578 ± 0.0282299 (W 0.0266747) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01339 ± 4.74377e-05 (W 8.99461e-05) | 0.01711 ± 0.000225079 (W 0.000350036) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.028999 ± 4.56107e-05 (W 0.000204967) | 0.130846 ± 0.0310181 (W 0.0304846) | - | 🔵 colmat 4.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024879 ± 0.000273008 (W 0.000217668) | 0.032789 ± 7.76745e-05 (W 0.00100682) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.089027 ± 0.00255053 (W 0.000223428) | 0.398517 ± 0.000262755 (W 0.0540524) | - | 🔵 colmat 4.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.105787 ± 0.000145717 (W 0.00132941) | 0.174565 ± 0.0016052 (W 0.00559889) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.373278 ± 0.00560803 (W 0.0028207) | 0.987739 ± 0.0331024 (W 0.0813238) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.395297 ± 0.00202001 (W 0.00175275) | 0.703758 ± 0.0306677 (W 0.0232359) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 5.7735e-06 (W 1.22474e-05) | 0.00047 ± 5.7735e-06 (W 2.12132e-05) | 0.00057 ± 5.7735e-06 (W 1.92354e-05) | 🔴 colmat 1.21× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00115 ± 2.64575e-05 (W 3.04959e-05) | 0.00097 ± 1.1547e-05 (W 1.34164e-05) | 0.00108 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` (marginal: spread 0.71 of the difference) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00195 ± 2.08167e-05 (W 3.56371e-05) | 0.001639 ± 3.06649e-05 (W 1.64317e-05) | 0.00161 ± 0 (W 1.54013e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0026 ± 2.3094e-05 (W 3.04959e-05) | 0.00229 ± 1.73205e-05 (W 2e-05) | 0.00217 ± 0 (W 1.64317e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00663 ± 0.000100167 (W 5.54076e-05) | 0.00599 ± 4.3589e-05 (W 3.4135e-05) | 0.00467 ± 1e-05 (W 1.54337e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.014819 ± 0.000113315 (W 6.14841e-05) | 0.013669 ± 7.26659e-05 (W 0.000129658) | 0.01205 ± 0.000228423 (W 6.10516e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00477 ± 3.51188e-05 (W 3.57771e-05) | 0.005529 ± 2.36714e-05 (W 2.57915e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00628 ± 9.11062e-05 (W 4.68743e-05) | 0.00527 ± 4.0501e-05 (W 3.82256e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01276 ± 3.21455e-05 (W 6.72778e-05) | 0.023749 ± 0.000502129 (W 0.000311221) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018339 ± 5.03322e-05 (W 0.000137012) | 0.017329 ± 0.000140607 (W 0.000540485) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028689 ± 0.000205508 (W 0.000857864) | 0.055918 ± 0.000493694 (W 0.000248027) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037558 ± 0.00021764 (W 0.000237839) | 0.037079 ± 0.000217945 (W 0.00019308) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046629 ± 0.000906696 (W 0.000624233) | 0.110166 ± 0.0011182 (W 0.00125548) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.061298 ± 0.000210713 (W 0.000205743) | 0.073428 ± 0.000156781 (W 0.00142987) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.181075 ± 0.00069503 (W 0.00121081) | 0.696138 ± 0.00654783 (W 0.0117908) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.207773 ± 0.0013601 (W 0.00161519) | 0.357629 ± 0.00476657 (W 0.00559108) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.676698 ± 0.00121879 (W 0.00408304) | 4.12285 ± 0.0179852 (W 0.120176) | - | 🔵 colmat 6.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.848652 ± 0.00353959 (W 0.00208183) | 1.89823 ± 0.00902122 (W 0.0350545) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01201 ± 8.44413e-05 (W 7.54407e-05) | 0.025749 ± 0.000600991 (W 0.000427234) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.024759 ± 0.000310698 (W 0.00027405) | 0.130866 ± 0.000569895 (W 0.00165673) | - | 🔵 colmat 5.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.053398 ± 0.000244336 (W 0.000463175) | 0.269651 ± 0.000622605 (W 0.0018537) | - | 🔵 colmat 5.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.093257 ± 0.000213854 (W 0.000653659) | 0.428646 ± 0.000502029 (W 0.00113476) | - | 🔵 colmat 4.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.359108 ± 0.00128047 (W 0.00141604) | 1.53354 ± 0.0112626 (W 0.00972975) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.33847 ± 0.00372468 (W 0.00156634) | 7.4782 ± 0.104391 (W 0.0375583) | - | 🔵 colmat 5.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.018429 ± 6.02771e-05 (W 0.000101854) | 0.031529 ± 0.000126623 (W 0.000390871) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013509 ± 0.000257941 (W 6.27001e-05) | 0.027699 ± 0.000677348 (W 0.000322725) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.043529 ± 0.000394775 (W 0.00036665) | 0.154985 ± 0.00095 (W 0.00134727) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.043559 ± 0.000720023 (W 0.000327375) | 0.117486 ± 0.000665758 (W 0.000860547) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.097437 ± 0.00015308 (W 0.00125201) | 0.324959 ± 0.0019511 (W 0.00225776) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.090457 ± 0.000515396 (W 0.000385698) | 0.233903 ± 0.00275616 (W 0.0018225) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.149575 ± 0.000678405 (W 0.0003111) | 0.501884 ± 0.00258124 (W 0.0032165) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.172074 ± 0.00111277 (W 0.00235512) | 0.369488 ± 0.00458935 (W 0.00137966) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.480344 ± 0.00204143 (W 0.00182247) | 1.64731 ± 0.00386501 (W 0.00966304) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.64423 ± 0.00132361 (W 0.00230973) | 1.09608 ± 0.0130055 (W 0.00715557) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.05592 ± 0.00641589 (W 0.00226936) | 8.00278 ± 0.0630862 (W 0.0229554) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.7265 ± 0.00529257 (W 0.00660125) | 4.2119 ± 0.325289 (W 0.0130831) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032699 ± 8.5049e-05 (W 0.000115456) | 0.073897 ± 0.000169903 (W 8.54827e-05) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032219 ± 7e-05 (W 8.64292e-05) | 0.073398 ± 2.51661e-05 (W 0.000803791) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.113456 ± 0.000291433 (W 0.000372417) | 0.265682 ± 0.000363291 (W 0.00102243) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.113486 ± 0.000453909 (W 0.000882588) | 0.266032 ± 0.000311625 (W 0.00163471) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.251512 ± 0.000606218 (W 0.0010839) | 0.586601 ± 0.00061237 (W 0.00113823) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.252262 ± 0.00112718 (W 0.00092775) | 0.587282 ± 7.57188e-05 (W 0.00199929) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.457875 ± 0.000417892 (W 0.00141735) | 0.95474 ± 0.000354824 (W 0.00116887) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.458056 ± 0.000848929 (W 0.000878404) | 0.956949 ± 0.00167482 (W 0.00103662) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.94419 ± 0.0035808 (W 0.00353247) | 4.38988 ± 0.0190643 (W 0.00899032) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.9456 ± 0.0116931 (W 0.00688599) | 4.38151 ± 0.00871979 (W 0.00362664) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.25511 ± 0.0210935 (W 0.00938992) | 18.8406 ± 0.273122 (W 0.0204563) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.26684 ± 0.019575 (W 0.0118248) | 19.3354 ± 0.147057 (W 0.0246823) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082498 ± 0.00129985 (W 0.000375998) | 0.090167 ± 8.5049e-05 (W 0.000718724) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082548 ± 0.000190867 (W 0.00023239) | 0.090677 ± 0.00012108 (W 0.000161942) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.278131 ± 0.00161853 (W 0.00105557) | 0.357509 ± 0.00150957 (W 0.00167191) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.285022 ± 0.000647264 (W 0.00327133) | 0.361219 ± 0.0234811 (W 0.00116434) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.554013 ± 0.00217273 (W 0.00113784) | 1.01065 ± 0.00254289 (W 0.00124705) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.554352 ± 0.00138626 (W 0.00234357) | 1.01335 ± 0.00196505 (W 0.00207606) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.94512 ± 0.000998115 (W 0.000957017) | 1.19059 ± 0.000945992 (W 0.00346044) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.94837 ± 0.000626844 (W 0.0011962) | 1.19935 ± 0.00350204 (W 0.00294411) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.54392 ± 0.0035967 (W 0.00755987) | 5.36404 ± 0.0148372 (W 0.0227705) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.54695 ± 0.00790563 (W 0.0092009) | 5.40186 ± 0.0251166 (W 0.0239611) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 14.8794 ± 0.0351646 (W 0.0218589) | 22.8671 ± 0.0143935 (W 0.0269778) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 14.8541 ± 0.0234518 (W 0.0291059) | 23.0232 ± 0.233673 (W 0.051902) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.036328 ± 9.55353e-05 (W 9.55625e-05) | 0.057448 ± 0.000306649 (W 0.00113235) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.037189 ± 0.000459021 (W 0.000260268) | 0.057968 ± 4.58258e-05 (W 0.000102127) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.097837 ± 0.000139954 (W 0.000300133) | 0.216373 ± 0.000718424 (W 0.000944166) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.098347 ± 0.000444335 (W 0.000319002) | 0.217323 ± 0.00106566 (W 0.000762876) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.199524 ± 0.00108173 (W 0.00119429) | 0.492294 ± 0.00322161 (W 0.0022361) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.209383 ± 0.000867241 (W 0.00182948) | 0.495344 ± 0.00301209 (W 0.00264249) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.32492 ± 0.00122545 (W 0.00133887) | 0.9556 ± 0.00149554 (W 0.00231437) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.326069 ± 0.000828535 (W 0.00167709) | 0.954089 ± 0.000131936 (W 0.00156688) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.07189 ± 0.003783 (W 0.00172163) | 2.66396 ± 0.0129729 (W 0.0134791) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.07376 ± 0.0033371 (W 0.00180535) | 2.65545 ± 0.00823718 (W 0.0101526) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.2772 ± 0.00779777 (W 0.00718803) | 9.23597 ± 0.0070087 (W 0.0152324) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.31793 ± 0.00466625 (W 0.00631404) | 9.2426 ± 0.0205213 (W 0.00929284) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00334 ± 5.50757e-05 (W 9.2358e-05) | 0.00403 ± 6.02771e-05 (W 5.10911e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.003309 ± 8.53834e-05 (W 0.000143535) | 0.00399 ± 5.1316e-05 (W 5.04975e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00979 ± 8.69502e-05 (W 0.00036573) | 0.01005 ± 0.000184057 (W 0.000195321) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01014 ± 0.000294845 (W 0.000502613) | 0.01012 ± 0.000233017 (W 0.000445177) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01925 ± 0.00025393 (W 0.000309542) | 0.019929 ± 0.000241185 (W 0.000275113) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02068 ± 0.000429849 (W 0.000455039) | 0.01958 ± 0.000181475 (W 0.000153256) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.02973 ± 0.000263642 (W 0.000342899) | 0.028589 ± 0.000158219 (W 0.000166793) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030039 ± 0.000297377 (W 0.000285885) | 0.029239 ± 0.000215477 (W 0.000475971) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.133275 ± 0.00106006 (W 0.00132147) | 0.135236 ± 0.00105161 (W 0.00201589) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.134066 ± 0.00122353 (W 0.000991237) | 0.135536 ± 0.000691954 (W 0.0010719) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.853303 ± 0.00259809 (W 0.00434927) | 0.841313 ± 0.00612974 (W 0.00353161) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.841383 ± 0.00194216 (W 0.00343639) | 0.846283 ± 0.00842924 (W 0.00334406) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00327 ± 3.05505e-05 (W 4.49444e-05) | 0.00361 ± 3.51188e-05 (W 2.65556e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00402 ± 3.51188e-05 (W 5.02016e-05) | 0.00439 ± 3.76431e-05 (W 8.26438e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01134 ± 0.000101489 (W 0.000130565) | 0.013809 ± 5.19615e-06 (W 0.000333185) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.012939 ± 0.000123977 (W 0.000157763) | 0.01608 ± 0.000103523 (W 0.000451864) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02374 ± 0.000323234 (W 0.000331332) | 0.034099 ± 0.00075798 (W 0.000703328) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.025979 ± 0.000336056 (W 0.000308383) | 0.037289 ± 0.000676782 (W 0.000594748) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.037918 ± 0.000579635 (W 0.000332474) | 0.063448 ± 0.000331512 (W 0.00103945) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.041959 ± 0.000705441 (W 0.000593395) | 0.072568 ± 0.00131797 (W 0.00145545) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.125716 ± 0.00028006 (W 0.00071862) | 0.286321 ± 0.00175586 (W 0.00413031) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.219153 ± 0.00134829 (W 0.00109205) | 0.30941 ± 0.000643413 (W 0.00506684) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.527483 ± 0.00137366 (W 0.00416329) | 1.20074 ± 0.0152448 (W 0.0338092) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.916271 ± 0.00422313 (W 0.00137922) | 1.27917 ± 0.0159702 (W 0.0446373) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00863 ± 8.5049e-05 (W 6.1149e-05) | 0.00565 ± 4.93288e-05 (W 2.8376e-05) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00948 ± 8.11193e-05 (W 6.28196e-05) | 0.006579 ± 4.7648e-05 (W 4.04252e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030839 ± 0.000270986 (W 8.24391e-05) | 0.02335 ± 0.00024956 (W 3.98397e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032179 ± 0.000135031 (W 0.000173147) | 0.024769 ± 0.000104403 (W 7.70597e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.070958 ± 0.000369717 (W 0.000221211) | 0.057678 ± 0.000600758 (W 0.000708755) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.072627 ± 0.000645554 (W 0.000531728) | 0.060148 ± 0.000532009 (W 0.000691932) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.128436 ± 0.000905005 (W 0.000749353) | 0.127446 ± 0.000644911 (W 0.000858905) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.133766 ± 0.00204181 (W 0.0008703) | 0.127876 ± 0.000751421 (W 0.00123573) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.477945 ± 0.00300806 (W 0.00268601) | 0.818644 ± 0.00349477 (W 0.00633814) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.564802 ± 0.00440618 (W 0.00376468) | 0.770806 ± 0.00312297 (W 0.0053948) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.0802 ± 0.00582398 (W 0.00521997) | 5.9195 ± 0.0328471 (W 0.0131529) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.37197 ± 0.00594806 (W 0.00643348) | 5.68223 ± 0.00795844 (W 0.007852) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00115 ± 0.000110151 (W 1.67332e-05) | 0.00134 ± 1.52753e-05 (W 1.41421e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00171 ± 0 (W 4.54973e-05) | 0.00166 ± 3.21455e-05 (W 4.74342e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00568 ± 0.00072808 (W 2.35415e-05) | 0.00582 ± 1.1547e-05 (W 2.31991e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00664 ± 3.46458e-05 (W 4.76886e-05) | 0.00673 ± 5.72742e-05 (W 4.15235e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01107 ± 5.80259e-05 (W 4.84789e-05) | 0.01426 ± 0.000113227 (W 0.000472548) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01338 ± 0.000170089 (W 0.000131857) | 0.01659 ± 0.000255147 (W 0.000557048) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.020219 ± 8.13654e-05 (W 0.000135939) | 0.027199 ± 0.000729178 (W 0.000587222) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.02435 ± 0.000130539 (W 0.000980623) | 0.032069 ± 0.000713606 (W 0.00094118) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.067257 ± 0.000608939 (W 0.000986358) | 0.133595 ± 0.001918 (W 0.00380708) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.081568 ± 0.000467582 (W 0.000207575) | 0.149295 ± 0.0030946 (W 0.00483855) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.229372 ± 0.000813859 (W 0.00126509) | 0.396788 ± 0.00500658 (W 0.0189641) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.284941 ± 0.00257692 (W 0.00130028) | 0.461226 ± 0.0119275 (W 0.0254703) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0006 ± 1.1547e-05 (W 2.60768e-05) | 0.00051 ± 0 (W 1.58114e-05) | 0.00052 ± 1e-05 (W 2.48998e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00127 ± 5.7735e-06 (W 2.77489e-05) | 0.00111 ± 1e-05 (W 1.67332e-05) | 0.00093 ± 0 (W 2.50998e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00201 ± 5.7735e-06 (W 2.70185e-05) | 0.00177 ± 2e-05 (W 2.40666e-05) | 0.00134 ± 5.7735e-06 (W 2.28035e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.50× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00308 ± 2.04206e-05 (W 3.27109e-05) | 0.00275 ± 1e-05 (W 2.30217e-05) | 0.00184 ± 0 (W 1.67332e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.67× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0076 ± 1.1547e-05 (W 4.88385e-05) | 0.00713 ± 5.25389e-05 (W 3.33347e-05) | 0.00394 ± 2.04206e-05 (W 3.03183e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.93× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.018319 ± 0.000318711 (W 0.000188993) | 0.017849 ± 8.12835e-05 (W 0.000156551) | 0.010969 ± 0.000171931 (W 6.53705e-05) | · | 🔴 colmat 1.67× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00415 ± 7.37111e-05 (W 3.46728e-05) | 0.00392 ± 4.58258e-05 (W 2.68738e-05) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005069 ± 6.22923e-05 (W 3.0679e-05) | 0.00481 ± 6.87047e-05 (W 5.60196e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01232 ± 0.00016078 (W 7.36431e-05) | 0.01429 ± 8.59089e-05 (W 0.000261301) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.013879 ± 0.000151163 (W 8.47485e-05) | 0.01622 ± 0.000266459 (W 0.000450659) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025199 ± 3.4641e-05 (W 0.000317804) | 0.032339 ± 0.000275379 (W 0.000308577) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027529 ± 8.88819e-05 (W 0.000133736) | 0.035179 ± 0.000202073 (W 0.000354993) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.039309 ± 0.000507379 (W 0.000121253) | 0.061768 ± 0.000672111 (W 0.00135682) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.043179 ± 0.000487887 (W 0.000271177) | 0.069818 ± 0.00193098 (W 0.000975188) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.125176 ± 0.000336204 (W 0.00082187) | 0.267341 ± 0.00505107 (W 0.0051846) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.141735 ± 0.000443723 (W 0.00119605) | 0.294341 ± 0.00179145 (W 0.00296935) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.503694 ± 0.000457286 (W 0.00312922) | 1.10685 ± 0.0225923 (W 0.0327301) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.559212 ± 0.00238299 (W 0.00448945) | 1.22408 ± 0.00429615 (W 0.0403784) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00579 ± 0.000169766 (W 6.04003e-05) | 0.020299 ± 0.000188221 (W 0.000288042) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01928 ± 0.000379566 (W 0.000175292) | 0.094007 ± 0.000281839 (W 0.000905632) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042938 ± 0.000105548 (W 0.00048385) | 0.182314 ± 0.000769177 (W 0.00171906) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.078807 ± 0.000576223 (W 0.000438925) | 0.266381 ± 0.00154044 (W 0.00148545) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.30162 ± 0.000970014 (W 0.00137733) | 0.756636 ± 0.00036 (W 0.00265616) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.16104 ± 0.00604431 (W 0.00379135) | 2.16466 ± 0.00415627 (W 0.00768028) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01128 ± 0.000110151 (W 0.000139155) | 0.025639 ± 0.00111447 (W 0.000278322) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012569 ± 0.000367152 (W 9.17131e-05) | 0.028849 ± 6.08276e-05 (W 0.000168787) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.036449 ± 0.000505404 (W 0.000184581) | 0.111786 ± 0.000280416 (W 0.000896461) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.039399 ± 0.000179156 (W 0.000332288) | 0.116096 ± 0.000275863 (W 0.00123547) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.076157 ± 0.00030586 (W 0.000362879) | 0.223393 ± 0.00169193 (W 0.00166487) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.080548 ± 0.000315685 (W 0.000219149) | 0.229163 ± 0.000799606 (W 0.0012866) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.131266 ± 0.000186815 (W 0.000781006) | 0.330609 ± 0.00119108 (W 0.0015555) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.154755 ± 0.002445 (W 0.00240984) | 0.359679 ± 0.000955849 (W 0.00291508) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.424217 ± 0.000461447 (W 0.00149018) | 0.884402 ± 0.00427842 (W 0.0038232) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.576801 ± 0.000899884 (W 0.00389558) | 1.00431 ± 0.0624808 (W 0.0109462) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.80304 ± 0.00153522 (W 0.00399449) | 2.82118 ± 0.00421605 (W 0.0112081) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.44688 ± 0.00630414 (W 0.00337928) | 3.46681 ± 0.00528308 (W 0.00626696) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033209 ± 4.3589e-05 (W 7.04982e-05) | 0.073237 ± 8.02517e-05 (W 0.000142086) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032799 ± 0.000131149 (W 0.00010178) | 0.072707 ± 0.000304714 (W 0.000139812) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115486 ± 0.000375953 (W 0.000291572) | 0.266022 ± 0.00159391 (W 0.00306735) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116066 ± 0.000476956 (W 0.000272925) | 0.265802 ± 0.000295511 (W 0.00179672) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.255162 ± 0.000162583 (W 0.000864588) | 0.575492 ± 0.0020355 (W 0.00183545) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.255722 ± 0.000393954 (W 0.000788836) | 0.575261 ± 0.00173462 (W 0.00172358) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.452306 ± 0.00118885 (W 0.00214527) | 0.934411 ± 0.00106221 (W 0.000627535) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.456846 ± 0.00186084 (W 0.0009881) | 0.93501 ± 0.00983705 (W 0.00214732) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.87328 ± 0.00763929 (W 0.0033506) | 4.26738 ± 0.0394791 (W 0.00335578) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.87624 ± 0.0074945 (W 0.00925156) | 4.27331 ± 0.000145775 (W 0.0041557) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.57466 ± 0.0109493 (W 0.0106809) | 18.2497 ± 0.0371351 (W 0.0132023) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.61891 ± 0.0209701 (W 0.0100389) | 18.395 ± 0.047651 (W 0.0260309) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.088068 ± 0.0002571 (W 0.000223372) | 0.096227 ± 0.000102632 (W 0.000784761) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.088517 ± 0.000877301 (W 0.000282873) | 0.096997 ± 0.00120351 (W 0.000943528) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.273641 ± 0.000404904 (W 0.00116971) | 0.360488 ± 0.0160915 (W 0.00092253) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.283711 ± 0.0018718 (W 0.00351387) | 0.361828 ± 0.00132499 (W 0.00160356) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.556252 ± 0.00107563 (W 0.00148418) | 1.00821 ± 0.000696211 (W 0.00127537) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.557402 ± 0.00269585 (W 0.00118187) | 1.00887 ± 0.00145793 (W 0.00116982) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.94213 ± 0.00152004 (W 0.00171278) | 1.1971 ± 0.00144242 (W 0.00370306) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.9445 ± 0.00232814 (W 0.00145896) | 1.19926 ± 0.00263405 (W 0.0026131) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.47869 ± 0.00449033 (W 0.0121333) | 5.37639 ± 0.012224 (W 0.0189935) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.49195 ± 0.0335441 (W 0.0157161) | 5.38246 ± 0.0234293 (W 0.0264251) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 14.1286 ± 0.0327943 (W 0.0134185) | 22.2574 ± 0.0708392 (W 0.0261801) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 14.1467 ± 0.0103974 (W 0.0105996) | 22.3892 ± 0.0431028 (W 0.0976596) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.036339 ± 0.000138564 (W 0.000128616) | 0.057688 ± 0.00011415 (W 0.000162844) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.036979 ± 0.000309246 (W 0.000110187) | 0.058268 ± 0.000115902 (W 0.000704926) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.097767 ± 0.000599694 (W 0.000328253) | 0.216174 ± 0.000557261 (W 0.00113135) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.098377 ± 0.000817333 (W 0.000890169) | 0.216903 ± 0.000759013 (W 0.0010929) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.199773 ± 0.00192003 (W 0.00189955) | 0.491785 ± 0.000351895 (W 0.00139569) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.208273 ± 0.000889963 (W 0.0023255) | 0.494164 ± 0.00196557 (W 0.00154079) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.325329 ± 0.00234616 (W 0.00127233) | 0.952339 ± 0.00219479 (W 0.000909109) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.32806 ± 0.0025929 (W 0.00147274) | 0.954929 ± 0.000496837 (W 0.00191839) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.04156 ± 0.00483765 (W 0.00289987) | 2.64846 ± 0.0189181 (W 0.00933419) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.0478 ± 0.00362882 (W 0.00328136) | 2.63384 ± 0.00588881 (W 0.0138877) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.19502 ± 0.0139689 (W 0.0149749) | 9.05059 ± 0.00615751 (W 0.0188565) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.21659 ± 0.0151683 (W 0.00676015) | 9.07327 ± 0.0099422 (W 0.0123519) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00314 ± 5.19615e-05 (W 9.62663e-05) | 0.00441 ± 6.80686e-05 (W 6.8273e-05) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00316 ± 0.000118462 (W 7.59605e-05) | 0.0044 ± 2.51661e-05 (W 5.01996e-05) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00814 ± 0.000183576 (W 0.000198729) | 0.008409 ± 0.000109986 (W 0.000121689) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00877 ± 8.62168e-05 (W 0.000203326) | 0.00868 ± 0.000129114 (W 0.000186714) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.017719 ± 0.000234009 (W 0.000260784) | 0.017769 ± 0.000204858 (W 0.00033937) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01784 ± 7.50555e-05 (W 0.000211234) | 0.018029 ± 0.000202567 (W 0.00027124) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.030409 ± 0.000466047 (W 0.00016208) | 0.029879 ± 6.9282e-05 (W 0.00028178) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.029839 ± 0.000251064 (W 0.000136455) | 0.030199 ± 0.000260832 (W 0.000151559) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.140836 ± 0.00102631 (W 0.00074193) | 0.140046 ± 0.001738 (W 0.00103623) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.140475 ± 0.000635164 (W 0.00114073) | 0.140336 ± 0.00129287 (W 0.000606788) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.847233 ± 0.00258858 (W 0.00198146) | 0.845413 ± 0.00281139 (W 0.00406544) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.850003 ± 0.00226033 (W 0.00501609) | 0.847613 ± 0.000279702 (W 0.00384761) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00672 ± 5.17397e-05 (W 4.09536e-05) | 0.00646 ± 3.21455e-05 (W 3.42958e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00818 ± 4.62637e-05 (W 8.29837e-05) | 0.00627 ± 1.1547e-05 (W 3.50599e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.026999 ± 0.000331713 (W 0.000335664) | 0.029599 ± 0.000136504 (W 0.000110091) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.027639 ± 0.00011845 (W 0.000167481) | 0.02532 ± 2.52389e-05 (W 0.000748847) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.058938 ± 0.000840317 (W 0.000703932) | 0.072068 ± 0.00108176 (W 0.000577564) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.064718 ± 0.00048816 (W 0.0016068) | 0.061088 ± 0.000470319 (W 0.00188607) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100897 ± 0.000603352 (W 0.00136871) | 0.199574 ± 0.00207418 (W 0.00189703) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097207 ± 0.000386264 (W 0.00050043) | 0.120247 ± 0.000792805 (W 0.00257109) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.345759 ± 0.00201963 (W 0.00205814) | 1.56406 ± 0.00681793 (W 0.0391026) | - | 🔵 colmat 4.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.548092 ± 0.00294025 (W 0.00145827) | 0.557132 ± 0.0128556 (W 0.0045657) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.5448 ± 0.00424754 (W 0.0048283) | 9.84578 ± 0.0856723 (W 0.300994) | - | 🔵 colmat 6.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.45994 ± 0.00895934 (W 0.00697844) | 3.97672 ± 0.00760537 (W 0.0236694) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01 ± 4.6188e-05 (W 3.85513e-05) | 0.00716 ± 0.000122202 (W 6.1158e-05) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013099 ± 0.000139787 (W 9.09082e-05) | 0.00815 ± 5.55908e-05 (W 7.81358e-05) | - | 🔴 colmat 1.61× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.042678 ± 0.000166133 (W 7.5022e-05) | 0.035309 ± 8.5049e-05 (W 0.000853657) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.050859 ± 0.000173877 (W 0.000137216) | 0.038069 ± 2e-05 (W 5.83284e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099526 ± 0.000568973 (W 0.000689246) | 0.102446 ± 0.000296918 (W 0.000810146) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127796 ± 0.00111297 (W 0.00220896) | 0.110276 ± 7.00024e-05 (W 0.00143525) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.194104 ± 0.00146316 (W 0.00100531) | 0.237432 ± 0.000963886 (W 0.000938599) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.205363 ± 0.00206125 (W 0.00140299) | 0.255822 ± 0.00101305 (W 0.00126868) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.778625 ± 0.00218115 (W 0.0027969) | 2.24359 ± 0.0217242 (W 0.00853295) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.00105 ± 0.00548974 (W 0.00270206) | 2.18118 ± 0.00449484 (W 0.00386695) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.86047 ± 0.00594792 (W 0.00935616) | 12.8892 ± 0.0269065 (W 0.0123774) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.84431 ± 0.00654906 (W 0.00669369) | 13.0746 ± 0.0172894 (W 0.0118373) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00849 ± 1.1547e-05 (W 2.56749e-05) | 0.006 ± 6.08276e-06 (W 2.0693e-05) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008089 ± 5.50757e-06 (W 3.8914e-05) | 0.008039 ± 2.00083e-05 (W 4.93275e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046928 ± 5.87963e-05 (W 0.000134693) | 0.046439 ± 8.52467e-05 (W 3.02043e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044638 ± 2.6839e-05 (W 0.000134582) | 0.044479 ± 4.72582e-05 (W 0.000125045) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070818 ± 0.000326584 (W 0.000122156) | 0.072167 ± 0.0144419 (W 0.0896133) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.067148 ± 0.000127671 (W 0.000163674) | 0.071708 ± 0.000314945 (W 0.00033558) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.120966 ± 0.000228692 (W 0.00024964) | 0.332739 ± 0.0020815 (W 0.166466) | - | 🔵 colmat 2.75× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120096 ± 0.00018155 (W 0.000483384) | 0.131976 ± 0.000778935 (W 0.00185487) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.350678 ± 0.00223027 (W 0.00157429) | 0.988759 ± 0.114895 (W 0.110236) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.3455 ± 0.000271975 (W 0.001074) | 0.432316 ± 0.00954052 (W 0.00502126) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.10615 ± 0.00315541 (W 0.00235122) | 2.39976 ± 0.175308 (W 0.182944) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.094 ± 0.00843065 (W 0.00300498) | 1.97858 ± 0.363473 (W 0.0457081) | - | 🔵 colmat 1.81× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00076 ± 5.7735e-06 (W 1.78885e-05) | 0.00062 ± 1.52753e-05 (W 2.50998e-05) | 0.00092 ± 5.7735e-06 (W 2.28035e-05) | 🔴 colmat 1.23× slower than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00173 ± 2.08167e-05 (W 3.39116e-05) | 0.00143 ± 1.73205e-05 (W 3.42053e-05) | 0.00186 ± 0 (W 2.38747e-05) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00297 ± 3.60555e-05 (W 1.92354e-05) | 0.00257 ± 5.7735e-06 (W 2.60768e-05) | 0.00286 ± 5.7735e-06 (W 1.80056e-05) | 🔴 colmat 1.16× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00423 ± 2.08167e-05 (W 3.15468e-05) | 0.00368 ± 5.7735e-06 (W 1.91625e-05) | 0.00399 ± 1e-05 (W 2.58844e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010019 ± 2.66521e-05 (W 4.78769e-05) | 0.009999 ± 3.82143e-05 (W 6.69492e-05) | 0.00956 ± 1.0504e-05 (W 2.34371e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.024419 ± 0.000135031 (W 0.000155821) | 0.025419 ± 0.000982455 (W 0.000186529) | 0.028949 ± 0.000442418 (W 0.000244825) | · | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00739 ± 2.3094e-05 (W 2.88305e-05) | 0.00712 ± 1.73205e-05 (W 4.58607e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00909 ± 2.3094e-05 (W 2.20045e-05) | 0.007379 ± 0.000191808 (W 0.000123811) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.024549 ± 0.000160935 (W 0.000395571) | 0.030709 ± 7.76745e-05 (W 0.000455269) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.028959 ± 0.000325115 (W 0.000131605) | 0.025969 ± 0.000228983 (W 0.000585629) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.052088 ± 0.000310725 (W 0.000469456) | 0.070267 ± 0.000430728 (W 0.000308041) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.066478 ± 0.00105646 (W 0.000381813) | 0.061278 ± 2.3388e-05 (W 0.000837269) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.083638 ± 0.000739223 (W 0.000579613) | 0.161365 ± 0.000990269 (W 0.00210778) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.097347 ± 0.000213854 (W 0.00086881) | 0.121026 ± 0.000402161 (W 0.00180518) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.33573 ± 0.00081431 (W 0.00141673) | 1.15636 ± 0.0107472 (W 0.0263848) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.372068 ± 0.000556507 (W 0.00182694) | 0.522594 ± 0.00653719 (W 0.0050172) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.41096 ± 0.00210962 (W 0.00441077) | 7.14029 ± 0.10699 (W 0.162974) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.67486 ± 0.00577573 (W 0.00206888) | 3.81793 ± 0.0264906 (W 0.0497545) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019999 ± 7.80833e-05 (W 0.00011498) | 0.032719 ± 0.000519711 (W 0.000317557) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.046419 ± 6.40859e-05 (W 0.000143893) | 0.159735 ± 0.000629153 (W 0.00134753) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.128976 ± 0.000301717 (W 0.000574644) | 0.32372 ± 0.00032909 (W 0.00151231) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.201653 ± 0.00149495 (W 0.000674418) | 0.533243 ± 0.00397501 (W 0.00259705) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.612501 ± 9.45163e-05 (W 0.00211972) | 2.09538 ± 0.00751922 (W 0.00799505) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.65812 ± 0.00668736 (W 0.00362216) | 11.9724 ± 0.497715 (W 0.0369423) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033839 ± 0.00013 (W 8.58487e-05) | 0.046238 ± 0.000147309 (W 0.00095425) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.023959 ± 0.000101786 (W 6.84704e-05) | 0.041378 ± 0.000348927 (W 0.000248141) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.073277 ± 0.000380022 (W 0.000235805) | 0.204893 ± 0.00160822 (W 0.00121834) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.076497 ± 0.000228889 (W 0.000395797) | 0.151845 ± 0.000391067 (W 0.00119694) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.179404 ± 0.0002968 (W 0.00163226) | 0.392747 ± 0.000433782 (W 0.00100257) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.205834 ± 0.000445421 (W 0.00144361) | 0.31424 ± 0.00112327 (W 0.00155431) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.30547 ± 0.000429182 (W 0.000911709) | 0.656549 ± 0.00339898 (W 0.00166978) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.355628 ± 0.000620999 (W 0.00129945) | 0.515313 ± 0.00189374 (W 0.00371307) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.938551 ± 0.00388382 (W 0.00180639) | 2.41836 ± 0.00503454 (W 0.0110132) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.26733 ± 0.00383381 (W 0.00345318) | 1.80735 ± 0.0105221 (W 0.00362244) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.95774 ± 0.0173333 (W 0.00553247) | 14.09 ± 0.0208385 (W 0.0398657) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.99601 ± 0.00702117 (W 0.0101423) | 8.57587 ± 0.224093 (W 0.0151436) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038459 ± 8.02081e-05 (W 9.85961e-05) | 0.078368 ± 0.000221789 (W 9.19745e-05) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.038709 ± 8.18535e-05 (W 0.000123682) | 0.078718 ± 8.96679e-05 (W 0.000105761) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145875 ± 0.000525389 (W 0.000321422) | 0.30325 ± 0.000398497 (W 0.000991706) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.150665 ± 0.00655059 (W 0.000639062) | 0.30323 ± 0.000470319 (W 0.00106872) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n96/b1` | 0.343939 ± 0.00116715 (W 0.000988266) | 0.693538 ± 0.00137053 (W 0.00129346) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.344089 ± 0.00151565 (W 0.000907458) | 0.696908 ± 0.00144884 (W 0.00142366) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.62642 ± 0.00236405 (W 0.00171543) | 1.23682 ± 0.00353251 (W 0.0011) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.62773 ± 0.0019099 (W 0.00267461) | 1.24044 ± 0.0110599 (W 0.00306476) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.62752 ± 0.0149734 (W 0.00521829) | 6.62297 ± 0.0125995 (W 0.00639105) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.62571 ± 0.0149354 (W 0.004561) | 6.65061 ± 0.0154863 (W 0.00602963) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.3836 ± 0.0372819 (W 0.0193402) | 29.665 ± 0.679772 (W 0.0214917) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 14.7715 ± 0.762064 (W 0.0473385) | 29.6405 ± 0.0235461 (W 0.0490701) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.102927 ± 0.000305942 (W 0.000123224) | 0.112476 ± 5.55608e-05 (W 0.00102509) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102697 ± 0.000565066 (W 0.000834591) | 0.112997 ± 0.000795858 (W 0.000169609) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.33385 ± 0.000731608 (W 0.00160107) | 0.421566 ± 0.000881351 (W 0.0014534) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.334179 ± 0.000772393 (W 0.00110373) | 0.433367 ± 0.00851464 (W 0.00098131) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.698038 ± 0.00140511 (W 0.00250564) | 1.19607 ± 0.000357911 (W 0.00132377) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.700428 ± 0.00196505 (W 0.00200166) | 1.19957 ± 0.00505981 (W 0.00188214) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.22809 ± 0.00302517 (W 0.00435253) | 1.61022 ± 0.00287658 (W 0.00369247) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.23369 ± 0.00741686 (W 0.00355976) | 1.62019 ± 0.00273597 (W 0.0197703) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.7778 ± 0.00725541 (W 0.00338869) | 8.27749 ± 0.05267 (W 0.0302812) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.8124 ± 0.00917507 (W 0.00575745) | 8.33015 ± 0.0134033 (W 0.0247707) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.1212 ± 0.747399 (W 0.0243879) | 36.9311 ± 0.0874752 (W 0.0301094) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 23.1776 ± 0.788339 (W 0.0188578) | 37.0699 ± 0.0312843 (W 0.146106) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046859 ± 0.000159615 (W 0.000119241) | 0.068378 ± 8.66025e-05 (W 9.30817e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047178 ± 0.000209523 (W 0.000111554) | 0.068828 ± 8.83195e-05 (W 0.000121845) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.130955 ± 0.000529632 (W 0.000222823) | 0.254452 ± 0.000196977 (W 0.000995831) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.131725 ± 0.000404376 (W 0.00162177) | 0.255392 ± 0.000377885 (W 0.00105119) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.270062 ± 0.00109986 (W 0.00166055) | 0.570412 ± 0.000410163 (W 0.000621144) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.270571 ± 0.00136702 (W 0.00187192) | 0.572222 ± 0.000589845 (W 0.005916) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.451146 ± 0.00418122 (W 0.00175226) | 1.15354 ± 0.00141052 (W 0.00181251) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.456045 ± 0.00111478 (W 0.00289796) | 1.15891 ± 0.00186958 (W 0.00226922) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.72288 ± 0.00602593 (W 0.00181383) | 4.0504 ± 0.0788195 (W 0.0769464) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.73409 ± 0.00108694 (W 0.00445028) | 4.07029 ± 0.0862736 (W 0.00282921) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.4345 ± 0.0141169 (W 0.0187608) | 15.7799 ± 0.303844 (W 0.0411334) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.41629 ± 0.0298498 (W 0.00844918) | 16.4074 ± 0.411506 (W 0.0357329) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00647 ± 0.000248261 (W 0.000124504) | 0.00919 ± 4.72582e-05 (W 6.27877e-05) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00649 ± 4.32474e-05 (W 0.000184714) | 0.00922 ± 5.82266e-05 (W 9.34093e-05) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.022099 ± 0.000170587 (W 0.000439674) | 0.02157 ± 0.000280429 (W 0.000209817) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022 ± 6.80686e-05 (W 0.000331842) | 0.022009 ± 7.54983e-05 (W 0.000220613) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.045428 ± 0.000191103 (W 0.000187409) | 0.045949 ± 9.86425e-05 (W 0.000345833) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.045439 ± 0.000186897 (W 0.00028406) | 0.046049 ± 0.000307225 (W 0.000776164) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072647 ± 0.000236996 (W 0.000257158) | 0.072528 ± 7.05006e-05 (W 0.000280879) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.073358 ± 0.000213378 (W 0.000386554) | 0.072448 ± 0.000316439 (W 0.000319769) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.408807 ± 0.000537029 (W 0.00151849) | 0.418097 ± 0.00160936 (W 0.00202459) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.407727 ± 0.00138385 (W 0.00220659) | 0.416466 ± 0.00134986 (W 0.00214524) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.7838 ± 0.00172644 (W 0.00572608) | 2.88337 ± 0.0692968 (W 0.00524167) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.77906 ± 0.0024629 (W 0.00377222) | 2.87255 ± 0.0731946 (W 0.00572705) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00585 ± 5.03322e-05 (W 6.19855e-05) | 0.00531 ± 5.03322e-05 (W 5.26042e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00694 ± 2.82902e-05 (W 6.02594e-05) | 0.00623 ± 2.08167e-05 (W 5.6641e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02048 ± 3.56417e-05 (W 0.00015808) | 0.021679 ± 0.000150766 (W 0.000453508) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.022789 ± 0.000180851 (W 0.000133586) | 0.024519 ± 7.57188e-05 (W 0.000638703) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.043909 ± 0.000241786 (W 0.000237527) | 0.049679 ± 0.000120652 (W 0.00137744) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.054178 ± 0.000190088 (W 0.00168167) | 0.059148 ± 0.00014 (W 0.0015402) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.071858 ± 0.000647246 (W 0.000342579) | 0.097347 ± 0.000939585 (W 0.00315046) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.079728 ± 0.000704486 (W 0.000367214) | 0.107416 ± 0.00212817 (W 0.00183391) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.286021 ± 0.000534821 (W 0.00132168) | 0.431676 ± 0.0021255 (W 0.00459578) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.477315 ± 0.00532113 (W 0.00291731) | 0.465055 ± 0.00266776 (W 0.00301136) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.33813 ± 0.00217937 (W 0.00286568) | 1.93375 ± 0.00148658 (W 0.0470573) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.12735 ± 0.00741801 (W 0.00747863) | 1.99699 ± 0.00921007 (W 0.0417903) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01036 ± 0.000100683 (W 5.66242e-05) | 0.007189 ± 0.000140998 (W 5.25186e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011519 ± 4.33628e-05 (W 5.71428e-05) | 0.00801 ± 7.02377e-05 (W 5.78809e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.043979 ± 0.000366652 (W 0.000145373) | 0.035619 ± 0.000115902 (W 0.00122123) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.046468 ± 0.000383888 (W 0.000190469) | 0.037469 ± 0.000141774 (W 9.15762e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.103717 ± 0.000967178 (W 0.000437981) | 0.102556 ± 6.78994e-05 (W 0.000786515) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.116206 ± 0.00058643 (W 0.00176286) | 0.109257 ± 0.000162287 (W 0.00133676) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.180604 ± 0.00132289 (W 0.00176208) | 0.236093 ± 0.000977224 (W 0.00149442) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.189384 ± 0.00112468 (W 0.00227048) | 0.239403 ± 0.000758431 (W 0.00142486) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.745586 ± 0.00174265 (W 0.00287377) | 2.08729 ± 0.0192015 (W 0.00648853) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.928071 ± 0.00669024 (W 0.00408892) | 2.07158 ± 0.00108519 (W 0.00610976) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.77576 ± 0.008625 (W 0.00488225) | 11.3226 ± 0.0266587 (W 0.0109523) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.49337 ± 0.0187579 (W 0.00813333) | 11.0845 ± 0.0149375 (W 0.0140606) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00766 ± 5.7735e-06 (W 3.31662e-05) | 0.00771 ± 5.50757e-06 (W 2.68179e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00805 ± 4.04145e-05 (W 4.86847e-05) | 0.00798 ± 4.87545e-05 (W 5.71839e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043599 ± 3.55949e-05 (W 0.000119885) | 0.043569 ± 5.5109e-05 (W 0.000809386) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044568 ± 7.10422e-05 (W 0.000143726) | 0.044429 ± 4.04145e-05 (W 0.000119316) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064538 ± 9.07377e-05 (W 0.000159468) | 0.068367 ± 0.0001968 (W 0.000648175) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066867 ± 8.31084e-05 (W 0.000239316) | 0.071408 ± 0.000100683 (W 0.000408499) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.110806 ± 0.000144212 (W 0.000359163) | 0.122836 ± 0.000117189 (W 0.00265312) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116136 ± 1.52753e-05 (W 0.000271421) | 0.128066 ± 0.000453909 (W 0.0014456) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.29393 ± 0.000496669 (W 0.00102482) | 0.360659 ± 0.0024899 (W 0.00556065) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31559 ± 0.000492375 (W 0.00125935) | 0.385418 ± 0.00457525 (W 0.00910246) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.883242 ± 0.00200336 (W 0.00152839) | 1.05275 ± 0.00859844 (W 0.0327053) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.9623 ± 0.0017723 (W 0.00323268) | 1.15673 ± 0.0327187 (W 0.0282185) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 5.7735e-06 (W 1.51658e-05) | 0.00074 ± 1e-05 (W 1.67332e-05) | 0.00072 ± 0 (W 2.88097e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00183 ± 1.1547e-05 (W 3.39116e-05) | 0.00176 ± 6.08276e-06 (W 2.59461e-05) | 0.00149 ± 5.7735e-06 (W 2.40832e-05) | · | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00309 ± 4.04145e-05 (W 2.89689e-05) | 0.00294 ± 1.52753e-05 (W 2.07364e-05) | 0.0024 ± 1.1547e-05 (W 3.56371e-05) | · | 🔴 colmat 1.29× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00436 ± 5.7735e-06 (W 3.11801e-05) | 0.00427 ± 2.13776e-05 (W 3.57771e-05) | 0.00349 ± 5.7735e-06 (W 3.27109e-05) | · | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01026 ± 9.48701e-05 (W 7.77965e-05) | 0.011049 ± 3.55012e-05 (W 0.000612794) | 0.00966 ± 7.40968e-05 (W 4.22646e-05) | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.78 of the difference) | 🔴 colmat 1.06× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.0271 ± 0.000167144 (W 0.000424775) | 0.029809 ± 0.000361985 (W 0.00115971) | 0.032119 ± 0.000198578 (W 0.000139535) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.006659 ± 0.00010065 (W 2.40042e-05) | 0.00588 ± 2.51661e-05 (W 6.14003e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00777 ± 9.65419e-05 (W 3.77001e-05) | 0.006879 ± 2.3388e-05 (W 4.36486e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.021999 ± 0.00015 (W 0.000142889) | 0.022449 ± 3.06649e-05 (W 0.000327321) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.02412 ± 0.000170432 (W 0.000116598) | 0.025339 ± 0.000221157 (W 0.000604213) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.044559 ± 0.000250892 (W 0.000198367) | 0.050079 ± 0.000430082 (W 0.000599942) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.055988 ± 0.000181934 (W 0.0015324) | 0.059388 ± 0.000407717 (W 0.00138352) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.071678 ± 0.000721757 (W 0.000536752) | 0.096627 ± 0.00114736 (W 0.00164177) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.080197 ± 0.000162666 (W 0.000302794) | 0.106577 ± 0.000643454 (W 0.00137522) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.274441 ± 0.00212106 (W 0.00128672) | 0.395448 ± 0.00176704 (W 0.00676229) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.303611 ± 0.000930804 (W 0.00109457) | 0.428306 ± 0.0016505 (W 0.0030359) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.21187 ± 0.00189178 (W 0.00326757) | 1.62817 ± 0.00424097 (W 0.0306002) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.36935 ± 0.00457563 (W 0.00554679) | 1.80379 ± 0.00405471 (W 0.0506351) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009049 ± 6.40859e-05 (W 2.62164e-05) | 0.026429 ± 0.000231589 (W 0.000500304) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.039809 ± 5.85947e-05 (W 4.9972e-05) | 0.111797 ± 0.00116277 (W 0.00130675) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.116356 ± 0.000258283 (W 0.000137318) | 0.222513 ± 0.00101547 (W 0.00151927) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.184834 ± 0.000520032 (W 0.000679681) | 0.331899 ± 0.00272613 (W 0.00197496) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.550942 ± 0.00086 (W 0.00216953) | 1.06116 ± 0.00434424 (W 0.00422378) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.45637 ± 0.0016354 (W 0.0020465) | 3.57232 ± 0.00280346 (W 0.0095407) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0218 ± 0.000826027 (W 2.33495e-05) | 0.040029 ± 0.000411461 (W 0.00059965) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.022569 ± 6.68356e-05 (W 4.94297e-05) | 0.041289 ± 0.000151327 (W 0.000354285) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.068038 ± 0.00191479 (W 0.000387389) | 0.146006 ± 0.00154619 (W 0.000692086) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.072238 ± 0.00257298 (W 0.000282912) | 0.150226 ± 0.000588691 (W 0.00116937) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.166904 ± 0.00039838 (W 0.000902149) | 0.282671 ± 0.00119968 (W 0.00188142) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.196583 ± 0.00022316 (W 0.00106345) | 0.312261 ± 0.000976456 (W 0.00199867) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.277281 ± 0.000589604 (W 0.00134254) | 0.447406 ± 0.00262054 (W 0.0030536) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.336259 ± 0.00347195 (W 0.00165852) | 0.500984 ± 0.00180539 (W 0.00230746) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.876923 ± 0.00231519 (W 0.00176428) | 1.39179 ± 0.00392123 (W 0.00422153) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.19308 ± 0.00297036 (W 0.00467632) | 1.70632 ± 0.00476294 (W 0.0049686) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.50688 ± 0.0103834 (W 0.00685328) | 5.646 ± 0.00886516 (W 0.0205364) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.70947 ± 0.0109755 (W 0.00968629) | 6.57595 ± 0.183488 (W 0.0122282) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039129 ± 2.08167e-05 (W 4.29325e-05) | 0.078228 ± 0.000176163 (W 9.8358e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039588 ± 0.00010724 (W 0.00100331) | 0.078698 ± 9.58662e-05 (W 0.00073464) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145395 ± 0.000896095 (W 0.00026145) | 0.29885 ± 0.000187262 (W 0.00132151) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.149805 ± 0.000236348 (W 0.000248004) | 0.29896 ± 0.000140119 (W 0.000999576) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.348498 ± 0.000575845 (W 0.00098821) | 0.693017 ± 0.00195949 (W 0.00143779) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.349119 ± 0.000680906 (W 0.00126691) | 0.693978 ± 0.00167357 (W 0.00118484) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.612201 ± 0.00220991 (W 0.00186824) | 1.22651 ± 0.00464585 (W 0.00148788) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.611571 ± 0.00368845 (W 0.00231091) | 1.22763 ± 0.00352582 (W 0.00364866) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.53342 ± 0.00259011 (W 0.00560772) | 6.54213 ± 0.00744764 (W 0.00507364) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.52884 ± 0.00570256 (W 0.00688917) | 6.5647 ± 0.023314 (W 0.00647717) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.4689 ± 0.014573 (W 0.0221501) | 28.2416 ± 0.260503 (W 0.0383902) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 11.4736 ± 0.0233817 (W 0.0312886) | 27.6814 ± 0.0259937 (W 0.0281605) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.103196 ± 0.000279518 (W 0.000112291) | 0.114776 ± 0.00103568 (W 0.000115664) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.103747 ± 5.74195e-05 (W 0.00023341) | 0.114197 ± 0.000241102 (W 0.000140973) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.33158 ± 0.0018407 (W 0.00139545) | 0.428787 ± 0.000640523 (W 0.000641901) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33239 ± 0.000514895 (W 0.00116775) | 0.428756 ± 0.000820183 (W 0.00134953) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.696907 ± 0.000334081 (W 0.00200433) | 1.2048 ± 0.0013174 (W 0.00119301) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.701408 ± 0.00195461 (W 0.00145747) | 1.20861 ± 0.00121998 (W 0.00284853) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.22114 ± 0.00497404 (W 0.00262108) | 1.60416 ± 0.00590494 (W 0.0146168) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.22535 ± 0.00418966 (W 0.00300973) | 1.6041 ± 0.00462436 (W 0.017522) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.70487 ± 0.0111907 (W 0.006178) | 8.19926 ± 0.0226109 (W 0.0241063) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.73319 ± 0.00353664 (W 0.00732415) | 8.16083 ± 0.0672899 (W 0.0307233) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 21.0867 ± 0.0230386 (W 0.0178238) | 35.0925 ± 0.179995 (W 0.029154) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 21.2409 ± 0.0694946 (W 0.0467737) | 35.1332 ± 0.0175582 (W 0.0385157) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046879 ± 0.000185023 (W 7.16819e-05) | 0.068347 ± 0.000145878 (W 0.0011257) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047048 ± 0.000250753 (W 0.000135216) | 0.068728 ± 0.000162891 (W 0.000112166) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.129806 ± 0.000546632 (W 0.000241185) | 0.254942 ± 0.000430929 (W 0.000896678) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.130786 ± 0.000600028 (W 0.000932639) | 0.256092 ± 0.000204287 (W 0.000873253) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.269311 ± 0.0016695 (W 0.0013122) | 0.572221 ± 0.00151064 (W 0.00140618) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.270882 ± 0.00116126 (W 0.000769871) | 0.573242 ± 0.000380175 (W 0.00126607) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.449766 ± 0.00241032 (W 0.00143697) | 1.15153 ± 0.000196054 (W 0.00143129) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.452386 ± 0.000283931 (W 0.00231296) | 1.15605 ± 0.001726 (W 0.00149668) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.69915 ± 0.00723528 (W 0.00362966) | 4.15504 ± 0.0816483 (W 0.0680132) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.70097 ± 0.00779544 (W 0.00657698) | 4.16524 ± 0.0784402 (W 0.0633641) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.31766 ± 0.028424 (W 0.0140173) | 14.9907 ± 0.0579573 (W 0.0070074) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.287 ± 0.0289563 (W 0.0197447) | 15.036 ± 0.0651051 (W 0.010497) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00641 ± 8.0829e-05 (W 0.000175836) | 0.009349 ± 4.98029e-05 (W 6.05079e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00639 ± 6.80686e-05 (W 0.000229887) | 0.00932 ± 3.27159e-05 (W 5.12835e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.021229 ± 8.62168e-05 (W 0.00026656) | 0.020889 ± 0.00010583 (W 0.000176761) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.02115 ± 0.000345066 (W 0.000198336) | 0.021489 ± 7.0946e-05 (W 0.000291169) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.044859 ± 7.5831e-05 (W 0.000181423) | 0.045148 ± 0.000283784 (W 0.000388255) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044669 ± 0.000230072 (W 0.000338716) | 0.045398 ± 0.000247857 (W 0.000235317) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072967 ± 0.000328923 (W 0.000656987) | 0.072727 ± 0.000224812 (W 0.000323454) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072628 ± 0.00036461 (W 0.000327465) | 0.073008 ± 0.000234379 (W 0.000369902) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.406517 ± 0.0028429 (W 0.00211191) | 0.414677 ± 0.00160288 (W 0.00164675) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.409247 ± 0.00016563 (W 0.00219174) | 0.416087 ± 0.00307326 (W 0.00226348) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.81834 ± 0.00487148 (W 0.00383767) | 2.81809 ± 0.00313847 (W 0.00511952) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.81469 ± 0.00220152 (W 0.00503726) | 2.8114 ± 0.00403928 (W 0.00618051) | - | · | - | `*` one row has no measurement here |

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
- harness commit: `ddb251afe9280b9e146564889ec8cf325162712d`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `d4226c5d8a9e356c6860db92591ac6fb4b907cde3fb3dbd163ea965f372941cc`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-small-aocl-t4-b --regimes linalg-small,linalg-mid`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T061822Z-p276.2-small-aocl-t4-b/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2810647.491 kHz, median 2967826.0 kHz; max 44 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 8268 sample(s))  **WARNING: run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (1899 sample(s) across 6 cell(s); recorded; run kept).**
</details>

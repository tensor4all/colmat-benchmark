# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T10:05:11.685540Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.65%, worst 1148.59% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 400 of 2136 engine cells exceed 5% and carry `!`; median within-process relative SD 0.95%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00457 ± 0.000114936 (W 3.54993e-05) | 0.0051 ± 1.48436e-05 (W 1.56589e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00565 ± 2.13776e-05 (W 0.000131599) | 0.00486 ± 0.000101489 (W 6.53452e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02063 ± 0.000204158 (W 0.000452719) | 0.029129 ± 0.00146216 (W 0.00142562) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.01997 ± 0.000170177 (W 0.000106683) | 0.028809 ± 0.00303055 (W 0.00304957) | - | 🔵 colmat 1.44× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.060648 ± 0.000905373 (W 0.00202573) | 0.063618 ± 0.00386347 (W 0.00658548) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.059888 ± 0.00104505 (W 0.00107344) | 0.061399 ± 0.00566549 (W 0.0084514) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.130926 ± 0.000664099 (W 0.0039359) | 0.196714 ± 0.0008937 (W 0.00663454) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.094667 ± 0.00129742 (W 0.000846606) | 0.113207 ± 0.00177849 (W 0.0113939) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.287811 ± 0.0023131 (W 0.00193441) | 1.51992 ± 0.00266125 (W 0.0192723) | - | 🔵 colmat 5.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.540573 ± 0.00520833 (W 0.00208202) | 0.647979 ± 0.00961315 (W 0.0295473) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.01207 ± 0.00634375 (W 0.00260638) | 8.79535 ± 0.24432 (W 0.0514266) | - | 🔵 colmat 8.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.24863 ± 0.0181843 (W 0.499867) | 4.84951 ± 0.0796287 (W 0.066016) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00852 ± 9.07377e-05 (W 7.78666e-05) | 0.00602 ± 4.16333e-05 (W 2.50839e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010699 ± 6.00028e-05 (W 0.000146004) | 0.00719 ± 0.00015885 (W 0.000122087) | - | 🔴 colmat 1.49× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.035548 ± 0.00247824 (W 0.000132963) | 0.028799 ± 8.02081e-05 (W 4.20714e-05) | - | 🔴 colmat 1.23× slower than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040409 ± 0.00017673 (W 9.15385e-05) | 0.030869 ± 0.000100167 (W 0.000102127) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.111976 ± 0.00314975 (W 0.000525569) | 0.085297 ± 0.00169816 (W 0.000156279) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.133736 ± 0.0010825 (W 0.00107858) | 0.088657 ± 0.00028332 (W 0.00151693) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.293811 ± 0.00331469 (W 0.00352851) | 0.209384 ± 0.00198094 (W 0.00114928) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.295001 ± 0.00413689 (W 0.00274944) | 0.205773 ± 0.00103266 (W 0.00240949) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.1516 ± 0.0184719 (W 0.0132131) | 2.07506 ± 0.00122962 (W 0.00550792) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.32775 ± 0.00562693 (W 0.0110201) | 1.84376 ± 0.0194858 (W 0.00482008) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.72903 ± 0.0188227 (W 0.0235441) | 12.9078 ± 0.154122 (W 0.165212) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.57904 ± 0.0429442 (W 0.0133185) | 12.7819 ± 0.767083 (W 0.0824547) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00208 ± 3.05505e-05 (W 2.34521e-05) | 0.00268 ± 1.73205e-05 (W 2.50998e-05) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00214 ± 2.51661e-05 (W 3.08221e-05) | 0.00229 ± 8.88819e-05 (W 2.44786e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.007579 ± 0.000259519 (W 5.54635e-05) | 0.019129 ± 6.65833e-05 (W 2.32013e-05) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00755 ± 0.000295691 (W 5.73079e-05) | 0.01133 ± 0.000733585 (W 2.91256e-05) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017959 ± 7.97517e-05 (W 0.000131656) | 0.039799 ± 0.00217939 (W 0.00176861) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017959 ± 8.83195e-05 (W 5.4012e-05) | 0.029909 ± 0.00456073 (W 0.0019431) | - | 🔵 colmat 1.67× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.030109 ± 0.00037272 (W 0.000237237) | 0.074568 ± 0.00342408 (W 0.00526425) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.038699 ± 0.000171553 (W 0.000322179) | 0.065918 ± 0.00574773 (W 0.00399598) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.121546 ± 0.00129438 (W 0.00109114) | 0.414197 ± 0.0385232 (W 0.0561776) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.160055 ± 0.00127189 (W 0.000815181) | 0.281461 ± 0.0104652 (W 0.0168798) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.534083 ± 0.00137982 (W 0.00234082) | 1.58853 ± 0.0332327 (W 0.049897) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.626111 ± 0.016296 (W 0.00177023) | 1.84594 ± 0.0153472 (W 0.0192096) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 1e-05 (W 2.07364e-05) | 0.00045 ± 1e-05 (W 1.67332e-05) | 0.00063 ± 0 (W 1.94936e-05) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00121 ± 2.08167e-05 (W 3.64692e-05) | 0.00104 ± 3.60555e-05 (W 0.000109681) | 0.0012 ± 5.7735e-06 (W 3.04959e-05) | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.65 of the difference) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0021 ± 1.52753e-05 (W 4.43847e-05) | 0.00187 ± 4.3589e-05 (W 1.78885e-05) | 0.00179 ± 5.7735e-06 (W 1.87083e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.003159 ± 5.02693e-05 (W 6.46313e-05) | 0.00286 ± 5.08953e-05 (W 5.91608e-05) | 0.00244 ± 0 (W 2.39625e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.29× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.007489 ± 6.56531e-05 (W 3.8682e-05) | 0.00765 ± 5.50757e-05 (W 4.40591e-05) | 0.00538 ± 5.7735e-07 (W 2.70037e-05) | · | 🔴 colmat 1.39× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02155 ± 0.000506873 (W 0.000329336) | 0.02422 ± 0.00140807 (W 0.000278477) | 0.01966 ± 0.000487887 (W 0.00015976) | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.99 of the difference) | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0047 ± 4.6188e-05 (W 4.88487e-05) | 0.005719 ± 9.43416e-05 (W 3.64993e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0065 ± 1.58219e-05 (W 6.03755e-05) | 0.005539 ± 4.7085e-05 (W 5.55176e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01708 ± 0.00030287 (W 0.000214836) | 0.027969 ± 0.000796411 (W 0.00238574) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02099 ± 1.51767e-05 (W 0.000119332) | 0.02394 ± 0.00414442 (W 0.000979128) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.052848 ± 0.0029887 (W 0.00249751) | 0.069858 ± 0.00581038 (W 0.00591771) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.064988 ± 0.00142755 (W 0.00171358) | 0.060448 ± 0.00228596 (W 0.00476719) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.089847 ± 0.00157766 (W 0.00152282) | 0.161835 ± 0.00546486 (W 0.00592107) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.092727 ± 0.00227572 (W 0.00115486) | 0.121047 ± 0.00430365 (W 0.011805) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.274151 ± 0.000871795 (W 0.0014259) | 1.12507 ± 0.031044 (W 0.0171312) | - | 🔵 colmat 4.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.33335 ± 0.00168966 (W 0.00131428) | 0.582841 ± 0.0135616 (W 0.0301246) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.944331 ± 0.00185028 (W 0.00730887) | 7.20461 ± 0.0634251 (W 0.159369) | - | 🔵 colmat 7.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.2363 ± 0.108055 (W 0.139348) | 4.52132 ± 0.0415813 (W 0.0454622) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01279 ± 3.21455e-05 (W 5.78904e-05) | 0.053218 ± 0.002693 (W 0.00135484) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.034949 ± 0.000262107 (W 0.000283075) | 0.285581 ± 0.0634109 (W 0.0047736) | - | 🔵 colmat 8.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.070327 ± 0.00036105 (W 0.000187761) | 0.574412 ± 0.00330035 (W 0.00697765) | - | 🔵 colmat 8.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.132465 ± 0.00151808 (W 0.00063806) | 0.915052 ± 0.00627046 (W 0.00595707) | - | 🔵 colmat 6.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.530864 ± 0.0057989 (W 0.00234058) | 3.33843 ± 0.054388 (W 0.0577313) | - | 🔵 colmat 6.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.59824 ± 0.00334663 (W 0.00724679) | 16.0619 ± 0.296612 (W 1.15275) | - | 🔵 colmat 10.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.020569 ± 8e-05 (W 0.000128064) | 0.062208 ± 0.000744849 (W 0.00175648) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01377 ± 3.78594e-05 (W 7.03513e-05) | 0.056328 ± 0.00140627 (W 0.00178162) | - | 🔵 colmat 4.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.069078 ± 0.000497745 (W 0.00132978) | 0.32531 ± 0.00489062 (W 0.00678063) | - | 🔵 colmat 4.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.058309 ± 0.000417804 (W 0.000382966) | 0.279581 ± 0.00804349 (W 0.00327869) | - | 🔵 colmat 4.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.147735 ± 0.00148176 (W 0.00175461) | 0.693488 ± 0.00267001 (W 0.00723411) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.148375 ± 0.00223377 (W 0.0013774) | 0.615431 ± 0.0126057 (W 0.00543945) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.257612 ± 0.0019794 (W 0.00251164) | 1.06988 ± 0.0231885 (W 0.0192344) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.276141 ± 0.00173865 (W 0.00198617) | 0.93237 ± 0.0350744 (W 0.00830613) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.665938 ± 0.0040373 (W 0.00432346) | 3.77566 ± 0.190197 (W 0.599415) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 1.08807 ± 0.0111261 (W 0.00484754) | 2.76038 ± 0.194461 (W 0.0308589) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.33151 ± 0.0389441 (W 0.0257887) | 18.7387 ± 0.215929 (W 0.197737) | - | 🔵 colmat 8.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.69883 ± 0.0424806 (W 0.0155594) | 10.9479 ± 0.357948 (W 1.47107) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039598 ± 0.000142479 (W 6.6882e-05) | 0.093077 ± 0.000485421 (W 0.000801361) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040049 ± 7.08543e-05 (W 8.07787e-05) | 0.093247 ± 0.000385327 (W 0.000704074) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.143845 ± 0.000627721 (W 0.000302688) | 0.344419 ± 0.00075527 (W 0.000881874) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144626 ± 0.000457832 (W 0.000179341) | 0.345029 ± 0.000392883 (W 0.00129108) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.427986 ± 0.128632 (W 0.00292723) | 0.787735 ± 0.00208721 (W 0.00102475) | - | 🔵 colmat 1.84× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n96/b1 [api-inclusive]` | 0.428007 ± 0.000755743 (W 0.00357502) | 0.784505 ± 0.00406557 (W 0.00158722) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.0322 ± 0.00251442 (W 0.00256763) | 1.45999 ± 0.00277394 (W 0.00532412) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.02661 ± 0.00570403 (W 0.00428317) | 1.45704 ± 0.00216405 (W 0.00560145) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.63535 ± 0.363051 (W 0.0049835) | 7.90198 ± 0.081566 (W 0.069143) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 3.64829 ± 0.124406 (W 0.0153117) | 7.94335 ± 0.0462208 (W 0.0970136) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 14.3656 ± 0.778906 (W 0.0192046) | 33.4894 ± 0.229627 (W 0.821403) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 14.6947 ± 0.828104 (W 0.620481) | 34.2197 ± 0.601674 (W 0.989807) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104507 ± 0.000264575 (W 0.000120487) | 0.121327 ± 0.000173205 (W 0.00110873) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104527 ± 0.00498773 (W 6.88135e-05) | 0.121146 ± 0.00696574 (W 0.00116484) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.407567 ± 0.0279385 (W 0.00307892) | 0.62945 ± 0.0162033 (W 0.00464557) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.407897 ± 0.000892827 (W 0.0204372) | 0.62751 ± 0.014432 (W 0.00477062) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.901012 ± 0.0514911 (W 0.00384344) | 1.5185 ± 0.0386447 (W 0.235395) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 0.895051 ± 0.635747 (W 0.00313124) | 1.57116 ± 7.05342 (W 8.06189) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.75796 ± 0.00632892 (W 0.00461528) | 2.10024 ± 0.00731916 (W 0.0265458) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.77053 ± 0.00559816 (W 0.00515588) | 2.1534 ± 0.0445117 (W 0.0714905) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.2969 ± 0.0186609 (W 0.0470531) | 10.4858 ± 0.0904923 (W 0.216874) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.34032 ± 0.0208373 (W 0.0862314) | 10.5018 ± 0.0797245 (W 0.0722955) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.6102 ± 0.137997 (W 0.290763) | 44.2828 ± 1.42921 (W 1.01329) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 23.729 ± 0.427321 (W 0.582449) | 45.0205 ± 0.316527 (W 0.83741) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.049859 ± 0.00332515 (W 0.000224974) | 0.074488 ± 0.000306149 (W 0.000699068) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n32/b1 [api-inclusive]` | 0.050129 ± 0.00063682 (W 0.000599899) | 0.075197 ± 0.000156462 (W 0.000116311) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.138116 ± 0.0105247 (W 0.001388) | 0.33009 ± 0.00159809 (W 0.00144907) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1 [api-inclusive]` | 0.151465 ± 0.0129466 (W 0.00384684) | 0.331779 ± 0.000448929 (W 0.00173971) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 0.276402 ± 0.000839839 (W 0.00171558) | 0.814184 ± 0.00306165 (W 0.00386236) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.279011 ± 0.00157738 (W 0.00225525) | 0.815924 ± 0.00187128 (W 0.00331356) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.502664 ± 0.00476742 (W 0.00193981) | 1.53964 ± 0.00885653 (W 0.0083057) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.506174 ± 0.00302535 (W 0.00243156) | 1.55544 ± 0.00628522 (W 0.146901) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.94875 ± 0.00882445 (W 0.080599) | 5.17638 ± 0.190709 (W 0.137574) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 1.95409 ± 0.0274216 (W 0.0753707) | 5.0843 ± 0.105777 (W 0.132806) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 7.06559 ± 0.494604 (W 0.85193) | 19.3927 ± 0.557297 (W 0.112663) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 6.91374 ± 0.0552962 (W 0.0102111) | 19.5808 ± 0.197841 (W 0.296996) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.278711 ± 0.00786104 (W 0.000770387) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 1.54561 ± 0.00104456 (W 0.00427394) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.6744 ± 0.0133162 (W 0.00544214) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 6.16152 ± 0.0174962 (W 0.0212164) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 28.5644 ± 0.0696529 (W 0.73043) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 173.209 ± 0.651697 (W 1.27034) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00967 ± 0.00053454 (W 0.000786515) | 0.00491 ± 5.47449e-05 (W 0.000381007) | - | 🔴 colmat 1.97× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00739 ± 0.000188237 (W 0.000217861) | 0.004809 ± 0.000424649 (W 0.000439545) | - | 🔴 colmat 1.54× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.016229 ± 0.000285675 (W 0.000416949) | 0.021189 ± 0.000522609 (W 0.00419478) | - | 🔵 colmat 1.31× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01752 ± 0.000307225 (W 0.00034484) | 0.019399 ± 0.00246033 (W 0.00303193) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.028079 ± 0.000210792 (W 0.000502909) | 0.061199 ± 0.0025147 (W 0.00383452) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.027839 ± 0.000161967 (W 0.000642533) | 0.062138 ± 0.00362842 (W 0.00389289) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.039489 ± 0.000366788 (W 0.000585992) | 0.092277 ± 0.00447514 (W 0.00497602) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.040209 ± 8.56174e-05 (W 0.000498927) | 0.098757 ± 0.00515632 (W 0.00561139) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.131886 ± 0.00231321 (W 0.00150128) | 0.513334 ± 0.0432135 (W 0.336607) | - | 🔵 colmat 3.89× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.132836 ± 0.00140151 (W 0.00194846) | 0.485944 ± 0.0296544 (W 0.0282006) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.665249 ± 0.00925558 (W 0.00477115) | 1.68315 ± 0.0429654 (W 0.0521363) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.666769 ± 0.0128715 (W 0.00785283) | 1.65646 ± 0.0238682 (W 0.0795135) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00354 ± 2e-05 (W 6.60167e-05) | 0.003959 ± 5.16753e-05 (W 2.72066e-05) | 0.00286 ± 3.78594e-05 (W 3.58636e-05) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00453 ± 0.000113578 (W 7.89303e-05) | 0.00484 ± 0.000135758 (W 0.000107225) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014019 ± 0.000226053 (W 0.000215136) | 0.019079 ± 0.00280792 (W 0.00231628) | 0.018199 ± 6.29312e-05 (W 4.55555e-05) | · | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01627 ± 0.000151681 (W 9.67538e-05) | 0.022719 ± 0.000504612 (W 0.00307423) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.037079 ± 0.000443058 (W 0.000355487) | 0.047199 ± 0.0040343 (W 0.00441066) | 0.045059 ± 0.000427329 (W 0.000135171) | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.78 of the difference) | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.054458 ± 0.000111505 (W 0.00199312) | 0.062658 ± 0.00711641 (W 0.0251177) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.071918 ± 0.00070812 (W 0.00068772) | 0.097857 ± 0.00342881 (W 0.012503) | 0.081858 ± 0.000331029 (W 0.000325967) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.085738 ± 0.000753014 (W 0.000985998) | 0.112546 ± 0.0147319 (W 0.0126269) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.254762 ± 0.000815741 (W 0.00258123) | 0.546252 ± 0.0318035 (W 0.0382664) | 0.332919 ± 0.0127478 (W 0.00703917) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.489893 ± 0.00420107 (W 0.00309101) | 0.586512 ± 0.00250272 (W 0.0278854) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.93262 ± 0.00246375 (W 0.00492414) | 2.59819 ± 0.0174851 (W 0.0606743) | 1.24018 ± 0.00741559 (W 0.00476754) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.87032 ± 0.0432673 (W 0.0075681) | 2.86955 ± 0.0488506 (W 0.0681553) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00871 ± 0.00167359 (W 4.05857e-05) | 0.00602 ± 3.60555e-05 (W 2.35627e-05) | 0.023029 ± 0.000247588 (W 0.000183494) | · | 🔵 colmat 2.64× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0097 ± 0.000142945 (W 5.81395e-05) | 0.007179 ± 7.75263e-05 (W 0.000111077) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.035239 ± 0.000614842 (W 7.66812e-05) | 0.028969 ± 0.000387427 (W 4.219e-05) | 0.155515 ± 0.000691954 (W 0.000693861) | 🔴 colmat 1.22× slower than `faer` | 🔵 colmat 4.41× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036878 ± 0.000147751 (W 0.0001303) | 0.030589 ± 9.64365e-05 (W 6.08046e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.110146 ± 0.00312055 (W 0.00118657) | 0.085937 ± 0.000524567 (W 9.65205e-05) | 0.502914 ± 0.00142205 (W 0.00152334) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 4.57× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.125916 ± 0.00110437 (W 0.00173815) | 0.087568 ± 0.000435259 (W 0.00153552) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.274412 ± 0.0030185 (W 0.00276004) | 0.203333 ± 0.000406174 (W 0.00101321) | 1.18342 ± 0.000500901 (W 0.0013956) | 🔴 colmat 1.35× slower than `faer` | 🔵 colmat 4.31× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.275851 ± 0.00145473 (W 0.00308159) | 0.191044 ± 0.000593043 (W 0.00165272) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.07684 ± 0.0189294 (W 0.00689782) | 1.8797 ± 0.00614993 (W 0.00598312) | 10.1795 ± 0.0177196 (W 0.0144624) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 9.45× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.25093 ± 0.0145121 (W 0.0140189) | 1.74391 ± 0.00774269 (W 0.0059721) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.5512 ± 0.0381559 (W 0.0195058) | 10.9939 ± 0.0749454 (W 0.166011) | 287.744 ± 10.8349 (W 4.37147) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 81.03× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.39874 ± 0.199945 (W 0.052791) | 10.5256 ± 0.0840223 (W 0.11314) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00162 ± 9.41293e-05 (W 1.82538e-05) | 0.00174 ± 0.000112694 (W 2.36897e-05) | 0.00169 ± 0.000268514 (W 3.56371e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00209 ± 2.08167e-05 (W 5.28507e-05) | 0.00225 ± 9.81495e-05 (W 0.000132023) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00622 ± 2.46374e-05 (W 2.90207e-05) | 0.0089 ± 1.1547e-05 (W 3.15167e-05) | 0.00847 ± 0.000400375 (W 0.000142633) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00756 ± 6.39296e-05 (W 5.59839e-05) | 0.00983 ± 3.56417e-05 (W 2.58128e-05) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.014949 ± 0.000419119 (W 7.84175e-05) | 0.028359 ± 0.00249682 (W 0.00166239) | 0.016759 ± 0.000157162 (W 5.59401e-05) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01753 ± 7.57188e-05 (W 6.81564e-05) | 0.030779 ± 0.00144991 (W 0.00191253) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.027689 ± 0.000519798 (W 0.000271647) | 0.045968 ± 0.00373948 (W 0.00400156) | 0.230703 ± 0.240049 (W 0.396692) | 🔵 colmat 1.66× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034669 ± 0.000122882 (W 0.00038304) | 0.057359 ± 0.0027788 (W 0.00603796) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.096147 ± 0.000666658 (W 0.000705939) | 0.183255 ± 0.00423843 (W 0.0126883) | 0.098277 ± 0.00222624 (W 0.0019823) | 🔵 colmat 1.91× faster than `faer` | · |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.140346 ± 0.00174383 (W 0.00162096) | 0.222343 ± 0.00850061 (W 0.018109) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.323979 ± 0.00230148 (W 0.00184048) | 0.899332 ± 0.0542212 (W 0.0168302) | 0.363249 ± 0.00174766 (W 0.00250188) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.514353 ± 0.00283688 (W 0.00295449) | 1.09335 ± 0.011187 (W 0.0156898) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00059 ± 5.7735e-06 (W 9.95992e-05) | 0.0005 ± 1e-05 (W 1.67332e-05) | 0.00053 ± 1.1547e-05 (W 1.64317e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00139 ± 2.51661e-05 (W 2.16795e-05) | 0.00123 ± 5.7735e-07 (W 1.87136e-05) | 0.00097 ± 1.52753e-05 (W 2.16795e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.43× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00238 ± 3.78594e-05 (W 6.34035e-05) | 0.00218 ± 1.52753e-05 (W 2.54598e-05) | 0.00144 ± 1e-05 (W 1.92354e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.65× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00353 ± 1.1547e-05 (W 2.77525e-05) | 0.00331 ± 1.1547e-05 (W 5.49545e-05) | 0.00197 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.79× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.009099 ± 8.90524e-05 (W 0.000138251) | 0.00829 ± 2.51661e-05 (W 6.05987e-05) | 0.00451 ± 2.3094e-05 (W 1.93442e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.02× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.027179 ± 0.000721919 (W 0.000405068) | 0.029089 ± 0.000547205 (W 0.000444659) | 0.018849 ± 0.000299962 (W 0.000312615) | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.72 of the difference) | 🔴 colmat 1.44× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004169 ± 3.76431e-05 (W 4.54555e-05) | 0.004269 ± 3.61985e-05 (W 3.35738e-05) | 0.00321 ± 1.1547e-05 (W 5.09902e-05) | · | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005299 ± 5.54106e-05 (W 3.35142e-05) | 0.00525 ± 2.02567e-05 (W 6.49015e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01506 ± 0.000131341 (W 0.000136515) | 0.020119 ± 0.00234194 (W 0.00232517) | 0.017489 ± 0.000241937 (W 5.26051e-05) | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.89 of the difference) | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017079 ± 0.000113006 (W 0.000101051) | 0.021889 ± 0.000493231 (W 0.00333208) | - | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.039109 ± 0.00138627 (W 0.000598366) | 0.047239 ± 0.00518855 (W 0.00438007) | 0.042078 ± 0.000288543 (W 0.000876036) | · | 🔵 colmat 1.08× faster than `lapack-aocl` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.057128 ± 0.00285162 (W 0.00221994) | 0.054319 ± 0.00594983 (W 0.00621274) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.070058 ± 0.000424539 (W 0.000644276) | 0.080587 ± 0.00472734 (W 0.0086212) | 0.069918 ± 0.00050362 (W 0.000282792) | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.89 of the difference) | · | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.084528 ± 0.0013428 (W 0.00056593) | 0.102127 ± 0.00151433 (W 0.0133006) | - | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.227963 ± 0.00461242 (W 0.00206964) | 0.457665 ± 0.0374455 (W 0.0378006) | 0.289071 ± 0.00310397 (W 0.00529757) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.301401 ± 0.00273222 (W 0.00212228) | 0.502174 ± 0.00441927 (W 0.015578) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.767016 ± 0.00353062 (W 0.00293113) | 2.18883 ± 0.0338738 (W 0.0598274) | 0.853184 ± 0.00392347 (W 0.00680302) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.11294 ± 0.00424943 (W 0.00522636) | 2.60563 ± 0.262168 (W 0.0821838) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00573 ± 2.51661e-05 (W 3.54006e-05) | 0.046749 ± 0.00191427 (W 0.00198384) | 0.00476 ± 1.1547e-05 (W 2.8464e-05) | 🔵 colmat 8.16× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02062 ± 0.000118027 (W 4.28859e-05) | 0.246812 ± 0.0662409 (W 0.00612119) | 0.024969 ± 0.00022643 (W 7.85252e-05) | 🔵 colmat 11.97× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n96/b1` | 0.051878 ± 8.93141e-05 (W 8.87485e-05) | 0.503334 ± 0.00353738 (W 0.00530874) | 0.077737 ± 0.000807626 (W 0.000765714) | 🔵 colmat 9.70× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.108057 ± 0.00037863 (W 0.000904404) | 0.703808 ± 0.010245 (W 0.00711465) | 0.167274 ± 0.00322493 (W 0.00342595) | 🔵 colmat 6.51× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.466615 ± 0.000815864 (W 0.00320809) | 2.10008 ± 0.0330819 (W 0.0185684) | 0.508784 ± 0.00386365 (W 0.00583136) | 🔵 colmat 4.50× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 1.41236 ± 0.00374954 (W 0.00368493) | 5.89127 ± 0.245883 (W 0.262663) | 1.90794 ± 0.00315577 (W 0.0098182) | 🔵 colmat 4.17× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01132 ± 4.51331e-05 (W 5.38451e-05) | 0.057798 ± 0.000492172 (W 0.00115861) | 0.01137 ± 3.05505e-05 (W 2.52428e-05) | 🔵 colmat 5.11× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012729 ± 5.50485e-05 (W 7.79378e-05) | 0.056568 ± 0.000861656 (W 0.0017859) | - | 🔵 colmat 4.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.049978 ± 0.00057714 (W 0.000393218) | 0.278592 ± 0.0443738 (W 0.00471585) | 0.130296 ± 0.00310566 (W 0.00786415) | 🔵 colmat 5.57× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.057158 ± 0.000390171 (W 0.000403169) | 0.281121 ± 0.0089924 (W 0.00409736) | - | 🔵 colmat 4.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.107357 ± 0.00488863 (W 0.000545896) | 0.582012 ± 0.0154731 (W 0.00818903) | 0.256302 ± 0.00103254 (W 0.00979694) | 🔵 colmat 5.42× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.148895 ± 0.00263414 (W 0.00101787) | 0.62034 ± 0.018343 (W 0.00940857) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.190704 ± 0.000145258 (W 0.00114045) | 0.874893 ± 0.0334829 (W 0.0130096) | 0.518064 ± 0.00243336 (W 0.00773571) | 🔵 colmat 4.59× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.276552 ± 0.000794267 (W 0.00166105) | 0.96166 ± 0.110025 (W 0.233209) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.613281 ± 0.0069935 (W 0.00259792) | 2.59945 ± 0.0236415 (W 0.0266932) | 2.56645 ± 0.0661534 (W 0.205181) | 🔵 colmat 4.24× faster than `faer` | 🔵 colmat 4.18× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.03097 ± 0.0142994 (W 0.00482078) | 2.9624 ± 0.181509 (W 0.0322136) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.95914 ± 0.00264109 (W 0.0163489) | 9.00177 ± 0.115624 (W 0.818325) | 16.8485 ± 0.24902 (W 0.161625) | 🔵 colmat 4.59× faster than `faer` | 🔵 colmat 8.60× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.68734 ± 0.0583163 (W 0.576066) | 9.25857 ± 0.109839 (W 0.290975) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039729 ± 0.000149366 (W 0.000134023) | 0.094557 ± 0.000285365 (W 0.000165136) | 0.079728 ± 4.50925e-05 (W 6.22599e-05) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040209 ± 0.000317857 (W 9.2012e-05) | 0.094757 ± 0.000537246 (W 0.000138275) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146556 ± 0.00124213 (W 0.000782184) | 0.355789 ± 0.00186761 (W 0.00349635) | 0.144275 ± 0.000457712 (W 0.000960641) | 🔵 colmat 2.43× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146955 ± 0.000428991 (W 0.000157052) | 0.357109 ± 0.00149078 (W 0.00139355) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.435296 ± 0.00101054 (W 0.00268977) | 0.796885 ± 0.00216308 (W 0.00156121) | 0.348749 ± 0.00124203 (W 0.00124063) | 🔵 colmat 1.83× faster than `faer` | 🔴 colmat 1.25× slower than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.434366 ± 0.00255781 (W 0.00210165) | 0.786725 ± 0.00131489 (W 0.00191016) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.0265 ± 0.00776137 (W 0.00338363) | 1.41728 ± 0.00480592 (W 0.0173561) | 0.719217 ± 0.00309749 (W 0.00160749) | 🔵 colmat 1.38× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.02165 ± 0.00934065 (W 0.00344106) | 1.42184 ± 0.00723039 (W 0.00910103) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.6053 ± 0.0202275 (W 0.013284) | 7.82814 ± 0.134583 (W 0.0348164) | 3.94312 ± 0.0196567 (W 0.0074166) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.6 ± 0.121579 (W 0.0924282) | 7.87689 ± 0.0349573 (W 0.0444977) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 12.979 ± 0.075239 (W 0.107297) | 31.5677 ± 0.0917028 (W 1.22521) | 30.9095 ± 0.310227 (W 0.185321) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 13.1022 ± 0.308706 (W 0.827797) | 31.9587 ± 0.225541 (W 0.813381) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.105737 ± 0.00031477 (W 0.000164594) | 0.122816 ± 0.000511175 (W 0.000228213) | 0.112727 ± 0.00013956 (W 0.00122862) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.106127 ± 0.000298714 (W 0.000159042) | 0.123156 ± 0.000215174 (W 0.00085865) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.410217 ± 0.00532318 (W 0.0141587) | 0.658549 ± 0.00452106 (W 0.00395245) | 0.791135 ± 0.0136386 (W 0.0130511) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.409347 ± 0.0130449 (W 0.00315041) | 0.657309 ± 0.0162734 (W 0.00202188) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.901322 ± 0.0382468 (W 0.00204274) | 1.50816 ± 5.84631 (W 0.00530471) | 1.32396 ± 1.36016 (W 0.0130129) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 0.908151 ± 0.0239346 (W 0.00414523) | 1.51205 ± 0.0544187 (W 0.00737515) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.74766 ± 0.00219668 (W 0.00535889) | 2.09718 ± 0.056124 (W 0.0586962) | 2.124 ± 0.0179943 (W 0.0679638) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.75528 ± 0.00214888 (W 0.014168) | 2.10065 ± 0.00620946 (W 0.0684541) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.24287 ± 0.0106484 (W 0.455744) | 10.3605 ± 0.0435174 (W 0.0873132) | 8.65098 ± 0.14702 (W 0.479395) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 6.24966 ± 0.0134612 (W 0.0214873) | 10.6282 ± 0.124819 (W 0.0805481) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 21.708 ± 0.103043 (W 0.742393) | 42.0763 ± 0.550466 (W 0.796124) | 55.8109 ± 1.35361 (W 0.45494) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 21.91 ± 0.169388 (W 1.13743) | 43.0623 ± 0.414159 (W 1.43842) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.049779 ± 0.000389898 (W 0.000247245) | 0.075088 ± 0.000395095 (W 0.000141793) | 0.072858 ± 0.000275015 (W 0.000771536) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.049778 ± 0.000376418 (W 0.000499204) | 0.075398 ± 0.00022053 (W 0.000565639) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.136516 ± 0.00914831 (W 0.00291932) | 0.330279 ± 0.152867 (W 0.00265895) | 0.776116 ± 0.00220298 (W 0.00845815) | · | 🔵 colmat 5.69× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n64/b1 [api-inclusive]` | 0.148765 ± 0.00478774 (W 0.00390096) | 0.332509 ± 0.000140607 (W 0.00239193) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 0.276262 ± 0.00122327 (W 0.00162853) | 0.810595 ± 0.00287855 (W 0.00264028) | 0.664319 ± 0.00520925 (W 0.013525) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.279401 ± 0.00220944 (W 0.00268661) | 0.813215 ± 0.00375781 (W 0.00129241) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.507543 ± 0.0038686 (W 0.00227159) | 1.5377 ± 0.00444864 (W 0.00721748) | 1.16937 ± 0.00305389 (W 0.0190663) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.503413 ± 0.0085705 (W 0.00164506) | 1.55326 ± 0.00987298 (W 0.00687988) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.98549 ± 0.216114 (W 0.230881) | 4.96298 ± 0.0966564 (W 0.178433) | 5.59641 ± 0.019101 (W 0.0125527) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n256/b1 [api-inclusive]` | 1.88193 ± 3.50578 (W 0.00568794) | 4.97357 ± 0.0351813 (W 0.158296) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 6.59423 ± 0.0677555 (W 0.0530995) | 18.5246 ± 0.167854 (W 0.150418) | 29.8482 ± 1.15755 (W 0.832722) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 4.53× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 6.6066 ± 0.145543 (W 0.660228) | 18.99 ± 0.224446 (W 0.218937) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.30428 ± 0.00304556 (W 0.00132651) | - | 0.201763 ± 0.000460551 (W 0.00085361) | - | 🔴 colmat 1.51× slower than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 1.52798 ± 0.0519128 (W 0.00366811) | - | 0.918301 ± 0.00202969 (W 0.00283043) | - | 🔴 colmat 1.66× slower than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `eig/n96/b1` | 3.45999 ± 0.405189 (W 0.00564426) | - | 4.07555 ± 0.00683364 (W 0.00606869) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 6.02833 ± 0.0302013 (W 0.0120085) | - | 7.83053 ± 0.0315288 (W 0.0101679) | - | 🔵 colmat 1.30× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 28.5784 ± 0.117635 (W 1.19832) | - | 28.4893 ± 0.09486 (W 0.0396165) | - | · | `*` one row has no measurement here |
| `eig/n512/b1` | 167.681 ± 0.172881 (W 1.19653) | - | 350.14 ± 3.70927 (W 3.10753) | - | 🔵 colmat 2.09× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00677 ± 0.000234379 (W 0.00010015) | 0.004919 ± 0.000321248 (W 0.00067047) | 0.01437 ± 3.751e-05 (W 8.08412e-05) | 🔴 colmat 1.38× slower than `faer` | 🔵 colmat 2.12× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00696 ± 0.000253785 (W 0.000274354) | 0.0047 ± 0.000276298 (W 0.000300333) | 0.00667 ± 2.12211e-05 (W 1.66493e-05) | 🔴 colmat 1.48× slower than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.014309 ± 0.000141905 (W 0.000251478) | 0.02212 ± 0.00136502 (W 0.00343323) | 0.048818 ± 0.000788404 (W 0.00249822) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01418 ± 5.03322e-05 (W 0.000383324) | 0.019149 ± 0.000844279 (W 0.00323767) | 0.104897 ± 0.000877515 (W 0.00238855) | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 7.40× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.023589 ± 0.000272213 (W 0.000213588) | 0.061328 ± 0.00209841 (W 0.00336115) | 0.059978 ± 0.00126461 (W 0.00660011) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.023669 ± 0.000232451 (W 0.000237866) | 0.062258 ± 0.00142935 (W 0.00262244) | 0.180424 ± 0.00216796 (W 0.00507431) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 7.62× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.033019 ± 0.000365103 (W 0.000779218) | 0.093457 ± 0.00766919 (W 0.00801376) | 0.186285 ± 0.0022115 (W 0.00334336) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 5.64× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.033238 ± 0.000355542 (W 0.000645833) | 0.097617 ± 0.0018071 (W 0.00685631) | 0.349609 ± 0.00272747 (W 0.00643799) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 10.52× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.127746 ± 0.0333653 (W 0.00140851) | 0.470296 ± 0.0209669 (W 0.0278858) | 0.890331 ± 0.000444643 (W 0.00416266) | 🔵 colmat 3.68× faster than `faer` | 🔵 colmat 6.97× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.128186 ± 0.00186443 (W 0.001798) | 0.447586 ± 0.0267964 (W 0.0477406) | 2.03859 ± 0.0145933 (W 0.015803) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 15.90× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.666979 ± 0.0108077 (W 0.00349642) | 1.54622 ± 0.00930697 (W 0.0641896) | 7.16169 ± 0.0755993 (W 0.0875817) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 10.74× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.66499 ± 0.0051188 (W 0.0171684) | 1.59062 ± 0.019269 (W 0.0569864) | 14.8026 ± 0.0219785 (W 0.122135) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 22.26× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00866 ± 9.65764e-05 (W 4.24417e-05) | 0.00719 ± 2.51661e-05 (W 4.13787e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010249 ± 9.0185e-05 (W 5.72556e-05) | 0.007759 ± 3.00056e-05 (W 8.11739e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.053569 ± 0.000482221 (W 0.000738202) | 0.032669 ± 0.000335311 (W 0.000112827) | - | 🔴 colmat 1.64× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.051819 ± 0.00018523 (W 0.00046218) | 0.032109 ± 1.52753e-05 (W 9.91464e-05) | - | 🔴 colmat 1.61× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.118466 ± 0.00207594 (W 0.00193859) | 0.083937 ± 0.0098899 (W 0.0080956) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.143015 ± 0.00084376 (W 0.00135056) | 0.086918 ± 0.0111988 (W 0.014502) | - | 🔴 colmat 1.65× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.214663 ± 0.00185499 (W 0.0017914) | 0.380288 ± 0.00378453 (W 0.00697734) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.266801 ± 0.00171797 (W 0.0015677) | 0.220423 ± 0.0104878 (W 0.0375652) | - | 🔴 colmat 1.21× slower than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.593091 ± 0.012927 (W 0.00426751) | 2.78948 ± 0.00635186 (W 0.0260225) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.06819 ± 0.0163727 (W 0.0665335) | 1.3394 ± 0.0191036 (W 0.0426174) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.99432 ± 0.00551906 (W 0.00574085) | 9.7418 ± 0.223859 (W 0.540287) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.94185 ± 0.0430589 (W 0.012094) | 5.9041 ± 0.224396 (W 0.0701744) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.012129 ± 0.00011185 (W 9.79913e-05) | 0.0093 ± 0.000110002 (W 3.14213e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01509 ± 0.000448163 (W 0.000140001) | 0.01043 ± 0.000104083 (W 5.9576e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.069127 ± 0.000871252 (W 0.000567227) | 0.056618 ± 6.1101e-05 (W 0.001006) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077557 ± 0.000269203 (W 0.000654055) | 0.060518 ± 0.000247857 (W 0.00025501) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.239572 ± 0.00364647 (W 0.0019348) | 0.171305 ± 0.000603117 (W 0.00211557) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.269482 ± 0.00372779 (W 0.00192088) | 0.175864 ± 0.00107392 (W 0.000890224) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.481335 ± 0.00487658 (W 0.00709796) | 0.519073 ± 0.00254092 (W 0.00388538) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.468096 ± 0.00429852 (W 0.00421749) | 0.508444 ± 0.00622885 (W 0.00655587) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.58878 ± 0.00620944 (W 0.00509586) | 4.2328 ± 0.0447578 (W 0.00795719) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.95056 ± 0.0194055 (W 0.0141708) | 4.12802 ± 0.0250558 (W 0.00549949) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.40475 ± 0.0375562 (W 0.0122809) | 18.4137 ± 0.565017 (W 0.166184) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 6.91462 ± 0.0171563 (W 0.0613914) | 17.6158 ± 0.50276 (W 0.791427) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00346 ± 1.76163e-05 (W 2.73861e-05) | 0.00851 ± 3.51188e-05 (W 1.75585e-05) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00361 ± 2.82902e-05 (W 3.08577e-05) | 0.00349 ± 2.02567e-05 (W 3.55696e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01729 ± 6.09945e-05 (W 9.87942e-05) | 0.067398 ± 0.000104403 (W 0.000109316) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01841 ± 5.85947e-05 (W 6.4384e-05) | 0.020479 ± 0.000136504 (W 9.1369e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.047538 ± 0.000441407 (W 0.000242453) | 0.105996 ± 0.00166784 (W 0.00200196) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.049149 ± 0.000220568 (W 0.000472543) | 0.052878 ± 0.00540878 (W 0.00284867) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077927 ± 0.000691809 (W 0.000351314) | 0.219974 ± 0.0628196 (W 0.12703) | - | 🔵 colmat 2.82× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.094687 ± 0.000334215 (W 0.000423261) | 0.120516 ± 0.00458422 (W 0.00844093) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.263572 ± 0.00139425 (W 0.00190215) | 0.923361 ± 0.0161805 (W 0.0843941) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.353689 ± 0.00494118 (W 0.00262223) | 0.596521 ± 0.0474355 (W 0.0192818) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.784775 ± 0.00467692 (W 0.00367035) | 2.52291 ± 0.140796 (W 0.118562) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.40238 ± 0.0152243 (W 0.0933445) | 2.7117 ± 0.257866 (W 0.0493121) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00084 ± 0 (W 3.33946e-05) | 0.00072 ± 5.7735e-06 (W 1.94936e-05) | 0.00086 ± 1.1547e-05 (W 3.1305e-05) | 🔴 colmat 1.17× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00201 ± 0 (W 2.16795e-05) | 0.00177 ± 0 (W 1.87083e-05) | 0.0018 ± 1.52753e-05 (W 1.67332e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00357 ± 3.56417e-05 (W 3.73791e-05) | 0.00321 ± 3.05505e-05 (W 2.38747e-05) | 0.00294 ± 5.7735e-06 (W 7.07107e-06) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00531 ± 2.64575e-05 (W 4.51354e-05) | 0.00483 ± 7.0946e-05 (W 4.10755e-05) | 0.00422 ± 1.73205e-05 (W 1.64317e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.015719 ± 0.000198184 (W 0.000138774) | 0.01587 ± 0.000447594 (W 6.72629e-05) | 0.01158 ± 0.0002498 (W 7.67157e-05) | · | 🔴 colmat 1.36× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.039079 ± 0.00188751 (W 0.000499816) | 0.041499 ± 0.000660596 (W 0.00116871) | 0.042589 ± 0.00128943 (W 0.000380029) | · | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00888 ± 1.52753e-05 (W 4.19547e-05) | 0.007919 ± 5.23482e-05 (W 5.14607e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01125 ± 3.60555e-05 (W 7.7758e-05) | 0.00868 ± 7e-05 (W 2.74991e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.045769 ± 0.000176163 (W 0.000799095) | 0.033399 ± 0.000672904 (W 8.25833e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.050848 ± 0.000481248 (W 0.000505726) | 0.033889 ± 0.000217792 (W 0.000103053) | - | 🔴 colmat 1.50× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.094297 ± 0.000933756 (W 0.00115064) | 0.085757 ± 0.0106495 (W 0.00348547) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.095837 ± 0.00154182 (W 0.000738681) | 0.085378 ± 0.00101737 (W 0.0114092) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.161965 ± 0.000140475 (W 0.0022741) | 0.266311 ± 0.0091209 (W 0.0112819) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.175624 ± 0.00162935 (W 0.00183533) | 0.216423 ± 0.0135028 (W 0.0282971) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.561342 ± 0.00050081 (W 0.00339978) | 2.21513 ± 0.0462002 (W 0.028062) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.63152 ± 0.00161986 (W 0.00283516) | 1.16306 ± 0.113782 (W 0.0280365) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.80963 ± 0.0743528 (W 0.0950048) | 8.0381 ± 0.320176 (W 0.450478) | - | 🔵 colmat 4.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.66345 ± 0.0212373 (W 0.0280471) | 5.35002 ± 0.0195871 (W 0.0368301) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024859 ± 0.000463069 (W 0.000573969) | 0.066138 ± 0.000510131 (W 0.0020377) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.070707 ± 0.000610762 (W 0.000149135) | 0.34144 ± 0.00577771 (W 0.00839398) | - | 🔵 colmat 4.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.218503 ± 0.00124677 (W 0.00144085) | 0.674369 ± 0.012084 (W 0.0132849) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.33902 ± 0.00182707 (W 0.00192572) | 1.23054 ± 0.519188 (W 0.716129) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.981219 ± 1.81706 (W 0.61872) | 4.50925 ± 8.53944 (W 0.782935) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 2.97213 ± 5.73473 (W 0.00675066) | 17.4076 ± 46.7418 (W 1.48621) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.043968 ± 0.000467504 (W 0.000282217) | 0.087997 ± 0.00193897 (W 0.000868826) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02428 ± 0.00015595 (W 0.000138316) | 0.082378 ± 0.00165393 (W 0.00150466) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.116616 ± 0.00170379 (W 0.000970334) | 0.416567 ± 0.00853027 (W 0.0118533) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.136176 ± 0.00100201 (W 0.0021025) | 0.383358 ± 0.00495486 (W 0.00676215) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.327269 ± 0.00236886 (W 0.00122601) | 0.857693 ± 0.00518276 (W 0.011601) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.389458 ± 0.00293575 (W 0.00174585) | 0.817875 ± 0.0194451 (W 0.0169073) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.505574 ± 0.0303644 (W 0.00546454) | 1.42224 ± 0.0262135 (W 0.0371138) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.61859 ± 0.0756987 (W 0.00325453) | 1.30414 ± 0.129558 (W 0.215454) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 1.34212 ± 0.00406493 (W 0.00301445) | 5.60653 ± 0.216725 (W 0.55674) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.08235 ± 0.0115937 (W 0.0026583) | 4.58134 ± 0.0201392 (W 0.0454817) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.63267 ± 0.148027 (W 0.0143308) | 22.9629 ± 0.810677 (W 1.16073) | - | 🔵 colmat 4.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.29949 ± 0.237788 (W 0.705787) | 15.9257 ± 1.54506 (W 0.358183) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049678 ± 0.00022519 (W 9.90217e-05) | 0.106407 ± 0.00022133 (W 0.00207293) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049718 ± 0.000179751 (W 0.000123395) | 0.107256 ± 0.000219955 (W 0.000188182) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.248812 ± 0.00184338 (W 0.00154411) | 0.425647 ± 0.00177517 (W 0.00200548) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.253882 ± 0.00269318 (W 0.0012966) | 0.427767 ± 0.00126929 (W 0.00192961) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.850604 ± 0.0023825 (W 0.00357802) | 0.989339 ± 0.0017476 (W 0.000560744) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.853083 ± 0.00245495 (W 0.00184554) | 0.990858 ± 0.00502286 (W 0.00139967) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.40963 ± 0.00324062 (W 0.00433768) | 1.97709 ± 0.0138543 (W 0.013084) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.45669 ± 0.0656495 (W 0.10673) | 1.96992 ± 0.00900755 (W 0.00515771) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 5.55023 ± 0.0311712 (W 0.0662487) | 12.9065 ± 0.0800239 (W 0.187361) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 5.58281 ± 0.0764035 (W 0.0322512) | 12.9255 ± 0.163441 (W 0.159141) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.5496 ± 0.734593 (W 0.115779) | 40.1279 ± 0.545078 (W 0.377965) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 22.5861 ± 0.222907 (W 0.827829) | 42.782 ± 2.90009 (W 1.37179) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.132506 ± 3.21455e-05 (W 0.000292379) | 0.156785 ± 0.00168986 (W 0.00125719) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.132226 ± 0.000265782 (W 0.000674902) | 0.157165 ± 0.0037011 (W 0.000692835) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.569273 ± 0.0024327 (W 0.00203806) | 0.770386 ± 0.00219635 (W 0.00260011) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.575652 ± 0.00145796 (W 0.00294644) | 0.776466 ± 0.00160859 (W 0.00387998) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.42788 ± 0.00216763 (W 0.00428392) | 1.93502 ± 0.0135794 (W 0.00729288) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.43918 ± 0.00429144 (W 0.00354775) | 1.95602 ± 0.0124149 (W 0.0138481) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.43056 ± 0.0198587 (W 0.0363315) | 2.91114 ± 0.00456913 (W 0.0474238) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 2.42265 ± 0.00521183 (W 0.00611226) | 2.92768 ± 0.00441209 (W 0.0380824) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 9.1937 ± 0.0395179 (W 0.182701) | 16.4963 ± 0.249428 (W 0.329721) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 9.17056 ± 0.0374825 (W 0.0144492) | 16.7364 ± 0.180271 (W 0.114533) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 33.1097 ± 0.67007 (W 1.47647) | 57.4378 ± 1.12264 (W 1.00757) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 33.1418 ± 0.0512036 (W 1.00962) | 58.2959 ± 0.666247 (W 0.873422) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.060398 ± 0.000255016 (W 0.000394297) | 0.093897 ± 0.000574195 (W 0.000970423) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.061528 ± 0.000384318 (W 0.000533807) | 0.093937 ± 0.000301164 (W 0.000184065) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.210554 ± 0.000822282 (W 0.0012731) | 0.406797 ± 0.00255212 (W 0.00203179) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.211783 ± 0.000898594 (W 0.00158377) | 0.408837 ± 0.00288988 (W 0.002445) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.451436 ± 0.00355395 (W 0.00232432) | 1.00683 ± 0.00324898 (W 0.00348896) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.453236 ± 0.0030537 (W 0.00232902) | 1.01171 ± 0.00737791 (W 0.00620793) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.784785 ± 0.00249044 (W 0.00315153) | 1.9558 ± 0.0126083 (W 0.00737306) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.805335 ± 0.00264979 (W 0.0068286) | 1.96813 ± 0.00517813 (W 0.128937) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.77378 ± 0.0222425 (W 0.00963543) | 7.547 ± 0.045414 (W 0.0673268) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.81485 ± 0.00542563 (W 0.011016) | 7.53125 ± 0.0423004 (W 0.0407342) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 10.7551 ± 0.797018 (W 0.79587) | 27.8821 ± 0.273645 (W 0.540717) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 10.188 ± 0.0150599 (W 0.0808678) | 27.2461 ± 0.338447 (W 0.835657) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.417957 ± 0.000317428 (W 0.00107954) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.31517 ± 0.00259396 (W 0.00576649) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 7.62274 ± 0.00902788 (W 0.0896548) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 14.2814 ± 0.0584669 (W 0.805851) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 53.6099 ± 0.0781674 (W 1.99324) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 212.286 ± 0.551116 (W 2.45944) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00988 ± 5.7735e-06 (W 0.000190555) | 0.013969 ± 0.000630571 (W 0.0004886) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.010219 ± 0.000137369 (W 9.88448e-05) | 0.013989 ± 0.00055828 (W 0.000540398) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.027339 ± 0.000517333 (W 0.000701762) | 0.049128 ± 0.0014811 (W 0.00539903) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.029119 ± 0.000308058 (W 0.000568173) | 0.052559 ± 0.00715789 (W 0.00654864) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.053998 ± 0.000473744 (W 0.000597832) | 0.111177 ± 0.00287458 (W 0.0121143) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.053888 ± 0.000126057 (W 0.000726092) | 0.110806 ± 0.0106693 (W 0.0152587) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.081198 ± 0.000190684 (W 0.00094296) | 0.174694 ± 0.00190867 (W 0.00802692) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.081198 ± 0.000508813 (W 0.000897406) | 0.167915 ± 0.00906191 (W 0.00939188) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.359739 ± 0.00255543 (W 0.00244785) | 0.791844 ± 0.0130413 (W 0.0361961) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.360899 ± 0.00102549 (W 0.00228667) | 0.761886 ± 0.0101835 (W 0.0385275) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.212 ± 0.0270185 (W 0.0322711) | 2.80408 ± 0.037257 (W 0.055672) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.19473 ± 0.0178393 (W 0.135397) | 2.81195 ± 0.034465 (W 0.064706) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00772 ± 3.05505e-05 (W 6.67023e-05) | 0.0067 ± 6.02771e-05 (W 4.44432e-05) | 0.00464 ± 7.57188e-05 (W 5.11859e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.66× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00907 ± 2.02567e-05 (W 0.00012786) | 0.00783 ± 1.73205e-05 (W 8.5658e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.041888 ± 0.000287889 (W 0.000533338) | 0.02769 ± 0.000112518 (W 7.83467e-05) | 0.023029 ± 0.000372424 (W 0.000201892) | 🔴 colmat 1.51× slower than `faer` | 🔴 colmat 1.82× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.049928 ± 0.000514451 (W 0.000458054) | 0.031039 ± 0.000112398 (W 5.74456e-05) | - | 🔴 colmat 1.61× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.081907 ± 0.000445216 (W 0.0013604) | 0.073848 ± 0.0128973 (W 0.0111409) | 0.087847 ± 0.000720578 (W 0.000725225) | · | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.136505 ± 0.000883985 (W 0.00215014) | 0.083787 ± 0.0168065 (W 0.0120253) | - | 🔴 colmat 1.63× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.147995 ± 0.000355509 (W 0.00319018) | 0.188645 ± 0.0181378 (W 0.0314693) | 0.072888 ± 0.000520288 (W 0.000700993) | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.89 of the difference) | 🔴 colmat 2.03× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.257502 ± 0.000550963 (W 0.00128589) | 0.195974 ± 0.0222971 (W 0.0250677) | - | 🔴 colmat 1.31× slower than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.523954 ± 0.0391665 (W 0.00452401) | 0.962649 ± 0.212242 (W 0.0627407) | 0.424997 ± 0.00359785 (W 0.0032313) | 🔵 colmat 1.84× faster than `faer` (marginal: spread 0.84 of the difference) | 🔴 colmat 1.23× slower than `lapack-aocl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.999759 ± 0.0130306 (W 0.00400441) | 1.07079 ± 0.0147142 (W 0.0487021) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.72154 ± 0.0175348 (W 0.00452511) | 4.26455 ± 0.280257 (W 0.493178) | 1.67182 ± 0.00776774 (W 0.00607487) | 🔵 colmat 2.48× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.68871 ± 0.0511689 (W 0.00866766) | 4.28788 ± 0.0290725 (W 0.0390525) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01252 ± 0.00149203 (W 3.7554e-05) | 0.00929 ± 6.02246e-05 (W 4.50577e-05) | 0.109617 ± 0.00127135 (W 0.000811875) | 🔴 colmat 1.35× slower than `faer` (marginal: spread 0.82 of the difference) | 🔵 colmat 8.76× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013609 ± 0.000185014 (W 0.000119784) | 0.01044 ± 1.52753e-05 (W 4.91965e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.069998 ± 0.000519711 (W 0.000298791) | 0.056298 ± 0.000138564 (W 0.000137434) | 1.82765 ± 0.00485521 (W 0.00319508) | 🔴 colmat 1.24× slower than `faer` | 🔵 colmat 26.11× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.073238 ± 0.000367029 (W 0.000672775) | 0.058518 ± 0.00053426 (W 0.000920824) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.240723 ± 0.00634053 (W 0.000581139) | 0.171004 ± 0.000647871 (W 0.00157959) | 6.27008 ± 0.0160069 (W 0.00894864) | 🔴 colmat 1.41× slower than `faer` | 🔵 colmat 26.05× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.29429 ± 0.00179812 (W 0.00409201) | 0.174765 ± 0.000675559 (W 0.00162798) | - | 🔴 colmat 1.68× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.444975 ± 0.00601071 (W 0.00603252) | 0.487785 ± 0.00182929 (W 0.0044051) | 14.9464 ± 0.050901 (W 0.0105938) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 33.59× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.530593 ± 0.00481993 (W 0.00404904) | 0.492804 ± 0.00188008 (W 0.00395275) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.44491 ± 0.00151863 (W 0.00850871) | 3.88203 ± 0.0085898 (W 0.00245734) | 118 ± 0.381761 (W 0.063627) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 81.67× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.90277 ± 0.243628 (W 0.0101472) | 3.87368 ± 0.004751 (W 0.00528502) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 5.07792 ± 0.033946 (W 0.019469) | 16.5487 ± 0.0603109 (W 0.0728145) | 977.446 ± 25.4952 (W 1.38761) | 🔵 colmat 3.26× faster than `faer` | 🔵 colmat 192.49× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 6.70571 ± 7.35967 (W 0.432016) | 16.2127 ± 0.100891 (W 0.128501) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00301 ± 1.1547e-05 (W 1.73205e-05) | 0.00307 ± 1.52753e-05 (W 1.34164e-05) | 0.029489 ± 8.45399e-05 (W 9.31622e-05) | · | 🔵 colmat 9.80× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00368 ± 9.53939e-05 (W 0.000102855) | 0.003489 ± 5.50757e-06 (W 4.98116e-05) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.99 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.016159 ± 0.000155027 (W 0.000121307) | 0.01885 ± 0.000201859 (W 4.43317e-05) | 0.287371 ± 0.0133438 (W 0.0210962) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 17.78× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01804 ± 0.000112829 (W 9.9445e-05) | 0.020079 ± 0.0001395 (W 0.000116736) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.043589 ± 0.000155027 (W 0.000445997) | 0.047259 ± 0.000481463 (W 0.00216281) | 0.535053 ± 0.0343806 (W 0.0311632) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 12.27× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.049119 ± 0.000633767 (W 0.00041343) | 0.053758 ± 0.00182748 (W 0.00269848) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.072977 ± 0.000592698 (W 0.000545852) | 0.093967 ± 0.00479862 (W 0.00431695) | 0.796866 ± 0.00650239 (W 0.0367161) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 10.92× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.088068 ± 0.00109188 (W 0.000797071) | 0.117476 ± 0.00826642 (W 0.0085499) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.245623 ± 0.00227437 (W 0.00147552) | 0.397948 ± 0.00524035 (W 0.0132374) | 1.86065 ± 0.0138996 (W 0.0880301) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 7.58× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.328209 ± 0.000161577 (W 0.00217383) | 0.490874 ± 0.0233923 (W 0.0196334) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.742837 ± 0.00660387 (W 0.00525975) | 1.42803 ± 0.0165238 (W 0.0293095) | 3.963 ± 0.0640032 (W 0.107176) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 5.33× faster than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.19949 ± 0.00100894 (W 0.00540784) | 1.75738 ± 0.0363043 (W 0.0591264) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0009 ± 1.52753e-05 (W 5.77062e-05) | 0.00084 ± 5.7735e-06 (W 1.30384e-05) | 0.00078 ± 0 (W 2.54951e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.96 of the difference) | 🔴 colmat 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00211 ± 2.64575e-05 (W 1.92354e-05) | 0.00203 ± 5.7735e-06 (W 2.38747e-05) | 0.00166 ± 1.73205e-05 (W 2.16795e-05) | · | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00367 ± 5.7735e-06 (W 4.32435e-05) | 0.00361 ± 5.7735e-06 (W 2.94958e-05) | 0.00279 ± 5.7735e-06 (W 1.54013e-05) | · | 🔴 colmat 1.32× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0055 ± 1.52753e-05 (W 3.91944e-05) | 0.00504 ± 3.05505e-05 (W 1.73205e-05) | 0.00419 ± 5.7735e-07 (W 2.16379e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.019109 ± 0.00026142 (W 0.000321419) | 0.016999 ± 0.000205184 (W 0.000108942) | 0.01249 ± 5.7735e-06 (W 5.9685e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.046129 ± 0.00108136 (W 0.000537011) | 0.047799 ± 0.000610825 (W 0.000318632) | 0.046909 ± 0.000876508 (W 0.000277662) | · | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00846 ± 3.10966e-05 (W 5.78809e-05) | 0.00731 ± 3.00056e-05 (W 5.70982e-05) | 0.00523 ± 3.01164e-05 (W 3.83562e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00997 ± 3.52184e-05 (W 5.88065e-05) | 0.008599 ± 2.51064e-05 (W 5.16653e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.041518 ± 0.000271883 (W 0.000501915) | 0.029209 ± 0.000117189 (W 5.59035e-05) | 0.022439 ± 8.62168e-05 (W 0.000184489) | 🔴 colmat 1.42× slower than `faer` | 🔴 colmat 1.85× slower than `lapack-aocl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.049028 ± 0.000844908 (W 0.000926567) | 0.032449 ± 0.000152753 (W 5.94138e-05) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.077798 ± 0.000210801 (W 0.000969226) | 0.077097 ± 0.0129522 (W 0.0102071) | 0.083437 ± 0.00243311 (W 0.00131504) | · | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.130636 ± 0.0015494 (W 0.00223134) | 0.083777 ± 0.000464927 (W 0.00098) | - | 🔴 colmat 1.56× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.138805 ± 0.000549145 (W 0.00136421) | 0.176885 ± 0.0188875 (W 0.0215073) | 0.068128 ± 0.000326548 (W 0.000591718) | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.88 of the difference) | 🔴 colmat 2.04× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.245852 ± 0.000200899 (W 0.00196412) | 0.191484 ± 0.0188291 (W 0.0190841) | - | 🔴 colmat 1.28× slower than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.459275 ± 0.00397649 (W 0.00270996) | 0.830053 ± 0.0111379 (W 0.0973928) | 0.32132 ± 0.00224118 (W 0.002182) | 🔵 colmat 1.81× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.61677 ± 0.0226086 (W 0.00404569) | 0.941891 ± 0.0203882 (W 0.0287211) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.49903 ± 0.00751279 (W 0.00404541) | 3.33018 ± 0.152786 (W 0.0332699) | 1.27312 ± 0.00467335 (W 0.0032005) | 🔵 colmat 2.22× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.32873 ± 0.0179926 (W 0.0057805) | 3.96558 ± 0.0236639 (W 0.0680311) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00992 ± 6.1101e-05 (W 2.25677e-05) | 0.057738 ± 0.000878419 (W 0.00173872) | 0.01283 ± 7.05715e-05 (W 5.34163e-05) | 🔵 colmat 5.82× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051768 ± 0.000346449 (W 4.4624e-05) | 0.286921 ± 0.00417734 (W 0.00333532) | 0.060498 ± 0.00123618 (W 0.000728684) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.191554 ± 0.00186929 (W 0.00116193) | 0.564432 ± 0.00180516 (W 0.00760757) | 0.173314 ± 0.000625028 (W 0.000493543) | 🔵 colmat 2.95× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.292771 ± 0.0114593 (W 0.00259154) | 0.857022 ± 0.078697 (W 0.199665) | 0.377359 ± 0.00376175 (W 0.0018556) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n256/b1` | 0.864942 ± 1.75368 (W 0.00327563) | 2.71755 ± 3.14129 (W 1.34446) | 2.55279 ± 6.11464 (W 0.0193873) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n512/b1` | 2.68324 ± 5.71137 (W 0.0854533) | 8.25135 ± 43.6871 (W 0.14224) | 10.0706 ± 66.721 (W 0.743596) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02128 ± 0.000470288 (W 5.60651e-05) | 0.079527 ± 0.000195533 (W 0.0012005) | 0.024049 ± 9.60746e-05 (W 7.26588e-05) | 🔵 colmat 3.74× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023179 ± 8.02081e-05 (W 6.33348e-05) | 0.083787 ± 0.000555614 (W 0.00315492) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.099847 ± 0.00112117 (W 0.000733905) | 0.353219 ± 0.00431827 (W 0.00652079) | 0.332939 ± 0.00324866 (W 0.00615159) | 🔵 colmat 3.54× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.140315 ± 0.000543259 (W 0.00180783) | 0.383418 ± 0.0118006 (W 0.00333594) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.283741 ± 0.00199369 (W 0.00208222) | 0.717028 ± 0.0219613 (W 0.00407355) | 0.63203 ± 0.0154078 (W 0.0151607) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.397078 ± 0.00233262 (W 0.00237397) | 0.808684 ± 0.00986214 (W 0.0119974) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.421767 ± 0.00535551 (W 0.00281705) | 1.12982 ± 0.0207377 (W 0.0183173) | 1.06401 ± 0.0120848 (W 0.0146321) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.621651 ± 0.00377901 (W 0.00315051) | 1.26394 ± 0.0174746 (W 0.0130509) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.21051 ± 0.00537584 (W 0.00528021) | 3.54419 ± 0.0392553 (W 0.113669) | 4.01567 ± 0.0263571 (W 0.0333221) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.01902 ± 0.0190937 (W 0.00837405) | 4.35661 ± 2.03046 (W 0.0386014) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.0027 ± 0.0161134 (W 0.0144454) | 13.1018 ± 0.0755621 (W 0.100527) | 14.3471 ± 0.242217 (W 0.143351) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 6.99877 ± 0.370658 (W 0.0263979) | 15.3909 ± 1.079 (W 0.951273) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050678 ± 0.000289155 (W 8.78311e-05) | 0.105147 ± 0.00055914 (W 0.000180769) | 0.063478 ± 0.000583866 (W 0.000315071) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050738 ± 0.000429267 (W 7.36023e-05) | 0.105897 ± 0.00055523 (W 0.000917635) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.249562 ± 0.00253993 (W 0.00267191) | 0.410487 ± 0.000979234 (W 0.0020482) | 0.230333 ± 0.000942921 (W 0.00136107) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.251172 ± 0.00122601 (W 0.000699521) | 0.411107 ± 0.000861181 (W 0.00123281) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.853873 ± 0.0029425 (W 0.00165928) | 0.97163 ± 0.00182237 (W 0.000975735) | 0.567422 ± 0.00126539 (W 0.000827762) | 🔵 colmat 1.14× faster than `faer` | 🔴 colmat 1.50× slower than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.848593 ± 0.00135593 (W 0.00280334) | 0.975379 ± 0.00440831 (W 0.00513052) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.42886 ± 0.0107677 (W 0.00981351) | 1.94694 ± 0.0140026 (W 0.0217517) | 1.16156 ± 0.00879728 (W 0.00317081) | 🔵 colmat 1.36× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.42874 ± 0.0143699 (W 0.0054309) | 1.95229 ± 0.0033997 (W 0.00777995) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.56721 ± 0.228902 (W 0.126839) | 12.3781 ± 0.0275822 (W 0.136926) | 7.79339 ± 0.0825178 (W 0.0848992) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 5.35888 ± 0.0618902 (W 0.0315851) | 12.6371 ± 0.0576347 (W 0.0655931) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 19.7311 ± 0.297791 (W 1.28893) | 39.6856 ± 1.39188 (W 0.928958) | 34.279 ± 0.147792 (W 0.198518) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 19.7438 ± 0.0474537 (W 0.149212) | 39.7786 ± 0.100007 (W 0.5079) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.132986 ± 0.00162433 (W 0.000345326) | 0.154805 ± 0.000658255 (W 0.000736465) | 0.139316 ± 0.000215484 (W 0.00106792) | 🔵 colmat 1.16× faster than `faer` | · |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.129966 ± 0.000463609 (W 0.000302903) | 0.154305 ± 0.00117687 (W 0.00131423) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.562092 ± 0.00309706 (W 0.00158298) | 0.786845 ± 0.00179517 (W 0.00455826) | 0.542893 ± 0.00127159 (W 0.00133125) | 🔵 colmat 1.40× faster than `faer` | · |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.563993 ± 0.000978402 (W 0.00158385) | 0.797285 ± 0.000684602 (W 0.00795892) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.42831 ± 0.00159063 (W 0.00380189) | 1.92412 ± 0.0153347 (W 0.00683199) | 2.23295 ± 0.00902551 (W 0.0218772) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 1.44099 ± 0.00121952 (W 0.284444) | 1.93575 ± 0.00818085 (W 0.00868883) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.42211 ± 0.0911951 (W 0.00916311) | 2.91551 ± 0.0373984 (W 0.0580943) | 3.4679 ± 0.0252191 (W 0.0238735) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 2.42616 ± 0.000566304 (W 0.00609915) | 2.9402 ± 0.0105728 (W 0.0354101) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.71692 ± 0.394157 (W 0.782208) | 16.3425 ± 0.350748 (W 0.734236) | 13.8761 ± 0.193663 (W 0.888182) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 8.7296 ± 0.0248726 (W 0.0880259) | 16.3614 ± 0.192429 (W 0.140598) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 31.4207 ± 0.0643634 (W 1.30373) | 54.1883 ± 0.70791 (W 0.905844) | 64.9173 ± 1.83212 (W 1.20255) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 31.7366 ± 0.0425852 (W 1.33196) | 56.1347 ± 0.802347 (W 0.981952) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.060088 ± 0.00011 (W 0.000495885) | 0.094097 ± 0.000453468 (W 0.000150665) | 0.099177 ± 0.00104943 (W 0.000837686) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.060908 ± 0.000356417 (W 0.000422753) | 0.094117 ± 0.000578302 (W 0.00014775) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.210864 ± 0.00273177 (W 0.00148715) | 0.406987 ± 0.00300042 (W 0.00337219) | 0.480495 ± 0.00501843 (W 0.00424361) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.212263 ± 0.000500899 (W 0.00107775) | 0.411117 ± 0.000511762 (W 0.00171032) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.451826 ± 0.00341588 (W 0.00151207) | 0.999328 ± 0.00363255 (W 0.00866231) | 1.15827 ± 0.0115759 (W 0.00589588) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.454915 ± 0.00404119 (W 0.00303619) | 1.01589 ± 0.0124602 (W 0.0226836) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.773106 ± 0.00116974 (W 0.00475693) | 1.95463 ± 0.00753318 (W 0.00772908) | 2.33854 ± 0.0834433 (W 0.00835001) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 0.780356 ± 0.00537796 (W 0.00289118) | 1.97002 ± 0.0193051 (W 0.013316) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.93688 ± 0.128939 (W 0.103351) | 7.49018 ± 0.0617546 (W 0.0341937) | 11.4638 ± 0.0748875 (W 0.0783397) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 3.90× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.75296 ± 0.256165 (W 0.0920691) | 7.52826 ± 0.177087 (W 0.0925621) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 9.76244 ± 0.00838094 (W 0.150992) | 26.5705 ± 0.190706 (W 0.356429) | 73.0094 ± 0.452218 (W 0.510553) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 7.48× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 9.91621 ± 0.0249911 (W 0.0537931) | 26.6896 ± 0.272354 (W 0.645089) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.417546 ± 0.00237217 (W 0.00213569) | - | 1.09895 ± 0.00388782 (W 0.00446885) | - | 🔵 colmat 2.63× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.30516 ± 0.00440182 (W 0.00719842) | - | 5.87991 ± 0.0252892 (W 0.00925003) | - | 🔵 colmat 2.55× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 7.83578 ± 0.11362 (W 0.0185961) | - | 12.5813 ± 0.146518 (W 0.0398656) | - | 🔵 colmat 1.61× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 14.4806 ± 0.135296 (W 1.00159) | - | 22.7307 ± 0.393177 (W 0.952578) | - | 🔵 colmat 1.57× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 53.732 ± 0.294386 (W 1.37728) | - | 109.619 ± 0.485848 (W 3.06271) | - | 🔵 colmat 2.04× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 204.48 ± 0.564494 (W 1.4215) | - | 492.821 ± 4.51013 (W 2.99826) | - | 🔵 colmat 2.41× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00986 ± 0.000151064 (W 0.000232873) | 0.013849 ± 0.000670602 (W 0.000623138) | 0.141685 ± 0.000772787 (W 0.00486573) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 14.37× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00955 ± 5.50757e-06 (W 0.000245117) | 0.01476 ± 0.000608917 (W 0.000610479) | 0.01116 ± 5.56776e-05 (W 1.66223e-05) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.026949 ± 0.00040207 (W 0.000509628) | 0.048209 ± 0.00440765 (W 0.00454433) | 0.187414 ± 0.00105064 (W 0.00495784) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 6.95× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.025719 ± 0.000139105 (W 0.000479831) | 0.052709 ± 0.000177371 (W 0.00624723) | 0.273712 ± 0.00598047 (W 0.00753245) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 10.64× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.049419 ± 0.00012822 (W 0.000399903) | 0.103727 ± 0.0111052 (W 0.0110288) | 0.228533 ± 0.000911055 (W 0.00388908) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 4.62× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.048939 ± 0.000317296 (W 0.000428021) | 0.102597 ± 0.0129903 (W 0.0104663) | 0.453436 ± 0.00791487 (W 0.00932485) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 9.27× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.078077 ± 0.000640133 (W 0.00095549) | 0.171585 ± 0.00493676 (W 0.00684403) | 0.445036 ± 0.00331462 (W 0.00892679) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 5.70× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.078758 ± 0.000462533 (W 0.00118737) | 0.172385 ± 0.00579719 (W 0.00485312) | 0.664688 ± 0.0106817 (W 0.0140885) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 8.44× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.360278 ± 0.00127954 (W 0.0020678) | 0.700387 ± 0.0160699 (W 0.0290702) | 2.18397 ± 0.0079502 (W 0.0251807) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 6.06× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.358639 ± 0.0023261 (W 0.00281722) | 0.717077 ± 0.0170399 (W 0.0375901) | 1.41844 ± 0.0228639 (W 0.0173457) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 3.96× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.15216 ± 0.006273 (W 0.00642426) | 2.78763 ± 0.0589926 (W 0.0642902) | 9.04613 ± 0.288333 (W 0.133855) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 4.20× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.14973 ± 0.0078124 (W 0.0700768) | 2.80528 ± 0.0362758 (W 0.0609484) | 4.1199 ± 0.148636 (W 0.277441) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00437 ± 3.60555e-05 (W 4.13787e-05) | 0.00508 ± 5.50757e-05 (W 4.08656e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00561 ± 1.52753e-05 (W 0.000139922) | 0.00469 ± 0.000147986 (W 7.92465e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01361 ± 0.000127084 (W 7.05429e-05) | 0.026579 ± 0.000377227 (W 0.0011279) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017769 ± 8.55395e-05 (W 0.000157912) | 0.020629 ± 0.000475079 (W 0.000399736) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.041238 ± 0.00036799 (W 0.000900173) | 0.076498 ± 0.00264852 (W 0.00422848) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.037398 ± 0.000178074 (W 0.00024093) | 0.056958 ± 0.00571483 (W 0.00552068) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103327 ± 0.00046653 (W 0.00548208) | 0.155695 ± 0.00327721 (W 0.00701097) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.076068 ± 0.0004769 (W 0.000748462) | 0.116216 ± 0.00469939 (W 0.0109718) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.201604 ± 0.00162077 (W 0.00157751) | 1.1434 ± 0.0142703 (W 0.0162506) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.350268 ± 0.00382504 (W 0.00236708) | 0.539553 ± 0.02438 (W 0.02911) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.709938 ± 0.0063915 (W 0.00640432) | 5.74609 ± 0.0462548 (W 0.0537116) | - | 🔵 colmat 8.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.40372 ± 0.0129947 (W 0.0201401) | 2.87395 ± 0.0694135 (W 0.108074) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00871 ± 0.000100732 (W 4.97323e-05) | 0.00563 ± 4.50925e-05 (W 1.54337e-05) | - | 🔴 colmat 1.55× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011029 ± 0.000155039 (W 7.64997e-05) | 0.00681 ± 0.000161658 (W 0.000278671) | - | 🔴 colmat 1.62× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030679 ± 0.000297041 (W 6.36396e-05) | 0.023259 ± 0.000168028 (W 2.75536e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.037539 ± 0.000237003 (W 9.60687e-05) | 0.025859 ± 0.000105987 (W 6.83374e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.070558 ± 0.00200285 (W 0.000269907) | 0.057258 ± 0.000648383 (W 8.64939e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.082348 ± 0.000278388 (W 0.000206367) | 0.062268 ± 0.000551483 (W 0.000102568) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.153106 ± 0.00135369 (W 0.000996444) | 0.130825 ± 0.00181068 (W 0.000947163) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.154745 ± 0.00092957 (W 0.00105232) | 0.135246 ± 0.000330807 (W 0.000957467) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.895621 ± 0.0118229 (W 0.00666889) | 0.858482 ± 0.00295375 (W 0.00993799) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.986859 ± 0.00179666 (W 0.00340937) | 0.847683 ± 0.00578685 (W 0.00499) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.95414 ± 0.0311895 (W 0.015336) | 7.5483 ± 0.0435404 (W 0.373947) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.4482 ± 0.018827 (W 0.0148753) | 7.14594 ± 0.0971578 (W 0.0955161) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00174 ± 0.000138924 (W 1.34164e-05) | 0.00265 ± 1.1547e-05 (W 2.07364e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00175 ± 1e-05 (W 2.50998e-05) | 0.00174 ± 1e-05 (W 7.32803e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.007279 ± 2.58908e-05 (W 2.59654e-05) | 0.019029 ± 0.000170177 (W 2.5774e-05) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006699 ± 3.00056e-05 (W 3.58218e-05) | 0.006849 ± 5.50757e-06 (W 4.83136e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.0147 ± 0.000136297 (W 3.33362e-05) | 0.037969 ± 0.00124648 (W 0.00141973) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013439 ± 5.7735e-07 (W 5.52838e-05) | 0.025089 ± 0.00138647 (W 0.00172138) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025379 ± 0.000110151 (W 0.000146155) | 0.072208 ± 0.00197073 (W 0.00340389) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024649 ± 0.000156205 (W 0.000147598) | 0.043448 ± 0.00380096 (W 0.00265156) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.089377 ± 0.00241372 (W 0.000850767) | 0.315211 ± 0.0693203 (W 0.0396575) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.120316 ± 0.0013407 (W 0.00194176) | 0.261831 ± 0.0108295 (W 0.00825239) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.363509 ± 0.0036595 (W 0.00283077) | 1.33998 ± 0.0346748 (W 0.0427061) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.440096 ± 0.00239053 (W 0.0027465) | 1.35463 ± 0.11517 (W 0.0575228) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00055 ± 1.52753e-05 (W 2.04939e-05) | 0.00047 ± 0 (W 1.22474e-05) | 0.00058 ± 1e-05 (W 2.16795e-05) | 🔴 colmat 1.17× slower than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00115 ± 2.64575e-05 (W 1.67332e-05) | 0.00097 ± 1e-05 (W 2.88097e-05) | 0.00108 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` (marginal: spread 0.71 of the difference) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00188 ± 3.51188e-05 (W 2.61572e-05) | 0.00168 ± 5.1316e-05 (W 1.94936e-05) | 0.00161 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00261 ± 2.3094e-05 (W 3.1372e-05) | 0.00231 ± 2.08167e-05 (W 2.07364e-05) | 0.00217 ± 5.7735e-06 (W 2.60768e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00654 ± 2.46374e-05 (W 5.24423e-05) | 0.00594 ± 3.05505e-05 (W 4.6219e-05) | 0.00463 ± 5.7735e-06 (W 2.17071e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.41× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.016609 ± 6.65833e-05 (W 0.000184692) | 0.01616 ± 0.000285395 (W 0.00026591) | 0.01147 ± 0.000189597 (W 5.26146e-05) | · | 🔴 colmat 1.45× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00487 ± 8.0829e-05 (W 5.14782e-05) | 0.00555 ± 5.19615e-05 (W 2.74263e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00653 ± 8.5049e-05 (W 3.92963e-05) | 0.00537 ± 9.29157e-05 (W 5.56884e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01302 ± 4.04145e-05 (W 6.61687e-05) | 0.028259 ± 0.000233524 (W 0.00164984) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01887 ± 0.000336056 (W 0.000108385) | 0.020729 ± 0.000370405 (W 0.00204444) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.033829 ± 0.000634455 (W 0.00110514) | 0.070387 ± 0.00244626 (W 0.00217191) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.038869 ± 0.000506376 (W 0.000352769) | 0.055948 ± 0.0011818 (W 0.00493966) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.067307 ± 0.0013847 (W 0.00161309) | 0.142336 ± 0.00394864 (W 0.00361141) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.079128 ± 0.000494995 (W 0.00113453) | 0.101426 ± 0.00443666 (W 0.00576911) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.215333 ± 0.00101425 (W 0.00198127) | 0.842573 ± 0.00176957 (W 0.00983375) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.271442 ± 0.00859237 (W 0.00131617) | 0.528152 ± 0.014327 (W 0.0290055) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.671428 ± 0.00104789 (W 0.00297061) | 4.77691 ± 0.183514 (W 0.262181) | - | 🔵 colmat 7.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.993909 ± 0.0223663 (W 0.00564213) | 2.81869 ± 0.163194 (W 0.0570593) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.011809 ± 7.64875e-05 (W 7.32482e-05) | 0.053848 ± 0.00158338 (W 0.00192182) | - | 🔵 colmat 4.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.032199 ± 0.000419563 (W 0.000201175) | 0.278662 ± 0.00563249 (W 0.00456086) | - | 🔵 colmat 8.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.058868 ± 0.000156312 (W 0.000390445) | 0.570882 ± 0.0109063 (W 0.0251572) | - | 🔵 colmat 9.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.099967 ± 0.000775263 (W 0.000283019) | 0.951138 ± 0.016277 (W 0.00649221) | - | 🔵 colmat 9.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.427706 ± 0.00333503 (W 0.00352799) | 2.95425 ± 0.0457117 (W 0.0238718) | - | 🔵 colmat 6.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.2092 ± 0.00135713 (W 0.00380704) | 11.6086 ± 0.127582 (W 0.839099) | - | 🔵 colmat 9.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.018419 ± 0.000248429 (W 8.68579e-05) | 0.060618 ± 0.000564476 (W 0.00103442) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.014069 ± 0.000235245 (W 9.69912e-05) | 0.056058 ± 0.00115868 (W 0.00220194) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.055119 ± 0.000251337 (W 0.00033095) | 0.317731 ± 0.00350175 (W 0.00494489) | - | 🔵 colmat 5.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.045069 ± 0.000396485 (W 0.000392466) | 0.286491 ± 0.00209292 (W 0.00764993) | - | 🔵 colmat 6.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.141215 ± 0.00110764 (W 0.003128) | 0.699628 ± 0.0243915 (W 0.00751328) | - | 🔵 colmat 4.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.111437 ± 0.000962502 (W 0.000631219) | 0.62176 ± 0.0185649 (W 0.00765112) | - | 🔵 colmat 5.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.227023 ± 0.00016792 (W 0.00422803) | 1.22595 ± 0.0137721 (W 0.00845647) | - | 🔵 colmat 5.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.204554 ± 0.00290002 (W 0.00318105) | 1.08277 ± 0.0160135 (W 0.010988) | - | 🔵 colmat 5.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.543053 ± 0.00804556 (W 0.00598387) | 3.43452 ± 0.0440042 (W 0.291437) | - | 🔵 colmat 6.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.751496 ± 0.00426338 (W 0.00711077) | 2.70439 ± 0.0835945 (W 0.0393437) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.7724 ± 0.131447 (W 0.0117387) | 13.5373 ± 0.200817 (W 0.992089) | - | 🔵 colmat 7.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 2.6086 ± 6.63877 (W 0.0111305) | 8.66116 ± 0.17865 (W 0.0371825) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.031949 ± 1e-05 (W 6.08276e-05) | 0.073588 ± 0.000261878 (W 0.000105182) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032219 ± 0.000174738 (W 0.000101735) | 0.074138 ± 0.000342199 (W 0.00127363) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.113707 ± 0.000240271 (W 0.000362893) | 0.265052 ± 0.000875043 (W 0.00138451) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115997 ± 0.00041421 (W 0.000412377) | 0.266342 ± 0.00109119 (W 0.00115117) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.255182 ± 0.00109587 (W 0.000873445) | 0.586122 ± 0.00101192 (W 0.00130517) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.255232 ± 0.000484183 (W 0.000840712) | 0.587232 ± 0.00178672 (W 0.00173185) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.529563 ± 0.00262609 (W 0.00571816) | 0.95437 ± 0.00214989 (W 0.0062263) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.527013 ± 0.00372916 (W 0.00143922) | 0.957349 ± 0.000867509 (W 0.0146669) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.40913 ± 0.0185727 (W 0.00748947) | 4.93843 ± 0.00591795 (W 0.0130515) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.43134 ± 0.019889 (W 0.00598012) | 4.94626 ± 0.0366777 (W 0.00701837) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 9.89732 ± 0.179394 (W 0.461852) | 22.0322 ± 0.204254 (W 1.69303) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 9.57987 ± 0.0430717 (W 0.026058) | 21.9272 ± 0.181851 (W 0.2726) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082118 ± 0.0010154 (W 0.000261512) | 0.090737 ± 0.00029506 (W 0.000958277) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082587 ± 0.000949077 (W 0.000172433) | 0.091277 ± 0.000370405 (W 0.000163646) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.288661 ± 0.00124917 (W 0.00164846) | 0.397668 ± 0.00398192 (W 0.0026559) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.300581 ± 0.00165684 (W 0.0032568) | 0.401607 ± 0.00305825 (W 0.00326598) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.63612 ± 0.0053486 (W 0.00227452) | 1.17193 ± 0.00844639 (W 0.0102366) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.63636 ± 0.00421884 (W 0.00294538) | 1.17703 ± 0.0112535 (W 0.00886224) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.12413 ± 0.00292557 (W 0.00589428) | 1.73274 ± 0.0304546 (W 0.0324008) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.12022 ± 0.00613825 (W 0.00367771) | 1.7083 ± 0.00722823 (W 0.019462) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.05992 ± 0.295457 (W 0.349684) | 7.06999 ± 0.104337 (W 0.0858392) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 4.07542 ± 0.00884784 (W 0.00654111) | 7.09908 ± 0.0479715 (W 0.0524536) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 16.6747 ± 0.240019 (W 0.0971504) | 28.4616 ± 0.242666 (W 0.355257) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 16.7667 ± 0.323485 (W 0.949789) | 28.9983 ± 0.252529 (W 0.26579) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.044248 ± 0.000219887 (W 0.000407687) | 0.058008 ± 0.00031749 (W 0.000824329) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.044959 ± 0.000516814 (W 0.000201247) | 0.058248 ± 0.000217332 (W 0.000885507) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112847 ± 0.000712121 (W 0.00101018) | 0.232622 ± 0.00128886 (W 0.00255862) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.113706 ± 0.00103797 (W 0.00079783) | 0.233963 ± 0.00200563 (W 0.00234709) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.250673 ± 0.00119562 (W 0.00151092) | 0.586261 ± 0.0136718 (W 0.00514029) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.252053 ± 0.00572242 (W 0.00622299) | 0.593502 ± 0.00634099 (W 0.00937258) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.379308 ± 0.00129861 (W 0.00184671) | 1.17282 ± 0.00429068 (W 0.00795059) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.380148 ± 0.00126429 (W 0.0024558) | 1.18314 ± 0.00435386 (W 0.0120884) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.46679 ± 0.00790479 (W 0.00488742) | 3.29465 ± 0.0354979 (W 0.062709) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.47938 ± 0.00416466 (W 0.00475357) | 3.45497 ± 0.0899615 (W 0.0900619) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.65314 ± 0.0363611 (W 0.0185072) | 12.3886 ± 0.0707455 (W 0.115028) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.66574 ± 0.0264859 (W 0.512362) | 12.5476 ± 0.308747 (W 0.18976) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00391 ± 9.29157e-05 (W 0.000273185) | 0.00412 ± 8.3865e-05 (W 0.000169665) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00407 ± 0.000108167 (W 0.000203052) | 0.00424 ± 0.000254231 (W 0.000306056) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.013489 ± 0.000147986 (W 0.000893213) | 0.037539 ± 0.00116225 (W 0.00236264) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01351 ± 0.00036 (W 0.000436715) | 0.038359 ± 0.00194938 (W 0.0027636) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.023229 ± 0.000184752 (W 0.000537864) | 0.050519 ± 0.00201466 (W 0.00372729) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02432 ± 0.000297658 (W 0.000942545) | 0.050428 ± 0.00112929 (W 0.00416783) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.033038 ± 0.000337471 (W 0.000635673) | 0.075518 ± 0.00362261 (W 0.00206224) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.034858 ± 0.000333042 (W 0.000756056) | 0.082867 ± 0.00558399 (W 0.00674182) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.089327 ± 0.000835033 (W 0.000900999) | 0.379168 ± 0.0169762 (W 0.0170199) | - | 🔵 colmat 4.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.089167 ± 0.000513508 (W 0.00136627) | 0.368219 ± 0.0132736 (W 0.0222003) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.351249 ± 0.000388887 (W 0.00244216) | 1.28977 ± 0.0552748 (W 0.0800258) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.356419 ± 0.00186511 (W 0.00213892) | 1.25504 ± 0.0971063 (W 0.0777396) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00341 ± 1.52753e-05 (W 3.13081e-05) | 0.00372 ± 3.4641e-05 (W 3.1148e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00424 ± 5.7735e-06 (W 3.19374e-05) | 0.0046 ± 9.16515e-05 (W 4.63918e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01206 ± 0.000173062 (W 0.000122382) | 0.017299 ± 0.00123814 (W 0.00115278) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013729 ± 0.000157735 (W 0.000182968) | 0.01994 ± 0.00280991 (W 0.00228787) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.025169 ± 9.80833e-05 (W 0.000149135) | 0.052628 ± 0.00402702 (W 0.00378593) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.027709 ± 0.000291433 (W 0.00020593) | 0.058008 ± 0.00319196 (W 0.0053547) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.052408 ± 0.00045584 (W 0.000689723) | 0.099017 ± 0.00360298 (W 0.00671519) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.059228 ± 0.000419325 (W 0.000821063) | 0.104827 ± 0.00574906 (W 0.00810204) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.175584 ± 0.000636894 (W 0.00157533) | 0.448416 ± 0.024666 (W 0.0206174) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.29136 ± 0.00263105 (W 0.001607) | 0.487055 ± 0.0102859 (W 0.031388) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.61733 ± 0.00249056 (W 0.00192003) | 2.04583 ± 0.0460309 (W 0.0324305) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.09137 ± 0.0121198 (W 0.0485806) | 2.29098 ± 0.0785619 (W 0.113765) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008859 ± 0.000195014 (W 3.62808e-05) | 0.00559 ± 8.66025e-05 (W 2.84464e-05) | - | 🔴 colmat 1.58× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0097 ± 0.000105057 (W 8.63614e-05) | 0.00664 ± 0.000176098 (W 3.97643e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.031479 ± 0.000102144 (W 8.31865e-05) | 0.022929 ± 0.000152753 (W 3.40779e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032509 ± 0.000236291 (W 9.79796e-05) | 0.025239 ± 9.64365e-05 (W 7.63295e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.071998 ± 6.1403e-05 (W 0.000331466) | 0.057798 ± 0.000584323 (W 0.00016274) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.072467 ± 0.00113345 (W 9.65671e-05) | 0.060298 ± 0.000376431 (W 0.000124378) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136645 ± 0.00645102 (W 0.000477408) | 0.129186 ± 0.000514536 (W 0.000171797) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.137786 ± 0.00120142 (W 0.000459707) | 0.129266 ± 0.000381576 (W 0.000424182) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.834343 ± 0.0064545 (W 0.00439286) | 0.811294 ± 0.0055076 (W 0.00325967) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.93142 ± 0.0031005 (W 0.00742743) | 0.773845 ± 0.00511944 (W 0.00539617) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.80561 ± 0.0223408 (W 0.0146307) | 6.58168 ± 0.0912898 (W 0.135832) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.16408 ± 0.0299155 (W 0.0176659) | 6.48631 ± 0.0292976 (W 0.138567) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00128 ± 1e-05 (W 1.80056e-05) | 0.00131 ± 5.7735e-06 (W 2.68328e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0017 ± 5.7735e-06 (W 2.50998e-05) | 0.00175 ± 1.52753e-05 (W 4.08656e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00557 ± 5.85947e-05 (W 1.91625e-05) | 0.00578 ± 5.7735e-06 (W 2.4682e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00663 ± 3.64737e-05 (W 3.79895e-05) | 0.00695 ± 2.5632e-05 (W 2.95838e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01107 ± 7.02377e-05 (W 4.17289e-05) | 0.020159 ± 0.000669908 (W 0.00154089) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01317 ± 3.17857e-05 (W 5.98189e-05) | 0.024289 ± 0.00136031 (W 0.00164638) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.020259 ± 6.05007e-05 (W 0.000128146) | 0.038599 ± 0.00134441 (W 0.00247751) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024189 ± 0.00113896 (W 0.000113698) | 0.049318 ± 0.00319375 (W 0.00333152) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.073777 ± 0.000674794 (W 0.000857338) | 0.201384 ± 0.00238532 (W 0.0127369) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.097007 ± 0.000481352 (W 0.00141612) | 0.225173 ± 0.00436979 (W 0.0110341) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.215583 ± 0.00274789 (W 0.00184224) | 0.899111 ± 0.0726623 (W 0.0561599) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.329269 ± 0.00156342 (W 0.0012354) | 1.08834 ± 0.0384229 (W 0.0345979) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0006 ± 0 (W 2.1312e-05) | 0.0005 ± 5.7735e-06 (W 1e-05) | 0.00052 ± 1.1547e-05 (W 2.70185e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00128 ± 1.52753e-05 (W 2.73861e-05) | 0.0011 ± 2.08167e-05 (W 2.16795e-05) | 0.00093 ± 5.7735e-06 (W 3.28634e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00204 ± 1e-05 (W 4.20714e-05) | 0.0018 ± 3.51188e-05 (W 1.41421e-05) | 0.00133 ± 5.7735e-06 (W 2.93292e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00305 ± 2.60832e-05 (W 5.35724e-05) | 0.00274 ± 1.52753e-05 (W 4.3359e-05) | 0.00181 ± 1e-05 (W 2.65932e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.69× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.0076 ± 2.08167e-05 (W 7.6467e-05) | 0.00703 ± 1.48436e-05 (W 6.14589e-05) | 0.00385 ± 2.08167e-05 (W 3.17836e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.97× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02058 ± 6.08276e-05 (W 0.000110373) | 0.021129 ± 0.000140631 (W 0.000275471) | 0.009909 ± 0.000206705 (W 5.29934e-05) | · | 🔴 colmat 2.08× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00422 ± 4.04145e-05 (W 4.83136e-05) | 0.00402 ± 6.1101e-05 (W 2.87263e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00523 ± 7.68136e-05 (W 5.56255e-05) | 0.00496 ± 6.69104e-05 (W 4.0917e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012669 ± 0.000140962 (W 8.91027e-05) | 0.017509 ± 0.000319808 (W 0.000794144) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01421 ± 3.66106e-05 (W 5.54734e-05) | 0.020029 ± 0.00198598 (W 0.00223341) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.026069 ± 0.000286182 (W 0.000185554) | 0.047839 ± 0.00559909 (W 0.00313087) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.028599 ± 0.000326241 (W 0.000265556) | 0.051359 ± 0.0045194 (W 0.00454955) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.054509 ± 0.00036455 (W 0.00069584) | 0.102627 ± 0.00255655 (W 0.00584547) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.061428 ± 0.000212211 (W 0.000719451) | 0.105476 ± 0.000957356 (W 0.0068886) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.178754 ± 0.00127812 (W 0.00140679) | 0.440206 ± 0.0142517 (W 0.0210523) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.212783 ± 0.000527352 (W 0.00245768) | 0.467585 ± 0.0126969 (W 0.0130416) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.549992 ± 0.00414877 (W 0.00445677) | 1.99217 ± 0.144663 (W 0.0394476) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.717997 ± 0.00416998 (W 0.00623234) | 2.18228 ± 0.0572115 (W 0.0473571) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005739 ± 4.00042e-05 (W 4.21213e-05) | 0.047469 ± 0.00243989 (W 0.00178081) | - | 🔵 colmat 8.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.019579 ± 0.000306285 (W 0.00013073) | 0.238463 ± 0.00504167 (W 0.00730398) | - | 🔵 colmat 12.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.043269 ± 0.000247771 (W 0.0002943) | 0.497964 ± 0.0101654 (W 0.00674805) | - | 🔵 colmat 11.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.079348 ± 0.000180436 (W 0.00041606) | 0.762255 ± 0.00703562 (W 0.00602045) | - | 🔵 colmat 9.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.386527 ± 0.00121562 (W 0.00282734) | 2.04659 ± 0.0235269 (W 0.0189207) | - | 🔵 colmat 5.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.08206 ± 0.00499918 (W 0.00438029) | 5.83115 ± 0.385179 (W 0.052251) | - | 🔵 colmat 5.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01145 ± 0.000265249 (W 0.000213228) | 0.053128 ± 0.000410764 (W 0.0019702) | - | 🔵 colmat 4.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012859 ± 0.000178214 (W 0.000166986) | 0.054848 ± 0.00258163 (W 0.0014693) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.037609 ± 0.000277921 (W 0.000335548) | 0.281011 ± 0.00525946 (W 0.0034923) | - | 🔵 colmat 7.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.040499 ± 0.000491155 (W 0.000299255) | 0.285951 ± 0.00707254 (W 0.00438854) | - | 🔵 colmat 7.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.095787 ± 0.000498932 (W 0.000833049) | 0.591821 ± 0.101318 (W 0.0109278) | - | 🔵 colmat 6.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.102897 ± 0.000372424 (W 0.000615488) | 0.60666 ± 0.00576042 (W 0.0123456) | - | 🔵 colmat 5.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.158975 ± 0.00303217 (W 0.00107323) | 1.05561 ± 0.0271759 (W 0.0159967) | - | 🔵 colmat 6.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.194864 ± 0.00142927 (W 0.00205702) | 1.09533 ± 0.0431353 (W 0.12757) | - | 🔵 colmat 5.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.483935 ± 0.00496252 (W 0.00183754) | 2.60373 ± 8.92521 (W 0.0258535) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 0.698578 ± 0.00453531 (W 0.00534739) | 2.7148 ± 0.0480708 (W 0.0503326) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.46011 ± 0.00288612 (W 0.00413607) | 7.80418 ± 0.106239 (W 0.0786695) | - | 🔵 colmat 5.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.29913 ± 0.0119286 (W 0.0107511) | 8.54585 ± 0.356642 (W 0.94555) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032909 ± 0.00026839 (W 7.89303e-05) | 0.072998 ± 0.000269506 (W 0.000139715) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033169 ± 0.000295014 (W 8.78635e-05) | 0.073328 ± 0.000181751 (W 0.000836761) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115647 ± 6.6335e-05 (W 0.000322796) | 0.266892 ± 0.000785366 (W 0.000957777) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.117946 ± 0.000607223 (W 0.000306085) | 0.266241 ± 0.00050329 (W 0.00176637) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.255932 ± 0.00260895 (W 0.000840292) | 0.573622 ± 0.0020567 (W 0.000886246) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.257342 ± 0.000829237 (W 0.00061841) | 0.571332 ± 0.00390291 (W 0.00144571) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.527153 ± 0.0023882 (W 0.00284455) | 0.933779 ± 0.00191638 (W 0.00291137) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.526993 ± 0.00342755 (W 0.00287638) | 0.933391 ± 0.00374998 (W 0.00246484) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.3703 ± 0.0220276 (W 0.0709752) | 4.81671 ± 0.00628474 (W 0.00531114) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.36293 ± 0.0078005 (W 0.0065746) | 4.85363 ± 0.00960235 (W 0.0137104) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 9.35683 ± 0.321872 (W 0.704294) | 20.939 ± 0.348604 (W 0.913711) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 9.05443 ± 0.107247 (W 0.0324928) | 21.3099 ± 0.139083 (W 0.105101) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.086868 ± 0.000390547 (W 0.00032639) | 0.097027 ± 0.000314696 (W 0.000644414) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.087057 ± 0.00103184 (W 0.000348688) | 0.097167 ± 0.000895842 (W 0.000700641) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.285012 ± 0.000893376 (W 0.00191426) | 0.400827 ± 0.00156869 (W 0.00566071) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.30041 ± 0.00507018 (W 0.0039373) | 0.403168 ± 0.00330013 (W 0.00527481) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.63853 ± 0.00335463 (W 0.00242726) | 1.18052 ± 0.0224559 (W 0.00566212) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.64058 ± 0.00475266 (W 0.0018067) | 1.18815 ± 0.012404 (W 0.00962965) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.11535 ± 0.00357387 (W 0.00429563) | 1.70919 ± 0.0406939 (W 0.0338193) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.11985 ± 0.00475159 (W 0.00624028) | 1.70787 ± 0.0532933 (W 0.0204708) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1` | 4.19731 ± 0.030285 (W 0.222984) | 7.05749 ± 0.0544672 (W 0.0376478) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.01959 ± 0.00990897 (W 0.00767535) | 7.10483 ± 0.0425228 (W 0.0378335) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 15.7925 ± 0.185249 (W 0.129483) | 27.7137 ± 0.0870778 (W 0.322105) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 15.7801 ± 0.0470973 (W 0.893257) | 27.8242 ± 0.237222 (W 0.275447) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.044509 ± 0.000289194 (W 0.000615089) | 0.057408 ± 0.000561456 (W 0.000144568) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.044828 ± 0.000735443 (W 0.000227016) | 0.057858 ± 0.000215917 (W 0.000736031) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112456 ± 0.000905152 (W 0.000532158) | 0.233542 ± 0.00164757 (W 0.00332434) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.113486 ± 0.000828463 (W 0.000850694) | 0.233833 ± 0.00193 (W 0.0025996) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.248081 ± 0.00138999 (W 0.00171822) | 0.58915 ± 0.00161482 (W 0.00445667) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.250202 ± 0.00642545 (W 0.00155152) | 0.590821 ± 0.0199184 (W 0.00811715) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.374568 ± 0.000987725 (W 0.00237945) | 1.17089 ± 0.00646581 (W 0.00543625) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.378658 ± 0.0022519 (W 0.00135103) | 1.17777 ± 0.00201566 (W 0.00685035) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.4474 ± 0.00614737 (W 0.00625952) | 3.29259 ± 0.0133324 (W 0.0555767) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.46696 ± 0.00516064 (W 0.00672675) | 3.43952 ± 0.0444896 (W 0.0942763) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.29989 ± 0.0216759 (W 0.0246974) | 12.2066 ± 0.253808 (W 0.11621) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.30602 ± 0.0565931 (W 0.0141315) | 12.5301 ± 0.0498117 (W 0.141378) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00341 ± 8.02081e-05 (W 8.21584e-05) | 0.004739 ± 0.000115659 (W 0.000287837) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00351 ± 6.51178e-05 (W 5.88405e-05) | 0.00501 ± 0.000397366 (W 0.000443137) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.011389 ± 6.05833e-05 (W 0.000192238) | 0.038399 ± 0.00249904 (W 0.00201531) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01095 ± 0.000125607 (W 0.000251952) | 0.038258 ± 0.000904157 (W 0.000818575) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018239 ± 0.000146401 (W 0.000202085) | 0.049229 ± 0.00193508 (W 0.00231401) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01831 ± 0.000261878 (W 0.000264366) | 0.045898 ± 0.0022926 (W 0.0021953) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.025649 ± 0.000294618 (W 0.000872839) | 0.080807 ± 0.000419563 (W 0.00535228) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.026969 ± 0.00027074 (W 0.000373658) | 0.079878 ± 0.00453093 (W 0.00578664) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.084517 ± 0.00116429 (W 0.00211597) | 0.375958 ± 0.00390472 (W 0.0230697) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.084257 ± 0.000367469 (W 0.000870101) | 0.378548 ± 0.0149215 (W 0.0200842) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.361538 ± 0.00222317 (W 0.0030632) | 1.25146 ± 0.122005 (W 0.0984899) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.360869 ± 0.0033249 (W 0.00322972) | 1.25977 ± 0.00218834 (W 0.0741727) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0066 ± 5.2915e-05 (W 4.9105e-05) | 0.00653 ± 1.1547e-05 (W 3.06137e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00821 ± 9.53939e-05 (W 3.9436e-05) | 0.00631 ± 6.55744e-05 (W 8.16774e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.039189 ± 0.000713573 (W 0.000922819) | 0.034729 ± 0.0017674 (W 0.00191493) | - | 🔴 colmat 1.13× slower than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.038229 ± 0.000388832 (W 0.000425726) | 0.028649 ± 0.07111 (W 0.00516465) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.080068 ± 0.00159202 (W 0.00153065) | 0.088487 ± 0.00881421 (W 0.00658041) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.082557 ± 0.000711941 (W 0.0011969) | 0.079687 ± 0.00364597 (W 0.00795987) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.167035 ± 0.000563205 (W 0.00285925) | 0.210504 ± 0.00830648 (W 0.00946901) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.126416 ± 0.000301364 (W 0.000525878) | 0.159745 ± 0.0132502 (W 0.0140214) | - | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.400118 ± 0.000268211 (W 0.0033886) | 1.59346 ± 0.0205469 (W 0.0169344) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.64594 ± 0.0128613 (W 0.0035955) | 0.713867 ± 0.0320344 (W 0.0519021) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.42023 ± 0.00233255 (W 0.00936568) | 8.68619 ± 0.0559065 (W 0.0737685) | - | 🔵 colmat 6.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.62735 ± 0.029788 (W 0.00524015) | 4.86542 ± 0.187063 (W 0.175503) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010289 ± 0.00020664 (W 8.18425e-05) | 0.007009 ± 4.00042e-05 (W 5.33217e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01331 ± 0.000135525 (W 0.000129338) | 0.00821 ± 9.2376e-05 (W 3.7112e-05) | - | 🔴 colmat 1.62× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.043219 ± 0.00040492 (W 0.000121681) | 0.035199 ± 4e-05 (W 0.000850265) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.052038 ± 0.00579528 (W 0.000134504) | 0.038479 ± 0.000101489 (W 9.23699e-05) | - | 🔴 colmat 1.35× slower than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n96/b1` | 0.130796 ± 0.00151017 (W 0.000820334) | 0.102357 ± 0.000369942 (W 0.00146744) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.158484 ± 0.00208179 (W 0.00207383) | 0.110916 ± 0.00125301 (W 0.000998905) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.329779 ± 0.00065582 (W 0.00321365) | 0.235583 ± 0.000444736 (W 0.00231983) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.332279 ± 0.000834126 (W 0.00224605) | 0.256262 ± 0.000312143 (W 0.00169948) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.23379 ± 0.114327 (W 0.0358469) | 2.26103 ± 0.00731109 (W 0.00521157) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.4197 ± 0.120342 (W 0.00369207) | 2.19611 ± 0.00201524 (W 0.0044457) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 3.99053 ± 0.0389299 (W 0.0192931) | 13.1333 ± 6.29228 (W 0.103289) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.88036 ± 0.0167122 (W 0.0240617) | 13.4751 ± 0.710446 (W 0.0774951) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008069 ± 1.57162e-05 (W 2.30695e-05) | 0.007439 ± 4.17971e-05 (W 2.3435e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008149 ± 2.25167e-05 (W 5.51026e-05) | 0.008029 ± 2.58908e-05 (W 3.67328e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.045368 ± 0.000245832 (W 6.76188e-05) | 0.059098 ± 0.000123423 (W 2.48998e-05) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044599 ± 0.00015308 (W 9.07375e-05) | 0.044508 ± 8.45596e-05 (W 0.000157157) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071078 ± 0.000258134 (W 0.000200513) | 0.097807 ± 0.00284992 (W 0.00427605) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.071087 ± 0.000355017 (W 0.00029311) | 0.080108 ± 0.00158817 (W 0.00325323) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122686 ± 0.000379781 (W 0.000659143) | 0.161405 ± 0.00531295 (W 0.0045875) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.125996 ± 0.000647328 (W 0.00085658) | 0.137745 ± 0.0075616 (W 0.00531159) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.354299 ± 0.00116518 (W 0.00229679) | 0.598251 ± 0.0102013 (W 0.171246) | - | 🔵 colmat 1.69× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.374438 ± 0.000846542 (W 0.00212904) | 0.498935 ± 0.0108384 (W 0.0161169) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.973469 ± 0.000862992 (W 0.00256154) | 2.09305 ± 0.211644 (W 0.145949) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.10672 ± 0.0064151 (W 0.00551326) | 2.2349 ± 0.0117903 (W 0.0196837) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00077 ± 1e-05 (W 4.91935e-05) | 0.00062 ± 2.08167e-05 (W 1.41421e-05) | 0.00095 ± 5.7735e-06 (W 2.88097e-05) | 🔴 colmat 1.24× slower than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00173 ± 1.52753e-05 (W 4.50555e-05) | 0.00146 ± 1.1547e-05 (W 3.11448e-05) | 0.00187 ± 5.7735e-06 (W 3.11448e-05) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00296 ± 2.08167e-05 (W 0.000162281) | 0.0026 ± 1.1547e-05 (W 2.09093e-05) | 0.00287 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.14× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00424 ± 2.3094e-05 (W 4.34074e-05) | 0.00369 ± 1.1547e-05 (W 3.76829e-05) | 0.00402 ± 5.7735e-06 (W 1.93959e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01212 ± 0.000121821 (W 0.000120234) | 0.00991 ± 6.68356e-05 (W 3.4703e-05) | 0.00957 ± 5.7735e-07 (W 3.30802e-05) | 🔴 colmat 1.22× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.029949 ± 0.000314802 (W 0.000408191) | 0.027959 ± 0.000260576 (W 0.000253612) | 0.028639 ± 0.000232451 (W 0.000258244) | 🔴 colmat 1.07× slower than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007189 ± 3.4356e-05 (W 6.5865e-05) | 0.007129 ± 2.00083e-05 (W 2.5499e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00922 ± 4.55741e-05 (W 3.38703e-05) | 0.0074 ± 1.09697e-05 (W 0.000114862) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.034399 ± 0.000585007 (W 0.00120806) | 0.033119 ± 0.000141892 (W 0.00222616) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.039119 ± 0.000777003 (W 0.000460024) | 0.028639 ± 0.000505008 (W 0.00489749) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.073817 ± 0.00173978 (W 0.00185584) | 0.075948 ± 0.00657293 (W 0.00544251) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.085187 ± 0.000700095 (W 0.000497734) | 0.073078 ± 0.00650579 (W 0.009194) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.124846 ± 0.000805564 (W 0.00216879) | 0.173445 ± 0.00287219 (W 0.00679411) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.127016 ± 0.000113578 (W 0.000566983) | 0.142355 ± 0.0148415 (W 0.0147567) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.371619 ± 0.0015949 (W 0.00221489) | 1.2085 ± 0.007819 (W 0.0117647) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.445716 ± 0.00502777 (W 0.00283247) | 0.653189 ± 0.0152894 (W 0.0216859) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.21689 ± 0.00175804 (W 0.0020128) | 7.12416 ± 0.0235666 (W 0.0534761) | - | 🔵 colmat 5.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.69487 ± 0.00371496 (W 0.00615485) | 4.54515 ± 0.0585102 (W 0.0728998) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01926 ± 0.000170647 (W 0.000136456) | 0.058058 ± 0.000410041 (W 0.00207833) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.056138 ± 0.000940018 (W 0.000330568) | 0.30857 ± 0.000914506 (W 0.00628283) | - | 🔵 colmat 5.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.170755 ± 0.00421673 (W 0.0014039) | 0.601081 ± 0.0177045 (W 0.0115094) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.260652 ± 0.00417601 (W 0.0019488) | 0.93194 ± 0.023454 (W 0.0116061) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.702388 ± 0.000975392 (W 0.00406962) | 3.36927 ± 0.0296503 (W 0.0165476) | - | 🔵 colmat 4.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.05986 ± 0.0491726 (W 0.00797197) | 15.0685 ± 0.361155 (W 1.20587) | - | 🔵 colmat 7.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033209 ± 6.65833e-05 (W 0.000106641) | 0.071488 ± 0.00182541 (W 0.00125817) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.024339 ± 9.0185e-05 (W 4.9982e-05) | 0.065828 ± 0.00140897 (W 0.00147609) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.098327 ± 0.000687685 (W 0.000930715) | 0.361098 ± 0.00209825 (W 0.00558479) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.089127 ± 0.00141322 (W 0.000518657) | 0.31167 ± 0.00295458 (W 0.00550397) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.261201 ± 0.000165561 (W 0.0014683) | 0.742367 ± 0.0182234 (W 0.0074283) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.260462 ± 0.00140322 (W 0.00245942) | 0.662829 ± 0.0144051 (W 0.00719154) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.391488 ± 0.00296476 (W 0.00569473) | 1.18219 ± 0.020637 (W 0.0166823) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.412376 ± 0.00418562 (W 0.0023747) | 1.02577 ± 0.00499856 (W 0.00590757) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.92767 ± 0.0033895 (W 0.00645765) | 3.96898 ± 0.0159498 (W 0.0303073) | - | 🔵 colmat 4.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.34096 ± 0.0749241 (W 0.0402214) | 3.38686 ± 0.0448157 (W 0.0504694) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.93726 ± 0.00036625 (W 0.00792458) | 19.399 ± 0.650247 (W 1.47559) | - | 🔵 colmat 6.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 4.54018 ± 0.0310753 (W 0.00940751) | 12.2482 ± 0.688272 (W 0.168713) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038739 ± 0.000105987 (W 4.4308e-05) | 0.078568 ± 0.000291497 (W 0.000323183) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039039 ± 0.000261024 (W 0.000111374) | 0.079978 ± 0.000258374 (W 0.000157077) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146475 ± 0.000230565 (W 0.000344378) | 0.300341 ± 0.000900074 (W 0.000965831) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.147506 ± 0.000530396 (W 0.000228233) | 0.30189 ± 0.00065168 (W 0.000945005) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.440726 ± 0.00244324 (W 0.0026649) | 0.691089 ± 0.00202595 (W 0.0015583) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.440466 ± 0.00504494 (W 0.00324433) | 0.690888 ± 0.00298468 (W 0.00199947) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.04935 ± 0.00766045 (W 0.00411799) | 1.21611 ± 0.0043763 (W 0.00459531) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.054 ± 0.00435566 (W 0.00199862) | 1.22082 ± 0.00419394 (W 0.00457995) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.77255 ± 0.00853881 (W 0.00431202) | 7.36226 ± 0.0266127 (W 0.0100249) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.78551 ± 0.306187 (W 0.00951688) | 7.55615 ± 0.0342615 (W 0.0155615) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 14.8654 ± 0.33231 (W 0.876704) | 32.1069 ± 0.268002 (W 0.22056) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 14.6627 ± 0.0484868 (W 0.0457118) | 32.0424 ± 1.19497 (W 0.31002) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.103347 ± 0.000545802 (W 0.000180375) | 0.112377 ± 9.56399e-05 (W 0.000966099) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.103687 ± 0.000150111 (W 0.000105954) | 0.113927 ± 0.000409655 (W 0.000711799) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.385407 ± 0.00236445 (W 0.00129578) | 0.440526 ± 0.00401698 (W 0.00229006) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.388278 ± 0.000111505 (W 0.0022744) | 0.443037 ± 0.011683 (W 0.00256983) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.860773 ± 0.00464695 (W 0.00296058) | 1.31066 ± 0.0137082 (W 0.00867279) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.867694 ± 0.00272494 (W 0.00393728) | 1.32354 ± 0.0181091 (W 0.010902) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.71852 ± 0.00907836 (W 0.00674148) | 1.86075 ± 0.0125958 (W 0.00781275) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.71893 ± 0.00439144 (W 0.00376928) | 1.88389 ± 0.0220176 (W 0.0256714) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.21648 ± 0.0113191 (W 0.00944382) | 9.89029 ± 0.0358235 (W 0.0856257) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.24279 ± 0.0205762 (W 0.00811794) | 10.0756 ± 0.675154 (W 0.740151) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 23.518 ± 0.767943 (W 0.0597595) | 42.0866 ± 0.26595 (W 1.17485) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 23.6806 ± 0.0326942 (W 0.121564) | 42.6077 ± 0.295079 (W 1.23163) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055669 ± 0.000113873 (W 0.000184128) | 0.068718 ± 0.00037099 (W 0.000116671) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.054978 ± 0.000437181 (W 0.000404254) | 0.069588 ± 0.000245439 (W 0.000144766) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166255 ± 0.00868052 (W 0.00179149) | 0.265032 ± 0.00224177 (W 0.00129034) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1 [api-inclusive]` | 0.164795 ± 0.000436463 (W 0.000976941) | 0.270621 ± 0.0946025 (W 0.00144954) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 0.357329 ± 0.00541611 (W 0.00193374) | 0.63727 ± 0.00338259 (W 0.00430336) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.354339 ± 0.0041954 (W 0.001781) | 0.63912 ± 0.0426309 (W 0.0051252) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.607781 ± 0.00646757 (W 0.00240538) | 1.26003 ± 0.00436478 (W 0.0073988) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.612991 ± 0.00168742 (W 0.00191995) | 1.27012 ± 0.0123127 (W 0.00521727) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.29161 ± 0.0404722 (W 0.00739484) | 4.79935 ± 0.184325 (W 0.110443) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.30977 ± 0.0308031 (W 0.0119483) | 4.68444 ± 0.132061 (W 0.122642) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 7.84491 ± 0.0485771 (W 0.0348304) | 18.6167 ± 0.258417 (W 0.312515) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.34454 ± 0.731706 (W 0.920916) | 18.0227 ± 0.300198 (W 0.101829) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008759 ± 0.000168465 (W 0.000287552) | 0.01005 ± 0.000378197 (W 0.00048082) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.008919 ± 0.000331286 (W 0.000691236) | 0.009749 ± 0.000115327 (W 0.000423704) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.02005 ± 0.000100201 (W 0.000273185) | 0.030099 ± 0.00149694 (W 0.00281828) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.02135 ± 8.09135e-05 (W 0.000205305) | 0.033559 ± 0.00403484 (W 0.00307962) | - | 🔵 colmat 1.57× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.037828 ± 0.000294618 (W 0.000491688) | 0.080977 ± 0.00294939 (W 0.00402459) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.037239 ± 0.000639557 (W 0.000421279) | 0.084818 ± 0.00244786 (W 0.00729679) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.053868 ± 0.000591343 (W 0.000734309) | 0.120396 ± 0.00390745 (W 0.00818837) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.054108 ± 0.000535942 (W 0.000841963) | 0.127916 ± 0.00329081 (W 0.00859652) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.204603 ± 0.000232265 (W 0.00269441) | 0.598611 ± 0.0264785 (W 0.0252253) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.205734 ± 0.000306769 (W 0.00253944) | 0.594401 ± 0.0141024 (W 0.0284927) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.34003 ± 0.00681225 (W 0.111791) | 1.78639 ± 0.0284409 (W 0.102437) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.32876 ± 0.179374 (W 0.204528) | 1.79047 ± 0.0269799 (W 0.0783842) | - | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00565 ± 1e-05 (W 6.9139e-05) | 0.00519 ± 1e-05 (W 4.01398e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0068 ± 4.10731e-05 (W 7.40898e-05) | 0.00616 ± 4.58258e-05 (W 4.35109e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028989 ± 6.245e-05 (W 0.000353101) | 0.023319 ± 0.000115326 (W 0.00292618) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.032109 ± 0.000484458 (W 0.000380684) | 0.027649 ± 0.00178422 (W 0.00396224) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.058048 ± 0.000108583 (W 0.000500601) | 0.063428 ± 0.00586632 (W 0.00692698) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.073797 ± 0.000895712 (W 0.000637837) | 0.065508 ± 0.00173552 (W 0.00946039) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.097047 ± 0.000542433 (W 0.00169202) | 0.114936 ± 0.0110841 (W 0.00750372) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.114326 ± 0.000893663 (W 0.000582459) | 0.130876 ± 0.00965145 (W 0.0136521) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.342999 ± 0.00310266 (W 0.00313127) | 0.610871 ± 0.00945197 (W 0.0389279) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.582611 ± 0.0534599 (W 0.276327) | 0.64612 ± 0.0254929 (W 0.0504118) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.22785 ± 0.00976691 (W 0.00926807) | 2.63976 ± 0.0278738 (W 0.0735437) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.20062 ± 0.0270257 (W 0.00424667) | 2.90499 ± 0.0494007 (W 0.105899) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010589 ± 0.00140694 (W 5.52829e-05) | 0.006969 ± 3.06649e-05 (W 4.25946e-05) | - | 🔴 colmat 1.52× slower than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01188 ± 0.000120708 (W 0.000184413) | 0.00806 ± 3.9879e-05 (W 9.44362e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.044738 ± 0.000736569 (W 0.00010417) | 0.035269 ± 0.000113725 (W 6.22093e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.046369 ± 0.00027335 (W 4.04512e-05) | 0.037898 ± 9.78621e-05 (W 4.83549e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.134265 ± 0.000648267 (W 0.00110801) | 0.102417 ± 0.000130512 (W 0.000104882) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.146725 ± 0.000957325 (W 0.000807636) | 0.110047 ± 9.80833e-05 (W 0.00161454) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.302191 ± 0.00413123 (W 0.00379751) | 0.234292 ± 0.000550424 (W 0.00172395) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.31769 ± 0.00251351 (W 0.00362682) | 0.240872 ± 0.00100486 (W 0.00151631) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.13128 ± 0.00755834 (W 0.00584275) | 2.0855 ± 0.00464906 (W 0.0119209) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.31454 ± 0.00686217 (W 0.0115315) | 2.08819 ± 0.00449911 (W 0.00333088) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.78152 ± 0.411627 (W 0.0301278) | 11.6668 ± 0.0381592 (W 0.139701) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.50299 ± 0.0514576 (W 0.0136975) | 11.3882 ± 0.0417907 (W 0.0500815) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00771 ± 2.04206e-05 (W 2.77164e-05) | 0.007689 ± 1.76163e-05 (W 3.994e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008109 ± 4.50592e-05 (W 4.82411e-05) | 0.008069 ± 4.20357e-05 (W 5.35836e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043658 ± 0.000135574 (W 9.68623e-05) | 0.043568 ± 6.48614e-05 (W 0.000127508) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044698 ± 0.000240306 (W 4.1028e-05) | 0.044588 ± 0.000159939 (W 0.000138117) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.067868 ± 7.07602e-05 (W 0.000458286) | 0.077367 ± 0.106018 (W 0.00332261) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.071427 ± 0.000377739 (W 0.00020737) | 0.081888 ± 0.0040364 (W 0.003719) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.114807 ± 0.000480139 (W 0.00048188) | 0.127345 ± 0.00484446 (W 0.00696734) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.122756 ± 0.000407226 (W 0.000271846) | 0.137265 ± 0.00385361 (W 0.00661612) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.30363 ± 0.00103905 (W 0.00221553) | 0.392378 ± 0.00635223 (W 0.013114) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.342989 ± 0.0010052 (W 0.00189191) | 0.452506 ± 0.0248778 (W 0.0311304) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.784595 ± 0.00280418 (W 0.00447479) | 1.27571 ± 0.0207746 (W 0.0235184) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.961129 ± 0.00224771 (W 0.00180452) | 1.5073 ± 0.00965399 (W 0.0211946) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00079 ± 1e-05 (W 3.78153e-05) | 0.00075 ± 0 (W 1.51658e-05) | 0.00071 ± 0 (W 3.16228e-05) | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.95 of the difference) | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00181 ± 1.52753e-05 (W 0.000115888) | 0.00175 ± 1.1547e-05 (W 2.84816e-05) | 0.00147 ± 5.7735e-06 (W 3.04959e-05) | · | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00296 ± 1e-05 (W 3.86937e-05) | 0.00287 ± 1.1547e-05 (W 2.88097e-05) | 0.00238 ± 2.08167e-05 (W 2.82843e-05) | · | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0044 ± 1.78979e-05 (W 4.76445e-05) | 0.00429 ± 3.51188e-05 (W 3.08901e-05) | 0.00348 ± 9.50438e-06 (W 3.50714e-05) | · | 🔴 colmat 1.26× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01316 ± 0.000126623 (W 0.000122173) | 0.010349 ± 1.0504e-05 (W 4.34546e-05) | 0.00963 ± 5.97523e-05 (W 3.06806e-05) | 🔴 colmat 1.27× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.037109 ± 0.000283549 (W 0.00047166) | 0.035888 ± 0.000136273 (W 0.000665254) | 0.031199 ± 1.73205e-05 (W 0.000180914) | · | 🔴 colmat 1.19× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00639 ± 3.78594e-05 (W 5.33592e-05) | 0.00581 ± 3.51188e-05 (W 3.11641e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00765 ± 3.78594e-05 (W 5.86362e-05) | 0.00701 ± 4.63717e-05 (W 3.94753e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031019 ± 0.000342199 (W 0.00050013) | 0.02536 ± 0.000425829 (W 0.00287132) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.033369 ± 9.32577e-05 (W 0.000565995) | 0.029199 ± 0.00151744 (W 0.00357319) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.060139 ± 0.000173696 (W 0.000747632) | 0.061328 ± 0.00401383 (W 0.00601476) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.076428 ± 0.000495008 (W 0.0008799) | 0.074987 ± 0.00612999 (W 0.00690577) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.096227 ± 0.000251462 (W 0.000723167) | 0.115297 ± 0.00993069 (W 0.0114452) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.99 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.114156 ± 0.000787329 (W 0.000733719) | 0.127346 ± 0.00638637 (W 0.0143219) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.31328 ± 0.00107969 (W 0.00261379) | 0.505684 ± 0.0105165 (W 0.0240383) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.388897 ± 0.00110905 (W 0.00208706) | 0.563123 ± 0.0235559 (W 0.0421298) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.02359 ± 0.00217539 (W 0.00219322) | 2.24143 ± 0.0300145 (W 0.065778) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.47884 ± 0.00604767 (W 0.00711617) | 2.71957 ± 0.0419799 (W 0.0487636) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00914 ± 5.68624e-05 (W 4.41271e-05) | 0.050679 ± 0.000909209 (W 0.000937738) | - | 🔵 colmat 5.54× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040079 ± 0.000650308 (W 6.51713e-05) | 0.254272 ± 0.00153095 (W 0.00382049) | - | 🔵 colmat 6.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.146956 ± 0.00212601 (W 0.000798865) | 0.531873 ± 0.0208123 (W 0.00986021) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.219283 ± 0.000500033 (W 0.00158637) | 0.746746 ± 0.010628 (W 0.00503323) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.632761 ± 0.00585278 (W 0.00385953) | 2.28971 ± 0.0072052 (W 0.0273283) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.84807 ± 0.00358604 (W 0.00374982) | 6.59879 ± 1.13241 (W 0.0966183) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021189 ± 5.08953e-05 (W 3.00217e-05) | 0.065218 ± 0.00105765 (W 0.000836319) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.022779 ± 5.80259e-05 (W 5.7543e-05) | 0.067478 ± 0.000690821 (W 0.00143936) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.078728 ± 0.000330939 (W 0.000433281) | 0.31507 ± 0.00633427 (W 0.00505589) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.088128 ± 0.00119971 (W 0.000661577) | 0.31907 ± 0.00358673 (W 0.00469102) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.213793 ± 0.00100062 (W 0.00112859) | 0.65118 ± 0.022956 (W 0.00762615) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.254642 ± 0.00177475 (W 0.00224077) | 0.663959 ± 0.00715295 (W 0.0108833) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.307491 ± 0.00153501 (W 0.00212145) | 0.993769 ± 0.0344504 (W 0.0127702) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.411457 ± 0.017233 (W 0.00349229) | 1.02275 ± 0.0231428 (W 0.0472907) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.841693 ± 0.00199219 (W 0.0016819) | 2.86043 ± 0.0293544 (W 0.232928) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.25419 ± 0.00804031 (W 0.00358689) | 3.28514 ± 0.203211 (W 0.185635) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.66561 ± 0.0130884 (W 0.0410081) | 9.78655 ± 0.0286913 (W 0.121912) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.18701 ± 0.0267571 (W 0.00507012) | 10.0438 ± 0.0941952 (W 0.101812) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039459 ± 9.2376e-05 (W 7.26719e-05) | 0.078168 ± 0.000368963 (W 0.00068963) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039829 ± 6.62596e-05 (W 9.96052e-05) | 0.078808 ± 0.000174872 (W 0.000149011) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146156 ± 0.000291376 (W 0.000258819) | 0.297241 ± 0.000899483 (W 0.00105044) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.146245 ± 0.000671588 (W 0.000289239) | 0.296981 ± 0.000456257 (W 0.00109203) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.441106 ± 0.00337228 (W 0.00324359) | 0.689688 ± 0.000462699 (W 0.00149532) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.443146 ± 0.0084088 (W 0.00334412) | 0.685089 ± 0.00500561 (W 0.00145851) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.05446 ± 0.0116783 (W 0.00754755) | 1.20812 ± 0.00453949 (W 0.00471509) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.04632 ± 0.0046436 (W 0.0170008) | 1.20299 ± 0.00760021 (W 0.00601551) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.74794 ± 0.092821 (W 0.0108794) | 7.25926 ± 0.0239886 (W 0.116139) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.88463 ± 0.0884152 (W 0.00534807) | 7.5 ± 0.0154001 (W 0.0127014) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.3744 ± 0.266257 (W 0.0897451) | 30.8334 ± 0.618632 (W 1.11647) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.3431 ± 0.042973 (W 0.132923) | 30.6435 ± 0.571119 (W 0.352717) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.102747 ± 0.000138264 (W 0.00011254) | 0.114147 ± 0.000561415 (W 0.000681596) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.106247 ± 0.00102302 (W 0.000154082) | 0.115377 ± 0.000764912 (W 0.0010389) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.385069 ± 0.000772425 (W 0.00223067) | 0.452796 ± 0.00348813 (W 0.0027895) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.388298 ± 0.00189342 (W 0.00171695) | 0.456085 ± 0.0015062 (W 0.00314972) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.864324 ± 0.0986314 (W 0.13034) | 1.30944 ± 0.0124564 (W 0.00667484) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 0.871583 ± 0.0014468 (W 0.00437918) | 1.31795 ± 0.0116601 (W 0.00930685) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.70426 ± 0.0532041 (W 0.0309659) | 1.87338 ± 0.0305568 (W 0.272674) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.7138 ± 0.00330145 (W 0.00447074) | 1.8373 ± 0.0263232 (W 0.0138134) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.40875 ± 0.230035 (W 0.316064) | 9.77407 ± 0.0280049 (W 0.0506383) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 6.20458 ± 0.0137848 (W 0.0177436) | 9.90631 ± 0.0663339 (W 0.172033) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 21.7226 ± 0.0576504 (W 0.0937855) | 39.923 ± 0.258461 (W 2.12838) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 21.8819 ± 0.0348819 (W 0.673864) | 40.8158 ± 0.309699 (W 1.44958) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.054848 ± 0.000266271 (W 0.000427879) | 0.068577 ± 0.000240251 (W 0.000132311) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.055298 ± 0.00132102 (W 0.00071305) | 0.069468 ± 1.52753e-05 (W 0.000900148) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.162705 ± 0.00100955 (W 0.00119376) | 0.264902 ± 0.000887299 (W 0.00228008) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.164584 ± 0.000176466 (W 0.00130038) | 0.268352 ± 0.000981728 (W 0.002051) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.356909 ± 0.00342782 (W 0.00215841) | 0.63228 ± 0.0033723 (W 0.0046178) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.360088 ± 0.00148586 (W 0.00334588) | 0.63532 ± 0.00325425 (W 0.00578754) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.601771 ± 0.00570984 (W 0.00305981) | 1.26441 ± 0.00276097 (W 0.0055805) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.612851 ± 0.000912172 (W 0.00208025) | 1.27767 ± 0.00713457 (W 0.00604645) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.21323 ± 0.140485 (W 0.00920606) | 4.76945 ± 0.119218 (W 0.0597836) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.19788 ± 0.00917691 (W 0.0123584) | 4.76844 ± 0.0790988 (W 0.0732844) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 7.6191 ± 0.520141 (W 0.363653) | 17.1333 ± 0.217431 (W 0.264084) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 7.53144 ± 0.0300076 (W 0.0205904) | 17.3595 ± 0.138986 (W 0.164616) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00793 ± 0.000158745 (W 0.000158121) | 0.00966 ± 0.000463609 (W 0.000582962) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00782 ± 3.46458e-05 (W 0.000214988) | 0.00972 ± 0.000245846 (W 0.000413187) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.018919 ± 0.000139954 (W 0.00033993) | 0.030119 ± 0.000450037 (W 0.00440139) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.018499 ± 0.000247857 (W 0.000283699) | 0.031319 ± 0.000822456 (W 0.00308443) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.032969 ± 0.000324705 (W 0.000315008) | 0.078228 ± 0.000967178 (W 0.00457269) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.033359 ± 0.000524436 (W 0.000760084) | 0.078898 ± 0.00554897 (W 0.00506479) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.048418 ± 0.000215144 (W 0.000349157) | 0.120656 ± 0.00437493 (W 0.00536611) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.048248 ± 0.000626328 (W 0.000353832) | 0.121636 ± 0.00314045 (W 0.00563298) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.187934 ± 0.000363731 (W 0.00139752) | 0.563902 ± 0.0325651 (W 0.0365234) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.186434 ± 0.00158207 (W 0.00155051) | 0.556152 ± 0.0181266 (W 0.0370658) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.95366 ± 0.22723 (W 0.139605) | 1.70748 ± 0.0566855 (W 0.0572004) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.95637 ± 0.232364 (W 0.0890166) | 1.68863 ± 0.0351605 (W 0.0732077) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- harness commit: `06905cbfb8cbace247b71dbe9541ba58997b2c1e`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `657219a9141d94d4d2b40f1ea8f02451185526016483f8e703d3d39a93bfbb00`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-small-aocl-t16-b --regimes linalg-small,linalg-mid`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T093246Z-p276.2-small-aocl-t16-b/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2950325.541 kHz, median 2969717.0 kHz; max 51 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 8192 sample(s))  **WARNING: run0-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (379 sample(s) across 6 cell(s); recorded; run kept).**
</details>

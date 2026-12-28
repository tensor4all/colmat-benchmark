# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-25T22:26:03.345500Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.64%, worst 51.11% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 41 of 2136 engine cells exceed 5% and carry `!`; median within-process relative SD 0.32%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00439 ± 5e-05 (W 4.82701e-05) | 0.005259 ± 0.000127986 (W 3.31662e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00564 ± 6.35085e-05 (W 4.75836e-05) | 0.00483 ± 5.50757e-05 (W 5.77062e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014769 ± 0.000141952 (W 5.91041e-05) | 0.021659 ± 0.00032909 (W 0.00070279) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.018639 ± 6.89952e-05 (W 0.000117772) | 0.016579 ± 1.73205e-05 (W 0.000132428) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.033259 ± 0.000185203 (W 8.78635e-05) | 0.053068 ± 0.00117521 (W 0.000173569) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.046429 ± 0.0001253 (W 0.000308704) | 0.040938 ± 0.000285062 (W 0.0012322) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.059919 ± 0.000200517 (W 0.00086604) | 0.164665 ± 0.000467536 (W 0.00120543) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.072107 ± 9.88956e-05 (W 0.000171427) | 0.079887 ± 0.000497021 (W 0.000579149) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.282391 ± 0.000910018 (W 0.00106469) | 1.60504 ± 0.00426356 (W 0.00367346) | - | 🔵 colmat 5.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.520373 ± 0.00271951 (W 0.00285194) | 0.62726 ± 0.00492859 (W 0.0033831) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.83261 ± 0.00693909 (W 0.00411116) | 13.5465 ± 0.0330487 (W 0.0193921) | - | 🔵 colmat 7.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.65919 ± 0.005788 (W 0.0113688) | 5.3204 ± 0.0112049 (W 0.00669841) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0078 ± 8.09135e-05 (W 6.47086e-05) | 0.006029 ± 4.98698e-05 (W 4.34879e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010169 ± 8.05419e-05 (W 9.02347e-05) | 0.00714 ± 1.67432e-05 (W 4.91447e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.032679 ± 0.000108167 (W 9.39681e-05) | 0.028179 ± 0.00017657 (W 6.91375e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.039609 ± 0.000530754 (W 7.80141e-05) | 0.031039 ± 0.000151327 (W 0.000159468) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.088577 ± 0.00131933 (W 0.000192484) | 0.080097 ± 0.000576203 (W 0.000108983) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.107956 ± 0.000340882 (W 0.00153153) | 0.089927 ± 0.000265393 (W 0.000130384) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.225154 ± 0.00179994 (W 0.00087426) | 0.206054 ± 0.000204842 (W 0.00157493) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.206554 ± 0.0028299 (W 0.0010431) | 0.206384 ± 0.000744144 (W 0.00143631) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.33946 ± 0.00895178 (W 0.00163013) | 2.04964 ± 0.00805999 (W 0.00433701) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.43552 ± 0.00785589 (W 0.00561619) | 1.98644 ± 0.00778414 (W 0.0077273) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 10.5735 ± 0.0851364 (W 0.0181244) | 16.9303 ± 0.0316136 (W 0.0185759) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.9382 ± 0.0534291 (W 0.0157035) | 18.1717 ± 0.0307461 (W 0.0188315) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00216 ± 0.000117189 (W 1.87083e-05) | 0.0027 ± 0.000788226 (W 1.31985e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00216 ± 5.7735e-06 (W 3.83406e-05) | 0.00227 ± 1e-05 (W 4.06473e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00752 ± 5.19615e-05 (W 4.50555e-05) | 0.019159 ± 9.64365e-05 (W 1.36125e-05) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00755 ± 2.13776e-05 (W 5.20115e-05) | 0.01107 ± 1.52753e-05 (W 3.53299e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01654 ± 5.19615e-06 (W 6.86025e-05) | 0.101277 ± 0.000104403 (W 9.36483e-05) | - | 🔵 colmat 6.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.016509 ± 0.000105642 (W 0.000128562) | 0.02016 ± 0.000113725 (W 9.67486e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029849 ± 9.50438e-06 (W 6.81124e-05) | 0.181595 ± 8.55005e-05 (W 0.000728231) | - | 🔵 colmat 6.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.033919 ± 0.000137961 (W 0.000209412) | 0.041159 ± 2.82902e-05 (W 0.000340562) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.158516 ± 0.000765716 (W 0.00117118) | 0.500874 ± 0.000855422 (W 0.00298438) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.170655 ± 0.000637414 (W 0.00106152) | 0.206444 ± 0.000806976 (W 0.00103873) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.41072 ± 0.00557302 (W 0.00346787) | 2.14295 ± 0.00219937 (W 0.00344409) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.05296 ± 0.0188476 (W 0.00119641) | 1.79674 ± 0.00944064 (W 0.00464947) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00053 ± 5.7735e-06 (W 1.78885e-05) | 0.00046 ± 5.7735e-06 (W 1.41421e-05) | 0.00035 ± 0 (W 2.82843e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.51× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00119 ± 1e-05 (W 1.94936e-05) | 0.00105 ± 1e-05 (W 1.58114e-05) | 0.00073 ± 0 (W 1.78885e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.63× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00208 ± 1.1547e-05 (W 4.39318e-05) | 0.00186 ± 2.51661e-05 (W 2.70185e-05) | 0.00123 ± 5.7735e-06 (W 1.92354e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.69× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00298 ± 3.05505e-05 (W 5.94138e-05) | 0.00272 ± 3.21455e-05 (W 2.97523e-05) | 0.00182 ± 1e-05 (W 1.41421e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.64× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00872 ± 0.00015179 (W 0.000141821) | 0.00808 ± 5.03322e-05 (W 0.00010111) | 0.00526 ± 2.64575e-05 (W 2.20273e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.66× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030889 ± 0.000315119 (W 0.000193313) | 0.028839 ± 0.000225167 (W 0.000332009) | 0.021429 ± 9.55528e-05 (W 0.000167781) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00462 ± 4.04145e-05 (W 3.20936e-05) | 0.00573 ± 1.52753e-05 (W 5.36954e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006349 ± 3.61985e-05 (W 0.00011781) | 0.00557 ± 9.07377e-05 (W 0.000102957) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.013999 ± 6.80686e-05 (W 5.74395e-05) | 0.022869 ± 0.000111879 (W 7.60874e-05) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.019949 ± 4.98029e-05 (W 5.1974e-05) | 0.017729 ± 0.000118955 (W 8.79221e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029659 ± 0.000110604 (W 0.000120125) | 0.051958 ± 9.95004e-05 (W 0.000759154) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048578 ± 0.000713337 (W 0.00167158) | 0.041368 ± 0.000110092 (W 0.00164642) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053638 ± 0.000161658 (W 0.000177655) | 0.117527 ± 0.00234485 (W 0.00282119) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.073117 ± 0.000326951 (W 0.000119621) | 0.080448 ± 0.000280554 (W 0.000573089) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.246163 ± 0.000750773 (W 0.00207488) | 1.16071 ± 0.00620165 (W 0.00716694) | - | 🔵 colmat 4.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.360659 ± 0.00370785 (W 0.0013191) | 0.439316 ± 0.00134748 (W 0.00145594) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.55148 ± 0.001423 (W 0.00134313) | 9.2225 ± 0.0906191 (W 0.0227631) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.96389 ± 0.00308841 (W 0.00458879) | 4.41396 ± 0.0184255 (W 0.00717517) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.012119 ± 9.66454e-05 (W 0.000141712) | 0.01874 ± 0.000104644 (W 8.18676e-05) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.044708 ± 8.12835e-05 (W 0.00114052) | 0.083867 ± 0.000572626 (W 0.000151454) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.086557 ± 0.000420991 (W 0.000139876) | 0.181474 ± 0.000465224 (W 0.00106423) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.149535 ± 4.58258e-05 (W 0.000868383) | 0.330879 ± 0.000319297 (W 0.00126429) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.798905 ± 0.00595745 (W 0.00147873) | 1.6979 ± 0.00685228 (W 0.00507052) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.19382 ± 0.00966402 (W 0.00621737) | 12.5703 ± 0.873056 (W 0.0166309) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.019699 ± 3.78594e-05 (W 0.000136555) | 0.026459 ± 7.17658e-05 (W 0.000113566) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.0137 ± 0.000106381 (W 4.6854e-05) | 0.021419 ± 0.000129642 (W 0.000113992) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.067377 ± 0.000370406 (W 0.000183115) | 0.108757 ± 0.000290655 (W 0.000831976) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.048389 ± 0.000278083 (W 0.00119626) | 0.072887 ± 7.54343e-05 (W 0.00119611) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.136706 ± 0.000482804 (W 0.000578543) | 0.232773 ± 0.000969656 (W 0.00106309) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.136046 ± 0.000602107 (W 0.000878807) | 0.178544 ± 0.000326109 (W 0.001039) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.251852 ± 0.00042613 (W 0.000871998) | 0.431977 ± 0.000685908 (W 0.00121326) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.282261 ± 0.00235895 (W 0.00133455) | 0.33406 ± 0.000852884 (W 0.00187742) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.38325 ± 0.00562383 (W 0.00181902) | 2.25771 ± 0.00562355 (W 0.00488708) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.55754 ± 0.00073293 (W 0.00270803) | 1.61601 ± 0.016887 (W 0.00260207) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.88995 ± 0.473844 (W 0.0153741) | 19.7891 ± 0.0732139 (W 0.020716) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 8.90092 ± 0.145503 (W 0.0157884) | 10.6923 ± 0.0187284 (W 0.0287366) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039439 ± 0.000175529 (W 0.00013841) | 0.092997 ± 0.000222711 (W 7.90569e-05) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039578 ± 6.96443e-05 (W 0.00086825) | 0.093307 ± 0.000217348 (W 8.92205e-05) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.141236 ± 0.000253246 (W 0.000136544) | 0.343969 ± 0.000577437 (W 0.00114425) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.139516 ± 0.000137394 (W 0.0010081) | 0.342679 ± 0.000925322 (W 0.00250212) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.31743 ± 0.000231805 (W 0.000855938) | 0.784766 ± 0.000796771 (W 0.00120761) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.3185 ± 0.000383967 (W 0.00111852) | 0.784637 ± 0.000683143 (W 0.00110205) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.610271 ± 0.000723809 (W 0.00399115) | 1.77806 ± 0.00154044 (W 0.00166749) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.62403 ± 0.000880159 (W 0.00125971) | 1.78728 ± 0.00310692 (W 0.00322831) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.45776 ± 0.0404819 (W 0.00925028) | 8.21502 ± 0.0128825 (W 0.00984445) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.46064 ± 0.0102767 (W 0.0066929) | 8.19644 ± 0.0211429 (W 0.00772752) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 25.8756 ± 0.133059 (W 0.0546147) | 48.5415 ± 0.282751 (W 0.080472) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 25.955 ± 0.154385 (W 0.0544966) | 48.6128 ± 0.0670607 (W 0.0363684) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.103507 ± 0.000528488 (W 0.000859898) | 0.121486 ± 0.0005058 (W 0.000100768) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.104167 ± 8.7178e-05 (W 0.000148142) | 0.121446 ± 0.00220992 (W 0.000151609) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.421436 ± 0.00194697 (W 0.00108799) | 0.598521 ± 0.000896449 (W 0.000935867) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.424047 ± 0.00148281 (W 0.00139646) | 0.600261 ± 0.00132287 (W 0.00118928) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.959921 ± 0.00169956 (W 0.000635177) | 1.40542 ± 0.00328998 (W 0.0016805) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.96957 ± 0.000639042 (W 0.00104867) | 1.46433 ± 0.00219923 (W 0.0018131) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.74483 ± 0.00687961 (W 0.00252485) | 2.33019 ± 0.00731747 (W 0.00291764) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.74694 ± 0.00319055 (W 0.00188687) | 2.33964 ± 0.00367233 (W 0.00213495) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.19732 ± 0.00846137 (W 0.00941134) | 11.106 ± 0.0211597 (W 0.0112948) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 8.21618 ± 0.0125693 (W 0.00546847) | 11.1094 ± 0.0469377 (W 0.0139918) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 48.0341 ± 0.0725975 (W 0.107294) | 64.4102 ± 0.916451 (W 0.0235156) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 48.6851 ± 0.803507 (W 0.677083) | 64.9601 ± 0.921787 (W 0.0795173) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.067778 ± 0.000315647 (W 0.00023581) | 0.074538 ± 0.000199826 (W 0.000144984) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.067898 ± 0.00024 (W 0.000133387) | 0.074558 ± 0.000321772 (W 0.000856228) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.281161 ± 0.0013754 (W 0.0010606) | 0.31768 ± 0.000323652 (W 0.000780516) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.28196 ± 0.00116229 (W 0.00117062) | 0.31811 ± 0.000379882 (W 0.00104325) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.682077 ± 0.00115064 (W 0.00154818) | 0.757905 ± 5.06392e-05 (W 0.00133171) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.693337 ± 0.000239725 (W 0.00226431) | 0.767795 ± 0.004294 (W 0.00231221) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.34627 ± 0.00177212 (W 0.00108037) | 1.46822 ± 0.00459858 (W 0.00190142) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.34489 ± 0.00607226 (W 0.00595514) | 1.46433 ± 0.00490408 (W 0.00177718) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 4.37474 ± 0.0393584 (W 0.00353711) | 5.96223 ± 0.0352143 (W 0.00382028) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 4.40242 ± 0.0386192 (W 0.00255624) | 5.98173 ± 0.0309445 (W 0.00237365) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 19.7352 ± 0.0780029 (W 0.0128526) | 29.0418 ± 0.218834 (W 0.0188659) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 19.6824 ± 0.193019 (W 0.0219983) | 28.9903 ± 0.326936 (W 0.094036) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.276531 ± 0.000543544 (W 0.00254149) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 1.4954 ± 0.00144084 (W 0.00217069) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.14 ± 0.0180578 (W 0.00913363) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.13172 ± 0.0300949 (W 0.00952473) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 26.2919 ± 0.0143834 (W 0.0320716) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 178.716 ± 0.403923 (W 0.0749302) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00451 ± 5.2915e-05 (W 5.56435e-05) | 0.00435 ± 1.52753e-05 (W 3.64692e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00449 ± 6.75056e-05 (W 4.60435e-05) | 0.00433 ± 5.7735e-06 (W 2.40832e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01939 ± 0.000106397 (W 9.62512e-05) | 0.01895 ± 0.000140524 (W 8.53651e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01931 ± 0.000206826 (W 0.000109487) | 0.018789 ± 0.000105532 (W 5.85423e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054038 ± 6.9282e-05 (W 0.00112591) | 0.053139 ± 0.000277093 (W 0.000165227) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.054608 ± 0.000295127 (W 0.000130576) | 0.052048 ± 0.000107751 (W 0.000137406) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.111796 ± 0.000635812 (W 0.000975925) | 0.111317 ± 0.000150921 (W 0.000299975) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.111937 ± 0.000136956 (W 0.000911013) | 0.111426 ± 0.000375899 (W 0.000353827) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.796316 ± 0.017223 (W 0.00243111) | 0.802846 ± 0.00164621 (W 0.00292072) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.791395 ± 0.00138793 (W 0.0017992) | 0.804235 ± 0.00120384 (W 0.00387476) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 7.57663 ± 0.27018 (W 0.0128571) | 7.1387 ± 0.0216637 (W 0.0114349) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 7.06132 ± 0.0330647 (W 0.00389298) | 7.1309 ± 0.0110043 (W 0.00539306) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00351 ± 5.7735e-06 (W 5.1051e-05) | 0.00391 ± 4.16333e-05 (W 1.84445e-05) | 0.00691 ± 1.52753e-05 (W 7.84111e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004489 ± 5.16753e-05 (W 4.37973e-05) | 0.004859 ± 9.05373e-05 (W 5.56255e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013179 ± 0.000220303 (W 0.00073106) | 0.013959 ± 0.000125527 (W 7.50686e-05) | 0.022609 ± 0.000206132 (W 7.91404e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.94 of the difference) | 🔵 colmat 1.72× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.015179 ± 0.000136137 (W 0.000168111) | 0.01604 ± 2.58908e-05 (W 9.82665e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.028999 ± 0.00023516 (W 0.00020025) | 0.031379 ± 9.45163e-05 (W 0.000129692) | 0.050569 ± 0.00030148 (W 0.000167004) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037379 ± 0.000135277 (W 0.00152642) | 0.039968 ± 0.000180583 (W 0.00162217) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055018 ± 0.000120583 (W 0.000184592) | 0.060198 ± 0.000588982 (W 0.000244659) | 0.093267 ± 0.000402161 (W 0.000220499) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.059629 ± 0.000436357 (W 0.000321231) | 0.065278 ± 0.000583866 (W 0.000321356) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.282342 ± 0.00172507 (W 0.0015714) | 0.365578 ± 0.00111258 (W 0.00195929) | 0.509856 ± 0.00153307 (W 0.00188952) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.468115 ± 0.00334718 (W 0.00473723) | 0.525333 ± 0.00199573 (W 0.00130517) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.67537 ± 0.00918663 (W 0.00621766) | 2.55609 ± 0.00742378 (W 0.00642053) | 3.38786 ± 0.0134127 (W 0.00657644) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.43313 ± 0.00486619 (W 0.0034083) | 3.29789 ± 0.00572272 (W 0.00565236) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00792 ± 1e-05 (W 3.7514e-05) | 0.00607 ± 5.03322e-05 (W 3.04335e-05) | 0.016619 ± 2.91605e-05 (W 6.55614e-05) | 🔴 colmat 1.30× slower than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008829 ± 0.000140998 (W 7.8634e-05) | 0.007099 ± 2.85832e-05 (W 7.18074e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.032829 ± 0.00013 (W 0.000736831) | 0.027959 ± 0.000216333 (W 6.84996e-05) | 0.128266 ± 0.000115902 (W 0.000395939) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 3.91× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035388 ± 0.000185599 (W 9.4495e-05) | 0.030689 ± 0.000263699 (W 0.000119708) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.090607 ± 0.00101362 (W 0.000780814) | 0.080347 ± 0.000271754 (W 6.9378e-05) | 0.434027 ± 0.00108387 (W 0.00124895) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 4.79× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.099397 ± 9.71253e-05 (W 0.00174611) | 0.088267 ± 0.000181934 (W 0.00167177) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.198455 ± 0.0017173 (W 0.00101601) | 0.200983 ± 0.00205873 (W 0.00108088) | 1.03976 ± 0.00164755 (W 0.00158545) | · | 🔵 colmat 5.24× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.194524 ± 0.00252959 (W 0.000875174) | 0.191134 ± 0.00109784 (W 0.00103549) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.32304 ± 0.0111647 (W 0.00235314) | 1.84908 ± 0.00727772 (W 0.00344718) | 8.81664 ± 0.0148256 (W 0.01137) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 6.66× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.38392 ± 0.0036667 (W 0.00699483) | 1.88595 ± 0.00746028 (W 0.00415571) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 10.8316 ± 0.0487214 (W 0.010363) | 15.1488 ± 1.09349 (W 0.00675393) | 70.6323 ± 0.0446031 (W 0.0508245) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 6.52× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.6533 ± 0.030882 (W 0.0194683) | 14.9738 ± 0.013331 (W 0.0181429) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0017 ± 2.08167e-05 (W 1.41421e-05) | 0.00181 ± 1.52753e-05 (W 8.3666e-06) | 0.002 ± 1.52753e-05 (W 6.09606e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00212 ± 1.73205e-05 (W 4.82701e-05) | 0.00221 ± 2.3094e-05 (W 1.87083e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00616 ± 1.52753e-05 (W 1.7869e-05) | 0.00973 ± 0.00119321 (W 3.68809e-05) | 0.00848 ± 0.00026 (W 4.43847e-05) | 🔵 colmat 1.58× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 1.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00742 ± 5.19615e-06 (W 5.33217e-05) | 0.01086 ± 8.5049e-05 (W 3.70162e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01387 ± 9.50281e-05 (W 3.26542e-05) | 0.017329 ± 1.58219e-05 (W 4.01784e-05) | 0.02254 ± 0.000583787 (W 0.000859392) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.0161 ± 0.000303793 (W 4.82214e-05) | 0.019619 ± 0.000278747 (W 7.35887e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025789 ± 5.22526e-05 (W 4.15957e-05) | 0.033559 ± 5.08953e-05 (W 6.74537e-05) | 0.058788 ± 0.000751603 (W 0.000298068) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.02988 ± 0.00036637 (W 0.000487596) | 0.036709 ± 0.000154371 (W 6.76018e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.132067 ± 0.000305997 (W 0.00018191) | 0.152876 ± 0.000138854 (W 0.000785589) | 0.290101 ± 0.000475668 (W 0.00136186) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.146936 ± 0.000437878 (W 0.00103558) | 0.161776 ± 0.000429915 (W 0.00105056) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.899077 ± 0.0111479 (W 0.00485459) | 0.974295 ± 0.014696 (W 0.00808932) | 2.37382 ± 0.134366 (W 0.0294124) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.933221 ± 0.00132286 (W 0.00136676) | 0.973765 ± 0.0180463 (W 0.00238866) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00058 ± 5.7735e-06 (W 1.94936e-05) | 0.00053 ± 5.7735e-06 (W 1.51658e-05) | 0.00033 ± 0 (W 2.60768e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.76× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0016 ± 1.52753e-05 (W 1.78382e-05) | 0.00147 ± 5.7735e-06 (W 1.81659e-05) | 0.00069 ± 5.7735e-06 (W 2.30217e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 2.32× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00235 ± 1e-05 (W 3.78312e-05) | 0.00217 ± 1e-05 (W 1.51658e-05) | 0.00115 ± 0 (W 1.67332e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 2.04× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00322 ± 1.52753e-05 (W 3.31843e-05) | 0.00299 ± 1e-05 (W 2.66871e-05) | 0.00172 ± 5.7735e-05 (W 1.48324e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00992 ± 0.000170098 (W 4.90642e-05) | 0.009479 ± 0.000147615 (W 3.31858e-05) | 0.00504 ± 5.7735e-07 (W 1.92666e-05) | · | 🔴 colmat 1.97× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033239 ± 0.00012 (W 0.0010592) | 0.031559 ± 0.000146401 (W 0.000108259) | 0.021269 ± 0.00042754 (W 0.00024587) | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.63 of the difference) | 🔴 colmat 1.56× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00408 ± 2.64575e-05 (W 2.72617e-05) | 0.004209 ± 2.0664e-05 (W 2.29826e-05) | 0.006999 ± 2.28108e-05 (W 7.01441e-05) | · | 🔵 colmat 1.72× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00518 ± 2e-05 (W 3.03315e-05) | 0.005109 ± 5.31068e-05 (W 3.04959e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01344 ± 0 (W 5.80362e-05) | 0.014249 ± 0.000146868 (W 5.7483e-05) | 0.022329 ± 0.00020232 (W 0.00011305) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.016 ± 8.02517e-05 (W 9.90015e-05) | 0.01667 ± 0.000160084 (W 5.32851e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029709 ± 0.000141067 (W 9.54322e-05) | 0.031469 ± 6.02771e-05 (W 0.000822296) | 0.049638 ± 0.000111505 (W 8.27182e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.039208 ± 5.02693e-05 (W 0.00162225) | 0.039909 ± 0.000135769 (W 0.00155916) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053978 ± 0.00014801 (W 0.00118894) | 0.056948 ± 0.000289194 (W 0.000151978) | 0.091997 ± 0.000332866 (W 0.000725762) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.058189 ± 0.000278275 (W 0.000144368) | 0.063498 ± 0.000448367 (W 0.000126768) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.267722 ± 0.00204637 (W 0.00174525) | 0.31659 ± 0.00120509 (W 0.00143895) | 0.507424 ± 0.000771168 (W 0.00171707) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.30068 ± 0.00113116 (W 0.00174857) | 0.34362 ± 0.00118655 (W 0.00212069) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.58473 ± 0.00789798 (W 0.00715918) | 2.40728 ± 0.009517 (W 0.00318561) | 3.37731 ± 0.00488884 (W 0.00677503) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.71462 ± 0.00191746 (W 0.00699416) | 2.37387 ± 0.00932051 (W 0.00287767) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005629 ± 1.51767e-05 (W 3.99149e-05) | 0.011939 ± 2.5632e-05 (W 8.62108e-05) | 0.0072 ± 3.64737e-05 (W 6.11735e-05) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020619 ± 0.00010208 (W 8.72594e-05) | 0.047748 ± 0.000321248 (W 0.000102144) | 0.035879 ± 0.000160416 (W 0.00012478) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.051948 ± 5.51392e-05 (W 0.00112385) | 0.100327 ± 0.000185831 (W 0.00105425) | 0.110526 ± 0.000550464 (W 0.000784605) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107756 ± 0.000481778 (W 0.000209991) | 0.165145 ± 0.000933613 (W 0.000277975) | 0.215323 ± 0.00113437 (W 0.0010156) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.6419 ± 0.0016939 (W 0.00132768) | 0.691359 ± 0.0069678 (W 0.00120247) | 1.26156 ± 0.00106297 (W 0.00347645) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 3.50299 ± 0.00590647 (W 0.00163695) | 3.63953 ± 0.0204206 (W 0.00331151) | 9.45379 ± 0.0310902 (W 0.006267) | · | 🔵 colmat 2.70× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01126 ± 5.2915e-05 (W 5.634e-05) | 0.01941 ± 1e-05 (W 7.15213e-05) | 0.014309 ± 5.34821e-05 (W 7.71123e-05) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012629 ± 0.000177962 (W 5.33507e-05) | 0.021039 ± 8.10987e-05 (W 0.000117087) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.041538 ± 0.00037506 (W 4.80448e-05) | 0.067778 ± 0.000548361 (W 0.000140211) | 0.090227 ± 0.000543078 (W 0.000176432) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.044218 ± 0.000675433 (W 0.000105623) | 0.070998 ± 0.000661461 (W 0.000205779) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.104987 ± 0.000355293 (W 0.000776827) | 0.151316 ± 0.000694651 (W 0.000856247) | 0.245962 ± 0.000358515 (W 0.000822045) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.126936 ± 0.000425245 (W 0.00103853) | 0.173115 ± 0.000698088 (W 0.00175555) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.210933 ± 0.00162679 (W 0.000943977) | 0.271331 ± 0.00214805 (W 0.00146048) | 0.577702 ± 0.0010057 (W 0.00259641) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.268602 ± 0.000451837 (W 0.00266309) | 0.31898 ± 0.00120079 (W 0.00174183) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.20626 ± 0.00454986 (W 0.00158383) | 1.23301 ± 0.00292867 (W 0.00225482) | 3.47947 ± 0.0142525 (W 0.005081) | · | 🔵 colmat 2.88× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.49534 ± 0.00584444 (W 0.00187023) | 1.52618 ± 0.00794269 (W 0.00520482) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.67911 ± 0.151764 (W 0.00614021) | 7.94368 ± 0.0123226 (W 0.0031936) | 25.1325 ± 0.0178547 (W 0.0208781) | · | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 8.63007 ± 0.099746 (W 0.0159377) | 8.64861 ± 0.180832 (W 0.00729664) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039178 ± 0.000129114 (W 8.58149e-05) | 0.094417 ± 0.000147309 (W 7.34847e-05) | 0.037319 ± 0.000119304 (W 0.00075914) | 🔵 colmat 2.41× faster than `faer` | · |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039649 ± 0.000185562 (W 0.000156062) | 0.094627 ± 0.000133167 (W 0.000849217) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.142736 ± 0.000405015 (W 0.000929163) | 0.357359 ± 0.000650922 (W 0.00155778) | 0.160295 ± 0.000389744 (W 0.00121416) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.140526 ± 0.000684588 (W 0.000941424) | 0.356169 ± 0.000582913 (W 0.00119564) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.32529 ± 0.00143567 (W 0.00177979) | 0.787844 ± 0.00127574 (W 0.00094247) | 0.379199 ± 0.000617518 (W 0.000795725) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.32411 ± 0.000691689 (W 0.0012434) | 0.788896 ± 0.000729856 (W 0.00100497) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.597451 ± 0.00131394 (W 0.00146916) | 1.73 ± 0.00629355 (W 0.00199259) | 0.728747 ± 0.00114118 (W 0.00204229) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.609251 ± 0.0017411 (W 0.00146048) | 1.73232 ± 0.00760911 (W 0.000837813) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.37204 ± 0.0101981 (W 0.00405082) | 8.08714 ± 0.00959596 (W 0.00529192) | 4.42284 ± 0.0150208 (W 0.00397786) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.37416 ± 0.00595059 (W 0.00698799) | 8.11229 ± 0.134369 (W 0.0233277) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.6416 ± 0.114519 (W 0.0224828) | 45.3373 ± 0.103858 (W 0.057219) | 36.1041 ± 0.305237 (W 0.0604045) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 22.6797 ± 0.127113 (W 0.0123115) | 45.2972 ± 0.123909 (W 0.0475492) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.104837 ± 0.000174012 (W 0.000173952) | 0.128506 ± 0.0100596 (W 0.000759988) | 0.110966 ± 0.000386954 (W 0.000140855) | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 1.06× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.105777 ± 0.000270247 (W 0.00119439) | 0.122736 ± 0.000324603 (W 0.00111034) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.430626 ± 0.00216425 (W 0.00149812) | 0.62882 ± 0.000532382 (W 0.00160819) | 0.455695 ± 0.000671864 (W 0.00139058) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.433626 ± 0.00303625 (W 0.00124239) | 0.630169 ± 0.00113731 (W 0.00150222) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.973029 ± 0.00153843 (W 0.000533962) | 1.39988 ± 0.00593779 (W 0.00156864) | 1.04567 ± 0.00104846 (W 0.000896699) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.980967 ± 0.00039717 (W 0.00068933) | 1.46073 ± 0.00581141 (W 0.00141568) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.72813 ± 0.00308147 (W 0.00270772) | 2.32711 ± 0.00889949 (W 0.00156555) | 2.14778 ± 0.00657588 (W 0.0107805) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.72849 ± 0.00331183 (W 0.00210558) | 2.33765 ± 0.00356877 (W 0.00787186) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.16174 ± 0.00949463 (W 0.0110089) | 10.9994 ± 0.0131778 (W 0.0172926) | 11.7361 ± 0.0138649 (W 0.00868212) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 8.18091 ± 0.0215297 (W 0.00695706) | 11.0389 ± 0.0335201 (W 0.00675297) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 45.8824 ± 0.288624 (W 0.0701264) | 62.5646 ± 0.414505 (W 0.0619565) | 88.51 ± 0.569628 (W 0.332385) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 46.3967 ± 0.122054 (W 0.0962505) | 62.6147 ± 0.169315 (W 0.0822045) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.067428 ± 0.000305505 (W 0.000807529) | 0.074358 ± 0.000156195 (W 0.000187844) | 0.063269 ± 0.000236658 (W 0.00115768) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.067968 ± 0.000345302 (W 0.000132023) | 0.074697 ± 5.61278e-05 (W 0.00102055) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.280641 ± 0.000151327 (W 0.00114838) | 0.3179 ± 0.000907873 (W 0.000776651) | 0.254042 ± 0.000285365 (W 0.000871144) | 🔵 colmat 1.13× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.281171 ± 0.000145717 (W 0.000805137) | 0.31776 ± 0.00105967 (W 0.00179642) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.68102 ± 0.00089655 (W 0.00317882) | 0.758947 ± 0.001444 (W 0.00831868) | 0.584802 ± 0.000430639 (W 0.00103767) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.691547 ± 0.000459831 (W 0.00276219) | 0.766045 ± 0.00150386 (W 0.0011773) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.34789 ± 0.00651966 (W 0.0014268) | 1.46336 ± 0.00151784 (W 0.00131431) | 1.20974 ± 0.00151165 (W 0.00434031) | 🔵 colmat 1.09× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.34579 ± 0.00774347 (W 0.00175862) | 1.46386 ± 0.000787919 (W 0.00332628) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 4.3298 ± 0.0471904 (W 0.00384784) | 5.90417 ± 0.0340412 (W 0.00880838) | 6.52263 ± 0.0184524 (W 0.00680779) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 4.39195 ± 0.0140209 (W 0.0110993) | 5.93917 ± 0.0291281 (W 0.00513207) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 19.5541 ± 0.169992 (W 0.0252014) | 28.1414 ± 0.226121 (W 0.0390893) | 40.2416 ± 0.039859 (W 0.23992) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 19.6386 ± 0.150659 (W 0.0130821) | 27.9957 ± 0.122295 (W 0.0348618) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.3016 ± 0.000399137 (W 0.00126259) | - | 0.207293 ± 0.000272556 (W 0.000899288) | - | 🔴 colmat 1.45× slower than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 1.51146 ± 0.0379185 (W 0.00705046) | - | 1.20146 ± 0.00232723 (W 0.000839405) | - | 🔴 colmat 1.26× slower than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `eig/n96/b1` | 2.98788 ± 0.0149159 (W 0.00676807) | - | 3.61269 ± 0.00242182 (W 0.00302844) | - | 🔵 colmat 1.21× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 4.99669 ± 0.0386329 (W 0.00901993) | - | 6.74335 ± 0.00546103 (W 0.00423158) | - | 🔵 colmat 1.35× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 25.6313 ± 0.0232704 (W 0.0349444) | - | 31.5134 ± 0.0223752 (W 0.0227069) | - | 🔵 colmat 1.23× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 181.505 ± 0.593853 (W 0.123135) | - | 358.452 ± 1.58833 (W 0.268018) | - | 🔵 colmat 1.97× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00438 ± 6.65833e-05 (W 3.60319e-05) | 0.00434 ± 3.05505e-05 (W 6.09918e-05) | 0.01129 ± 0.000113873 (W 0.000113478) | · | 🔵 colmat 2.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.005599 ± 5.16753e-05 (W 2.89862e-05) | 0.00431 ± 3.51188e-05 (W 1.87083e-05) | 0.00798 ± 0.000141892 (W 1.7782e-05) | 🔴 colmat 1.30× slower than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.019149 ± 3e-05 (W 0.000104476) | 0.019099 ± 8.88819e-05 (W 8.75797e-05) | 0.059158 ± 0.000228583 (W 0.000121845) | · | 🔵 colmat 3.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01918 ± 1.00167e-05 (W 6.15248e-05) | 0.01872 ± 9.53939e-05 (W 5.05401e-05) | 0.054378 ± 0.000164986 (W 0.000176825) | · | 🔵 colmat 2.84× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054248 ± 0.000115036 (W 0.000105992) | 0.053948 ± 0.000317228 (W 0.000670276) | 0.145055 ± 0.000145717 (W 0.000685099) | · | 🔵 colmat 2.67× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.055018 ± 0.000277308 (W 0.00013069) | 0.053968 ± 0.000165198 (W 8.53241e-05) | 0.134256 ± 0.000230072 (W 0.000660957) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.110727 ± 0.000543949 (W 0.000334267) | 0.110847 ± 0.00120978 (W 0.000246149) | 0.431886 ± 0.0019592 (W 0.00515437) | · | 🔵 colmat 3.90× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.110796 ± 0.000937091 (W 0.00107761) | 0.110847 ± 0.000372667 (W 0.00025575) | 0.360719 ± 0.00126057 (W 0.00353302) | · | 🔵 colmat 3.26× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.809346 ± 0.00500724 (W 0.00247199) | 0.791265 ± 0.00918037 (W 0.00309383) | 2.65652 ± 0.00287509 (W 0.00800944) | · | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.813724 ± 0.00284902 (W 0.00193693) | 0.795456 ± 0.0144865 (W 0.00322043) | 2.20848 ± 0.0051604 (W 0.00550604) | · | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 6.80534 ± 0.173268 (W 0.00521444) | 6.85321 ± 0.00218281 (W 0.00879754) | 20.3838 ± 0.844059 (W 0.0389461) | · | 🔵 colmat 3.00× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 6.79993 ± 0.186385 (W 0.0155912) | 6.85853 ± 0.152302 (W 0.00921056) | 15.6763 ± 0.0480314 (W 0.0137322) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008519 ± 6.55006e-05 (W 6.47781e-05) | 0.00726 ± 8.18535e-05 (W 3.1372e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01037 ± 8.0829e-05 (W 9.88393e-05) | 0.00783 ± 5.56776e-05 (W 7.70863e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.031729 ± 7.76745e-05 (W 9.28978e-05) | 0.032569 ± 0.000321299 (W 7.39594e-05) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038079 ± 0.000193477 (W 0.000189106) | 0.032039 ± 3.51188e-05 (W 0.000845115) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.074378 ± 0.000132616 (W 0.00010051) | 0.080038 ± 0.0001006 (W 0.00081072) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.124456 ± 0.000479163 (W 0.000887813) | 0.108957 ± 0.00061869 (W 0.00134067) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.140316 ± 0.000840004 (W 0.000211904) | 0.363218 ± 0.00144338 (W 0.00206782) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.244553 ± 0.00095653 (W 0.00147831) | 0.249842 ± 0.00188982 (W 0.00246279) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.835344 ± 0.00244643 (W 0.00187089) | 3.31296 ± 0.0212894 (W 0.00921486) | - | 🔵 colmat 3.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.27109 ± 0.00770373 (W 0.00149386) | 1.56247 ± 0.00522133 (W 0.00361693) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.37405 ± 0.0198223 (W 0.00565652) | 17.3 ± 0.114491 (W 0.0442369) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 7.05508 ± 0.037491 (W 0.00599983) | 9.0037 ± 0.0304435 (W 0.00851922) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0112 ± 0.000188237 (W 7.60612e-05) | 0.00913 ± 8.45399e-05 (W 4.02641e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01438 ± 0.00116777 (W 0.00010048) | 0.0104 ± 4.30155e-05 (W 0.000115764) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.059278 ± 0.000259294 (W 6.87023e-05) | 0.055828 ± 0.000283608 (W 0.000129384) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.068878 ± 0.00087765 (W 6.37511e-05) | 0.060138 ± 0.00010504 (W 0.000179248) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.178434 ± 0.0010243 (W 0.000822934) | 0.170675 ± 0.000346983 (W 0.00113823) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.195414 ± 0.00113351 (W 0.00118967) | 0.207353 ± 0.00136324 (W 0.00102037) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.431156 ± 0.00141147 (W 0.000874289) | 0.522434 ± 0.0247362 (W 0.00426676) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.422746 ± 0.00062494 (W 0.00158021) | 0.579062 ± 0.00313732 (W 0.00435413) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 3.01916 ± 0.0599808 (W 0.00204257) | 4.2361 ± 0.0236048 (W 0.00825877) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.33707 ± 0.0716411 (W 0.0183848) | 4.50092 ± 0.166124 (W 0.0178762) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 23.1194 ± 0.227556 (W 0.20027) | 29.8493 ± 0.0755879 (W 0.0310048) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 24.0234 ± 0.0865774 (W 0.0601315) | 30.708 ± 0.0316468 (W 0.408469) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0034 ± 5.85947e-05 (W 1.61617e-05) | 0.008509 ± 1.67432e-05 (W 2.07894e-05) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00349 ± 0.000109697 (W 3.72451e-05) | 0.003519 ± 2.85832e-05 (W 4.34994e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.017099 ± 0.000172309 (W 0.000119559) | 0.067357 ± 0.000177004 (W 0.000598079) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017349 ± 5.5109e-05 (W 4.52913e-05) | 0.02019 ± 4.59021e-05 (W 5.73873e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.043568 ± 0.00035512 (W 0.000196772) | 0.267912 ± 0.000325341 (W 0.00077959) | - | 🔵 colmat 6.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.043848 ± 0.000246293 (W 0.00011986) | 0.047568 ± 9.84886e-05 (W 0.000118825) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.084767 ± 0.000563116 (W 0.000222954) | 0.487785 ± 0.000266521 (W 0.00105132) | - | 🔵 colmat 5.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.092647 ± 0.000267644 (W 0.000718727) | 0.100726 ± 0.000249273 (W 0.000397832) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.500785 ± 0.00239781 (W 0.00175383) | 1.32406 ± 0.000213854 (W 0.0023651) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.513985 ± 0.00135826 (W 0.00102892) | 0.608581 ± 0.00773216 (W 0.00115438) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 3.00755 ± 0.0082606 (W 0.0014826) | 4.71049 ± 0.0171442 (W 0.00375753) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 3.2605 ± 0.000726857 (W 0.0404061) | 3.77276 ± 0.0172474 (W 0.00287383) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00081 ± 0 (W 2.04939e-05) | 0.00071 ± 5.7735e-06 (W 1.67332e-05) | 0.00064 ± 5.7735e-06 (W 2.50998e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00196 ± 2.64575e-05 (W 2.68328e-05) | 0.00174 ± 5.7735e-06 (W 2.07364e-05) | 0.00167 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00353 ± 4.3589e-05 (W 4.20714e-05) | 0.0032 ± 3.05505e-05 (W 5.06971e-05) | 0.003149 ± 1.12694e-05 (W 2.34521e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.005249 ± 3.00056e-05 (W 4.03386e-05) | 0.00477 ± 2.08167e-05 (W 3.91944e-05) | 0.00504 ± 2.08167e-05 (W 8.3666e-06) | 🔴 colmat 1.10× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01646 ± 0.00014526 (W 0.000104246) | 0.015689 ± 0.000198411 (W 0.000131085) | 0.01729 ± 0.000303217 (W 0.000116492) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.059788 ± 0.000167572 (W 0.000439804) | 0.057579 ± 0.000488027 (W 0.000354802) | 0.064458 ± 0.000121244 (W 0.00023484) | · | 🔵 colmat 1.08× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.008689 ± 4.59021e-05 (W 5.34528e-05) | 0.007939 ± 0.000247124 (W 2.60231e-05) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0113 ± 0.000111505 (W 7.59427e-05) | 0.008809 ± 3.52184e-05 (W 2.79696e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030619 ± 0.000115902 (W 0.000839422) | 0.033688 ± 0.000110395 (W 0.000252557) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.039068 ± 0.000139644 (W 0.000233461) | 0.033569 ± 0.000121244 (W 0.000155949) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.071437 ± 0.000159343 (W 8.34997e-05) | 0.080937 ± 0.000210571 (W 0.000199678) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.092257 ± 0.000784241 (W 0.00125027) | 0.111677 ± 0.00184582 (W 0.00187412) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.135086 ± 0.000578619 (W 0.000433205) | 0.251563 ± 0.000904611 (W 0.00236686) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.178864 ± 0.000836919 (W 0.00139604) | 0.248733 ± 0.00116777 (W 0.00130491) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.825006 ± 0.00244862 (W 0.00200819) | 2.47452 ± 0.0141038 (W 0.00749955) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.958832 ± 0.00153243 (W 0.00117052) | 1.16478 ± 0.0283234 (W 0.00159799) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.42427 ± 0.00803408 (W 0.0043327) | 12.9813 ± 0.0855544 (W 0.0133211) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 6.06503 ± 0.0556659 (W 0.0612471) | 7.3773 ± 0.0189516 (W 0.00725853) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.022459 ± 0.000100167 (W 0.00019847) | 0.029749 ± 0.000157162 (W 0.000144983) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.085298 ± 0.000356203 (W 0.000253344) | 0.143415 ± 0.000296142 (W 0.000940199) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.183564 ± 0.000245153 (W 0.000943007) | 0.30695 ± 0.000317228 (W 0.000957546) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.33591 ± 0.00281558 (W 0.00106378) | 0.597443 ± 0.000581868 (W 0.00132556) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 2.1463 ± 0.00948335 (W 0.00288986) | 3.64308 ± 0.13594 (W 0.0104472) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 12.1752 ± 0.0381545 (W 0.0277392) | 19.0806 ± 0.0256327 (W 0.0199291) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.042859 ± 4.3589e-05 (W 0.000186963) | 0.051019 ± 0.00017131 (W 0.000654738) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024729 ± 0.000355575 (W 6.61604e-05) | 0.045028 ± 4.95681e-05 (W 0.00021012) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.156625 ± 0.000363456 (W 0.00019532) | 0.227072 ± 0.000643188 (W 0.000929802) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.143136 ± 0.00131472 (W 0.00178199) | 0.190694 ± 0.0010701 (W 0.0018347) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.339069 ± 0.00026674 (W 0.00111489) | 0.480554 ± 0.00142711 (W 0.00107562) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.385998 ± 0.00118553 (W 0.00176589) | 0.449615 ± 0.00103567 (W 0.00157528) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.67132 ± 0.00242478 (W 0.00160452) | 0.953281 ± 0.00186552 (W 0.000821669) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.806536 ± 0.00291828 (W 0.0014052) | 0.880705 ± 0.00158068 (W 0.00195855) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.41198 ± 0.0139567 (W 0.00723718) | 6.06604 ± 0.234807 (W 0.00970505) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 4.80906 ± 0.0156791 (W 0.00612702) | 5.39094 ± 0.0975488 (W 0.00592616) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 27.4188 ± 0.0413585 (W 0.0412211) | 34.5323 ± 2.94885 (W 0.0276772) | - | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 28.3267 ± 0.0300336 (W 0.0225036) | 30.483 ± 0.0638264 (W 0.0198312) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049798 ± 0.000120708 (W 0.000187086) | 0.106866 ± 0.00017361 (W 0.000743199) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049468 ± 2.58908e-05 (W 0.000826734) | 0.106597 ± 0.000200367 (W 0.000729324) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.200703 ± 0.000948209 (W 0.00228526) | 0.425247 ± 0.000943404 (W 0.00281761) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.201104 ± 0.000797308 (W 0.00116017) | 0.425577 ± 0.000679647 (W 0.00136213) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.506074 ± 0.0020903 (W 0.00358681) | 0.985328 ± 0.00212548 (W 0.0026724) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.506654 ± 0.0022198 (W 0.00465724) | 0.985517 ± 0.00125675 (W 0.000323658) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.0424 ± 0.00378413 (W 0.00690331) | 2.26424 ± 0.0106731 (W 0.00372167) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.04253 ± 0.00145095 (W 0.0065294) | 2.27548 ± 0.00374083 (W 0.00517722) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 7.05923 ± 0.078036 (W 0.0624728) | 12.714 ± 0.0551291 (W 0.0128333) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 7.05399 ± 0.0541071 (W 0.0551171) | 12.6727 ± 0.117544 (W 0.0133209) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 51.1266 ± 0.34661 (W 0.146118) | 74.8717 ± 0.167204 (W 0.351397) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 51.0037 ± 0.318406 (W 0.337284) | 74.4928 ± 0.654086 (W 0.392958) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.131545 ± 8.55005e-05 (W 0.000897859) | 0.153995 ± 0.00905352 (W 0.000725279) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.132026 ± 0.000243106 (W 0.000637908) | 0.155235 ± 6.245e-05 (W 0.000976586) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.593372 ± 3.25115e-05 (W 0.00251737) | 0.765455 ± 0.000773777 (W 0.0010764) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.594831 ± 0.00119945 (W 0.00129609) | 0.766025 ± 0.000973571 (W 0.000897374) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.39451 ± 0.00389356 (W 0.0026915) | 1.90608 ± 0.00397077 (W 0.00283616) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.39955 ± 0.000270204 (W 0.00587062) | 1.91098 ± 0.00276247 (W 0.0066792) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.6736 ± 0.00319684 (W 0.00387203) | 3.36975 ± 0.00828974 (W 0.0113949) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 2.69337 ± 0.00309571 (W 0.0103562) | 3.38229 ± 0.00621419 (W 0.00355688) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 15.4345 ± 0.121971 (W 0.0480012) | 19.3118 ± 0.0664934 (W 0.022614) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 15.346 ± 0.183188 (W 0.0419229) | 18.9624 ± 0.263683 (W 0.0277075) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 97.2158 ± 0.726225 (W 0.365) | 113.375 ± 0.393371 (W 0.227481) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 96.8111 ± 0.826709 (W 0.605813) | 113.054 ± 0.338171 (W 0.181776) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.079498 ± 0.000320776 (W 0.000134292) | 0.093707 ± 0.000200333 (W 0.00020584) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.079948 ± 0.000240001 (W 0.000109436) | 0.094167 ± 0.000245764 (W 0.000146185) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.362918 ± 0.000404203 (W 0.00112447) | 0.408536 ± 0.000592372 (W 0.000909732) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.364089 ± 0.000302821 (W 0.00144023) | 0.423707 ± 0.00169835 (W 0.00247729) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.90175 ± 0.00130623 (W 0.000369098) | 0.989689 ± 0.00169242 (W 0.000670581) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.903212 ± 0.00156918 (W 0.000565976) | 0.990528 ± 0.0010964 (W 0.000412374) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.84033 ± 0.00639068 (W 0.00177959) | 1.98376 ± 0.00115215 (W 0.000809953) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.84027 ± 0.00498644 (W 0.00789557) | 1.98283 ± 0.00458372 (W 0.000661347) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 7.98494 ± 0.00362972 (W 0.00581122) | 9.80921 ± 0.0514385 (W 0.00968624) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 8.01085 ± 0.0164977 (W 0.0034113) | 9.86071 ± 0.0499304 (W 0.00279625) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 46.8588 ± 0.0373537 (W 0.0327581) | 56.5993 ± 0.0318852 (W 0.211823) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 46.9328 ± 0.0176169 (W 0.0399853) | 56.6044 ± 0.158482 (W 0.0869294) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.405517 ± 0.00115941 (W 0.00123334) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.20719 ± 0.0176673 (W 0.0022919) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.47935 ± 0.0324846 (W 0.010994) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 9.98985 ± 0.00779869 (W 0.00686795) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 56.4999 ± 0.0678698 (W 0.0929675) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 277.267 ± 1.61876 (W 0.453732) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.012789 ± 9.76746e-05 (W 6.52097e-05) | 0.01367 ± 3.51188e-05 (W 6.7796e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.01271 ± 1e-05 (W 5.16362e-05) | 0.013589 ± 3.80832e-05 (W 3.12618e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.065928 ± 3.51188e-05 (W 0.000129422) | 0.069707 ± 0.000115832 (W 8.85681e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065827 ± 6.10765e-05 (W 0.000116919) | 0.069147 ± 5.02693e-05 (W 8.47184e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.186774 ± 0.000393107 (W 0.00160285) | 0.194814 ± 0.000603849 (W 0.00124793) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.186854 ± 0.000270986 (W 0.000703726) | 0.195254 ± 0.000298514 (W 0.000387234) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.408957 ± 0.00192001 (W 0.00119784) | 0.423607 ± 0.00039879 (W 0.00102937) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.408787 ± 0.00204311 (W 0.00161273) | 0.424577 ± 0.000664254 (W 0.00196622) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.84457 ± 0.00829716 (W 0.00235526) | 2.91091 ± 0.00451116 (W 0.00341574) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.84922 ± 0.0119306 (W 0.00263331) | 2.91117 ± 0.00171893 (W 0.00237734) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.4805 ± 0.0599229 (W 0.0169714) | 20.6853 ± 0.0115633 (W 0.0196372) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.4697 ± 0.0341267 (W 0.0198587) | 20.6735 ± 0.0278183 (W 0.0229467) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007699 ± 9.78621e-05 (W 5.60018e-05) | 0.00679 ± 5.2915e-05 (W 3.16228e-05) | 0.010689 ± 0 (W 7.09317e-05) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00906 ± 2.51661e-05 (W 9.79602e-05) | 0.00792 ± 2.64575e-05 (W 6.84777e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029119 ± 2.64575e-05 (W 8.66025e-05) | 0.027579 ± 0.000185831 (W 7.94494e-05) | 0.052968 ± 2e-05 (W 0.000192055) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.032649 ± 0.000196554 (W 0.000141598) | 0.031019 ± 0.000430155 (W 7.4364e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.069748 ± 0.000462853 (W 0.000138179) | 0.069757 ± 0.000121533 (W 6.67922e-05) | 0.134066 ± 0.000315769 (W 0.000536758) | · | 🔵 colmat 1.92× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.113086 ± 0.00103712 (W 0.000775381) | 0.106736 ± 0.000170354 (W 0.00105972) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.136736 ± 0.000125033 (W 0.000967241) | 0.145166 ± 0.000518922 (W 0.000900413) | 0.287551 ± 0.000827224 (W 0.00115653) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.224823 ± 0.000404933 (W 0.0015232) | 0.225883 ± 0.00126677 (W 0.00115255) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.805805 ± 0.000294924 (W 0.00196408) | 0.918622 ± 0.00198386 (W 0.00670621) | 2.04705 ± 0.0135345 (W 0.00367185) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |
| `lu/n256/b1 [api-inclusive]` | 1.19064 ± 0.0063765 (W 0.00243729) | 1.30149 ± 0.00474486 (W 0.00352993) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.1653 ± 0.0184958 (W 0.00351854) | 5.58366 ± 0.058063 (W 0.00736367) | 12.9712 ± 0.0077075 (W 0.0296156) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 6.72636 ± 0.0351568 (W 0.0048102) | 7.15851 ± 0.0424982 (W 0.00837682) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01157 ± 0.000131149 (W 4.97323e-05) | 0.00913 ± 0.000100664 (W 2.68924e-05) | 0.014749 ± 2.58908e-05 (W 4.46464e-05) | 🔴 colmat 1.27× slower than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.012789 ± 0.000733783 (W 5.70289e-05) | 0.010449 ± 2.66521e-05 (W 6.17187e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.060848 ± 0.000257164 (W 9.35414e-05) | 0.055378 ± 0.000168028 (W 0.000134052) | 0.098946 ± 0.000254336 (W 0.000149517) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.064588 ± 0.000446132 (W 0.000117983) | 0.058958 ± 0.00010504 (W 0.000871523) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.180964 ± 0.000934897 (W 0.00100592) | 0.170274 ± 0.000444335 (W 0.00120516) | 0.31293 ± 0.000197315 (W 0.001432) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.221283 ± 0.000562968 (W 0.00139986) | 0.204534 ± 0.000957469 (W 0.00111029) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.399128 ± 0.00127659 (W 0.00219411) | 0.487565 ± 0.00518529 (W 0.00456273) | 0.817315 ± 0.00206158 (W 0.00389466) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.478366 ± 0.00138338 (W 0.00171871) | 0.560323 ± 0.000730205 (W 0.00333071) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.91224 ± 0.0293938 (W 0.00296987) | 3.92948 ± 0.126073 (W 0.00651914) | 6.58267 ± 0.00895345 (W 0.00468725) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.21666 ± 0.0233025 (W 0.0137868) | 4.19616 ± 0.030314 (W 0.0100736) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 23.8243 ± 0.0303588 (W 0.0221247) | 28.1963 ± 0.00733878 (W 0.0266183) | 49.4013 ± 0.0703013 (W 0.0495813) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 23.6389 ± 0.0393168 (W 0.0132671) | 28.1175 ± 0.00769171 (W 0.028144) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00298 ± 5.68624e-05 (W 2.28736e-05) | 0.00299 ± 5.7735e-06 (W 1.30384e-05) | 0.00462 ± 3.60555e-05 (W 5.94138e-05) | · | 🔵 colmat 1.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00353 ± 5.1316e-05 (W 4.47012e-05) | 0.00352 ± 2.08167e-05 (W 3.52449e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01513 ± 6.30106e-05 (W 5.76047e-05) | 0.01826 ± 0.000113006 (W 3.06969e-05) | 0.027589 ± 9.92321e-05 (W 0.00016226) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01716 ± 7.03586e-05 (W 9.10895e-05) | 0.02007 ± 5.55908e-05 (W 5.98356e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038639 ± 0.000132035 (W 5.41295e-05) | 0.043879 ± 0.000117189 (W 5.13936e-05) | 0.080658 ± 0.00040499 (W 5.54644e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043369 ± 0.000198973 (W 9.14779e-05) | 0.046869 ± 6.245e-05 (W 7.29952e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.076737 ± 0.000408085 (W 0.000683474) | 0.089507 ± 0.000294924 (W 0.00064953) | 0.264192 ± 0.000974541 (W 0.00221419) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.084537 ± 0.000376511 (W 0.000168254) | 0.092257 ± 0.000138684 (W 0.000148776) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.452316 ± 0.00258552 (W 0.0015089) | 0.514084 ± 0.00281945 (W 0.00151501) | 1.2326 ± 0.0198694 (W 0.00340327) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.480626 ± 0.000949468 (W 0.00141189) | 0.524193 ± 0.00173136 (W 0.00123624) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.84061 ± 0.00383308 (W 0.00455481) | 2.99983 ± 0.00242033 (W 0.00188232) | 8.12233 ± 0.0115457 (W 0.0108593) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 3.10782 ± 0.0707324 (W 0.00424545) | 3.06129 ± 0.00594641 (W 0.0016377) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00096 ± 1.52753e-05 (W 2.19089e-05) | 0.00096 ± 0 (W 1.48324e-05) | 0.00063 ± 5.7735e-06 (W 2.1822e-05) | · | 🔴 colmat 1.52× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00193 ± 2e-05 (W 2.50998e-05) | 0.00195 ± 1.1547e-05 (W 1.83902e-05) | 0.00166 ± 0 (W 1.30384e-05) | · | 🔴 colmat 1.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0036 ± 7.0406e-05 (W 2.99533e-05) | 0.00352 ± 3.98372e-05 (W 1.83902e-05) | 0.00314 ± 1e-05 (W 1.35351e-05) | · | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00555 ± 7.50555e-05 (W 4.68103e-05) | 0.00565 ± 9.53939e-05 (W 3.26067e-05) | 0.00509 ± 0 (W 1.34164e-05) | · | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.017099 ± 0.000213745 (W 5.37708e-05) | 0.016849 ± 0.000150444 (W 7.89513e-05) | 0.017869 ± 0.000452339 (W 6.44228e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.060928 ± 9.60902e-05 (W 0.000431126) | 0.060378 ± 0.000557165 (W 0.000261532) | 0.066848 ± 0.000333816 (W 0.000879102) | · | 🔵 colmat 1.10× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00834 ± 3.82143e-05 (W 5.11488e-05) | 0.00722 ± 2.08167e-05 (W 1.93442e-05) | 0.01057 ± 4.87545e-05 (W 4.34891e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00985 ± 4.04145e-05 (W 2.40062e-05) | 0.00874 ± 7.68136e-05 (W 4.055e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031079 ± 0.0003747 (W 0.000125755) | 0.029139 ± 0.000141774 (W 5.05094e-05) | 0.051248 ± 0.00019 (W 0.00079593) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.034089 ± 4.93288e-05 (W 0.000108103) | 0.032119 ± 0.000100664 (W 0.000114978) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.073947 ± 0.000106397 (W 0.000942431) | 0.071078 ± 0.00019975 (W 0.000118293) | 0.129036 ± 0.000440719 (W 0.000807979) | · | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.116427 ± 0.000568161 (W 0.00190108) | 0.108867 ± 0.00135412 (W 0.00200347) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.146305 ± 0.000495843 (W 0.000905549) | 0.139886 ± 0.000480531 (W 0.000278979) | 0.278301 ± 0.00092901 (W 0.00096259) | · | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.235233 ± 0.00104892 (W 0.00219801) | 0.223303 ± 0.00119679 (W 0.00295089) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.835085 ± 0.00644124 (W 0.00161333) | 0.839924 ± 0.00423463 (W 0.000590558) | 1.73137 ± 0.0107209 (W 0.00349839) | · | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.874003 ± 0.00285965 (W 0.0015682) | 0.908693 ± 0.00760921 (W 0.00116136) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.24378 ± 0.00622352 (W 0.00932033) | 5.28439 ± 0.0147142 (W 0.00382413) | 11.4563 ± 0.0168537 (W 0.0134719) | · | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 5.53069 ± 0.00790516 (W 0.0370047) | 5.52192 ± 0.00942173 (W 0.00446668) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01007 ± 0.000160594 (W 3.55556e-05) | 0.02227 ± 0.000133293 (W 0.000145476) | 0.01786 ± 5.85947e-05 (W 2.88149e-05) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051858 ± 0.000244602 (W 8.29174e-05) | 0.095677 ± 0.000386566 (W 0.00105597) | 0.101297 ± 0.000441826 (W 7.98142e-05) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.150785 ± 0.00222331 (W 0.00128137) | 0.218503 ± 0.000591805 (W 0.00152985) | 0.31207 ± 6.4291e-05 (W 0.00110891) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.3398 ± 0.00673288 (W 0.0017781) | 0.392038 ± 0.000555632 (W 0.00135582) | 0.599532 ± 0.00123646 (W 0.00264146) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 1.96219 ± 0.00310744 (W 0.00210896) | 2.0359 ± 0.00687406 (W 0.00780382) | 3.73464 ± 0.00479365 (W 0.00664614) | · | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 11.2145 ± 0.0234585 (W 0.0107262) | 11.5448 ± 0.0355992 (W 0.00785746) | 25.9129 ± 0.0645579 (W 0.0250529) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021529 ± 0.000459021 (W 2.71901e-05) | 0.042918 ± 0.000195065 (W 0.000285953) | 0.035558 ± 0.00040005 (W 6.04003e-05) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.0233 ± 0.000272274 (W 4.32574e-05) | 0.045068 ± 0.000177764 (W 0.00026286) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.120936 ± 0.00116828 (W 0.000648663) | 0.172265 ± 0.00054203 (W 0.000626901) | 0.282641 ± 0.000459819 (W 0.00131917) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.139915 ± 0.000577042 (W 0.00100271) | 0.191734 ± 0.000731186 (W 0.00125844) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.30665 ± 0.00224349 (W 0.00125545) | 0.381358 ± 0.00165899 (W 0.000921097) | 0.767726 ± 0.000615695 (W 0.00114546) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.374538 ± 0.000639713 (W 0.00261614) | 0.446305 ± 0.00237402 (W 0.00227707) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.665451 ± 0.00707481 (W 0.00113111) | 0.742249 ± 0.00859393 (W 0.00154797) | 1.69219 ± 0.00174837 (W 0.00416817) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.788328 ± 0.00300785 (W 0.00847389) | 0.860055 ± 0.00162847 (W 0.0010015) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.12956 ± 0.0079463 (W 0.00193503) | 4.24608 ± 0.0115084 (W 0.00483988) | 11.0042 ± 0.029009 (W 0.0152964) | · | 🔵 colmat 2.66× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 4.71818 ± 0.0312383 (W 0.00403692) | 4.84192 ± 0.0171836 (W 0.00833322) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 25.9552 ± 0.0717221 (W 0.0171567) | 26.448 ± 0.0647499 (W 0.0181438) | 68.5295 ± 0.165661 (W 0.0207323) | · | 🔵 colmat 2.64× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 28.1082 ± 0.0724259 (W 0.0163504) | 28.5933 ± 0.058438 (W 0.0243116) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050558 ± 0.000113168 (W 6.54164e-05) | 0.105217 ± 7e-05 (W 0.00083197) | 0.063938 ± 0.000462925 (W 0.00103997) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050228 ± 0.000145363 (W 8.97792e-05) | 0.105027 ± 7.59627e-05 (W 0.00106036) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.198264 ± 0.000974286 (W 0.000794162) | 0.408987 ± 0.000555098 (W 0.00217308) | 0.30701 ± 0.000530604 (W 0.0010292) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.199073 ± 0.000709084 (W 0.00135307) | 0.408287 ± 0.00113583 (W 0.00131889) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.504884 ± 0.00158946 (W 0.00304951) | 0.96913 ± 0.000712152 (W 0.000861869) | 0.858133 ± 0.00382209 (W 0.00217209) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.504284 ± 0.00298156 (W 0.00185079) | 0.968559 ± 0.00102928 (W 0.000755575) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.02442 ± 0.00295618 (W 0.0166302) | 2.26477 ± 0.0107813 (W 0.00454399) | 1.76232 ± 0.00306151 (W 0.0026758) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.02797 ± 0.0019516 (W 0.00877077) | 2.2599 ± 0.00394603 (W 0.00540132) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.64797 ± 0.0158755 (W 0.0579787) | 12.274 ± 0.0704137 (W 0.0152502) | 14.011 ± 0.0101936 (W 0.055274) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 6.69501 ± 0.086171 (W 0.0626721) | 12.2841 ± 0.0425956 (W 0.013014) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 47.7575 ± 0.488488 (W 0.127165) | 71.602 ± 0.0522876 (W 0.123437) | 104.924 ± 0.0845192 (W 0.117714) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 47.8939 ± 0.478031 (W 0.127633) | 71.5839 ± 0.135111 (W 0.351836) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.129836 ± 0.00198041 (W 0.00113436) | 0.152655 ± 0.00213809 (W 0.00107316) | 0.164374 ± 0.000325664 (W 0.000952831) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.130556 ± 0.000236982 (W 0.000797444) | 0.152855 ± 9.16515e-05 (W 0.00141052) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.590371 ± 0.00446778 (W 0.00221443) | 0.784276 ± 0.00141455 (W 0.00129405) | 0.858783 ± 0.00091657 (W 0.00131773) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.585052 ± 0.000690027 (W 0.00176459) | 0.786934 ± 0.00276253 (W 0.00108275) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.3884 ± 0.0074075 (W 0.00536675) | 1.87962 ± 0.00321311 (W 0.000997311) | 2.22391 ± 0.00348651 (W 0.00127022) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 1.39234 ± 0.00158644 (W 0.00348868) | 1.88145 ± 0.0015142 (W 0.00687106) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.65759 ± 0.00608313 (W 0.00957393) | 3.358 ± 0.00747054 (W 0.00333892) | 4.57928 ± 0.00541967 (W 0.00683315) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 2.67326 ± 0.00081566 (W 0.0042894) | 3.35279 ± 0.0112222 (W 0.00432895) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 14.852 ± 0.0711708 (W 0.0375881) | 18.7946 ± 0.123926 (W 0.00887087) | 31.2485 ± 0.330286 (W 0.0352162) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 14.8354 ± 0.0329172 (W 0.0488339) | 18.6208 ± 0.0204478 (W 0.0226491) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 94.1517 ± 0.85403 (W 0.150912) | 110.918 ± 0.262794 (W 0.147433) | 210.577 ± 0.91169 (W 1.53295) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 94.8631 ± 0.329048 (W 0.234923) | 111.248 ± 0.172721 (W 0.264923) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.079368 ± 0.000585927 (W 8.55295e-05) | 0.093867 ± 0.000335012 (W 8.29458e-05) | 0.094028 ± 0.000294138 (W 0.000702344) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.079598 ± 0.00012741 (W 0.00111888) | 0.093567 ± 0.000457501 (W 0.000826214) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.362629 ± 0.00012141 (W 0.00114663) | 0.408267 ± 0.000798812 (W 0.00116026) | 0.513593 ± 0.000931254 (W 0.00221848) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.363658 ± 0.000844008 (W 0.00112314) | 0.422746 ± 0.000706739 (W 0.00169063) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.902392 ± 0.000773169 (W 0.00108126) | 0.988779 ± 0.00118635 (W 0.0004247) | 1.28708 ± 0.00277626 (W 0.00185423) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.90209 ± 0.0017406 (W 0.000945965) | 0.992239 ± 0.00216456 (W 0.000614998) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.84982 ± 0.0111791 (W 0.00144799) | 1.97554 ± 0.00303346 (W 0.0014599) | 2.80127 ± 0.00226038 (W 0.00424968) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.83587 ± 0.0301506 (W 0.00495105) | 1.9747 ± 0.00192268 (W 0.0013499) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 7.96013 ± 0.0124497 (W 0.00584429) | 9.76805 ± 0.0363567 (W 0.00595641) | 16.8059 ± 0.100993 (W 0.00953988) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 8.00313 ± 0.0345598 (W 0.010544) | 9.75777 ± 0.0145954 (W 0.0105446) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 46.7122 ± 0.0876547 (W 0.0408385) | 55.7518 ± 0.102916 (W 0.0551949) | 104.683 ± 0.250448 (W 0.0524217) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 46.8117 ± 0.072425 (W 0.0301037) | 55.9233 ± 0.149595 (W 0.102555) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.404277 ± 0.00130838 (W 0.00258845) | - | 0.648389 ± 0.0127808 (W 0.00105385) | - | 🔵 colmat 1.60× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19285 ± 0.00946679 (W 0.011705) | - | 3.73951 ± 0.0816697 (W 0.00246044) | - | 🔵 colmat 1.71× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.60615 ± 0.0346658 (W 0.00697613) | - | 9.583 ± 0.0313552 (W 0.00528909) | - | 🔵 colmat 1.71× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.0251 ± 0.0326805 (W 0.00372916) | - | 19.2586 ± 0.0211942 (W 0.0250869) | - | 🔵 colmat 1.92× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 56.0545 ± 0.192361 (W 0.079831) | - | 93.6054 ± 0.102407 (W 0.0875078) | - | 🔵 colmat 1.67× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 275.647 ± 1.29586 (W 0.956204) | - | 622.106 ± 6.16856 (W 0.742525) | - | 🔵 colmat 2.26× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.01266 ± 0.000123964 (W 7.57846e-05) | 0.013599 ± 2.3094e-05 (W 5.24147e-05) | 0.031749 ± 7.02377e-05 (W 5.71839e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.01105 ± 5.63057e-05 (W 1.87963e-05) | 0.0135 ± 1.00167e-05 (W 3.67736e-05) | 0.021329 ± 0.000228554 (W 6.63265e-05) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.064947 ± 0.000200517 (W 0.000169322) | 0.069348 ± 0.000154759 (W 0.000101623) | 0.170095 ± 0.000118899 (W 0.000986667) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065208 ± 0.000158273 (W 7.8436e-05) | 0.068578 ± 7.76745e-05 (W 8.08035e-05) | 0.180725 ± 0.000264443 (W 0.00207907) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.184614 ± 0.000650333 (W 0.00152773) | 0.193424 ± 0.000550121 (W 0.00132248) | 0.469494 ± 0.000491183 (W 0.00156663) | · | 🔵 colmat 2.54× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.183994 ± 0.000317857 (W 0.000862236) | 0.192964 ± 0.000177858 (W 0.00155835) | 0.452546 ± 0.000936675 (W 0.00132779) | · | 🔵 colmat 2.46× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.402107 ± 0.00284418 (W 0.00177113) | 0.418887 ± 0.00250395 (W 0.00135714) | 1.2148 ± 0.0021255 (W 0.0023471) | · | 🔵 colmat 3.02× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.401037 ± 0.00154826 (W 0.000264031) | 0.419277 ± 0.00394787 (W 0.00120432) | 1.09182 ± 0.00298244 (W 0.00338045) | · | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.82696 ± 0.00812951 (W 0.0036336) | 2.87509 ± 0.00367296 (W 0.00240689) | 8.91509 ± 0.0149446 (W 0.0138965) | · | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.82625 ± 0.00431698 (W 0.000681799) | 2.87479 ± 0.00757837 (W 0.00385944) | 7.12803 ± 0.0237602 (W 0.0179674) | · | 🔵 colmat 2.52× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.1327 ± 0.041694 (W 0.0103809) | 20.3711 ± 0.202919 (W 0.0100856) | 55.7497 ± 0.0220376 (W 0.0963265) | · | 🔵 colmat 2.77× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.1202 ± 0.0438011 (W 0.0135525) | 20.3869 ± 0.314861 (W 0.0460619) | 42.234 ± 0.00833496 (W 0.0368557) | · | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00419 ± 4e-05 (W 2.01296e-05) | 0.00508 ± 7e-05 (W 2.80571e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00538 ± 3.25115e-05 (W 6.46699e-05) | 0.00473 ± 0.000177858 (W 5.21939e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01324 ± 0.000108029 (W 7.50087e-05) | 0.02143 ± 8.19776e-05 (W 9.78586e-05) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01726 ± 0.00010591 (W 0.000152883) | 0.014509 ± 1.95021e-05 (W 8.95505e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027869 ± 4.16333e-05 (W 8.7631e-05) | 0.050218 ± 0.000261024 (W 0.000176619) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036818 ± 0.000121903 (W 0.000231241) | 0.030769 ± 0.000328684 (W 0.000149432) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.046729 ± 0.000134288 (W 0.000118061) | 0.095737 ± 0.000102632 (W 0.000525861) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.062838 ± 8.02081e-05 (W 0.000745003) | 0.055698 ± 0.000433128 (W 0.000282371) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.194584 ± 0.000161658 (W 0.000712816) | 0.946101 ± 0.0054142 (W 0.00556291) | - | 🔵 colmat 4.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.3453 ± 0.000712727 (W 0.0020034) | 0.360589 ± 0.00121504 (W 0.00103143) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.988819 ± 0.0038288 (W 0.00090581) | 6.99563 ± 0.0216498 (W 0.0121317) | - | 🔵 colmat 7.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.72612 ± 0.0079153 (W 0.00731094) | 2.30465 ± 0.197942 (W 0.00554429) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.007739 ± 3.56417e-05 (W 8.07973e-05) | 0.00556 ± 3.4641e-05 (W 2.62145e-05) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0102 ± 0.000119304 (W 7.54937e-05) | 0.00671 ± 4.50925e-05 (W 5.03508e-05) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.028589 ± 0.00734659 (W 0.000116276) | 0.023109 ± 7.54983e-05 (W 5.26042e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035469 ± 0.000245764 (W 0.000101637) | 0.025589 ± 0.00015308 (W 0.000117585) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.065597 ± 0.000745259 (W 0.000156455) | 0.056778 ± 0.000222209 (W 4.0351e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.080037 ± 0.000267208 (W 0.000306546) | 0.061508 ± 0.000351188 (W 0.000373468) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.174875 ± 0.00114159 (W 0.00332561) | 0.125386 ± 0.000703633 (W 0.00155479) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.153665 ± 0.000690601 (W 0.00100636) | 0.135626 ± 0.00103636 (W 0.00101069) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.885212 ± 0.00677802 (W 0.0012588) | 0.866573 ± 0.00477195 (W 0.00967821) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.883513 ± 0.00489071 (W 0.00166083) | 0.908072 ± 0.00454856 (W 0.0030481) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.50981 ± 0.0105287 (W 0.0115268) | 8.78386 ± 0.0511943 (W 0.00889046) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.5311 ± 0.0135334 (W 0.0177199) | 8.70203 ± 0.100906 (W 0.0238287) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00177 ± 1e-05 (W 1.09545e-05) | 0.00268 ± 2.51661e-05 (W 1.28141e-05) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00172 ± 1.52753e-05 (W 3.96232e-05) | 0.0017 ± 1.52753e-05 (W 4.26615e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.007509 ± 2.36714e-05 (W 1.22556e-05) | 0.01904 ± 0.000130615 (W 1.89288e-05) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006749 ± 1.0504e-05 (W 3.17049e-05) | 0.00668 ± 1.73205e-05 (W 4.28276e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01461 ± 8.95005e-05 (W 2.17555e-05) | 0.099437 ± 7.02377e-05 (W 5.52014e-05) | - | 🔵 colmat 6.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013329 ± 1.48436e-05 (W 0.00101069) | 0.01297 ± 0.000112518 (W 6.02437e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025459 ± 6.94286e-05 (W 5.30773e-05) | 0.176215 ± 0.00022942 (W 5.08852e-05) | - | 🔵 colmat 6.92× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.023699 ± 7.54983e-05 (W 6.25156e-05) | 0.023369 ± 6.35085e-05 (W 4.64575e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.112286 ± 0.000636561 (W 0.000594862) | 0.409397 ± 0.000262863 (W 0.00105229) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.124946 ± 0.000252389 (W 0.0012865) | 0.123866 ± 0.000640807 (W 0.00217636) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.684909 ± 0.00336851 (W 0.00183786) | 1.21941 ± 0.00665816 (W 0.00417166) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.631191 ± 0.00163796 (W 0.00169799) | 0.749696 ± 0.0510086 (W 0.00415461) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 1e-05 (W 2.40832e-05) | 0.00047 ± 5.7735e-06 (W 1.34164e-05) | 0.00031 ± 0 (W 2.38747e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00112 ± 0 (W 2.94958e-05) | 0.00098 ± 1e-05 (W 1.30384e-05) | 0.0006 ± 0 (W 2.40666e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00189 ± 2.64575e-05 (W 2.28035e-05) | 0.0017 ± 1.52753e-05 (W 1.34164e-05) | 0.00093 ± 0 (W 2.68328e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 2.03× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00259 ± 1.1547e-05 (W 2.38747e-05) | 0.00228 ± 2e-05 (W 1.58114e-05) | 0.00132 ± 1e-05 (W 3.04959e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.96× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00627 ± 3.01164e-05 (W 4.8736e-05) | 0.00562 ± 8.5049e-05 (W 4.46677e-05) | 0.00337 ± 1e-05 (W 2.68328e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.86× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01878 ± 0.00015695 (W 8.94612e-05) | 0.017549 ± 0.00014121 (W 0.000147344) | 0.010439 ± 4.50592e-05 (W 5.80371e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.80× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00462 ± 6.08276e-06 (W 5.31037e-05) | 0.00562 ± 5.50757e-05 (W 2.10286e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00619 ± 2.08167e-05 (W 4.63595e-05) | 0.00528 ± 2.3094e-05 (W 9.77916e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01281 ± 0.000128415 (W 3.055e-05) | 0.02201 ± 0.000347501 (W 6.95651e-05) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018229 ± 3.60555e-05 (W 5.09048e-05) | 0.01515 ± 0.000118323 (W 5.07474e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025529 ± 0.000159939 (W 0.000125089) | 0.049519 ± 0.000550182 (W 0.000176404) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.036499 ± 5e-05 (W 0.00102953) | 0.030439 ± 0.000125033 (W 9.42141e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041358 ± 0.000396838 (W 0.000210163) | 0.093767 ± 0.000829237 (W 0.000869626) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.064098 ± 0.000457384 (W 0.000216564) | 0.057178 ± 0.000325935 (W 0.000174414) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.171535 ± 0.000493944 (W 0.00116624) | 0.523244 ± 0.00454083 (W 0.00496148) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.264651 ± 0.000791896 (W 0.000862997) | 0.285741 ± 0.000432782 (W 0.00324116) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.868693 ± 0.00625833 (W 0.00168364) | 5.13709 ± 0.025973 (W 0.0107836) | - | 🔵 colmat 5.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.34758 ± 0.00194004 (W 0.00475693) | 1.92487 ± 0.16724 (W 0.00506) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01118 ± 0.000271515 (W 5.20221e-05) | 0.016209 ± 2.62742e-05 (W 7.40358e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.038358 ± 7.47685e-05 (W 0.000642493) | 0.078047 ± 0.000188237 (W 8.76487e-05) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.070568 ± 0.000184636 (W 0.00121356) | 0.164085 ± 0.000916088 (W 0.000594782) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.115036 ± 0.000178158 (W 0.000680587) | 0.285591 ± 0.00125097 (W 0.00110256) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.621861 ± 0.00118036 (W 0.00218971) | 1.08494 ± 0.00160132 (W 0.00232933) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.80922 ± 0.010815 (W 0.00554215) | 6.65172 ± 0.149555 (W 0.00734607) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.017389 ± 7.93725e-05 (W 0.000138915) | 0.022109 ± 0.00011547 (W 6.52633e-05) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013429 ± 0.0001757 (W 7.83537e-05) | 0.019169 ± 6.35085e-06 (W 0.0001073) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.057568 ± 0.000174701 (W 0.000131263) | 0.099497 ± 0.000228692 (W 0.000766626) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.044089 ± 0.000181907 (W 0.000343245) | 0.068028 ± 0.000234307 (W 0.000125089) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.118156 ± 0.000261534 (W 0.000195229) | 0.213283 ± 0.00143361 (W 0.00103101) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.109097 ± 0.000338004 (W 0.000285827) | 0.156096 ± 0.000835223 (W 0.00112537) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.214933 ± 0.00072519 (W 0.000790549) | 0.385658 ± 0.000804322 (W 0.00167883) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.221144 ± 0.000257831 (W 0.00181898) | 0.292691 ± 0.000661614 (W 0.00112685) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.96688 ± 0.00372458 (W 0.000991315) | 1.43433 ± 0.000951438 (W 0.00318848) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.02888 ± 0.00149633 (W 0.00296961) | 1.11418 ± 0.00180448 (W 0.0022085) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 5.31308 ± 0.00533852 (W 0.010638) | 9.23703 ± 0.0317948 (W 0.00883237) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.37722 ± 0.0177552 (W 0.0142482) | 6.3333 ± 0.0489056 (W 0.00750285) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032039 ± 0.000134288 (W 0.000109772) | 0.073467 ± 0.000292592 (W 0.000716047) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032349 ± 0.000130128 (W 5.17687e-05) | 0.073558 ± 0.000245392 (W 0.000114154) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.114207 ± 0.000941196 (W 0.000905654) | 0.266201 ± 0.000981051 (W 0.00113735) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114476 ± 0.000602854 (W 0.00041682) | 0.266312 ± 0.000388073 (W 0.00116677) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.247562 ± 0.000301054 (W 0.0010779) | 0.589571 ± 0.00157054 (W 0.00140309) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.248522 ± 0.00073987 (W 0.000992082) | 0.589201 ± 0.00164373 (W 0.00133386) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.439734 ± 0.00107035 (W 0.00130458) | 1.13462 ± 0.00314818 (W 0.000943946) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.441086 ± 0.00084605 (W 0.00163587) | 1.13262 ± 0.00433907 (W 0.00109971) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.11545 ± 0.00437043 (W 0.00492058) | 5.17332 ± 0.0121678 (W 0.00481985) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.11631 ± 0.00570571 (W 0.00625468) | 5.20532 ± 0.018381 (W 0.00538753) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.087 ± 0.00798146 (W 0.0276135) | 27.0086 ± 0.0219438 (W 0.0201935) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.138 ± 0.0104824 (W 0.0061534) | 27.1272 ± 0.256188 (W 0.0103765) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082777 ± 0.000252389 (W 0.000423121) | 0.090957 ± 0.000183303 (W 0.000102782) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.083117 ± 0.00254924 (W 0.000272695) | 0.091137 ± 0.000215019 (W 0.000805838) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.3339 ± 0.00924125 (W 0.00108251) | 0.357219 ± 0.000299388 (W 0.00183608) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33797 ± 0.000850823 (W 0.00143333) | 0.353539 ± 0.00101347 (W 0.00114086) | - | · | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.746356 ± 0.000310698 (W 0.0016155) | 1.02752 ± 0.00131367 (W 0.00128118) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.747387 ± 0.000590771 (W 0.00123265) | 1.04608 ± 0.00847164 (W 0.00238408) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.32493 ± 0.00188832 (W 0.00122547) | 1.48709 ± 0.00646965 (W 0.00197882) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.32887 ± 0.00178006 (W 0.00292158) | 1.48255 ± 0.0078726 (W 0.0033708) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 5.36377 ± 0.0115987 (W 0.00857536) | 6.88796 ± 0.017074 (W 0.0095161) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 5.37654 ± 0.0108155 (W 0.00778301) | 6.91205 ± 0.0259556 (W 0.017256) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 28.3102 ± 0.106556 (W 0.023303) | 37.2482 ± 0.150048 (W 0.0432103) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 28.2494 ± 0.132982 (W 0.0221263) | 37.1742 ± 0.305253 (W 0.0260864) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051388 ± 0.000273661 (W 0.000251411) | 0.057778 ± 0.000321299 (W 0.000125284) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052328 ± 0.000407063 (W 0.000227911) | 0.058288 ± 0.00028589 (W 0.000217182) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.199144 ± 0.000758017 (W 0.000808087) | 0.213163 ± 0.000607536 (W 0.00155109) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.199654 ± 0.000958149 (W 0.00100087) | 0.212763 ± 0.000759518 (W 0.00143882) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.475855 ± 0.00204918 (W 0.00212657) | 0.499454 ± 0.00159312 (W 0.000780811) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.474965 ± 0.000564075 (W 0.00133551) | 0.499514 ± 0.00181353 (W 0.00129869) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.892022 ± 0.00160874 (W 0.00181226) | 0.991979 ± 0.00171759 (W 0.000951383) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.892943 ± 0.00168343 (W 0.00157028) | 0.996118 ± 0.00270272 (W 0.00172783) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.79575 ± 0.00825826 (W 0.00240012) | 3.62483 ± 0.00348974 (W 0.00245338) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.80203 ± 0.00976657 (W 0.00410935) | 3.63319 ± 0.00711348 (W 0.00294097) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 11.5417 ± 0.340861 (W 0.0243702) | 16.2718 ± 0.155836 (W 0.0183904) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 11.7665 ± 0.0718809 (W 0.00510416) | 16.2858 ± 0.03686 (W 0.00853093) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00397 ± 2.88675e-05 (W 5.14782e-05) | 0.00391 ± 2.08167e-05 (W 4.38178e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00396 ± 4.50925e-05 (W 3.57771e-05) | 0.00388 ± 3.25115e-05 (W 2.17761e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.0145 ± 0.000108721 (W 8.89899e-05) | 0.014119 ± 3.45977e-05 (W 8.93549e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.014329 ± 9.30609e-05 (W 3.04959e-05) | 0.014039 ± 8.35484e-05 (W 4.35465e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.039709 ± 0.000141067 (W 8.38165e-05) | 0.038809 ± 0.000136504 (W 5.45894e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.040218 ± 0.000193202 (W 5.9306e-05) | 0.038459 ± 8e-05 (W 9.06433e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.071967 ± 0.000298463 (W 0.000232659) | 0.070878 ± 0.000244199 (W 0.000131252) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072098 ± 0.000313209 (W 0.00015437) | 0.070318 ± 0.000121025 (W 0.000132783) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.436306 ± 0.00409266 (W 0.00155862) | 0.432537 ± 0.00148634 (W 0.00212072) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.437826 ± 0.00322442 (W 0.00170455) | 0.430806 ± 0.000751306 (W 0.00173987) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.08955 ± 0.0018844 (W 0.00509074) | 3.07725 ± 0.00759477 (W 0.010642) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.0943 ± 0.00376062 (W 0.00453582) | 3.09349 ± 0.00456573 (W 0.00765476) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00325 ± 2.08167e-05 (W 2.82843e-05) | 0.00358 ± 4.32474e-05 (W 3.02026e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00407 ± 1.52753e-05 (W 4.67247e-05) | 0.004559 ± 0.000115182 (W 7.0251e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0115 ± 7.05715e-05 (W 0.000113403) | 0.01206 ± 0.00012329 (W 0.000145991) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01309 ± 0.000117886 (W 0.000100356) | 0.01396 ± 6.67108e-05 (W 0.000141733) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024139 ± 0.000174356 (W 0.00113778) | 0.025649 ± 0.000361156 (W 9.84886e-05) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026459 ± 0.000204206 (W 0.00017214) | 0.028569 ± 5.50757e-05 (W 0.000218445) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.044158 ± 0.000330807 (W 0.000312177) | 0.046269 ± 0.00021305 (W 0.000284915) | - | · | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.047469 ± 0.000391127 (W 0.000456579) | 0.051219 ± 0.000457413 (W 0.000256286) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.194674 ± 0.000618507 (W 0.000589765) | 0.204713 ± 0.000574752 (W 0.00108562) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.279322 ± 0.000412731 (W 0.00150802) | 0.29504 ± 0.00158936 (W 0.00265921) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.05486 ± 0.00319521 (W 0.00333427) | 1.25994 ± 0.000865223 (W 0.00341322) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.43349 ± 0.00271722 (W 0.00699152) | 1.67054 ± 0.00531035 (W 0.00414339) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00802 ± 0.000221759 (W 5.83549e-05) | 0.00563 ± 5.7735e-06 (W 2.31991e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00879 ± 3.78594e-05 (W 5.14422e-05) | 0.00657 ± 7.2111e-05 (W 4.44882e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.028949 ± 0.000285832 (W 9.28978e-05) | 0.023139 ± 0.000166073 (W 4.52581e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030429 ± 0.000134536 (W 0.000100846) | 0.024989 ± 7.13933e-05 (W 0.000402094) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.068178 ± 8.88819e-05 (W 0.000157877) | 0.056928 ± 7.95005e-05 (W 8.53182e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.070238 ± 0.000756241 (W 0.000131409) | 0.059468 ± 0.000287286 (W 0.000401211) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.132816 ± 0.000916226 (W 0.00063745) | 0.123236 ± 0.000372201 (W 0.000161748) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.135806 ± 0.000407775 (W 0.000209232) | 0.128236 ± 0.00135204 (W 0.00102206) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.791895 ± 0.00645335 (W 0.00164061) | 0.820825 ± 0.0011291 (W 0.00287491) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.821094 ± 0.00229589 (W 0.00129972) | 0.841274 ± 0.00242823 (W 0.00273737) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.42644 ± 0.0443431 (W 0.00774969) | 7.87492 ± 0.0358817 (W 0.00708883) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.2468 ± 0.0215668 (W 0.0177223) | 7.73469 ± 0.0981928 (W 0.0290138) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00132 ± 0 (W 1.34164e-05) | 0.00126 ± 0 (W 1.30384e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0017 ± 5.7735e-06 (W 3.03315e-05) | 0.00163 ± 1.52753e-05 (W 4.5246e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.005669 ± 5.7735e-07 (W 1e-05) | 0.00556 ± 1e-05 (W 9.06642e-06) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00666 ± 1.21244e-05 (W 3.95626e-05) | 0.00648 ± 3.40637e-05 (W 4.87463e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01109 ± 4.7085e-05 (W 4.73096e-05) | 0.01042 ± 0.000503131 (W 3.36482e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013029 ± 4.52806e-05 (W 6.52403e-05) | 0.01236 ± 0.000520577 (W 6.86753e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.01985 ± 2.51064e-05 (W 4.29453e-05) | 0.019049 ± 0.000111447 (W 0.00070184) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.023159 ± 3.56417e-05 (W 7.33567e-05) | 0.022409 ± 3.95011e-05 (W 5.05391e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.088557 ± 0.000116477 (W 0.00070233) | 0.087007 ± 0.000338083 (W 0.000116882) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.099607 ± 0.000245425 (W 0.000663687) | 0.100387 ± 0.00048645 (W 0.000413402) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.480045 ± 0.00195308 (W 0.00189704) | 0.479506 ± 0.00180076 (W 0.00158041) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.521714 ± 0.00137449 (W 0.00162036) | 0.527603 ± 0.00208137 (W 0.00150291) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 0 (W 2.38747e-05) | 0.0005 ± 1.1547e-05 (W 2.82843e-05) | 0.0003 ± 1e-05 (W 2.19089e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.90× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00128 ± 5.7735e-06 (W 2.91239e-05) | 0.00116 ± 2.25167e-05 (W 1.41421e-05) | 0.00057 ± 1e-05 (W 2.44786e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00204 ± 1.1547e-05 (W 1.51658e-05) | 0.00188 ± 3.05505e-05 (W 3.42053e-05) | 0.00089 ± 5.7735e-06 (W 2.70185e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 2.29× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00348 ± 5.7735e-06 (W 4.3763e-05) | 0.00336 ± 7.02377e-05 (W 4.47795e-05) | 0.00123 ± 0 (W 2.16795e-05) | · | 🔴 colmat 2.83× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00701 ± 0.000107858 (W 8.17141e-05) | 0.006599 ± 8.49137e-05 (W 5.6269e-05) | 0.00321 ± 1e-05 (W 2.60768e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.18× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.021539 ± 7.57188e-05 (W 4.59151e-05) | 0.0207 ± 6.08276e-05 (W 0.000288363) | 0.00996 ± 7.50555e-05 (W 7.98261e-05) | · | 🔴 colmat 2.16× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00398 ± 4.04145e-05 (W 2.92951e-05) | 0.00401 ± 1e-05 (W 2.23607e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00492 ± 1.52753e-05 (W 3.11448e-05) | 0.00485 ± 2.64575e-05 (W 3.33946e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01195 ± 0.000101589 (W 6.26363e-05) | 0.012389 ± 0.000109531 (W 8.12791e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.013759 ± 0.000140524 (W 7.10232e-05) | 0.01431 ± 0.000155886 (W 6.06655e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.023839 ± 0.000130512 (W 7.62837e-05) | 0.025999 ± 4.04145e-05 (W 4.82939e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.02663 ± 9.46942e-05 (W 0.00010198) | 0.028529 ± 9.07377e-05 (W 0.000129577) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.042219 ± 0.000185599 (W 0.000248109) | 0.045219 ± 0.00038106 (W 5.66683e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.046968 ± 0.000190351 (W 0.000183017) | 0.050748 ± 0.000125766 (W 0.000894885) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.187984 ± 0.00134113 (W 0.0012338) | 0.197414 ± 0.00119013 (W 0.000946664) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.196054 ± 0.00141409 (W 0.00155002) | 0.216833 ± 0.000972574 (W 0.00118409) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.99936 ± 0.00243006 (W 0.00550789) | 1.20741 ± 0.00492169 (W 0.00277065) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.06379 ± 0.00689645 (W 0.00245852) | 1.29617 ± 0.0044491 (W 0.00324597) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00572 ± 2.08167e-05 (W 2.55969e-05) | 0.01112 ± 2.08167e-05 (W 8.18914e-05) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.018929 ± 0.000261534 (W 7.84366e-05) | 0.044678 ± 6.55006e-05 (W 0.000130741) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042968 ± 0.000450134 (W 0.00013244) | 0.094497 ± 0.000563235 (W 0.000186333) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.079527 ± 0.000970052 (W 0.000406987) | 0.157215 ± 8.5049e-05 (W 0.00112814) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.467735 ± 0.000616117 (W 0.00139983) | 0.537383 ± 0.00115169 (W 0.0018089) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.15911 ± 0.00245076 (W 0.00572262) | 2.39308 ± 0.00961386 (W 0.00391632) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01106 ± 5.08626e-05 (W 5.60562e-05) | 0.01705 ± 6.02522e-05 (W 5.66507e-05) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.0123 ± 0.000120652 (W 0.00010377) | 0.018739 ± 0.000125033 (W 0.000136493) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.038019 ± 0.000558241 (W 0.000157931) | 0.062518 ± 0.000208087 (W 0.000182893) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.040939 ± 0.000561721 (W 0.000847426) | 0.066118 ± 0.000425088 (W 0.000168571) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.094747 ± 0.000248261 (W 0.000947539) | 0.145705 ± 0.00087134 (W 0.000973491) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.099177 ± 0.000210713 (W 0.000956587) | 0.150715 ± 0.000895786 (W 0.00124694) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.182105 ± 0.000507796 (W 0.00103174) | 0.260832 ± 0.00129168 (W 0.00112986) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.204853 ± 0.0027386 (W 0.00177379) | 0.282811 ± 0.000416173 (W 0.00155317) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.835434 ± 0.00261613 (W 0.00231117) | 0.903652 ± 0.00538089 (W 0.00158277) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.96315 ± 0.00130347 (W 0.0013483) | 1.04496 ± 0.00321719 (W 0.00343002) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.56449 ± 0.0217677 (W 0.00688861) | 4.7917 ± 0.0151313 (W 0.00606941) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.09532 ± 0.0116944 (W 0.0161433) | 5.33466 ± 0.00746955 (W 0.0080832) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032419 ± 0.000167033 (W 4.49444e-05) | 0.072728 ± 0.000190998 (W 0.00012737) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032669 ± 1.52753e-05 (W 0.000147139) | 0.072928 ± 0.000120554 (W 0.00104487) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.116946 ± 0.000583507 (W 0.000556909) | 0.267292 ± 0.000865583 (W 0.000962344) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.117137 ± 0.000733758 (W 0.000318206) | 0.266072 ± 0.000998993 (W 0.00076533) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.250622 ± 0.000254231 (W 0.00106324) | 0.576992 ± 0.00153813 (W 0.0079941) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.251062 ± 0.000436157 (W 0.00144388) | 0.577602 ± 0.000609098 (W 0.00128971) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.435375 ± 0.00157477 (W 0.00119699) | 1.10874 ± 0.00132144 (W 0.00100845) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.436665 ± 0.000720195 (W 0.00115796) | 1.10704 ± 0.00182526 (W 0.00123298) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.04142 ± 0.00278307 (W 0.00681688) | 5.04744 ± 0.0108571 (W 0.00405261) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.0467 ± 0.00262739 (W 0.00493848) | 5.09139 ± 0.00644627 (W 0.00515341) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.1463 ± 0.111922 (W 0.0126733) | 26.2235 ± 0.262321 (W 0.0255407) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.2121 ± 0.107846 (W 0.0190497) | 26.1946 ± 0.0295899 (W 0.0235969) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.087577 ± 0.00159687 (W 0.000378216) | 0.096517 ± 0.000331175 (W 6.42121e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.088267 ± 0.000456326 (W 0.00103614) | 0.097337 ± 0.000677348 (W 0.00127277) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.33391 ± 0.00133682 (W 0.00113988) | 0.361379 ± 0.00203712 (W 0.00131854) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.341129 ± 0.0012129 (W 0.00148072) | 0.355489 ± 0.00507829 (W 0.00131822) | - | · | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.749007 ± 0.00181371 (W 0.00163708) | 1.02392 ± 0.00229534 (W 0.00237722) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.753967 ± 0.0021722 (W 0.0015727) | 1.0418 ± 0.00180951 (W 0.00200591) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.32003 ± 0.00500619 (W 0.00202161) | 1.50007 ± 0.00358152 (W 0.00206044) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.3226 ± 0.00263053 (W 0.00276475) | 1.49723 ± 0.00321178 (W 0.00211313) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 5.34163 ± 0.0155782 (W 0.0026518) | 6.88695 ± 0.0270146 (W 0.0123374) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 5.34898 ± 0.00986893 (W 0.00541095) | 6.91724 ± 0.0114584 (W 0.0136723) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 27.366 ± 0.0325036 (W 0.0245574) | 36.2033 ± 0.286758 (W 0.0551017) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 27.345 ± 0.0472422 (W 0.0203527) | 36.2822 ± 0.12966 (W 0.0264527) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.051529 ± 0.000141139 (W 0.000186025) | 0.057749 ± 6.02522e-05 (W 7.21817e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.051768 ± 9.71253e-05 (W 0.00016677) | 0.058168 ± 0.000244759 (W 0.00111622) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.199034 ± 0.000786643 (W 0.000756361) | 0.212494 ± 0.00111894 (W 0.002111) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.199194 ± 0.000645833 (W 0.00125684) | 0.213633 ± 0.00173782 (W 0.00112727) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.473165 ± 0.00204257 (W 0.000999054) | 0.496894 ± 0.00101328 (W 0.00149548) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.475414 ± 0.00137744 (W 0.00204188) | 0.497434 ± 0.000526261 (W 0.00153682) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.894742 ± 0.00199601 (W 0.00108959) | 0.991299 ± 0.0019595 (W 0.000847453) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.891543 ± 0.000849185 (W 0.00151892) | 0.994849 ± 0.00346901 (W 0.000938232) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.77121 ± 0.00460706 (W 0.00621255) | 3.61296 ± 0.00763068 (W 0.00335365) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.764 ± 0.00747483 (W 0.00373286) | 3.61594 ± 0.00727899 (W 0.00686849) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 11.5715 ± 0.0672732 (W 0.0121446) | 16.0183 ± 0.0225701 (W 0.016608) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 11.7329 ± 0.127447 (W 0.0122746) | 15.996 ± 0.0243604 (W 0.0141665) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00432 ± 3.78594e-05 (W 4.06103e-05) | 0.00431 ± 3.64737e-05 (W 4.91935e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.005799 ± 0.0001138 (W 0.000155628) | 0.00427 ± 3.49333e-05 (W 2.72268e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.015889 ± 1.76163e-05 (W 0.000100605) | 0.01585 ± 6.08276e-06 (W 5.21373e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.015739 ± 5.45008e-05 (W 5.93742e-05) | 0.015699 ± 2.08167e-05 (W 8.83363e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.044038 ± 0.000160157 (W 6.71439e-05) | 0.043489 ± 0.000260832 (W 0.00115922) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044228 ± 9.02053e-05 (W 8.85675e-05) | 0.043688 ± 0.000165258 (W 0.000100386) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.075408 ± 0.000228649 (W 0.000116319) | 0.075537 ± 0.000255278 (W 0.000158525) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.075827 ± 0.000213253 (W 0.000884462) | 0.074387 ± 0.00018791 (W 0.000140101) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.452176 ± 0.00495 (W 0.000760973) | 0.451596 ± 0.00394825 (W 0.000750147) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.453276 ± 0.00251001 (W 0.000789026) | 0.453066 ± 0.00148987 (W 0.00118265) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.23988 ± 0.00568183 (W 0.00419086) | 3.24306 ± 0.0181845 (W 0.00613928) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.2448 ± 0.00815287 (W 0.00788998) | 3.24479 ± 0.0129881 (W 0.00945215) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006659 ± 2.66521e-05 (W 6.64545e-05) | 0.00648 ± 5.7735e-06 (W 1.80056e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00806 ± 1.0504e-05 (W 7.67607e-05) | 0.00632 ± 3.78594e-05 (W 0.000105822) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.023029 ± 0.000175215 (W 0.000136298) | 0.027839 ± 0.000135769 (W 8.38451e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.027829 ± 0.000165581 (W 0.000111028) | 0.022589 ± 9.34719e-05 (W 8.07354e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.051849 ± 0.000271711 (W 0.000142763) | 0.067228 ± 4.6694e-05 (W 0.000177627) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.067158 ± 0.000470659 (W 0.000629824) | 0.055408 ± 0.000480052 (W 0.00157389) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.094757 ± 0.000507674 (W 0.000599667) | 0.188174 ± 0.000652865 (W 0.00172783) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.114397 ± 0.000257941 (W 0.000234105) | 0.109457 ± 0.000397895 (W 0.000818929) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.478535 ± 0.00113474 (W 0.00113754) | 1.75177 ± 0.00277249 (W 0.00771322) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.758857 ± 0.00158804 (W 0.00291508) | 0.757186 ± 0.0120011 (W 0.00268748) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.96067 ± 0.00535781 (W 0.0017494) | 14.4147 ± 0.143305 (W 0.0364952) | - | 🔵 colmat 4.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.1122 ± 0.012585 (W 0.00423712) | 5.94882 ± 0.025827 (W 0.00853816) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0095 ± 1.58219e-05 (W 3.46886e-05) | 0.00713 ± 0.00014 (W 3.24376e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.012319 ± 6.89952e-05 (W 9.49173e-05) | 0.00832 ± 0.000176918 (W 8.999e-05) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.041169 ± 0.000134536 (W 0.000728639) | 0.034929 ± 0.000104403 (W 5.68331e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.049479 ± 0.000145717 (W 0.000197427) | 0.038049 ± 0.000209523 (W 0.000119889) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.110386 ± 0.000343551 (W 0.000226211) | 0.099897 ± 0.000111505 (W 9.10945e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.135696 ± 0.000572393 (W 0.00142095) | 0.110126 ± 0.000560946 (W 0.0014689) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.278621 ± 0.000172975 (W 0.000795711) | 0.236803 ± 0.000803754 (W 0.00164944) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.263422 ± 0.000285623 (W 0.00121527) | 0.253402 ± 0.000296142 (W 0.00151886) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.71214 ± 0.00438601 (W 0.00151891) | 2.2638 ± 0.0176172 (W 0.00520172) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.80891 ± 0.00508042 (W 0.00129237) | 2.32718 ± 0.00167121 (W 0.00402539) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.8074 ± 0.0781088 (W 0.0324271) | 18.324 ± 0.0619904 (W 0.0163395) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 13.3036 ± 0.0593773 (W 0.015739) | 20.351 ± 0.0449583 (W 0.0286876) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008039 ± 3.72872e-05 (W 3.04664e-05) | 0.00746 ± 5.7735e-06 (W 9.06642e-06) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00808 ± 4.58258e-05 (W 3.71376e-05) | 0.00809 ± 4.16333e-05 (W 6.4933e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.045058 ± 0.000134946 (W 0.000127221) | 0.058938 ± 0.000138684 (W 3.11448e-05) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044608 ± 6.0803e-05 (W 0.000143535) | 0.044639 ± 8.45399e-05 (W 0.000184397) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.068328 ± 0.000263572 (W 0.00063881) | 0.29407 ± 8.02517e-05 (W 0.00102726) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067258 ± 0.00011547 (W 0.000146933) | 0.067788 ± 9.84886e-05 (W 0.00132653) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.125556 ± 0.00018791 (W 0.000875517) | 0.528944 ± 0.000729178 (W 0.0012205) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.124996 ± 0.00011547 (W 0.00111522) | 0.126466 ± 0.000295127 (W 0.00126156) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.465135 ± 0.000713328 (W 0.000696428) | 1.25079 ± 0.00191404 (W 0.00168868) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.448065 ± 0.00141915 (W 0.00162797) | 0.472315 ± 0.00195055 (W 0.00122582) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.18622 ± 0.00120562 (W 0.00248523) | 3.82993 ± 0.00759119 (W 0.00454219) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.06807 ± 0.00442753 (W 0.00117063) | 2.80879 ± 0.022741 (W 0.00328173) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00074 ± 1.52753e-05 (W 1.94936e-05) | 0.00063 ± 1.52753e-05 (W 1.41421e-05) | 0.00068 ± 0 (W 1.94936e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00169 ± 5.7735e-06 (W 2.64575e-05) | 0.00144 ± 1e-05 (W 1.78885e-05) | 0.00151 ± 5.7735e-06 (W 2.30217e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0029 ± 6.35085e-06 (W 3.20936e-05) | 0.00257 ± 1.73205e-05 (W 2.48998e-05) | 0.00256 ± 5.7735e-06 (W 2e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004149 ± 3.5171e-05 (W 3.08221e-05) | 0.003669 ± 5.50757e-06 (W 3.39882e-05) | 0.00381 ± 1.18462e-05 (W 2.51635e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.011029 ± 0.000140429 (W 2.3881e-05) | 0.00997 ± 3.23574e-05 (W 6.30341e-05) | 0.011159 ± 1.12694e-05 (W 4.13437e-05) | 🔴 colmat 1.11× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035749 ± 0.000217025 (W 0.000145774) | 0.033439 ± 0.000312143 (W 0.000446542) | 0.037659 ± 0.000294618 (W 0.000110996) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.05× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00725 ± 0.000110151 (W 5.76047e-05) | 0.007089 ± 2.70247e-05 (W 2.91582e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.008869 ± 6.84617e-05 (W 5.22714e-05) | 0.00723 ± 0.000102632 (W 0.00015333) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022479 ± 0.000147422 (W 0.000612468) | 0.028719 ± 0.00020232 (W 5.14782e-05) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.028929 ± 0.00015308 (W 8.04984e-05) | 0.02415 ± 4.0501e-05 (W 8.58848e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.050129 ± 4.16333e-05 (W 0.000767889) | 0.068158 ± 0.000262742 (W 0.000886188) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068508 ± 0.000166533 (W 0.00160098) | 0.057198 ± 0.00014167 (W 0.00162503) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.089577 ± 7.50555e-05 (W 0.000223942) | 0.142575 ± 0.00198253 (W 0.00220654) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.113766 ± 8.68927e-05 (W 0.00140713) | 0.110967 ± 0.00064757 (W 0.0016077) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.452485 ± 0.000823074 (W 0.00132497) | 1.29858 ± 0.00687366 (W 0.00533925) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.583421 ± 0.000296142 (W 0.00113689) | 0.58319 ± 0.00190118 (W 0.00158829) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.82985 ± 0.00784056 (W 0.00890596) | 9.91288 ± 0.048884 (W 0.0217855) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.40172 ± 0.0140639 (W 0.00138932) | 5.10606 ± 0.0160194 (W 0.00405132) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019559 ± 0.000165025 (W 8.36797e-05) | 0.023489 ± 1e-05 (W 7.09662e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.062168 ± 0.000105987 (W 0.000159337) | 0.114846 ± 0.000344428 (W 0.00158301) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.126556 ± 0.00025482 (W 0.000212791) | 0.252773 ± 0.000434749 (W 0.00125472) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.224683 ± 0.00158752 (W 0.000871001) | 0.456006 ± 0.00202641 (W 0.00110127) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.27093 ± 0.00182255 (W 0.00235568) | 2.04764 ± 0.00634341 (W 0.00161622) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.88368 ± 0.0127471 (W 0.0104963) | 15.4168 ± 0.155587 (W 0.0181194) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.032869 ± 0.000384318 (W 0.000136638) | 0.037079 ± 0.000129152 (W 0.000137267) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024049 ± 0.00156758 (W 3.96005e-05) | 0.033249 ± 0.000117189 (W 0.000134276) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.108326 ± 0.000187431 (W 0.000135942) | 0.168345 ± 0.000565924 (W 0.000942857) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.092227 ± 0.000168028 (W 8.97563e-05) | 0.120366 ± 0.000197654 (W 0.00135211) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.235713 ± 0.000363639 (W 0.000936736) | 0.369909 ± 0.000183004 (W 0.0010382) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.250973 ± 0.00350859 (W 0.00159188) | 0.29537 ± 0.000347247 (W 0.00159153) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.452966 ± 0.00095142 (W 0.00100677) | 0.695668 ± 0.00149275 (W 0.00120747) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.520874 ± 0.00200652 (W 0.00106772) | 0.579212 ± 0.00056138 (W 0.00223302) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.41634 ± 0.00646549 (W 0.00157533) | 3.20571 ± 0.00543027 (W 0.00268868) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.62794 ± 0.00135407 (W 0.00298134) | 2.75007 ± 0.0119988 (W 0.00387342) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 15.496 ± 0.0467575 (W 0.00917684) | 24.0457 ± 0.114316 (W 0.0442214) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 15.3339 ± 0.0203424 (W 0.0158079) | 17.4994 ± 0.0286074 (W 0.0108816) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038819 ± 0.000117898 (W 0.000107481) | 0.078787 ± 0.000250892 (W 0.000114788) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039049 ± 6.70099e-05 (W 4.92159e-05) | 0.078857 ± 6.80686e-05 (W 0.000110423) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.147815 ± 0.000357445 (W 0.000958616) | 0.30278 ± 0.000492227 (W 0.00158513) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144886 ± 0.000940138 (W 0.000310171) | 0.305261 ± 0.000536271 (W 0.00251988) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.345719 ± 0.00136515 (W 0.000984757) | 0.689018 ± 0.00224016 (W 0.00171638) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.34731 ± 0.00193113 (W 0.00215808) | 0.688688 ± 0.00213866 (W 0.00124436) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.681259 ± 0.00133514 (W 0.00149897) | 1.39573 ± 0.00475147 (W 0.00235666) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.682749 ± 0.00185155 (W 0.00181051) | 1.39742 ± 0.0194732 (W 0.00166267) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.70897 ± 0.0122207 (W 0.0139531) | 7.41538 ± 0.00737956 (W 0.0442235) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.71561 ± 0.0234811 (W 0.00519519) | 7.44999 ± 0.14 (W 0.00651238) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 28.0913 ± 0.167853 (W 0.120329) | 49.2483 ± 0.164788 (W 0.149565) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 28.29 ± 0.195629 (W 0.125017) | 49.0528 ± 0.110173 (W 0.184131) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101767 ± 0.00165838 (W 7.11491e-05) | 0.114077 ± 0.000433532 (W 0.000464543) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102297 ± 0.00106931 (W 0.00127578) | 0.113597 ± 0.000442418 (W 0.000615157) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.415148 ± 0.00426017 (W 0.00101151) | 0.437487 ± 0.00133008 (W 0.00110683) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.417437 ± 0.00385306 (W 0.0055641) | 0.449726 ± 0.000670515 (W 0.00224243) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.983669 ± 0.00189327 (W 0.00106152) | 1.28495 ± 0.00205042 (W 0.00161377) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.98571 ± 0.00094399 (W 0.000832658) | 1.29397 ± 0.00179853 (W 0.00133756) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.85749 ± 0.00220733 (W 0.00258463) | 2.04907 ± 0.00632223 (W 0.00250663) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.86221 ± 0.00294879 (W 0.00186932) | 2.05519 ± 0.00784388 (W 0.00143099) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.74746 ± 0.0150328 (W 0.00963554) | 10.9642 ± 0.0304965 (W 0.0341083) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 8.7767 ± 0.01633 (W 0.00897611) | 10.9907 ± 0.0349776 (W 0.0151283) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 53.3655 ± 0.931347 (W 0.0652236) | 69.2015 ± 0.130376 (W 0.162757) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 55.0727 ± 0.101663 (W 0.0610499) | 70.6512 ± 0.738479 (W 0.165446) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.062208 ± 0.00101928 (W 5.43065e-05) | 0.068628 ± 9.12159e-05 (W 0.000115075) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.062828 ± 0.00249031 (W 0.000197053) | 0.068948 ± 9.55528e-05 (W 8.30133e-05) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n64/b1` | 0.245293 ± 0.000208567 (W 0.000692991) | 0.262632 ± 0.000151327 (W 0.000661001) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.250702 ± 0.000228983 (W 0.00140301) | 0.263532 ± 0.000533135 (W 0.00109432) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.598562 ± 0.000981546 (W 0.000987242) | 0.621691 ± 0.000240278 (W 0.000969923) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.599662 ± 0.000673169 (W 0.00103289) | 0.64012 ± 0.000967087 (W 0.00159392) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.17693 ± 0.00490978 (W 0.000937736) | 1.28845 ± 0.00225424 (W 0.00126664) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.17727 ± 0.00366064 (W 0.00140556) | 1.28728 ± 0.00235644 (W 0.00143929) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 4.73173 ± 0.0245708 (W 0.0089138) | 5.75347 ± 0.00430355 (W 0.00548035) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 4.73101 ± 0.00690759 (W 0.00448841) | 5.76458 ± 0.0115807 (W 0.00325025) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 25.7746 ± 0.0237183 (W 0.0129) | 32.284 ± 0.147526 (W 0.0232948) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 25.789 ± 0.0678779 (W 0.0109421) | 32.2845 ± 0.0788292 (W 0.127563) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00873 ± 5.72742e-05 (W 5.6083e-05) | 0.00924 ± 5.50757e-05 (W 6.3042e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0087 ± 5.50757e-05 (W 3.49027e-05) | 0.00915 ± 3.78594e-05 (W 3.78312e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040278 ± 0.000143063 (W 7.42967e-05) | 0.042119 ± 0.000109697 (W 6.80441e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040268 ± 0.000129114 (W 0.00010663) | 0.042049 ± 4.46132e-05 (W 0.000893624) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.112076 ± 5.17397e-05 (W 0.00132423) | 0.116236 ± 0.000300721 (W 0.000959646) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.112157 ± 0.000337194 (W 0.000662655) | 0.115546 ± 0.000273922 (W 0.000721117) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.230043 ± 0.00138153 (W 0.00131348) | 0.237582 ± 0.00101328 (W 0.0011885) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.229892 ± 0.00104933 (W 0.00105829) | 0.237912 ± 0.000819585 (W 0.000920196) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.48706 ± 0.000693762 (W 0.00261352) | 1.52727 ± 0.00306626 (W 0.00238909) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.48675 ± 0.00128806 (W 0.00171972) | 1.52628 ± 0.00532449 (W 0.00231378) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.7511 ± 0.0223936 (W 0.0194459) | 10.9414 ± 0.0285563 (W 0.00896447) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.7706 ± 0.0105937 (W 0.0118469) | 10.9468 ± 0.0218178 (W 0.00825783) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.005649 ± 3.23574e-05 (W 7.10296e-05) | 0.00525 ± 0 (W 2.40832e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0068 ± 8.32666e-05 (W 7.19736e-05) | 0.00616 ± 2.3094e-05 (W 6.66348e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.020919 ± 0.000126295 (W 0.000120993) | 0.019429 ± 5.08953e-05 (W 0.000106861) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023379 ± 0.000159239 (W 0.00012316) | 0.02181 ± 8.7178e-05 (W 7.82451e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.047588 ± 0.000201537 (W 0.000109208) | 0.045378 ± 6.61085e-05 (W 0.000913993) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056028 ± 5.25389e-05 (W 0.00150501) | 0.054199 ± 0.000143447 (W 0.00154323) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.091457 ± 0.000336006 (W 0.000253589) | 0.087927 ± 0.000412283 (W 0.000196151) | - | · | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097337 ± 0.000434665 (W 0.000152151) | 0.094457 ± 0.000205183 (W 0.000289879) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.494405 ± 0.00121952 (W 0.00147027) | 0.473026 ± 0.0033307 (W 0.00160339) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.682679 ± 0.001914 (W 0.00152036) | 0.662279 ± 0.00182104 (W 0.00203045) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.99823 ± 0.00784973 (W 0.00163267) | 3.23667 ± 0.00546378 (W 0.00708385) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.78468 ± 0.0108879 (W 0.00373562) | 3.942 ± 0.0147647 (W 0.00570464) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00976 ± 1.57162e-05 (W 5.14023e-05) | 0.007089 ± 6.00028e-05 (W 3.35455e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010969 ± 6.02522e-05 (W 6.95931e-05) | 0.00818 ± 0.000100167 (W 5.26716e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.042419 ± 7.45676e-05 (W 0.000850367) | 0.034899 ± 9.53939e-05 (W 0.000118597) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044718 ± 0.000186065 (W 9.64375e-05) | 0.037289 ± 4.3589e-05 (W 0.000775789) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.114196 ± 0.000364774 (W 0.000179801) | 0.099767 ± 0.000623084 (W 0.000610463) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.125526 ± 0.000315331 (W 0.00173304) | 0.109157 ± 0.000287664 (W 0.000204312) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.242252 ± 0.00223862 (W 0.000887048) | 0.232683 ± 0.000588405 (W 0.00134922) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.244843 ± 0.000509088 (W 0.00126741) | 0.236773 ± 0.000352406 (W 0.00123249) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.5827 ± 0.00740885 (W 0.00471852) | 2.08708 ± 0.00966757 (W 0.00579172) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.7371 ± 0.0018758 (W 0.00907811) | 2.22879 ± 0.00642462 (W 0.00383499) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.5719 ± 0.0320149 (W 0.0118634) | 16.776 ± 0.0674051 (W 0.0148501) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 12.8735 ± 0.0574378 (W 0.0312957) | 17.1167 ± 0.0131479 (W 0.027876) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.007679 ± 3.56417e-05 (W 3.99787e-05) | 0.00761 ± 1.1547e-05 (W 2.43557e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00811 ± 7.71168e-05 (W 7.29808e-05) | 0.00805 ± 2.95014e-05 (W 5.75691e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043689 ± 3.15753e-05 (W 0.00010802) | 0.043419 ± 0.000203299 (W 0.000142384) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044558 ± 8.93141e-05 (W 0.000149206) | 0.044478 ± 0.000183195 (W 0.000165721) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064778 ± 4.50925e-05 (W 0.000169794) | 0.064898 ± 0.000134288 (W 0.00140326) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066968 ± 0.000150997 (W 0.000110318) | 0.067528 ± 6.08276e-05 (W 0.000105082) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.116826 ± 0.000168226 (W 0.000150706) | 0.119097 ± 0.000170098 (W 0.000803213) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121276 ± 0.000165227 (W 0.000292485) | 0.122766 ± 6.80686e-05 (W 0.000872451) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.400578 ± 0.00110975 (W 0.00135215) | 0.415027 ± 0.000888745 (W 0.00131117) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.416687 ± 0.000272636 (W 0.00146433) | 0.429376 ± 0.000262298 (W 0.00170422) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.87635 ± 0.00290336 (W 0.00114411) | 1.94232 ± 0.00132536 (W 0.0119797) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.93464 ± 0.0348026 (W 0.00130638) | 2.0038 ± 0.00154215 (W 0.00117987) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00079 ± 0 (W 2.12132e-05) | 0.00076 ± 5.7735e-06 (W 8.94427e-06) | 0.00063 ± 5.7735e-06 (W 3.04959e-05) | · | 🔴 colmat 1.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00203 ± 1.1547e-05 (W 1.92354e-05) | 0.00203 ± 2.51661e-05 (W 2.58844e-05) | 0.00141 ± 0 (W 3.1305e-05) | · | 🔴 colmat 1.44× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00295 ± 2e-05 (W 2.77489e-05) | 0.0029 ± 2.95014e-05 (W 2.54951e-05) | 0.00242 ± 6.08276e-06 (W 1.87083e-05) | · | 🔴 colmat 1.22× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004109 ± 3.50761e-05 (W 3.72317e-05) | 0.00407 ± 6.245e-05 (W 2.60768e-05) | 0.00366 ± 5.7735e-06 (W 2.16795e-05) | · | 🔴 colmat 1.12× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.011769 ± 0.000135769 (W 6.20911e-05) | 0.01175 ± 5.62168e-05 (W 2.11021e-05) | 0.01096 ± 2.3094e-05 (W 2.36284e-05) | · | 🔴 colmat 1.07× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.038248 ± 0.00022127 (W 0.000302485) | 0.037589 ± 0.000306121 (W 0.000256551) | 0.037489 ± 0.000104835 (W 0.000157624) | · | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00626 ± 3.51188e-05 (W 3.5975e-05) | 0.00584 ± 2.64575e-05 (W 3.17364e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00753 ± 2.88675e-05 (W 5.42421e-05) | 0.006869 ± 3.66106e-05 (W 2.30911e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.021489 ± 4.50925e-05 (W 8.59255e-05) | 0.020569 ± 0.000126532 (W 2.20068e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.024139 ± 0.000141599 (W 6.7855e-05) | 0.023379 ± 1.57162e-05 (W 4.21699e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.048229 ± 3.72872e-05 (W 7.75841e-05) | 0.047069 ± 0.000271539 (W 8.57572e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.058098 ± 0.00013 (W 0.00164185) | 0.055448 ± 0.000315331 (W 0.00159409) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.090037 ± 0.000270556 (W 0.000963328) | 0.087807 ± 0.000341516 (W 0.000881996) | - | · | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.096017 ± 0.000289885 (W 0.00104713) | 0.094447 ± 0.00039128 (W 0.000324423) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.478084 ± 0.00084056 (W 0.00144396) | 0.459376 ± 0.000334081 (W 0.00173063) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.510954 ± 0.00164931 (W 0.00152537) | 0.490775 ± 0.00130897 (W 0.00163253) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.94267 ± 0.0139879 (W 0.00115625) | 2.99147 ± 0.00375341 (W 0.00539972) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.03877 ± 0.0065052 (W 0.00231315) | 3.08038 ± 0.00509566 (W 0.00371682) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0091 ± 0.000372872 (W 3.31104e-05) | 0.017579 ± 4.2194e-05 (W 9.43679e-05) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040429 ± 0.00127226 (W 0.00064517) | 0.070078 ± 0.000276786 (W 0.000727292) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.107367 ± 0.00129155 (W 0.0010913) | 0.157176 ± 0.000170735 (W 0.00102766) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.216074 ± 0.0061291 (W 0.0011747) | 0.277551 ± 0.00032 (W 0.000804941) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.10889 ± 0.00325198 (W 0.00138101) | 1.20444 ± 0.000759755 (W 0.00132901) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.1563 ± 0.024244 (W 0.00833538) | 6.50633 ± 0.0164165 (W 0.00463231) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021329 ± 0.000328462 (W 3.39897e-05) | 0.031239 ± 0.000195533 (W 7.01014e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.022819 ± 0.000759281 (W 3.8887e-05) | 0.033109 ± 4.98698e-05 (W 0.000184744) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.084378 ± 0.00191664 (W 0.000739789) | 0.114717 ± 0.000272581 (W 0.000299684) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.087708 ± 0.000789107 (W 0.000627505) | 0.118306 ± 0.000150444 (W 0.000758626) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.218334 ± 0.00259358 (W 0.000841762) | 0.268672 ± 0.000173205 (W 0.00108168) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.242053 ± 0.0026035 (W 0.00176469) | 0.291651 ± 0.000313422 (W 0.00168341) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.443156 ± 0.00372524 (W 0.0016528) | 0.511904 ± 0.00081348 (W 0.00101222) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.502924 ± 0.00413899 (W 0.00126344) | 0.563272 ± 0.000327543 (W 0.00147728) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.24978 ± 0.00748453 (W 0.0018505) | 2.3604 ± 0.00752509 (W 0.00145387) | - | · | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.56487 ± 0.00709166 (W 0.00259323) | 2.65711 ± 0.0061522 (W 0.00118246) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 13.9889 ± 0.0396867 (W 0.00652312) | 14.4699 ± 0.0317159 (W 0.00783151) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 14.9721 ± 0.0227482 (W 0.0061826) | 15.4736 ± 0.0325278 (W 0.0170813) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039979 ± 0.000385097 (W 0.000103471) | 0.078418 ± 7.55447e-05 (W 0.000792325) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040219 ± 0.000159478 (W 0.000106368) | 0.078518 ± 5.9808e-05 (W 0.000112594) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.147565 ± 0.000172357 (W 0.000628378) | 0.298261 ± 1.52753e-05 (W 0.00169069) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144485 ± 0.000252627 (W 0.000101859) | 0.300631 ± 0.00013 (W 0.00124891) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.350849 ± 0.000486038 (W 0.00112923) | 0.684919 ± 0.00215762 (W 0.00124652) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.353629 ± 0.00123721 (W 0.00386829) | 0.68569 ± 0.00212952 (W 0.00125266) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.671888 ± 0.00117213 (W 0.00135997) | 1.37374 ± 0.0047254 (W 0.00166417) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.670319 ± 0.0010856 (W 0.00148045) | 1.39687 ± 0.01288 (W 0.00155275) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.66623 ± 0.00256206 (W 0.00427054) | 7.30881 ± 0.011082 (W 0.0341189) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.67803 ± 0.0253413 (W 0.00479987) | 7.33056 ± 0.0188592 (W 0.0602426) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 24.8892 ± 0.114224 (W 0.0581739) | 46.0394 ± 0.143596 (W 0.212666) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 25.0409 ± 0.145828 (W 0.0605794) | 45.7631 ± 0.146981 (W 0.180686) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.102316 ± 0.000287484 (W 0.000757631) | 0.115286 ± 0.000257042 (W 0.000920165) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102807 ± 0.00148759 (W 0.000269128) | 0.114706 ± 0.00020459 (W 0.000271725) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.415067 ± 0.000816721 (W 0.000931789) | 0.441256 ± 0.00290642 (W 0.00108092) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.417057 ± 0.000578734 (W 0.00138303) | 0.454916 ± 0.00317366 (W 0.00316385) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.98184 ± 0.0079441 (W 0.000973668) | 1.29375 ± 0.0027125 (W 0.00152157) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.983169 ± 0.000841786 (W 0.000698466) | 1.30116 ± 0.00187541 (W 0.00231297) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.85234 ± 0.00354305 (W 0.0016563) | 2.04771 ± 4.10731e-05 (W 0.00161604) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.85686 ± 0.00351468 (W 0.0110723) | 2.04795 ± 0.00297655 (W 0.0020534) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 8.66873 ± 0.0251548 (W 0.00799337) | 10.8618 ± 0.0141157 (W 0.0221117) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 8.69808 ± 0.0393349 (W 0.00660861) | 10.9087 ± 0.0279981 (W 0.00733475) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 51.5017 ± 0.0355821 (W 0.0852793) | 67.3111 ± 0.0618324 (W 0.11549) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 51.7189 ± 0.115636 (W 0.0557053) | 67.4584 ± 0.0595486 (W 0.234568) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.062248 ± 0.000306159 (W 0.000161245) | 0.068718 ± 0.000350428 (W 6.14003e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.062858 ± 0.000242735 (W 0.000144365) | 0.068807 ± 0.000278981 (W 0.000153477) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.244122 ± 0.000670975 (W 0.00108514) | 0.262842 ± 0.000590028 (W 0.00130481) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.249062 ± 0.00161655 (W 0.00115553) | 0.263152 ± 0.000558015 (W 0.00108418) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.598242 ± 0.00288322 (W 0.00129254) | 0.621591 ± 0.00208478 (W 0.00109259) | - | · | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.599402 ± 0.00238929 (W 0.0195594) | 0.63962 ± 0.000503061 (W 0.00280272) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.17382 ± 0.00145717 (W 0.000889309) | 1.287 ± 0.00181259 (W 0.00128277) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.17422 ± 0.0018104 (W 0.00137505) | 1.28848 ± 0.00353769 (W 0.000846917) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 4.6858 ± 0.0119298 (W 0.00271591) | 5.7162 ± 0.00579222 (W 0.0050782) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 4.68604 ± 0.0113071 (W 0.00366969) | 5.73365 ± 0.0111839 (W 0.00275647) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 25.6495 ± 0.0857357 (W 0.0169306) | 30.8851 ± 0.0174625 (W 0.019374) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 25.6734 ± 0.118645 (W 0.0179271) | 31.0367 ± 0.0643238 (W 0.0269684) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00896 ± 5.62168e-05 (W 8.9812e-05) | 0.009459 ± 5.89661e-05 (W 6.73053e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.011859 ± 0.000187742 (W 1.31643e-05) | 0.00939 ± 3.06649e-05 (W 4.47214e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040339 ± 5.56776e-05 (W 9.44458e-05) | 0.042529 ± 5.50757e-05 (W 5.179e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040328 ± 0.000178401 (W 2.94958e-05) | 0.042018 ± 0.000141811 (W 0.000103809) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.114366 ± 0.000291925 (W 0.000708625) | 0.118696 ± 0.00013004 (W 0.000776209) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.115147 ± 0.000407775 (W 0.000164406) | 0.118646 ± 0.000230934 (W 0.000921331) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.229062 ± 0.000712341 (W 0.000908258) | 0.239422 ± 0.00043558 (W 0.00119373) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.229033 ± 0.000503309 (W 0.000827624) | 0.239722 ± 0.00151738 (W 0.00137563) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.49532 ± 0.00778354 (W 0.00280565) | 1.53015 ± 0.0160756 (W 0.000714455) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.51332 ± 0.011727 (W 0.00183681) | 1.5607 ± 0.0037798 (W 0.00119109) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.7135 ± 0.0125725 (W 0.0099695) | 10.8856 ± 0.0169347 (W 0.0092312) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.7226 ± 0.00495276 (W 0.0095997) | 10.8809 ± 0.0275028 (W 0.00593375) | - | · | - | `*` one row has no measurement here |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 1 --label p276.2-small-mkl-t1-b --regimes linalg-small,linalg-mid`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261225T214952Z-p276.2-small-mkl-t1-b/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2957024 kHz, mean 2975319.56 kHz, median 2975099.5 kHz; max 43 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 9316 sample(s))
</details>

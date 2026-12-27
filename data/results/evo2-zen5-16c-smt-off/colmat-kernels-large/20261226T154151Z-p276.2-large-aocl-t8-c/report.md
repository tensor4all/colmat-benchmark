# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T15:55:27.180240Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.82%, worst 30.54% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 46 of 688 engine cells exceed 5% and carry `!`; median within-process relative SD 0.35%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.15627 ± 0.00648729 (W 0.00851297) | 3.14124 ± 0.00362823 (W 0.00965197) | 7.10451 ± 0.0220559 (W 0.038537) | · | 🔵 colmat 2.25× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 11.3224 ± 0.0114481 (W 0.0234615) | 11.3706 ± 0.0292785 (W 0.0307821) | 21.9487 ± 1.48792 (W 0.499701) | · | 🔵 colmat 1.94× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.1539 ± 0.00174439 (W 0.00946603) | 3.15251 ± 0.00405331 (W 0.00841361) | 6.09482 ± 0.453641 (W 0.0251905) | · | 🔵 colmat 1.93× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 11.3301 ± 0.0204369 (W 0.0162527) | 11.3591 ± 0.00796905 (W 0.0199943) | 21.1396 ± 0.731164 (W 0.883171) | · | 🔵 colmat 1.87× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0326 ± 0.0147678 (W 0.00521472) | 12.0601 ± 0.0168659 (W 0.00595543) | 15.9109 ± 0.00783074 (W 0.0114354) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 40.5953 ± 0.0921647 (W 0.017318) | 40.7892 ± 0.0566226 (W 0.0148622) | 44.1205 ± 0.00649292 (W 0.0369482) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0403 ± 0.00702947 (W 0.00812539) | 12.0568 ± 0.0230597 (W 0.00974553) | 15.9776 ± 0.0153255 (W 0.0114125) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 40.6334 ± 0.0845875 (W 0.017037) | 40.8296 ± 0.0233044 (W 0.0188948) | 44.1987 ± 0.0609734 (W 0.0284096) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.251672 ± 0.000699643 (W 0.00188924) | 0.547994 ± 0.00766331 (W 0.0166161) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.412506 ± 0.00213356 (W 0.00144051) | 0.425786 ± 0.013598 (W 0.0144964) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.200724 ± 0.000297041 (W 0.00194779) | 0.537063 ± 0.0200782 (W 0.0206404) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.412316 ± 0.00115019 (W 0.00287294) | 0.353319 ± 0.0200301 (W 0.0194675) | - | 🔴 colmat 1.17× slower than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.674198 ± 0.00283768 (W 0.00298402) | 2.15089 ± 0.0243173 (W 0.0227617) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.63692 ± 0.0231622 (W 0.00341689) | 1.89637 ± 0.0531506 (W 0.049778) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 0.711699 ± 0.00168443 (W 0.00169463) | 2.17029 ± 0.0557033 (W 0.0521134) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.61719 ± 0.00605031 (W 0.00302328) | 1.41671 ± 0.0266067 (W 0.0445759) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.6217 ± 0.00915146 (W 0.00289415) | 1.3061 ± 0.010448 (W 0.00830682) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.829995 ± 0.0110709 (W 0.00322636) | 1.74886 ± 0.00666449 (W 0.00698183) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.62335 ± 0.00373753 (W 0.00267827) | 1.34579 ± 0.0102161 (W 0.00150661) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.832265 ± 0.00582467 (W 0.00350725) | 1.25863 ± 0.00496503 (W 0.00308548) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 2.37461 ± 0.0269918 (W 0.00525382) | 5.52744 ± 0.029867 (W 0.00664919) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.21711 ± 0.0156173 (W 0.00705451) | 9.3995 ± 0.0752058 (W 0.0132517) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 2.43696 ± 0.0211634 (W 0.00538854) | 5.55248 ± 0.0124025 (W 0.00602573) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.20183 ± 0.0235154 (W 0.00840353) | 5.00372 ± 0.0463297 (W 0.00652729) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.087718 ± 0.000564615 (W 0.000462667) | 0.291511 ± 0.00235194 (W 0.0174908) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.109297 ± 0.00172702 (W 0.000543726) | 0.195614 ± 0.00960752 (W 0.0162843) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.080058 ± 0.000164885 (W 0.000299139) | 0.307091 ± 0.00116641 (W 0.0209507) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.102537 ± 0.0014956 (W 0.000595508) | 0.178694 ± 0.0224928 (W 0.021652) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.276701 ± 0.00110071 (W 0.00169966) | 0.795736 ± 0.00913882 (W 0.0485199) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.378968 ± 0.00218089 (W 0.0013349) | 0.65067 ± 0.0176962 (W 0.0323579) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.264871 ± 0.000751922 (W 0.00222082) | 0.835044 ± 0.0184688 (W 0.0387212) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.436546 ± 0.0110474 (W 0.00173693) | 0.570053 ± 0.00784885 (W 0.0260433) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00752 ± 3.60555e-05 (W 0.000131701) | 0.007579 ± 4.20357e-05 (W 4.49911e-05) | 0.00543 ± 2e-05 (W 2.67432e-05) | · | 🔴 colmat 1.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00785 ± 6.98594e-05 (W 7.19319e-05) | 0.008389 ± 2.60832e-05 (W 4.11376e-05) | 0.00543 ± 6.35085e-06 (W 2.38747e-05) | 🔵 colmat 1.07× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.019249 ± 0.000778267 (W 0.000197336) | 0.0273 ± 0.000301331 (W 0.0003056) | 0.021099 ± 0.000695871 (W 0.000196935) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n513/b1` | 0.01756 ± 8.45596e-05 (W 0.000210232) | 0.019159 ± 0.000521374 (W 0.000207035) | 0.01957 ± 0.000255024 (W 0.000162682) | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.195654 ± 0.000624564 (W 0.000974034) | 0.515144 ± 0.00739907 (W 0.0190319) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.244853 ± 0.000681159 (W 0.00105238) | 0.355439 ± 0.00155346 (W 0.0166222) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.196884 ± 0.000889476 (W 0.001424) | 0.517543 ± 0.0228373 (W 0.0202387) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.419696 ± 0.0016162 (W 0.00319733) | 0.33615 ± 0.0222933 (W 0.0186998) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.644929 ± 0.00238918 (W 0.00266607) | 2.12994 ± 0.0542217 (W 0.040751) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.62136 ± 0.0194842 (W 0.00452912) | 1.66737 ± 0.0244917 (W 0.0350561) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.693068 ± 0.000818719 (W 0.00311103) | 2.17077 ± 0.0477387 (W 0.0306653) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.60252 ± 0.00897347 (W 0.0030661) | 1.33476 ± 0.0186726 (W 0.058665) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.401357 ± 0.000650461 (W 0.00184874) | 1.66876 ± 0.00685295 (W 0.0108366) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.418347 ± 0.00140993 (W 0.00117954) | 1.70585 ± 0.0315841 (W 0.0100655) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.21952 ± 0.00566885 (W 0.00312471) | 6.26847 ± 0.0633537 (W 0.0274556) | - | 🔵 colmat 5.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.34745 ± 0.00179384 (W 0.00376603) | 5.78828 ± 0.054332 (W 0.0260312) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.520154 ± 0.00142289 (W 0.00187097) | 1.8926 ± 0.0199015 (W 0.0142707) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.866452 ± 0.0018959 (W 0.00317236) | 1.33717 ± 0.0178994 (W 0.0777816) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.548763 ± 0.00258134 (W 0.00247537) | 1.97888 ± 0.013556 (W 0.0176662) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.883602 ± 0.00414117 (W 0.00493304) | 1.35959 ± 0.0194117 (W 0.0120664) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.85844 ± 0.0146417 (W 0.00369068) | 7.39408 ± 0.0472968 (W 0.0356203) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 3.21595 ± 0.0132083 (W 0.00513406) | 4.32247 ± 0.0166618 (W 0.0199394) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 1.9958 ± 0.00711846 (W 0.00211159) | 6.94932 ± 0.0256453 (W 0.0394267) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 3.44952 ± 0.039199 (W 0.00526961) | 4.08738 ± 0.65026 (W 0.0228131) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.567 ± 0.0084637 (W 0.00240009) | 7.16467 ± 0.00459265 (W 0.0071323) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.56731 ± 0.00682706 (W 0.00363084) | 7.15855 ± 0.00703056 (W 0.00550796) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.60368 ± 0.00742363 (W 0.00310398) | 5.46931 ± 0.0676758 (W 0.0134549) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.60801 ± 0.0117173 (W 0.00451395) | 5.46501 ± 0.00772921 (W 0.00613292) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 10.0436 ± 0.0426798 (W 0.0105841) | 27.3261 ± 0.301933 (W 0.0294621) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 10.0571 ± 0.0205106 (W 0.0137544) | 27.3007 ± 0.143959 (W 0.0278865) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 10.1169 ± 0.0161448 (W 0.0166051) | 18.2919 ± 0.0474632 (W 0.00916634) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 10.0744 ± 0.00244242 (W 0.0058185) | 18.3206 ± 0.0148416 (W 0.0175283) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.51834 ± 0.0111227 (W 0.00603402) | 8.82463 ± 0.0063187 (W 0.0175067) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.52857 ± 0.00800771 (W 0.00788377) | 8.81732 ± 0.0147321 (W 0.0180698) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.57916 ± 0.00506441 (W 0.00489746) | 6.52388 ± 0.0588937 (W 0.00738282) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.5693 ± 0.0106325 (W 0.00473546) | 6.54668 ± 0.00707778 (W 0.0179849) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 17.5723 ± 0.0265862 (W 0.021161) | 33.696 ± 0.0832385 (W 0.0591331) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 17.5892 ± 0.0278341 (W 0.0277036) | 34.4955 ± 0.350021 (W 0.243912) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 17.7191 ± 0.0325914 (W 0.0211651) | 23.4575 ± 0.0265585 (W 0.0533253) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 17.753 ± 0.0138763 (W 0.0224917) | 23.583 ± 0.0234168 (W 0.067148) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.21509 ± 0.00332779 (W 0.0031474) | 4.57061 ± 0.00607332 (W 0.0193348) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.21633 ± 0.0028289 (W 0.00312385) | 4.51807 ± 0.0481806 (W 0.0132531) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.23415 ± 0.0124708 (W 0.00335438) | 4.5388 ± 0.00819445 (W 0.0189882) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.24279 ± 0.004323 (W 0.00179656) | 4.55138 ± 0.020779 (W 0.0148208) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 4.70877 ± 0.0147722 (W 0.00798425) | 14.939 ± 0.0492329 (W 0.0175096) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 4.71944 ± 0.013291 (W 0.0129557) | 14.9294 ± 0.0492366 (W 0.0227921) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 4.8696 ± 0.0388996 (W 0.00503482) | 14.948 ± 0.0300778 (W 0.0216681) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 4.8991 ± 0.015944 (W 0.00415617) | 14.999 ± 0.0220301 (W 0.0271336) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.151945 ± 0.00101961 (W 0.000884884) | 0.320639 ± 0.00722174 (W 0.0129747) | 0.190915 ± 0.00172705 (W 0.00321853) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.352329 ± 0.00201118 (W 0.00218656) | 0.415116 ± 0.0138086 (W 0.014634) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.161225 ± 0.000927955 (W 0.000960153) | 0.32249 ± 0.00265746 (W 0.0199864) | 0.212073 ± 0.00191755 (W 0.00217834) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.35816 ± 0.00393623 (W 0.00166956) | 0.344129 ± 0.0188458 (W 0.0211728) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.566743 ± 0.00206063 (W 0.00245415) | 1.27707 ± 0.0350018 (W 0.0416322) | 0.789116 ± 0.00820818 (W 0.00201573) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 1.42366 ± 0.0116534 (W 0.00382263) | 1.85047 ± 0.0292877 (W 0.0621454) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.600341 ± 0.00278649 (W 0.00177275) | 1.27457 ± 0.0147061 (W 0.0250465) | 0.742276 ± 0.0100217 (W 0.00407229) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 1.38469 ± 0.00977521 (W 0.00304851) | 1.3715 ± 0.0477599 (W 0.0320198) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.581132 ± 0.0109767 (W 0.00268918) | 1.30889 ± 0.00538934 (W 0.00251178) | 9.1152 ± 0.0064532 (W 0.0106406) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 15.69× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.776786 ± 0.0115828 (W 0.0030814) | 1.74252 ± 0.0198821 (W 0.00330604) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.576652 ± 0.0028148 (W 0.00203544) | 1.34505 ± 0.0125858 (W 0.00313248) | 9.3355 ± 0.00735222 (W 0.00651458) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 16.19× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.779045 ± 0.0149156 (W 0.00526848) | 1.24618 ± 0.00304583 (W 0.00428721) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 2.29999 ± 0.0252239 (W 0.00544499) | 5.48327 ± 0.0203498 (W 0.00990091) | 73.7725 ± 0.100838 (W 0.0304729) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 32.08× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 2.98306 ± 0.0145881 (W 0.00896707) | 9.31292 ± 0.0141411 (W 0.0156214) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 2.29851 ± 0.0102213 (W 0.00912154) | 5.53282 ± 0.0271783 (W 0.00516365) | 73.907 ± 0.0346438 (W 0.025943) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 32.15× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 2.98671 ± 0.0120991 (W 0.0118566) | 4.96906 ± 0.0101638 (W 0.00505467) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.084098 ± 0.000690628 (W 0.000603034) | 0.163495 ± 0.00451296 (W 0.0135848) | 0.086907 ± 0.00585109 (W 0.00216666) | 🔵 colmat 1.94× faster than `faer` | · | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.107636 ± 0.000705762 (W 0.000553913) | 0.199774 ± 0.0144633 (W 0.015637) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.079557 ± 0.000336839 (W 0.000685733) | 0.160915 ± 0.0125772 (W 0.0148337) | 0.107727 ± 0.000771751 (W 0.00190407) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.103206 ± 0.000811831 (W 0.0013526) | 0.203344 ± 0.0161874 (W 0.021064) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.279351 ± 0.00067656 (W 0.00234869) | 0.514384 ± 0.013783 (W 0.01887) | 0.357809 ± 0.000707602 (W 0.00130184) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.374299 ± 0.00310131 (W 0.00178996) | 0.64106 ± 0.00295504 (W 0.0165786) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.279381 ± 0.00130209 (W 0.00135587) | 0.496706 ± 0.0146994 (W 0.0230099) | 0.373569 ± 0.00139663 (W 0.00297887) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.348409 ± 0.00141197 (W 0.00170931) | 0.557593 ± 0.00731291 (W 0.0189797) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00892 ± 9.05005e-05 (W 0.000143175) | 0.0082 ± 3.76431e-05 (W 3.29742e-05) | 0.00439 ± 2.95014e-05 (W 2.14523e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 2.03× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.009849 ± 1.58219e-05 (W 9.17616e-05) | 0.01022 ± 6.76782e-05 (W 3.79249e-05) | 0.0045 ± 1.1547e-05 (W 2.70407e-05) | · | 🔴 colmat 2.19× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.024769 ± 0.000347898 (W 0.000274518) | 0.030399 ± 8.32666e-05 (W 0.000256846) | 0.01849 ± 0.000515141 (W 0.000268965) | 🔵 colmat 1.23× faster than `faer` | 🔴 colmat 1.34× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.02264 ± 2.5632e-05 (W 0.000223914) | 0.022949 ± 0.000405093 (W 0.000162995) | 0.017789 ± 0.000562406 (W 0.000225201) | · | 🔴 colmat 1.27× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.150365 ± 0.000321326 (W 0.000823074) | 0.286201 ± 0.00126057 (W 0.00312128) | 0.174654 ± 0.00382757 (W 0.00162405) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.191744 ± 0.00203536 (W 0.000714514) | 0.373388 ± 0.0157081 (W 0.0164354) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.156045 ± 0.00115544 (W 0.00126307) | 0.295691 ± 0.0006362 (W 0.020975) | 0.175205 ± 0.000447698 (W 0.00175996) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.362828 ± 0.00128758 (W 0.00330351) | 0.357829 ± 0.0187313 (W 0.0172807) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.554783 ± 0.00137919 (W 0.00247774) | 1.14978 ± 0.0174209 (W 0.0321833) | 0.62579 ± 0.00768974 (W 0.0034084) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.40344 ± 0.0149095 (W 0.00497004) | 1.59784 ± 0.0334494 (W 0.0444124) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.577332 ± 0.00177749 (W 0.00226424) | 1.20513 ± 0.0306891 (W 0.0395226) | 0.63278 ± 0.00569935 (W 0.0027359) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n513/b1 [api-inclusive]` | 1.38243 ± 0.00242227 (W 0.00310545) | 1.28303 ± 0.0280409 (W 0.0478857) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.369158 ± 0.000885118 (W 0.00177464) | 0.998399 ± 0.00141955 (W 0.00560593) | 0.507544 ± 0.00249632 (W 0.00653958) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.381728 ± 0.00335977 (W 0.00140124) | 1.02391 ± 0.00364192 (W 0.00676775) | 0.534593 ± 0.00330929 (W 0.0064781) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 1.11743 ± 0.0123239 (W 0.00349724) | 2.82519 ± 0.038345 (W 0.00907616) | 1.85477 ± 0.00739437 (W 0.0130698) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 1.22901 ± 0.00309339 (W 0.00257328) | 2.62171 ± 0.0218594 (W 0.0179491) | 1.92993 ± 0.00706529 (W 0.0135717) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.486155 ± 0.00100497 (W 0.00211418) | 1.23563 ± 0.0230098 (W 0.00667626) | 1.25611 ± 0.0110366 (W 0.0221777) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.802915 ± 0.00426672 (W 0.00247249) | 1.36256 ± 0.0344795 (W 0.0764904) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.495845 ± 0.00152356 (W 0.0017113) | 1.28006 ± 0.0147101 (W 0.00412782) | 1.35998 ± 0.0055962 (W 0.0171459) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 0.827384 ± 0.00425579 (W 0.00393567) | 1.34279 ± 0.0181797 (W 0.0290323) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.72528 ± 0.00701711 (W 0.0102837) | 3.98215 ± 0.0111964 (W 0.013348) | 4.1504 ± 0.0174077 (W 0.0177007) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 2.99397 ± 0.0128578 (W 0.00773778) | 4.22241 ± 0.0111769 (W 0.125255) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 1.86425 ± 0.00485834 (W 0.00351988) | 3.80553 ± 0.00506436 (W 0.0190232) | 4.28383 ± 0.0618628 (W 0.0230764) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.16334 ± 0.00329787 (W 0.00882149) | 3.98597 ± 0.0333319 (W 0.0129527) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.54863 ± 0.00974892 (W 0.00446114) | 7.18374 ± 0.00423971 (W 0.0123661) | 3.39345 ± 0.0211196 (W 0.00513436) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.55229 ± 0.0104378 (W 0.0061209) | 7.18795 ± 0.0191654 (W 0.00792097) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.61031 ± 0.0125833 (W 0.00154023) | 5.47083 ± 0.0286898 (W 0.00959017) | 3.47697 ± 0.0162645 (W 0.00328809) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.62056 ± 0.0126431 (W 0.00678607) | 5.47368 ± 0.0519874 (W 0.00828006) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 10.0044 ± 0.0118752 (W 0.011707) | 27.3095 ± 0.0312777 (W 0.0305926) | 21.4144 ± 0.0316326 (W 0.012193) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 10.02 ± 0.0240907 (W 0.00838028) | 27.3789 ± 0.0447172 (W 0.0225667) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 10.0279 ± 0.0359584 (W 0.0130083) | 18.2779 ± 0.0326088 (W 0.0101646) | 21.4129 ± 0.158549 (W 0.0186425) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 10.0671 ± 0.013061 (W 0.00823643) | 18.2743 ± 0.0159253 (W 0.017369) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.48836 ± 0.00345463 (W 0.00784328) | 8.89161 ± 0.00631001 (W 0.0171974) | 5.8411 ± 0.0252093 (W 0.0199359) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.50183 ± 0.00265285 (W 0.00670921) | 8.89543 ± 0.00522459 (W 0.0119757) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.57832 ± 0.00398425 (W 0.00321392) | 6.48925 ± 0.0326991 (W 0.015622) | 5.97385 ± 0.00142954 (W 0.0196596) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.58863 ± 0.00470121 (W 0.00420248) | 6.5542 ± 0.0170198 (W 0.017654) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 17.6226 ± 0.0628717 (W 0.0279511) | 33.6253 ± 0.0227525 (W 0.0421366) | 30.1796 ± 0.122864 (W 0.0421258) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 17.6309 ± 0.0250605 (W 0.0296876) | 33.6694 ± 0.0196643 (W 0.0861222) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 17.6783 ± 0.0271119 (W 0.0220331) | 23.4257 ± 0.0458738 (W 0.0381607) | 30.2154 ± 0.45174 (W 0.0152391) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 17.7561 ± 0.0441878 (W 0.0133969) | 23.5422 ± 0.152489 (W 0.0604919) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.21567 ± 0.00520003 (W 0.0018374) | 4.57688 ± 0.0823005 (W 0.016638) | 3.93526 ± 0.0164741 (W 0.0213038) | 🔵 colmat 3.76× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.21762 ± 0.00266569 (W 0.00187886) | 4.50786 ± 0.105927 (W 0.0065729) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.23195 ± 0.00841322 (W 0.00215218) | 4.54746 ± 0.00509654 (W 0.015781) | 3.98176 ± 0.00720136 (W 0.0148667) | 🔵 colmat 3.69× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.23392 ± 0.010649 (W 0.00376743) | 4.57699 ± 0.00242056 (W 0.019657) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 4.70813 ± 0.0269414 (W 0.00908747) | 14.9364 ± 0.0476932 (W 0.0229112) | 15.9354 ± 0.143964 (W 0.124714) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 3.38× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 4.71318 ± 0.0229614 (W 0.0116212) | 14.8684 ± 0.0251025 (W 0.0269798) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 4.76832 ± 0.0204305 (W 0.00772846) | 14.8881 ± 0.00971434 (W 0.0209229) | 15.7421 ± 0.0291723 (W 0.0603286) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 4.82084 ± 0.0363806 (W 0.00864559) | 15.0083 ± 0.0183341 (W 0.0302164) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.428547 ± 0.00154316 (W 0.00172605) | 0.720487 ± 0.0104643 (W 0.0143324) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.835004 ± 0.00538674 (W 0.00295006) | 0.763825 ± 0.00279111 (W 0.00513266) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.406427 ± 0.00039542 (W 0.00556672) | 0.713058 ± 0.00252223 (W 0.00721272) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.826245 ± 0.00707123 (W 0.00300855) | 0.66285 ± 0.00883999 (W 0.00780847) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.45589 ± 0.00741559 (W 0.00214424) | 2.71711 ± 0.0107989 (W 0.0221333) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.19519 ± 0.00444875 (W 0.00557689) | 2.71043 ± 0.0028412 (W 0.00895252) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.51239 ± 0.00552708 (W 0.00297185) | 2.72418 ± 0.0187023 (W 0.0373225) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.20517 ± 0.00473418 (W 0.00885256) | 2.52129 ± 0.0247184 (W 0.012189) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.891862 ± 0.00875194 (W 0.00276935) | 2.81312 ± 0.0128057 (W 0.00583991) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.31425 ± 0.00433402 (W 0.00234399) | 3.86831 ± 0.0160036 (W 0.00668088) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.925341 ± 0.00436351 (W 0.00283635) | 2.88676 ± 0.00961553 (W 0.00593089) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.32962 ± 0.00975103 (W 0.00439374) | 2.89909 ± 0.00723957 (W 0.0070837) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 4.09216 ± 0.0180247 (W 0.0102165) | 10.6699 ± 0.0236614 (W 0.0116586) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 5.68631 ± 0.0195481 (W 0.0104426) | 14.8852 ± 0.0866718 (W 0.0141659) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 4.14908 ± 0.00817057 (W 0.00750079) | 10.8037 ± 0.0386521 (W 0.0080082) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 5.77152 ± 0.0243202 (W 0.0079466) | 10.5386 ± 0.0358595 (W 0.0120595) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.211993 ± 0.000497464 (W 0.00111015) | 0.706088 ± 0.0809295 (W 0.0665526) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.258762 ± 0.00409776 (W 0.00134125) | 0.415737 ± 0.00447674 (W 0.0160644) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.188504 ± 0.00068166 (W 0.00169268) | 0.842633 ± 0.0810158 (W 0.128796) | - | 🔵 colmat 4.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.226963 ± 0.000907432 (W 0.00117431) | 0.375389 ± 0.00619521 (W 0.00926079) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.690828 ± 0.00188497 (W 0.00243888) | 2.04273 ± 0.134313 (W 0.137238) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.96705 ± 0.00216822 (W 0.0034514) | 1.21171 ± 0.0116453 (W 0.0433638) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.648719 ± 0.00119249 (W 0.00191165) | 2.03835 ± 0.0804761 (W 0.123117) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.10375 ± 0.0291204 (W 0.0821811) | 1.10169 ± 0.00142648 (W 0.0165956) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.0139 ± 0.000170608 (W 0.000128489) | 0.01597 ± 0.000330712 (W 0.000102783) | 0.01253 ± 0.000154791 (W 6.63197e-05) | 🔵 colmat 1.15× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01291 ± 9.07377e-05 (W 6.64026e-05) | 0.015229 ± 8.7409e-05 (W 7.21893e-05) | 0.012299 ± 4.07063e-05 (W 5.54554e-05) | 🔵 colmat 1.18× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.032919 ± 0.00138564 (W 0.000225898) | 0.059638 ± 0.000447698 (W 0.000361862) | 0.047199 ± 0.000382143 (W 0.000209596) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.030829 ± 0.000410366 (W 0.00017) | 0.038399 ± 0.000467047 (W 0.00028624) | 0.046819 ± 0.000596322 (W 0.00111443) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.369499 ± 0.00139901 (W 0.00166402) | 0.722288 ± 0.00111894 (W 0.0128424) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.827906 ± 0.0043571 (W 0.00313774) | 0.67474 ± 0.00355726 (W 0.00682046) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.395217 ± 0.000386769 (W 0.00221818) | 0.726847 ± 0.00955427 (W 0.0121449) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.821375 ± 0.00438156 (W 0.00248298) | 0.644689 ± 0.00510091 (W 0.00830518) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.4035 ± 0.00463299 (W 0.00457867) | 2.7794 ± 0.0332878 (W 0.0277394) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.09598 ± 0.0186129 (W 0.00451783) | 2.575 ± 0.01278 (W 0.0152045) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.4727 ± 0.00399911 (W 0.00453768) | 2.75346 ± 0.0230645 (W 0.0281302) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.18749 ± 0.00269391 (W 0.00545343) | 2.47807 ± 0.0309329 (W 0.0285502) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.808605 ± 0.00063327 (W 0.00162192) | 2.1426 ± 0.00749559 (W 0.0118719) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.831074 ± 0.00268027 (W 0.00161769) | 2.17948 ± 0.0141607 (W 0.0174955) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 2.50459 ± 0.00796017 (W 0.00635868) | 7.95048 ± 0.0591649 (W 0.0482943) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 2.88167 ± 0.00582334 (W 0.00655755) | 7.90356 ± 0.073292 (W 0.103604) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.13214 ± 0.00213974 (W 0.00207972) | 2.74269 ± 0.00757064 (W 0.0182297) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 1.8041 ± 0.010614 (W 0.00336526) | 2.2729 ± 0.00453656 (W 0.0170807) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.1735 ± 0.0055671 (W 0.00225915) | 2.81676 ± 0.00328075 (W 0.0167883) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 1.85573 ± 0.0030719 (W 0.0068842) | 2.44681 ± 0.0920264 (W 0.160083) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 4.54348 ± 0.00437057 (W 0.00571767) | 11.1488 ± 0.0188625 (W 0.0789744) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 7.10245 ± 0.0252637 (W 0.0121018) | 10.2648 ± 0.761274 (W 0.783301) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.99415 ± 0.00496139 (W 0.0238753) | 11.0943 ± 0.0343564 (W 0.0750301) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 7.58915 ± 0.0295973 (W 0.00882784) | 8.59476 ± 0.961169 (W 0.307287) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.72704 ± 0.00594681 (W 0.00458993) | 10.7483 ± 0.161506 (W 0.038791) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 3.73042 ± 0.010751 (W 0.00546331) | 10.9073 ± 0.113 (W 0.0879514) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.82827 ± 0.00428526 (W 0.00173535) | 8.56036 ± 0.219151 (W 0.0647623) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 3.82213 ± 0.00688612 (W 0.00881948) | 8.27534 ± 0.00830902 (W 0.0443163) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 16.567 ± 0.00946641 (W 0.014405) | 34.1221 ± 0.269393 (W 0.0788438) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 16.5673 ± 0.0231478 (W 0.00738492) | 33.7415 ± 0.065868 (W 0.0821846) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 16.8267 ± 0.0582874 (W 0.0107154) | 25.7775 ± 0.0350934 (W 0.0271315) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 16.8357 ± 0.0311539 (W 0.0122656) | 25.7156 ± 0.0586068 (W 0.0363169) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.27496 ± 0.0126132 (W 0.00998123) | 13.4147 ± 0.0607561 (W 0.0586872) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 6.28834 ± 0.0184584 (W 0.00874938) | 13.4928 ± 0.0546104 (W 0.0820224) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.42538 ± 0.0199289 (W 0.00609446) | 10.3121 ± 0.186163 (W 0.0674939) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 6.44103 ± 0.0180672 (W 0.0108577) | 10.4105 ± 0.15062 (W 0.082192) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 27.9774 ± 0.0440329 (W 0.0345253) | 44.8665 ± 0.236378 (W 0.160814) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 28.0918 ± 0.0819386 (W 0.0500097) | 45.3894 ± 0.201335 (W 0.420639) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 28.254 ± 0.0506846 (W 0.021878) | 35.8462 ± 0.121273 (W 0.0946351) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 28.3733 ± 0.0530619 (W 0.0384223) | 36.0574 ± 0.130224 (W 0.105261) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.8324 ± 0.0129128 (W 0.0056406) | 6.96641 ± 0.00562643 (W 0.0129413) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.84045 ± 0.0161148 (W 0.00465531) | 6.98039 ± 0.00429838 (W 0.0168054) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.83281 ± 0.018172 (W 0.00423875) | 6.97345 ± 0.0151127 (W 0.0124023) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.85243 ± 0.00491051 (W 0.00272189) | 6.99543 ± 0.0102792 (W 0.00919389) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.70071 ± 0.0112138 (W 0.0158794) | 22.9527 ± 0.0727347 (W 0.0617206) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 8.75335 ± 0.0178087 (W 0.0185913) | 23.1375 ± 0.0786363 (W 0.12966) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.75768 ± 0.00297297 (W 0.0292264) | 23.0088 ± 0.0389273 (W 0.0511432) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 8.80943 ± 0.0551993 (W 0.0230425) | 23.0887 ± 0.0652796 (W 0.0469664) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.33911 ± 0.00178153 (W 0.00184841) | 0.600181 ± 0.00430998 (W 0.00710169) | 0.290321 ± 0.0058801 (W 0.000812632) | 🔵 colmat 1.77× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.765746 ± 0.00359646 (W 0.00227755) | 0.758897 ± 0.00478794 (W 0.00596865) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.350389 ± 0.0023499 (W 0.00173542) | 0.589621 ± 0.00643112 (W 0.0115879) | 0.30343 ± 0.00405331 (W 0.00134461) | 🔵 colmat 1.68× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.765236 ± 0.00370871 (W 0.00200702) | 0.652849 ± 0.00501875 (W 0.00805471) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.33577 ± 0.002962 (W 0.00387272) | 2.27142 ± 0.0132041 (W 0.015858) | 1.08444 ± 0.00430957 (W 0.00681602) | 🔵 colmat 1.70× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 2.93121 ± 0.0125242 (W 0.00496207) | 2.70409 ± 0.000625167 (W 0.0122749) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.37873 ± 0.00262225 (W 0.00346673) | 2.23417 ± 0.0169132 (W 0.0306799) | 1.10589 ± 0.00566036 (W 0.00979799) | 🔵 colmat 1.62× faster than `faer` | 🔴 colmat 1.25× slower than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 2.93992 ± 0.0241768 (W 0.00399444) | 2.48424 ± 0.0276162 (W 0.0235662) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.837294 ± 0.0110272 (W 0.00415892) | 2.77704 ± 0.00573503 (W 0.00603863) | 115.43 ± 0.351175 (W 0.0376159) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 137.86× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.2377 ± 0.00679282 (W 0.00396072) | 3.80963 ± 0.0244914 (W 0.00691381) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.849693 ± 0.00753734 (W 0.00267699) | 2.90673 ± 0.0325014 (W 0.0104692) | 118.205 ± 0.247231 (W 0.0432778) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 139.11× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.25659 ± 0.0109966 (W 0.00397577) | 2.89851 ± 0.00548738 (W 0.00559681) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.96513 ± 0.0119149 (W 0.00359836) | 10.6554 ± 0.0371218 (W 0.0123951) | 928.514 ± 3.06805 (W 0.478625) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 234.17× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 5.41168 ± 0.0179328 (W 0.00960142) | 14.9125 ± 0.125182 (W 0.0127266) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 4.02879 ± 0.0262838 (W 0.00851044) | 10.8338 ± 0.0530684 (W 0.00449427) | 936.57 ± 1.87353 (W 0.848399) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 232.47× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 5.49131 ± 0.0308938 (W 0.0183464) | 10.5327 ± 0.0192504 (W 0.00882235) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.211033 ± 0.00129049 (W 0.00127454) | 0.356749 ± 0.015383 (W 0.0153499) | 0.413548 ± 0.00309057 (W 0.00663579) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.254152 ± 0.00216948 (W 0.000759454) | 0.391678 ± 0.0156166 (W 0.0145976) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.189844 ± 0.00115547 (W 0.00130229) | 0.32522 ± 0.0121352 (W 0.015801) | 0.446426 ± 0.00260166 (W 0.00511819) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.227353 ± 0.000979405 (W 0.00096141) | 0.374439 ± 0.00570425 (W 0.0150773) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.696959 ± 0.000207895 (W 0.0020467) | 1.01535 ± 0.00721071 (W 0.0253446) | 1.11441 ± 0.00891678 (W 0.0135723) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.857873 ± 0.00253447 (W 0.00217251) | 1.2047 ± 0.01193 (W 0.0225039) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.662529 ± 0.00287235 (W 0.00212794) | 0.95719 ± 0.0218493 (W 0.0171184) | 1.1243 ± 0.00869123 (W 0.00710989) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.97532 ± 0.00442933 (W 0.0029345) | 1.10057 ± 0.012351 (W 0.0151941) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01479 ± 8.0829e-05 (W 0.000241073) | 0.015049 ± 0.00119203 (W 0.000132542) | 0.012819 ± 0.000149901 (W 5.83635e-05) | · | 🔴 colmat 1.15× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.014449 ± 2.28108e-05 (W 6.9378e-05) | 0.01441 ± 0.00129525 (W 5.36591e-05) | 0.01259 ± 0.000349615 (W 8.52309e-05) | · | 🔴 colmat 1.15× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.037729 ± 0.000378021 (W 0.000264664) | 0.058089 ± 0.000281846 (W 0.00027593) | 0.046659 ± 0.000813777 (W 0.000325822) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `triangular_solve/n513/b1` | 0.037209 ± 0.000516753 (W 0.000195908) | 0.042908 ± 0.000242982 (W 0.000314761) | 0.048829 ± 0.00158715 (W 0.000271653) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.32824 ± 0.00211013 (W 0.0014088) | 0.580392 ± 0.0013308 (W 0.00652814) | 0.267502 ± 0.00412403 (W 0.000738506) | 🔵 colmat 1.77× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.760857 ± 0.0047054 (W 0.00305577) | 0.673859 ± 0.00805992 (W 0.0111913) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.33906 ± 0.000776072 (W 0.00170227) | 0.576693 ± 0.00382493 (W 0.00991709) | 0.299131 ± 0.00185572 (W 0.00195091) | 🔵 colmat 1.70× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.756876 ± 0.00411767 (W 0.00210886) | 0.64796 ± 0.00201353 (W 0.00629588) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.29569 ± 0.00625773 (W 0.00171631) | 2.24978 ± 0.00641482 (W 0.00835184) | 1.07041 ± 0.00796162 (W 0.00586247) | 🔵 colmat 1.74× faster than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 2.82002 ± 0.0108986 (W 0.00506773) | 2.5697 ± 0.0075752 (W 0.0175649) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.33175 ± 0.00193634 (W 0.00292019) | 2.22461 ± 0.0158404 (W 0.0332295) | 1.1134 ± 0.0047281 (W 0.0116455) | 🔵 colmat 1.67× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `solve/n513/b1 [api-inclusive]` | 2.91779 ± 0.014125 (W 0.00612351) | 2.48512 ± 0.00790422 (W 0.0320772) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.766156 ± 0.000540833 (W 0.001209) | 1.57666 ± 0.00754571 (W 0.0135503) | 1.51368 ± 0.00834617 (W 0.015798) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.784635 ± 0.00216759 (W 0.00172935) | 1.60343 ± 0.0153977 (W 0.0137889) | 1.47636 ± 0.00908996 (W 0.0154939) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 2.37032 ± 0.00262124 (W 0.00536937) | 5.10263 ± 0.0394699 (W 0.0260934) | 5.1595 ± 0.0170216 (W 0.0133089) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 2.74317 ± 0.0117435 (W 0.00285801) | 4.89182 ± 0.0145982 (W 0.036244) | 5.14289 ± 0.0254185 (W 0.018727) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.08775 ± 0.000924504 (W 0.00287705) | 2.13257 ± 0.00631566 (W 0.0108094) | 2.31094 ± 0.0145744 (W 0.0142202) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 1.72936 ± 0.00317979 (W 0.00367399) | 2.27294 ± 0.0105381 (W 0.01441) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.11477 ± 0.00283132 (W 0.00372655) | 2.19209 ± 0.00921116 (W 0.0106951) | 2.31666 ± 0.0184667 (W 0.0151815) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 1.78816 ± 0.00141359 (W 0.00356633) | 2.29995 ± 0.0170046 (W 0.0126261) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 4.36005 ± 0.00768252 (W 0.00529429) | 8.08696 ± 0.0225422 (W 0.0463986) | 8.63115 ± 0.0174799 (W 0.0204055) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 6.86245 ± 0.0238538 (W 0.00580972) | 10.0253 ± 1.19864 (W 0.407603) | - | 🔵 colmat 1.46× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.7832 ± 0.0017149 (W 0.00813901) | 8.05751 ± 0.00994344 (W 0.0394576) | 8.81499 ± 0.0281507 (W 0.0335618) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 7.31533 ± 0.0333387 (W 0.0166612) | 8.32133 ± 1.4424 (W 0.0933316) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.74376 ± 0.0148316 (W 0.00361336) | 10.9922 ± 0.0460867 (W 0.0471133) | 4.35095 ± 0.0283521 (W 0.00951859) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 3.74195 ± 0.00986911 (W 0.00404124) | 10.9042 ± 0.0561335 (W 0.0748465) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.84656 ± 0.00758267 (W 0.00535916) | 8.25491 ± 0.155076 (W 0.0201129) | 4.44624 ± 0.014436 (W 0.00437049) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 3.85462 ± 0.0167834 (W 0.00417844) | 8.56794 ± 0.0231456 (W 0.0519643) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 16.5774 ± 0.0181396 (W 0.0272495) | 33.9808 ± 0.277024 (W 0.0458928) | 18.3502 ± 0.0285032 (W 0.0233707) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 16.5698 ± 0.013811 (W 0.0133575) | 33.8102 ± 0.0824724 (W 0.126408) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 16.7505 ± 0.0469779 (W 0.0166719) | 25.8001 ± 0.0273539 (W 0.0816448) | 18.572 ± 0.0515301 (W 0.0129513) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 16.8451 ± 0.089741 (W 0.029938) | 25.8895 ± 0.0469621 (W 0.0473606) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.28313 ± 0.00245056 (W 0.00931895) | 13.4554 ± 0.0597305 (W 0.0788341) | 7.70094 ± 0.0546594 (W 0.0211898) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 6.3128 ± 0.0105508 (W 0.00689538) | 13.3905 ± 0.110945 (W 0.108113) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.41622 ± 0.0172944 (W 0.00750623) | 10.3546 ± 0.0253605 (W 0.0369686) | 7.8516 ± 0.0285307 (W 0.00965323) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 6.45378 ± 0.0194556 (W 0.00672076) | 10.232 ± 0.168507 (W 0.0846111) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 27.8842 ± 0.0305599 (W 0.0425714) | 44.5879 ± 0.171024 (W 0.131058) | 32.1189 ± 0.135015 (W 0.0615931) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 28.0217 ± 0.0620702 (W 0.0480964) | 44.8624 ± 0.203374 (W 0.168806) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 28.2654 ± 0.0168497 (W 0.0267514) | 35.6291 ± 0.0263943 (W 0.107605) | 32.3479 ± 0.195737 (W 0.0640787) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 28.3658 ± 0.0998914 (W 0.0517816) | 35.8887 ± 0.123495 (W 0.109571) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.83489 ± 0.00601612 (W 0.00396853) | 6.95457 ± 0.0164354 (W 0.0125477) | 10.5361 ± 0.101378 (W 0.0187035) | 🔵 colmat 3.79× faster than `faer` | 🔵 colmat 5.74× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.8356 ± 0.00728044 (W 0.00286144) | 6.97779 ± 0.00367405 (W 0.0142835) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.8445 ± 0.00631715 (W 0.00378762) | 6.96343 ± 0.0177467 (W 0.0111709) | 10.7845 ± 0.0990607 (W 0.0151354) | 🔵 colmat 3.78× faster than `faer` | 🔵 colmat 5.85× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.87029 ± 0.0110355 (W 0.00270671) | 6.99763 ± 0.020727 (W 0.0296256) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.56234 ± 0.039038 (W 0.0139314) | 22.8485 ± 0.0588466 (W 0.0442421) | 71.2401 ± 0.140427 (W 0.062947) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 8.32× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 8.6553 ± 0.0109082 (W 0.0154016) | 23.0459 ± 0.0398136 (W 0.0429239) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.58975 ± 0.0130044 (W 0.0182068) | 22.9705 ± 0.0207137 (W 0.0607503) | 71.3816 ± 0.612079 (W 0.233091) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 8.31× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 8.6999 ± 0.0213509 (W 0.018208) | 23.1154 ± 0.0241366 (W 0.081975) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-large-aocl-t8-c --regimes linalg-boundary,gemm-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T154151Z-p276.2-large-aocl-t8-c/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 8T: min 2000000 kHz, mean 2953644.307 kHz, median 2970467.0 kHz; max 53.25 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 3275 sample(s))  **WARNING: run0-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (87 sample(s) across 6 cell(s); recorded; run kept).**
</details>

# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T12:32:38.699860Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.69%, worst 27.17% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 35 of 688 engine cells exceed 5% and carry `!`; median within-process relative SD 0.31%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.15091 ± 0.00494418 (W 0.00514679) | 3.15462 ± 0.00262808 (W 0.0086141) | 7.12365 ± 0.00613688 (W 0.0106684) | · | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 11.3027 ± 0.023924 (W 0.0251759) | 11.3697 ± 0.0363677 (W 0.0153891) | 21.9039 ± 0.0718361 (W 0.0274656) | · | 🔵 colmat 1.94× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.1511 ± 0.00981548 (W 0.00998888) | 3.1622 ± 0.00463039 (W 0.00761202) | 7.15887 ± 0.0265238 (W 0.00850069) | · | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 11.3629 ± 0.0182799 (W 0.0232683) | 11.3546 ± 0.0290832 (W 0.0304792) | 21.996 ± 0.0421291 (W 0.0224434) | · | 🔵 colmat 1.94× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0655 ± 0.00960553 (W 0.0116165) | 12.0423 ± 0.00482606 (W 0.0161094) | 28.298 ± 0.0902652 (W 0.0524529) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 40.8213 ± 0.0655919 (W 0.0171697) | 40.7121 ± 0.142164 (W 0.0156149) | 94.6453 ± 0.380918 (W 0.139255) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0668 ± 0.00745617 (W 0.00912603) | 12.0453 ± 0.0240456 (W 0.0150885) | 28.3112 ± 0.0637147 (W 0.105006) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 40.7388 ± 0.0959879 (W 0.0159904) | 40.6868 ± 0.0664196 (W 0.0248259) | 94.7506 ± 0.389712 (W 0.138291) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.252902 ± 0.0010961 (W 0.000892721) | 0.554722 ± 0.00508664 (W 0.0174538) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.411587 ± 0.000849888 (W 0.00222491) | 0.423727 ± 0.0165465 (W 0.0187878) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.200733 ± 0.000476708 (W 0.0014326) | 0.569562 ± 0.00750531 (W 0.0179213) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.412917 ± 0.00470485 (W 0.00134967) | 0.384858 ± 0.0232641 (W 0.0122583) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.673849 ± 0.00185037 (W 0.002987) | 2.14023 ± 0.0050051 (W 0.0409919) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.64693 ± 0.0201394 (W 0.00462238) | 1.89161 ± 0.0229869 (W 0.0382182) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.712387 ± 0.00279154 (W 0.00226943) | 2.20086 ± 0.00577314 (W 0.0359104) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.61107 ± 0.0060125 (W 0.00330649) | 1.43294 ± 0.0155111 (W 0.0435629) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.61246 ± 0.00289446 (W 0.00211186) | 1.30009 ± 0.00177629 (W 0.00142352) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.830113 ± 0.00849021 (W 0.00330681) | 1.74792 ± 0.0967418 (W 0.00479225) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 0.63109 ± 0.00603266 (W 0.00398679) | 1.32423 ± 0.00273764 (W 0.00215399) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.829214 ± 0.00356111 (W 0.00444121) | 1.25861 ± 0.108481 (W 0.00346018) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 2.39083 ± 0.000335311 (W 0.00380636) | 5.45543 ± 0.0295775 (W 0.00564694) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.25318 ± 0.0263421 (W 0.00622146) | 9.37463 ± 0.0797752 (W 0.0204946) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 2.41489 ± 0.00206137 (W 0.00493517) | 5.57843 ± 0.0386716 (W 0.00924069) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.21155 ± 0.00498598 (W 0.0091295) | 5.03921 ± 0.0450406 (W 0.00355076) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.091537 ± 0.00114325 (W 0.000606778) | 0.33042 ± 0.00451886 (W 0.0255548) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.108937 ± 0.000564984 (W 0.000582143) | 0.194994 ± 0.0115592 (W 0.0130418) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.083848 ± 0.00021688 (W 0.000369202) | 0.334299 ± 0.00337154 (W 0.0207361) | - | 🔵 colmat 3.99× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.103007 ± 0.000277369 (W 0.000895212) | 0.171825 ± 0.00355331 (W 0.0165705) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.280971 ± 0.00406758 (W 0.00124224) | 0.869942 ± 0.0120196 (W 0.0424543) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.379058 ± 0.00152502 (W 0.001408) | 0.64086 ± 0.00278194 (W 0.0225196) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.269181 ± 0.00121726 (W 0.00106409) | 0.893132 ± 0.0190375 (W 0.0395448) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.435176 ± 0.00116052 (W 0.00151115) | 0.572052 ± 0.0148968 (W 0.0199095) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.007519 ± 9.07377e-05 (W 0.000117266) | 0.00765 ± 3.21455e-05 (W 3.92963e-05) | 0.00571 ± 1.1547e-05 (W 3.2836e-05) | · | 🔴 colmat 1.32× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00752 ± 0.000136504 (W 5.69148e-05) | 0.00767 ± 6.28517e-05 (W 5.63312e-05) | 0.00582 ± 1e-05 (W 2.59461e-05) | · | 🔴 colmat 1.29× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.019299 ± 6.02771e-05 (W 0.000111644) | 0.026229 ± 0.000130615 (W 0.000172642) | 0.023759 ± 0.00128811 (W 0.000383029) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n513/b1` | 0.017459 ± 0.00010116 (W 0.000131774) | 0.019189 ± 0.000341028 (W 0.000354425) | 0.021459 ± 0.000510523 (W 0.000240153) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.194544 ± 0.00242079 (W 0.00178004) | 0.528363 ± 0.013256 (W 0.0111608) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.243922 ± 0.0027497 (W 0.00172223) | 0.376448 ± 0.0177797 (W 0.0149502) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.198993 ± 0.000294228 (W 0.00178697) | 0.551112 ± 0.0115438 (W 0.0198929) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.417817 ± 0.0024721 (W 0.00113693) | 0.371098 ± 0.00448819 (W 0.0227377) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.64849 ± 0.00604575 (W 0.00156823) | 2.14006 ± 0.0160665 (W 0.0508596) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.62505 ± 0.00451249 (W 0.00788213) | 1.64902 ± 0.0154629 (W 0.0425092) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.697758 ± 0.0030874 (W 0.00282463) | 2.17545 ± 0.0158435 (W 0.0318808) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.6045 ± 0.00775187 (W 0.003325) | 1.34903 ± 0.0264705 (W 0.0312747) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.404907 ± 0.0025056 (W 0.00193127) | 1.67103 ± 0.0104634 (W 0.0113075) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.423366 ± 0.00227047 (W 0.0014858) | 1.74069 ± 0.00358142 (W 0.00677276) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.22136 ± 0.00295653 (W 0.00424458) | 6.33766 ± 0.0245758 (W 0.0261908) | - | 🔵 colmat 5.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.33871 ± 0.00413634 (W 0.0034795) | 5.89594 ± 0.0357622 (W 0.0268246) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.522783 ± 0.00120817 (W 0.00250832) | 1.91375 ± 0.00405996 (W 0.0115458) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.875172 ± 0.00290921 (W 0.00296834) | 1.35759 ± 0.0120999 (W 0.0812303) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.553372 ± 0.00282165 (W 0.00157345) | 2.00053 ± 0.00749856 (W 0.0197367) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.895861 ± 0.00249044 (W 0.00302485) | 1.39443 ± 0.00224446 (W 0.00336156) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.85668 ± 0.00358127 (W 0.00460257) | 7.45476 ± 0.0169669 (W 0.0506987) | - | 🔵 colmat 4.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 3.23627 ± 0.00272355 (W 0.00544077) | 4.39495 ± 0.0166564 (W 0.012676) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 1.98438 ± 0.00735363 (W 0.00301905) | 7.00599 ± 0.0360859 (W 0.0215923) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 3.37758 ± 0.00589448 (W 0.015165) | 4.4385 ± 0.18002 (W 0.33845) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.58775 ± 0.0150069 (W 0.00521804) | 7.14854 ± 0.0323465 (W 0.0105932) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.57683 ± 0.00345265 (W 0.00529951) | 7.13785 ± 0.00415484 (W 0.00492955) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.61379 ± 0.00846227 (W 0.00398164) | 5.44645 ± 0.00286993 (W 0.00666869) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.60466 ± 0.00319957 (W 0.00529454) | 5.44476 ± 0.0126665 (W 0.00849551) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 10.0654 ± 0.012085 (W 0.0142026) | 27.2602 ± 0.353345 (W 0.0195204) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 10.0868 ± 0.00688664 (W 0.0114649) | 27.2519 ± 0.455092 (W 0.0273786) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 10.1264 ± 0.0216876 (W 0.00836392) | 18.2355 ± 0.0434445 (W 0.0126374) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 10.1062 ± 0.0156301 (W 0.00837296) | 18.2406 ± 0.00558474 (W 0.0208157) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.55663 ± 0.00522667 (W 0.00426802) | 8.80005 ± 0.0112316 (W 0.0136734) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.5814 ± 0.00543445 (W 0.00618733) | 8.83255 ± 0.0190905 (W 0.0157758) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.63204 ± 0.00651959 (W 0.00592586) | 6.51332 ± 0.0493171 (W 0.0194898) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.63066 ± 0.0173251 (W 0.00385939) | 6.52497 ± 0.0153407 (W 0.0168639) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 17.7426 ± 0.0338237 (W 0.0165829) | 33.66 ± 0.469942 (W 0.0744849) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 17.7839 ± 0.026142 (W 0.0229711) | 33.8071 ± 0.0382338 (W 0.494814) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 17.9304 ± 0.0156543 (W 0.0241316) | 23.3265 ± 0.0463522 (W 0.0561111) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 17.9186 ± 0.0125688 (W 0.0166887) | 23.5481 ± 0.0223116 (W 0.0622819) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.21497 ± 0.00188429 (W 0.00407656) | 4.58405 ± 0.0184543 (W 0.0219655) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.22043 ± 0.00539678 (W 0.0027404) | 4.57232 ± 0.0252151 (W 0.0203537) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.23376 ± 0.00824855 (W 0.00280859) | 4.53854 ± 0.0242176 (W 0.018499) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.22725 ± 0.00681837 (W 0.00232281) | 4.57864 ± 0.0218134 (W 0.0143026) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 4.72753 ± 0.00830985 (W 0.0134152) | 15.1706 ± 0.0593085 (W 0.0121697) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 4.73381 ± 0.0121544 (W 0.0081323) | 15.1994 ± 0.0211125 (W 0.0259394) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 4.85876 ± 0.00940324 (W 0.00758587) | 14.9316 ± 0.0169952 (W 0.020296) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 4.86097 ± 0.0160805 (W 0.00727546) | 15.0007 ± 0.0180199 (W 0.0423791) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.153755 ± 0.00105057 (W 0.00064605) | 0.31957 ± 0.0149387 (W 0.0156976) | 0.184754 ± 0.000908625 (W 0.00155869) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.354388 ± 0.00347381 (W 0.00231531) | 0.389097 ± 0.0168642 (W 0.0146294) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.160215 ± 0.000676683 (W 0.00134487) | 0.33291 ± 0.0162542 (W 0.0182326) | 0.187534 ± 0.00261833 (W 0.00159114) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.356148 ± 0.00262514 (W 0.00156638) | 0.377018 ± 0.0190658 (W 0.0196797) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.568232 ± 0.000230072 (W 0.00148336) | 1.2574 ± 0.0133002 (W 0.0434278) | 0.654759 ± 0.00199084 (W 0.00354158) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.41404 ± 0.00642142 (W 0.00452552) | 1.77479 ± 0.025561 (W 0.0323731) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.60203 ± 0.00345396 (W 0.00216833) | 1.29124 ± 0.0218518 (W 0.0538847) | 0.681789 ± 0.00733062 (W 0.00275907) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 1.38262 ± 0.00327537 (W 0.00160046) | 1.37636 ± 0.011935 (W 0.0324207) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.598081 ± 0.00447362 (W 0.00299344) | 1.29974 ± 0.00138495 (W 0.00182053) | 8.21003 ± 0.00969451 (W 0.0181701) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 13.73× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.764166 ± 0.00677227 (W 0.00370001) | 1.73809 ± 0.00108733 (W 0.00675327) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.590711 ± 0.00356638 (W 0.00283934) | 1.32269 ± 0.00246812 (W 0.0103732) | 8.39755 ± 0.0070713 (W 0.0206431) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 14.22× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.777795 ± 0.00793515 (W 0.00508447) | 1.24718 ± 0.00147276 (W 0.00405653) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 2.29586 ± 0.00681456 (W 0.00176177) | 5.44026 ± 0.0188531 (W 0.00611256) | 66.5993 ± 0.0132552 (W 0.0611982) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 29.01× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 2.97073 ± 0.0171321 (W 0.00551507) | 9.29321 ± 0.0379032 (W 0.0058689) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 2.3288 ± 0.00941766 (W 0.00340566) | 5.52212 ± 0.00316318 (W 0.0026316) | 67.5187 ± 0.0522124 (W 0.049887) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 28.99× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 2.98692 ± 0.0181258 (W 0.0110555) | 4.97968 ± 0.0223741 (W 0.00442035) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.083138 ± 0.000365459 (W 0.000416372) | 0.159255 ± 0.00106964 (W 0.0191593) | 0.139236 ± 0.000987485 (W 0.00222606) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.108577 ± 0.00043715 (W 0.00067927) | 0.199224 ± 0.0114822 (W 0.0150441) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.079848 ± 0.000817649 (W 0.000806709) | 0.152745 ± 0.00826844 (W 0.0168062) | 0.146395 ± 0.00207792 (W 0.00235511) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.102437 ± 0.00198326 (W 0.000661641) | 0.176045 ± 0.0148423 (W 0.0192139) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.277331 ± 0.00366852 (W 0.00231699) | 0.502064 ± 0.00659177 (W 0.0204441) | 0.520374 ± 0.00230938 (W 0.00567475) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.371379 ± 0.000838725 (W 0.00164125) | 0.649259 ± 0.00368945 (W 0.0189584) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.276421 ± 0.00203222 (W 0.00168413) | 0.500594 ± 0.0104146 (W 0.0263492) | 0.539193 ± 0.00394091 (W 0.00473074) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.347309 ± 0.00218303 (W 0.00116506) | 0.564642 ± 0.0107353 (W 0.0302735) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00904 ± 0.000115326 (W 8.21359e-05) | 0.00811 ± 5.1316e-05 (W 7.20153e-05) | 0.00541 ± 1.73205e-05 (W 2.22531e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.67× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00902 ± 8.7178e-05 (W 0.000123253) | 0.008209 ± 2.0664e-05 (W 3.44993e-05) | 0.00553 ± 5.50757e-06 (W 2.64424e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.63× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.025149 ± 0.00017 (W 0.000198651) | 0.030109 ± 0.000344287 (W 0.000241189) | 0.023019 ± 9.17987e-05 (W 0.000187694) | 🔵 colmat 1.20× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.022779 ± 0.00035738 (W 0.000236916) | 0.022079 ± 9.53939e-05 (W 0.000194227) | 0.02126 ± 0.000190316 (W 0.000203003) | · | 🔴 colmat 1.07× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.149876 ± 0.00113242 (W 0.0011857) | 0.285491 ± 0.0171331 (W 0.0179695) | 0.177135 ± 0.00123507 (W 0.00260795) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.190314 ± 0.000481248 (W 0.00187178) | 0.365279 ± 0.0145526 (W 0.0149628) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.158075 ± 0.000373631 (W 0.0011256) | 0.296071 ± 0.00225777 (W 0.0174953) | 0.182304 ± 0.0026668 (W 0.00294943) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.362099 ± 0.00147546 (W 0.00280186) | 0.356328 ± 0.00333832 (W 0.0212794) | - | · | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.549682 ± 0.00264315 (W 0.00268226) | 1.13016 ± 0.0239209 (W 0.0240532) | 0.63289 ± 0.00274165 (W 0.00388759) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.39808 ± 0.00784592 (W 0.00496796) | 1.60358 ± 0.0420807 (W 0.030581) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1` | 0.579061 ± 0.00151055 (W 0.00150807) | 1.23803 ± 0.0255056 (W 0.0347539) | 0.664509 ± 0.00427941 (W 0.00365193) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 1.37591 ± 0.0010982 (W 0.00514825) | 1.31367 ± 0.0164901 (W 0.054153) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.374098 ± 0.00105813 (W 0.00214396) | 1.02358 ± 0.00929668 (W 0.00977361) | 0.337919 ± 0.0015048 (W 0.00201957) | 🔵 colmat 2.74× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.379777 ± 0.00119486 (W 0.0022063) | 1.05437 ± 0.00369616 (W 0.011516) | 0.349329 ± 0.00349506 (W 0.00226172) | 🔵 colmat 2.78× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 1.1185 ± 0.00649487 (W 0.00168429) | 2.89991 ± 0.0240116 (W 0.0128808) | 1.3689 ± 0.00415969 (W 0.00320331) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 1.22607 ± 0.00671327 (W 0.00317795) | 2.65111 ± 0.000891284 (W 0.0151488) | 1.39683 ± 0.00112416 (W 0.00399941) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.488655 ± 0.00261376 (W 0.00127377) | 1.25713 ± 0.00345399 (W 0.0067933) | 0.61746 ± 0.000379961 (W 0.00404999) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.818424 ± 0.00512285 (W 0.00257667) | 1.33493 ± 0.00694577 (W 0.00799098) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.500964 ± 0.00262595 (W 0.00172383) | 1.29422 ± 0.00865676 (W 0.0077068) | 0.663939 ± 0.00147056 (W 0.00121521) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 0.837654 ± 0.00418623 (W 0.0041369) | 1.36325 ± 0.00893555 (W 0.00549251) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.72821 ± 0.00391076 (W 0.00363474) | 4.00969 ± 0.0345915 (W 0.0134006) | 2.77153 ± 0.002489 (W 0.00737445) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.00149 ± 0.00589488 (W 0.00655002) | 4.30956 ± 0.204368 (W 0.343197) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 1.8628 ± 0.00676439 (W 0.00227692) | 3.8505 ± 0.0089452 (W 0.0146894) | 2.91199 ± 0.00839462 (W 0.00799058) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.12821 ± 0.0102184 (W 0.00913632) | 4.03218 ± 0.256681 (W 0.0253163) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.55598 ± 0.00219499 (W 0.00329442) | 7.15667 ± 0.00757984 (W 0.0108665) | 3.24007 ± 0.0042875 (W 0.00520915) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.56563 ± 0.00817588 (W 0.00507722) | 7.1655 ± 0.0058691 (W 0.00429041) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.63329 ± 0.0070807 (W 0.00581823) | 5.40552 ± 0.0407744 (W 0.0121233) | 3.30632 ± 0.00810648 (W 0.00327799) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.62055 ± 0.00645148 (W 0.00406575) | 5.45153 ± 0.00857448 (W 0.00718123) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 10.0274 ± 0.0320644 (W 0.00995111) | 27.2518 ± 0.00897274 (W 0.0219995) | 10.5416 ± 0.0313886 (W 0.0124177) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-mkl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 10.076 ± 0.0223474 (W 0.0091357) | 27.2182 ± 0.0714547 (W 0.0178921) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 10.0702 ± 0.0147677 (W 0.0117951) | 18.1735 ± 0.0710745 (W 0.0261933) | 10.611 ± 0.0150703 (W 0.0105615) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-mkl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 10.0795 ± 0.0226944 (W 0.0160934) | 18.2014 ± 0.00838193 (W 0.0185807) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.53466 ± 0.012614 (W 0.0052621) | 8.85145 ± 0.0194803 (W 0.0176812) | 5.93656 ± 0.00576156 (W 0.0133839) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.56008 ± 0.00880792 (W 0.00332999) | 8.85957 ± 0.0204355 (W 0.025137) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.61727 ± 0.0138853 (W 0.00279171) | 6.46916 ± 0.0389301 (W 0.0115067) | 6.10539 ± 0.0056028 (W 0.0158918) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.62981 ± 0.00944237 (W 0.00533449) | 6.54772 ± 0.01315 (W 0.017214) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 17.8033 ± 0.0221876 (W 0.0246694) | 33.6075 ± 0.44318 (W 0.0352842) | 21.0433 ± 0.0346251 (W 0.0278221) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 17.8359 ± 0.0127735 (W 0.017235) | 33.7062 ± 0.0276921 (W 0.0969557) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 17.8484 ± 0.0244659 (W 0.023199) | 23.2936 ± 0.0684934 (W 0.0123251) | 21.3969 ± 0.0790506 (W 0.0406435) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 17.8611 ± 0.0255448 (W 0.0196217) | 23.4208 ± 0.0289436 (W 0.0508257) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.20943 ± 0.00482726 (W 0.00233466) | 4.5849 ± 0.0170104 (W 0.0244247) | 2.47627 ± 0.00526649 (W 0.00510677) | 🔵 colmat 3.79× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.20782 ± 0.00313745 (W 0.00310192) | 4.53729 ± 0.0366259 (W 0.0111067) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.23125 ± 0.00376237 (W 0.00339) | 4.55105 ± 0.0158202 (W 0.0159603) | 2.5308 ± 0.00783181 (W 0.005417) | 🔵 colmat 3.70× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.23267 ± 0.0071844 (W 0.00351308) | 4.57539 ± 0.0131045 (W 0.0147243) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 4.70807 ± 0.0213053 (W 0.00546684) | 15.187 ± 0.110639 (W 0.0196795) | 8.42648 ± 0.00359668 (W 0.00994452) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 4.69517 ± 0.00975294 (W 0.00779256) | 15.1356 ± 0.0848485 (W 0.0504189) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 4.72784 ± 0.0178773 (W 0.00562396) | 14.9716 ± 0.0538412 (W 0.0216841) | 8.61411 ± 0.00627558 (W 0.0148248) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 4.73624 ± 0.00760609 (W 0.00917822) | 14.9838 ± 0.052009 (W 0.0172565) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.412427 ± 0.00117014 (W 0.00177909) | 0.727467 ± 0.0102939 (W 0.0102413) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.822334 ± 0.00237899 (W 0.00268014) | 0.739487 ± 0.0129637 (W 0.00781015) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.396678 ± 0.00255233 (W 0.00197769) | 0.716407 ± 0.00880878 (W 0.00726615) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.811444 ± 0.000795544 (W 0.00278099) | 0.6349 ± 0.011686 (W 0.0104392) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.43848 ± 0.00857097 (W 0.00213508) | 2.73386 ± 0.0319471 (W 0.0255103) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.23594 ± 0.061758 (W 0.00994666) | 2.63547 ± 0.00364251 (W 0.0199829) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.5001 ± 0.00453232 (W 0.00399258) | 2.74761 ± 0.0110501 (W 0.0239614) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.17493 ± 0.0184087 (W 0.0089916) | 2.4589 ± 0.0268678 (W 0.0300177) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.906991 ± 0.00690511 (W 0.0059919) | 2.82037 ± 0.0127393 (W 0.00144805) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.32276 ± 0.00223786 (W 0.00393416) | 3.85707 ± 0.00852132 (W 0.00451703) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.92768 ± 0.0116779 (W 0.00251218) | 2.90049 ± 0.0238235 (W 0.00269601) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.34094 ± 0.00923994 (W 0.00312181) | 2.90996 ± 0.0084051 (W 0.00229616) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 4.15475 ± 0.0112175 (W 0.011381) | 10.8343 ± 0.0418586 (W 0.00779239) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 5.74755 ± 0.0174273 (W 0.0110216) | 14.7919 ± 0.0403938 (W 0.00714605) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 4.19683 ± 0.0214691 (W 0.00696509) | 10.9258 ± 0.0313132 (W 0.00944423) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 5.81089 ± 0.0137641 (W 0.010804) | 10.5787 ± 0.0604967 (W 0.0269059) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.215733 ± 0.0002498 (W 0.000638083) | 0.791125 ± 0.0825516 (W 0.0873858) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.251592 ± 0.000985038 (W 0.00208468) | 0.389698 ± 0.0162998 (W 0.0118984) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.193244 ± 0.00117144 (W 0.000876975) | 0.801365 ± 0.0988957 (W 0.14106) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.225843 ± 0.000173205 (W 0.00103308) | 0.368938 ± 0.0147503 (W 0.0187793) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.697948 ± 0.00139955 (W 0.00218152) | 2.10624 ± 0.123808 (W 0.100841) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.96307 ± 0.00321532 (W 0.00162725) | 1.19065 ± 0.0268002 (W 0.0107713) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.659279 ± 0.00154985 (W 0.00209384) | 1.94405 ± 0.0973915 (W 0.148298) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.11187 ± 0.0883639 (W 0.0125185) | 1.07994 ± 0.0141792 (W 0.0324447) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.013429 ± 0.000280084 (W 0.000103326) | 0.01571 ± 0.0001695 (W 0.000114636) | 0.01726 ± 0.000159124 (W 6.18652e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01297 ± 5.47449e-05 (W 7.76292e-05) | 0.01534 ± 0.000378022 (W 6.96226e-05) | 0.017489 ± 7.20902e-05 (W 5.89347e-05) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.032889 ± 0.00153854 (W 0.000226716) | 0.059878 ± 0.000984598 (W 0.000225916) | 0.065138 ± 9.64365e-05 (W 0.000297372) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.031939 ± 0.000204042 (W 0.000206567) | 0.038419 ± 0.000505714 (W 0.000201095) | 0.064568 ± 0.000180278 (W 0.000186091) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.356089 ± 0.00320414 (W 0.00182602) | 0.719187 ± 0.0066603 (W 0.00907786) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.817004 ± 0.00205576 (W 0.00251514) | 0.655619 ± 0.00556187 (W 0.00936562) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.385358 ± 0.00250189 (W 0.00146756) | 0.728697 ± 0.0105901 (W 0.0112872) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.818144 ± 0.0027023 (W 0.00396749) | 0.63021 ± 0.00127307 (W 0.00700577) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.40147 ± 0.00754815 (W 0.00566005) | 2.77997 ± 0.034482 (W 0.0301933) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.06587 ± 0.0200203 (W 0.00602294) | 2.50133 ± 0.0117905 (W 0.02587) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.46244 ± 0.00668965 (W 0.00388297) | 2.76965 ± 0.018984 (W 0.0263413) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.16067 ± 0.00373228 (W 0.00902407) | 2.42507 ± 0.0283386 (W 0.0179248) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.816824 ± 0.0024415 (W 0.0022843) | 2.15475 ± 0.015838 (W 0.015326) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.841803 ± 0.00264489 (W 0.00175677) | 2.21486 ± 0.00519512 (W 0.011162) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 2.50043 ± 0.00350426 (W 0.00385338) | 8.00512 ± 0.0351105 (W 0.0461524) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 2.90641 ± 0.00281308 (W 0.00292789) | 7.86421 ± 0.0327909 (W 0.0705893) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.13892 ± 0.00130495 (W 0.00293529) | 2.76663 ± 0.00730653 (W 0.0188227) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 1.82662 ± 0.000832827 (W 0.00491959) | 2.28586 ± 0.00045595 (W 0.0136762) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.1816 ± 0.00260651 (W 0.00789284) | 2.82191 ± 0.00352216 (W 0.0167951) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 1.84998 ± 0.00171834 (W 0.0044322) | 2.33349 ± 0.0904549 (W 0.0682642) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 4.54697 ± 0.00857556 (W 0.0123006) | 11.1298 ± 0.0582066 (W 0.0406974) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 7.19085 ± 0.0304147 (W 0.0167816) | 8.70596 ± 1.36449 (W 0.0731675) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 5.02008 ± 0.00409167 (W 0.00585718) | 11.1012 ± 0.00943185 (W 0.0793874) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 7.58951 ± 0.0158868 (W 0.00974104) | 8.61766 ± 0.0706406 (W 0.904335) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.54624 ± 0.0112725 (W 0.00452507) | 10.7889 ± 0.0465129 (W 0.0237155) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 3.5412 ± 0.00825518 (W 0.00512527) | 10.8458 ± 0.14349 (W 0.0188054) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.62535 ± 0.0110677 (W 0.0032289) | 8.17976 ± 0.193873 (W 0.00866284) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 3.62152 ± 0.00592286 (W 0.00416547) | 8.15372 ± 0.0460381 (W 0.0126755) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 15.5091 ± 0.0690547 (W 0.0114396) | 33.3688 ± 0.0679325 (W 0.0173107) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 15.6052 ± 0.0647229 (W 0.0193383) | 33.3625 ± 0.15414 (W 0.0618636) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 15.8073 ± 0.0798248 (W 0.0234869) | 25.6976 ± 0.0828111 (W 0.0242795) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 15.9025 ± 0.0469553 (W 0.0235515) | 25.6823 ± 0.10347 (W 0.0295903) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.13902 ± 0.0110387 (W 0.00572785) | 13.3262 ± 0.108277 (W 0.0124051) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 6.17012 ± 0.0195183 (W 0.00874141) | 13.4001 ± 0.110077 (W 0.0306503) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.26542 ± 0.0150959 (W 0.00646803) | 10.2901 ± 0.139883 (W 0.0251756) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 6.28146 ± 0.00761051 (W 0.00909491) | 10.0403 ± 0.00591312 (W 0.0259573) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 27.3885 ± 0.116727 (W 0.0321909) | 44.7242 ± 0.304105 (W 0.153886) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 27.491 ± 0.0344856 (W 0.0540961) | 44.8884 ± 0.152543 (W 0.127999) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 27.9405 ± 0.138075 (W 0.0741052) | 35.5934 ± 0.074683 (W 0.104071) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 27.7575 ± 0.0644589 (W 0.0477728) | 35.8149 ± 0.051918 (W 0.087344) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.81615 ± 0.0124025 (W 0.00529403) | 6.96615 ± 0.010686 (W 0.00960171) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.82433 ± 0.00628742 (W 0.00327279) | 7.00015 ± 0.0117042 (W 0.0126118) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.82088 ± 0.00452352 (W 0.0032543) | 6.98915 ± 0.00472606 (W 0.0154444) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.84255 ± 0.00560342 (W 0.00276313) | 7.02803 ± 0.0168248 (W 0.0135439) | - | 🔵 colmat 3.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.67881 ± 0.0108452 (W 0.0168041) | 22.9802 ± 0.084605 (W 0.0702022) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 8.70197 ± 0.0231325 (W 0.0142575) | 23.2937 ± 0.0461919 (W 0.0914924) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.67949 ± 0.00727674 (W 0.022913) | 23.139 ± 0.0402034 (W 0.0486826) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 8.81255 ± 0.0279399 (W 0.02109) | 23.1939 ± 0.048472 (W 0.0864205) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.32902 ± 0.0016776 (W 0.00162756) | 0.579332 ± 0.00274596 (W 0.00745067) | 0.368319 ± 0.00213586 (W 0.00158392) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.763425 ± 0.00521072 (W 0.00293973) | 0.736787 ± 0.00606502 (W 0.00798845) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.343139 ± 0.000292632 (W 0.00194112) | 0.565092 ± 0.00363805 (W 0.00883446) | 0.375898 ± 0.00179199 (W 0.00222886) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.756656 ± 0.0110187 (W 0.00248528) | 0.63569 ± 0.0059497 (W 0.00797998) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.31682 ± 0.00446481 (W 0.00329119) | 2.19488 ± 0.0126335 (W 0.0236715) | 1.77953 ± 0.00561581 (W 0.00638892) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 2.99561 ± 0.00568168 (W 0.00534051) | 2.63583 ± 0.0133328 (W 0.0193743) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.36282 ± 0.00169767 (W 0.00203041) | 2.18065 ± 0.00985924 (W 0.0261689) | 1.81543 ± 0.00482059 (W 0.00677049) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 2.89798 ± 0.00485836 (W 0.00538213) | 2.43924 ± 0.0173778 (W 0.0228122) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.839974 ± 0.00824204 (W 0.00343411) | 2.79928 ± 0.071857 (W 0.00127569) | 5.52589 ± 0.00991678 (W 0.0172056) | 🔵 colmat 3.33× faster than `faer` | 🔵 colmat 6.58× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.24418 ± 0.00202334 (W 0.00319759) | 3.82911 ± 0.00877915 (W 0.00498695) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.851233 ± 0.00508749 (W 0.00231912) | 2.90476 ± 0.0204639 (W 0.00667846) | 5.66334 ± 0.00423156 (W 0.0136295) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 6.65× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.27282 ± 0.00838823 (W 0.00364107) | 2.91259 ± 0.0331885 (W 0.00149316) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.98939 ± 0.0194221 (W 0.00884404) | 10.7996 ± 0.0313239 (W 0.00738356) | 44.6666 ± 0.00788238 (W 0.0659874) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 11.20× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 5.5141 ± 0.0192411 (W 0.011996) | 14.8286 ± 0.0267977 (W 0.00793645) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 4.0488 ± 0.0138901 (W 0.00737133) | 10.8725 ± 0.017729 (W 0.00972492) | 45.1699 ± 0.0368858 (W 0.0416453) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 11.16× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 5.54269 ± 0.0203061 (W 0.0159568) | 10.627 ± 0.0322419 (W 0.0096481) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.208333 ± 0.000254336 (W 0.00087487) | 0.345599 ± 0.00419743 (W 0.0138547) | 0.198384 ± 0.00278473 (W 0.00339843) | 🔵 colmat 1.66× faster than `faer` | · |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.252822 ± 0.000620452 (W 0.000965822) | 0.404827 ± 0.0103773 (W 0.0148341) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.189984 ± 0.000516753 (W 0.0011324) | 0.330709 ± 0.0112139 (W 0.0158876) | 0.200294 ± 0.0026216 (W 0.00641901) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-mkl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.228393 ± 0.00104446 (W 0.000990117) | 0.376658 ± 0.00523928 (W 0.0135454) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.692468 ± 0.0015245 (W 0.00309205) | 0.998089 ± 0.0194484 (W 0.027683) | 0.906322 ± 0.00299949 (W 0.0105038) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.855553 ± 0.00221475 (W 0.0012852) | 1.1928 ± 0.0119983 (W 0.00540168) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.662019 ± 0.00145308 (W 0.0021067) | 0.95466 ± 0.00956522 (W 0.0184071) | 0.93237 ± 0.00871292 (W 0.00719813) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.97546 ± 0.00158412 (W 0.00326992) | 1.09892 ± 0.0122437 (W 0.0163615) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01398 ± 0.00025 (W 0.00015512) | 0.01478 ± 0.000389821 (W 7.86912e-05) | 0.017699 ± 9.01684e-05 (W 3.7085e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.90 of the difference) | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01321 ± 0.00011576 (W 8.30981e-05) | 0.01441 ± 0.000196723 (W 6.73892e-05) | 0.017829 ± 1.57162e-05 (W 2.78801e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.036319 ± 0.000115326 (W 0.000129758) | 0.056098 ± 0.000195517 (W 0.000287969) | 0.067988 ± 5.85947e-05 (W 0.000213715) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.035939 ± 0.000645833 (W 0.000213846) | 0.040928 ± 0.000439508 (W 0.00105311) | 0.066578 ± 9.34897e-05 (W 0.000462472) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.323319 ± 0.000611119 (W 0.00193461) | 0.568532 ± 0.00417919 (W 0.00570439) | 0.363719 ± 0.00204504 (W 0.0021195) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.755727 ± 0.00363813 (W 0.00280705) | 0.658749 ± 0.0042618 (W 0.0090844) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.335 ± 0.00142391 (W 0.00215898) | 0.569252 ± 0.00444813 (W 0.0128016) | 0.373038 ± 0.000352751 (W 0.0024807) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.754876 ± 0.00498984 (W 0.00363703) | 0.62759 ± 0.0053865 (W 0.00704175) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.28293 ± 0.00204023 (W 0.00276305) | 2.19775 ± 0.00956775 (W 0.0238581) | 1.76517 ± 0.00124435 (W 0.00490423) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 2.79794 ± 0.0305131 (W 0.00972031) | 2.49995 ± 0.00903876 (W 0.0246113) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.32872 ± 0.00366438 (W 0.00278149) | 2.19023 ± 0.012795 (W 0.025118) | 1.79836 ± 0.00757538 (W 0.00700776) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 2.89092 ± 0.00274316 (W 0.004736) | 2.40895 ± 0.0249707 (W 0.0393923) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.771796 ± 0.00175074 (W 0.00204029) | 1.57779 ± 0.000372693 (W 0.00436016) | 0.93449 ± 0.000825288 (W 0.00208828) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.787965 ± 0.00460631 (W 0.00153502) | 1.60589 ± 0.00441023 (W 0.00577247) | 0.966989 ± 0.000933306 (W 0.00363766) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 2.38101 ± 0.00627886 (W 0.00774047) | 5.07489 ± 0.0163791 (W 0.0387678) | 3.55382 ± 0.00536572 (W 0.0056487) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 2.76226 ± 0.00368498 (W 0.00360686) | 4.93259 ± 0.0227259 (W 0.0275993) | 3.61556 ± 0.00262947 (W 0.00740777) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.09381 ± 0.00208971 (W 0.00215076) | 2.15581 ± 0.00987081 (W 0.010955) | 1.76801 ± 0.000460652 (W 0.00376189) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 1.76283 ± 0.000779487 (W 0.00330391) | 2.28628 ± 0.0958736 (W 0.0705851) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 1.11727 ± 0.00378833 (W 0.00181706) | 2.19138 ± 0.00887789 (W 0.0172899) | 1.83254 ± 0.00207515 (W 0.00257774) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 1.79674 ± 0.00454164 (W 0.0073297) | 2.33275 ± 0.232692 (W 0.148377) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 4.36638 ± 0.00213779 (W 0.00730783) | 8.18355 ± 0.0582444 (W 0.0530636) | 8.45211 ± 0.00451133 (W 0.0126943) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 6.9164 ± 0.0211132 (W 0.010632) | 8.70719 ± 1.22044 (W 0.692267) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.79975 ± 0.0119446 (W 0.00977101) | 8.16407 ± 0.0859348 (W 0.0520144) | 8.68925 ± 0.00552479 (W 0.00970445) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 7.32543 ± 0.0221281 (W 0.0134947) | 10.0417 ± 1.24408 (W 0.491773) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.55614 ± 0.0166911 (W 0.00753409) | 10.8366 ± 0.0388149 (W 0.0228545) | 3.9717 ± 0.0079841 (W 0.00417745) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 3.55148 ± 0.00709497 (W 0.00530714) | 10.8004 ± 0.033445 (W 0.0149399) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.65558 ± 0.00861477 (W 0.00395996) | 8.17145 ± 0.187592 (W 0.0082385) | 4.04598 ± 0.0135759 (W 0.00519446) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 3.63631 ± 0.00982922 (W 0.0131073) | 8.47254 ± 0.189266 (W 0.012097) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 15.5838 ± 0.017457 (W 0.0191916) | 33.479 ± 0.198618 (W 0.0420674) | 17.7818 ± 0.019787 (W 0.0144582) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 15.7278 ± 0.0545471 (W 0.0200737) | 33.385 ± 0.0728177 (W 0.038565) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 15.8777 ± 0.0561793 (W 0.0099851) | 25.5733 ± 0.023468 (W 0.0278107) | 18.0389 ± 0.0290448 (W 0.0243068) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 15.9024 ± 0.0563292 (W 0.0153319) | 25.5983 ± 0.0391967 (W 0.0474039) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.15989 ± 0.0115036 (W 0.00343996) | 13.3278 ± 0.0319669 (W 0.0176177) | 7.81458 ± 0.0224683 (W 0.0116604) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 6.18133 ± 0.0061061 (W 0.00577818) | 13.3226 ± 0.0672683 (W 0.0382392) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.28426 ± 0.00939603 (W 0.00828535) | 10.3394 ± 0.0155798 (W 0.0182587) | 7.99999 ± 0.0145727 (W 0.0131464) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 6.28594 ± 0.00976412 (W 0.00742878) | 10.346 ± 0.12108 (W 0.0226612) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 27.3811 ± 0.104431 (W 0.0309217) | 44.2273 ± 0.033933 (W 0.12475) | 35.6201 ± 0.0198455 (W 0.051285) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 27.5021 ± 0.104176 (W 0.0530353) | 44.5272 ± 0.163637 (W 0.552941) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 27.8261 ± 0.0772971 (W 0.0409673) | 35.2211 ± 0.131478 (W 0.0761166) | 36.0929 ± 0.0182473 (W 0.0334129) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 27.826 ± 0.0427065 (W 0.0328281) | 35.5971 ± 0.0572234 (W 0.0751458) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.81655 ± 0.00315858 (W 0.00188881) | 6.97821 ± 0.0166306 (W 0.0190094) | 4.74469 ± 0.0049033 (W 0.011053) | 🔵 colmat 3.84× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.83941 ± 0.0116157 (W 0.00435004) | 6.9885 ± 0.00565959 (W 0.0123995) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.83292 ± 0.00609948 (W 0.00545484) | 7.00106 ± 0.00967405 (W 0.0125156) | 4.80714 ± 0.00596849 (W 0.00464252) | 🔵 colmat 3.82× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.84363 ± 0.00619373 (W 0.0036163) | 7.0072 ± 0.0068372 (W 0.019041) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.58244 ± 0.0225385 (W 0.0202926) | 23.007 ± 0.0317073 (W 0.0570452) | 20.7654 ± 0.0110559 (W 0.0370681) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 8.61289 ± 0.0255619 (W 0.0217495) | 23.0749 ± 0.0442918 (W 0.0266329) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.55852 ± 0.00979139 (W 0.0164445) | 23.1227 ± 0.03417 (W 0.0505851) | 20.8768 ± 0.0262606 (W 0.0275485) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 8.67625 ± 0.00901516 (W 0.015432) | 23.0904 ± 0.041554 (W 0.0640063) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `89f5f42fce535eca1a5f8158d5c798253dc5882342ae5c6c4c500bdc923fd0fd`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-large-mkl-t8-b --regimes linalg-boundary,gemm-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T121934Z-p276.2-large-mkl-t8-b/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2954897.876 kHz, median 2970231.0 kHz; max 53 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 3141 sample(s))  **WARNING: run0-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (78 sample(s) across 6 cell(s); recorded; run kept).**
</details>

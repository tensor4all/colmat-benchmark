# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T14:57:10.871310Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.71%, worst 16.19% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 22 of 688 engine cells exceed 5% and carry `!`; median within-process relative SD 0.28%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.15571 ± 0.0178705 (W 0.0076868) | 6.1514 ± 0.0247899 (W 0.00514758) | 11.4631 ± 0.267901 (W 0.0473126) | · | 🔵 colmat 1.86× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 21.7518 ± 0.147846 (W 0.0250548) | 21.8394 ± 1.16367 (W 0.00834123) | 40.8162 ± 0.350568 (W 0.146742) | · | 🔵 colmat 1.88× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.17463 ± 0.0138352 (W 0.00760064) | 6.14685 ± 0.0128623 (W 0.00553521) | 11.3807 ± 0.184281 (W 0.0388287) | · | 🔵 colmat 1.84× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 21.7338 ± 0.0731661 (W 0.0216036) | 21.5457 ± 0.20552 (W 0.00817578) | 40.3785 ± 0.445524 (W 0.129793) | · | 🔵 colmat 1.86× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.7548 ± 0.0394648 (W 0.0129632) | 23.8069 ± 0.0966516 (W 0.0146472) | 31.6837 ± 0.0349205 (W 0.0149205) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 80.0235 ± 0.194192 (W 0.0248436) | 80.2725 ± 0.233785 (W 0.0373525) | 83.2043 ± 0.133207 (W 0.0294001) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.7842 ± 0.0253616 (W 0.0213675) | 23.8137 ± 0.00575405 (W 0.0193065) | 31.7806 ± 0.0556133 (W 0.010967) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 80.163 ± 0.122812 (W 0.0298559) | 80.477 ± 0.0602847 (W 0.0375209) | 83.1824 ± 0.296761 (W 0.053752) | · | · |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.246592 ± 0.00174078 (W 0.00174111) | 0.516273 ± 0.0129805 (W 0.0102917) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.430466 ± 0.00510063 (W 0.00146299) | 0.408388 ± 0.0022228 (W 0.00531546) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.235023 ± 0.000716226 (W 0.00160485) | 0.516323 ± 0.018202 (W 0.00854418) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.425906 ± 0.00395035 (W 0.00205489) | 0.359309 ± 0.00567803 (W 0.00932203) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.891051 ± 0.00333908 (W 0.0017221) | 2.06195 ± 0.0541256 (W 0.0232687) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.78147 ± 0.00433484 (W 0.00135076) | 1.91994 ± 0.00294204 (W 0.0649728) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.96862 ± 0.00621794 (W 0.00183927) | 2.10374 ± 0.00712167 (W 0.0178302) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.7787 ± 0.00251973 (W 0.00450133) | 1.41063 ± 0.00993619 (W 0.019365) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.719417 ± 0.00146602 (W 0.00237317) | 1.30066 ± 0.00133949 (W 0.00116939) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.875322 ± 0.00763781 (W 0.0024705) | 1.74433 ± 0.0896736 (W 0.0048974) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 0.725997 ± 0.00497307 (W 0.00269574) | 1.34523 ± 0.000690869 (W 0.0025163) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.904531 ± 0.00883503 (W 0.00272593) | 1.25338 ± 0.00117757 (W 0.00210574) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.36909 ± 0.0137793 (W 0.00884896) | 6.12581 ± 0.0432014 (W 0.00674502) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.05075 ± 0.0212046 (W 0.00523418) | 9.85605 ± 0.00436899 (W 0.0171434) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.5032 ± 0.0204439 (W 0.00691443) | 6.19853 ± 0.0404363 (W 0.00406567) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.07319 ± 0.0237751 (W 0.0052892) | 5.64733 ± 0.0640877 (W 0.00926442) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.092117 ± 0.000519327 (W 0.000477985) | 0.32298 ± 0.0105209 (W 0.0506788) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.111957 ± 0.0008026 (W 0.000450642) | 0.209733 ± 0.0031245 (W 0.00532273) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.081027 ± 0.000657673 (W 0.000436692) | 0.32253 ± 0.0050964 (W 0.0465212) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.108467 ± 0.000259808 (W 0.00105148) | 0.184734 ± 0.00632743 (W 0.00491984) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.343409 ± 0.000710422 (W 0.00256279) | 0.95055 ± 0.0405371 (W 0.0928673) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.439846 ± 0.00159215 (W 0.00145828) | 0.667929 ± 0.0204418 (W 0.020531) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.331779 ± 0.000549473 (W 0.00209062) | 0.966619 ± 0.0674772 (W 0.048781) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.485745 ± 0.00125888 (W 0.00128551) | 0.589061 ± 0.00971179 (W 0.0111389) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00787 ± 5.50757e-05 (W 6.31284e-05) | 0.00813 ± 6.60328e-05 (W 0.000103843) | 0.00542 ± 1e-05 (W 2.10286e-05) | · | 🔴 colmat 1.45× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.007549 ± 5.25389e-05 (W 8.1708e-05) | 0.00767 ± 2e-05 (W 5.82512e-05) | 0.00538 ± 1.52753e-05 (W 2.40042e-05) | · | 🔴 colmat 1.40× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.020459 ± 9.07377e-05 (W 0.000121145) | 0.028159 ± 0.00262125 (W 0.000195832) | 0.019079 ± 0.000333672 (W 0.00103231) | 🔵 colmat 1.38× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n513/b1` | 0.01963 ± 8.13654e-05 (W 0.000136592) | 0.02179 ± 0.000341922 (W 0.00016387) | 0.018879 ± 0.000461823 (W 0.000145208) | 🔵 colmat 1.11× faster than `faer` | · | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.191024 ± 0.000641561 (W 0.00121677) | 0.505134 ± 0.0121021 (W 0.0106795) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.261101 ± 0.00175595 (W 0.00136139) | 0.371878 ± 0.00812008 (W 0.00776046) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.229842 ± 0.00147316 (W 0.00220991) | 0.513703 ± 0.00534307 (W 0.0124011) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.423617 ± 0.000436357 (W 0.00239233) | 0.341169 ± 0.00749849 (W 0.00622266) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.867172 ± 0.00482372 (W 0.00274597) | 2.03211 ± 0.0231781 (W 0.0322913) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.76103 ± 0.00707864 (W 0.00353575) | 1.687 ± 0.0229725 (W 0.046112) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.913011 ± 0.00407745 (W 0.00162488) | 2.02171 ± 0.0274193 (W 0.0249106) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.75471 ± 0.00535799 (W 0.00434597) | 1.32111 ± 0.00205611 (W 0.0143562) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.421587 ± 0.00146348 (W 0.00188826) | 1.48609 ± 0.00452089 (W 0.00911001) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.439917 ± 0.000629023 (W 0.00150422) | 1.54354 ± 0.00962679 (W 0.00589176) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.74426 ± 0.00716396 (W 0.00330207) | 6.05989 ± 0.0718545 (W 0.0532805) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.6815 ± 0.0129574 (W 0.00441548) | 5.76003 ± 0.0123338 (W 0.0352481) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.603981 ± 0.00261382 (W 0.00191746) | 1.67668 ± 0.00905917 (W 0.010489) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.926221 ± 0.00389492 (W 0.00254651) | 1.33119 ± 0.00713762 (W 0.00323591) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.63512 ± 0.00604248 (W 0.00199171) | 1.73911 ± 0.00514761 (W 0.0107454) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.94548 ± 0.00539055 (W 0.00530457) | 1.37399 ± 0.00267608 (W 0.00400597) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.90415 ± 0.00756509 (W 0.0056962) | 7.15654 ± 0.080431 (W 0.0261986) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 4.14118 ± 0.0241433 (W 0.00893225) | 5.00393 ± 0.00950788 (W 0.013634) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.81868 ± 0.00364169 (W 0.00475496) | 6.87586 ± 0.0202889 (W 0.0267785) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 4.10546 ± 0.00965459 (W 0.00728666) | 4.48144 ± 0.0189679 (W 0.00888719) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.62706 ± 0.00775505 (W 0.0106506) | 7.09347 ± 0.000853347 (W 0.00344479) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.62803 ± 0.00465537 (W 0.00563319) | 7.09369 ± 0.00468996 (W 0.0071518) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.69438 ± 0.00734192 (W 0.00538657) | 5.39834 ± 0.0449811 (W 0.00831859) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.68606 ± 0.00287077 (W 0.00439461) | 5.39992 ± 0.000219356 (W 0.0041733) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 11.4006 ± 0.038608 (W 0.00694419) | 28.9869 ± 0.417368 (W 0.028442) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 11.4022 ± 0.0132199 (W 0.0136743) | 28.3523 ± 0.0615555 (W 0.0286735) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.451 ± 0.0556597 (W 0.0101203) | 19.5025 ± 0.020402 (W 0.019903) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 11.393 ± 0.0181202 (W 0.0135779) | 19.5098 ± 0.0030857 (W 0.0409061) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.84447 ± 0.0100197 (W 0.00974285) | 8.69638 ± 0.00378761 (W 0.0109475) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.85496 ± 0.00534451 (W 0.00856777) | 8.68379 ± 0.0052124 (W 0.0097239) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.95171 ± 0.0319712 (W 0.0110088) | 6.38386 ± 0.0369722 (W 0.00593911) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.96391 ± 0.00877635 (W 0.00542475) | 6.41644 ± 0.0209632 (W 0.0126623) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.7204 ± 0.0372772 (W 0.0164275) | 35.0092 ± 0.498669 (W 0.0430157) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 20.6923 ± 0.00499605 (W 0.0179317) | 35.0715 ± 0.098856 (W 0.213712) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 20.8986 ± 0.0525016 (W 0.0135932) | 24.8634 ± 0.0370972 (W 0.0242899) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 20.9277 ± 0.0449347 (W 0.0248872) | 25.02 ± 0.0243253 (W 0.126171) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.40409 ± 0.00464054 (W 0.00271662) | 4.52257 ± 0.0708152 (W 0.00333911) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.42132 ± 0.0110151 (W 0.00383312) | 4.53502 ± 0.0586887 (W 0.00620435) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.43559 ± 0.0102635 (W 0.00429512) | 4.49862 ± 0.00613542 (W 0.00266191) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.44486 ± 0.00464856 (W 0.00288237) | 4.51196 ± 0.0253506 (W 0.00410134) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.25296 ± 0.0117924 (W 0.00613413) | 15.5266 ± 0.019567 (W 0.0222978) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 6.27753 ± 0.015628 (W 0.00615576) | 15.5974 ± 0.0798146 (W 0.0310218) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.51493 ± 0.0451561 (W 0.00505719) | 15.5894 ± 0.0110888 (W 0.0136059) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 6.49911 ± 0.0757561 (W 0.0112025) | 15.6308 ± 0.0272335 (W 0.0141732) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.166164 ± 0.000565084 (W 0.000934397) | 0.32674 ± 0.00378968 (W 0.0063409) | 0.221323 ± 0.000338349 (W 0.00202469) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.366378 ± 0.00475555 (W 0.00321824) | 0.402637 ± 0.00696273 (W 0.010184) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.175345 ± 0.000631348 (W 0.000997136) | 0.321929 ± 0.00318503 (W 0.0121535) | 0.223843 ± 0.000811148 (W 0.00177833) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.365928 ± 0.00350939 (W 0.00237658) | 0.354269 ± 0.0050309 (W 0.0109656) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.727947 ± 0.00172181 (W 0.0019038) | 1.24591 ± 0.00478942 (W 0.021606) | 0.888281 ± 0.00314377 (W 0.00302763) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.56885 ± 0.00705299 (W 0.00325859) | 1.86187 ± 0.0440805 (W 0.0452667) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.786605 ± 0.00083865 (W 0.0035456) | 1.2943 ± 0.0145369 (W 0.0298927) | 0.983969 ± 0.00161172 (W 0.0054467) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 1.57967 ± 0.00358908 (W 0.00290076) | 1.36916 ± 0.0167896 (W 0.0326898) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.654039 ± 0.00850733 (W 0.00393944) | 1.3001 ± 0.0022175 (W 0.00151123) | 9.0931 ± 0.0180622 (W 0.00413791) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 13.90× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.823683 ± 0.00668075 (W 0.00277496) | 1.73713 ± 0.00157065 (W 0.00497503) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.661339 ± 0.00640227 (W 0.00206868) | 1.33909 ± 0.00258968 (W 0.00161672) | 9.29849 ± 0.00996938 (W 0.00553857) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 14.06× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.833893 ± 0.00208537 (W 0.0025682) | 1.245 ± 0.110145 (W 0.0025674) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 3.25239 ± 0.00665943 (W 0.00698577) | 6.10915 ± 0.0343964 (W 0.0105524) | 73.704 ± 0.251149 (W 0.0309093) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 22.66× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.8183 ± 0.0111194 (W 0.00713088) | 9.78522 ± 0.0293841 (W 0.0157982) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.31388 ± 0.0145024 (W 0.0079433) | 6.20506 ± 0.0350484 (W 0.00481195) | 73.5786 ± 0.0927062 (W 0.0310708) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 22.20× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.85522 ± 0.0142216 (W 0.0063188) | 5.54727 ± 0.0184751 (W 0.00595284) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.088377 ± 0.000415592 (W 0.000343137) | 0.175644 ± 0.0102423 (W 0.0122984) | 0.090667 ± 0.00484542 (W 0.000565975) | 🔵 colmat 1.99× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.110647 ± 0.000490951 (W 0.000275839) | 0.206724 ± 0.0126958 (W 0.00550054) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.083348 ± 0.00101113 (W 0.00059566) | 0.166084 ± 0.00365472 (W 0.00544179) | 0.099617 ± 0.000556642 (W 0.0030326) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.108166 ± 0.000951236 (W 0.000653704) | 0.179724 ± 0.00136354 (W 0.00666387) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.346419 ± 0.00159381 (W 0.0017984) | 0.534783 ± 0.0104555 (W 0.020203) | 0.370308 ± 0.00121377 (W 0.00336218) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.433976 ± 0.00096451 (W 0.00140307) | 0.662719 ± 0.0180447 (W 0.0172704) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.341589 ± 0.00113315 (W 0.00108457) | 0.530763 ± 0.00654504 (W 0.0166452) | 0.393577 ± 0.0023921 (W 0.00217075) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.394518 ± 0.00163922 (W 0.00242287) | 0.580781 ± 0.0132406 (W 0.0194274) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00956 ± 0.000192632 (W 0.000147974) | 0.009329 ± 9.49052e-05 (W 6.95938e-05) | 0.00441 ± 1.52753e-05 (W 1.92354e-05) | · | 🔴 colmat 2.17× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00923 ± 7.14866e-05 (W 0.000158282) | 0.00825 ± 3.64737e-05 (W 5.54184e-05) | 0.00446 ± 1.0504e-05 (W 2.08614e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 2.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.026799 ± 0.000175784 (W 0.000310796) | 0.032679 ± 0.00124589 (W 0.000210395) | 0.019119 ± 6.15386e-05 (W 0.00039406) | 🔵 colmat 1.22× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.025609 ± 0.000150622 (W 0.000271632) | 0.026009 ± 0.000465575 (W 0.000244428) | 0.017769 ± 0.000415492 (W 0.000110717) | · | 🔴 colmat 1.44× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.164865 ± 0.000925041 (W 0.00106051) | 0.298091 ± 0.00240552 (W 0.00498384) | 0.184104 ± 0.00191635 (W 0.00224812) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.202673 ± 0.000534834 (W 0.000917783) | 0.359968 ± 0.00406293 (W 0.00965582) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.169934 ± 0.000994978 (W 0.00226959) | 0.30973 ± 0.00788684 (W 0.00603391) | 0.191474 ± 0.00169885 (W 0.00148613) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.366268 ± 0.000823428 (W 0.00256699) | 0.339819 ± 0.00559289 (W 0.00587637) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.709468 ± 0.00209219 (W 0.00282884) | 1.15922 ± 0.0136811 (W 0.027623) | 0.669309 ± 0.00717802 (W 0.0035355) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.54204 ± 0.0067999 (W 0.00533585) | 1.6243 ± 0.0173888 (W 0.0353151) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.744076 ± 0.00199554 (W 0.00235426) | 1.21559 ± 0.0133409 (W 0.0246251) | 0.759406 ± 0.00598234 (W 0.00199468) | 🔵 colmat 1.63× faster than `faer` | · |  |
| `solve/n513/b1 [api-inclusive]` | 1.52527 ± 0.00780207 (W 0.00473138) | 1.3024 ± 0.0171773 (W 0.0151641) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.371708 ± 0.00100621 (W 0.00171757) | 0.808184 ± 0.00644121 (W 0.00293533) | 0.649869 ± 0.00290129 (W 0.00216244) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.379508 ± 0.00074272 (W 0.00139583) | 0.826654 ± 0.00583504 (W 0.00394774) | 0.687208 ± 0.00614723 (W 0.00401999) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 1.57589 ± 0.00563738 (W 0.00460992) | 2.48515 ± 0.0118828 (W 0.0137641) | 2.81638 ± 0.0148664 (W 0.0115685) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 1.49839 ± 0.00444209 (W 0.00272749) | 2.31201 ± 0.000989212 (W 0.00448283) | 2.88428 ± 0.0129405 (W 0.0120284) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.550983 ± 0.000862071 (W 0.00188031) | 0.985558 ± 0.00611943 (W 0.00791025) | 1.24506 ± 0.00223265 (W 0.0104447) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.865902 ± 0.00319823 (W 0.00427641) | 1.2932 ± 0.00524634 (W 0.0053783) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.567442 ± 0.000882398 (W 0.0035651) | 1.01828 ± 0.00930752 (W 0.00466422) | 1.32366 ± 0.00659914 (W 0.0119131) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 0.883652 ± 0.00539818 (W 0.00250731) | 1.34558 ± 0.00816955 (W 0.00717525) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.67156 ± 0.0127333 (W 0.00393253) | 3.57332 ± 0.0156517 (W 0.0103963) | 5.13046 ± 0.0112637 (W 0.0218324) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.93293 ± 0.0107106 (W 0.0125582) | 4.89797 ± 0.0196263 (W 0.0252466) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.65856 ± 0.00899792 (W 0.00318786) | 3.45153 ± 0.0119718 (W 0.0118831) | 5.306 ± 0.00305961 (W 0.0101737) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.88238 ± 0.00464444 (W 0.00763638) | 4.37955 ± 0.182368 (W 0.0105324) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.6124 ± 0.00219529 (W 0.00743713) | 7.10618 ± 0.0215991 (W 0.0047053) | 3.37913 ± 0.0144002 (W 0.00483111) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.61192 ± 0.00322675 (W 0.00441531) | 7.11312 ± 0.00177523 (W 0.00357004) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.70712 ± 0.00880629 (W 0.00519136) | 5.35433 ± 0.0240822 (W 0.00950595) | 3.45286 ± 0.00989879 (W 0.00322495) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.70643 ± 0.0157401 (W 0.00374065) | 5.39112 ± 0.0479887 (W 0.00449566) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 11.284 ± 0.0178952 (W 0.0112871) | 28.6115 ± 0.271794 (W 0.0402041) | 21.5625 ± 0.031756 (W 0.00941304) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 11.3046 ± 0.0187442 (W 0.0221) | 28.4208 ± 0.483869 (W 0.12572) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.3746 ± 0.0311705 (W 0.0123977) | 19.4452 ± 0.0348555 (W 0.0228851) | 21.6772 ± 0.0545009 (W 0.0180635) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 11.3789 ± 0.0226618 (W 0.0170708) | 19.467 ± 0.0298028 (W 0.0206314) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.83635 ± 0.0079266 (W 0.00946899) | 8.73491 ± 0.0192498 (W 0.00878557) | 5.89944 ± 0.054379 (W 0.0125804) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.84912 ± 0.00987389 (W 0.0067272) | 8.74381 ± 0.0231459 (W 0.0264546) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.94168 ± 0.011268 (W 0.00692512) | 6.43388 ± 0.00743268 (W 0.00684773) | 6.04505 ± 0.0306201 (W 0.00791212) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.94861 ± 0.00698128 (W 0.010696) | 6.45071 ± 0.00807665 (W 0.00938145) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.6795 ± 0.040889 (W 0.0243053) | 35.7573 ± 0.506705 (W 0.036581) | 31.1604 ± 0.0697206 (W 0.0278624) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 20.669 ± 0.0231851 (W 0.0117674) | 35.0342 ± 0.383206 (W 0.176678) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 20.8152 ± 0.0250895 (W 0.0199125) | 24.7633 ± 0.0174134 (W 0.028634) | 31.406 ± 0.360323 (W 0.0987241) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 20.8746 ± 0.0102933 (W 0.0138888) | 24.9753 ± 0.0240048 (W 0.149798) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.42251 ± 0.00932796 (W 0.00302024) | 4.51841 ± 0.00120985 (W 0.00935895) | 3.79352 ± 0.0124664 (W 0.00936655) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.4242 ± 0.0107734 (W 0.00341584) | 4.53348 ± 0.0336361 (W 0.00832412) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.44356 ± 0.0054786 (W 0.00243731) | 4.48751 ± 0.00887075 (W 0.0100823) | 3.85098 ± 0.00727408 (W 0.0126574) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.4481 ± 0.00133076 (W 0.00272075) | 4.50744 ± 0.0112063 (W 0.00434037) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.26576 ± 0.020425 (W 0.00772061) | 15.497 ± 0.0521874 (W 0.0123108) | 16.507 ± 0.142024 (W 0.023112) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 6.33084 ± 0.0536533 (W 0.00588116) | 15.6113 ± 0.00896854 (W 0.0166203) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.37837 ± 0.00819174 (W 0.0123522) | 15.5528 ± 0.0292203 (W 0.0178981) | 16.3367 ± 0.0363025 (W 0.0381224) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 6.38366 ± 0.00325614 (W 0.0127204) | 15.6688 ± 0.0342935 (W 0.0184009) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.474375 ± 0.000628649 (W 0.00213033) | 0.736697 ± 0.00993005 (W 0.0094078) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.884892 ± 0.00591697 (W 0.00326978) | 0.780065 ± 0.00102504 (W 0.0103444) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.491834 ± 0.00188918 (W 0.00233855) | 0.744705 ± 0.00656367 (W 0.0136945) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.886021 ± 0.00666289 (W 0.00267472) | 0.706427 ± 0.012536 (W 0.0118633) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 2.10639 ± 0.00451272 (W 0.00776286) | 3.13848 ± 0.0151682 (W 0.0441985) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.74908 ± 0.0141693 (W 0.00469067) | 3.28121 ± 0.0328371 (W 0.0544995) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.20577 ± 0.00362431 (W 0.0045177) | 3.21934 ± 0.018657 (W 0.0478694) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.78767 ± 0.0208697 (W 0.00585485) | 3.0331 ± 0.0402481 (W 0.0701727) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.15664 ± 0.00348651 (W 0.00212335) | 2.77929 ± 0.0255782 (W 0.00174519) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.54931 ± 0.00782679 (W 0.00271137) | 3.8294 ± 0.0039382 (W 0.00655028) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.20381 ± 0.012456 (W 0.00194811) | 2.88356 ± 0.0133732 (W 0.00274783) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.59038 ± 0.000499621 (W 0.00275918) | 2.89845 ± 0.00865719 (W 0.00257645) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.70911 ± 0.0189478 (W 0.0231949) | 12.2779 ± 0.0444101 (W 0.00761371) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 8.19774 ± 0.0210029 (W 0.0155488) | 16.3469 ± 0.0453545 (W 0.0174363) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.81526 ± 0.0265901 (W 0.0109527) | 12.3826 ± 0.0203232 (W 0.0074568) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.28728 ± 0.0357429 (W 0.0166284) | 12.1529 ± 0.0684127 (W 0.0101797) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.236042 ± 0.000665833 (W 0.000944703) | 0.981639 ± 0.00413719 (W 0.0102557) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.274881 ± 0.00103684 (W 0.00107366) | 0.417247 ± 0.00284436 (W 0.00405441) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.215083 ± 0.000840417 (W 0.00116953) | 1.00531 ± 0.00655531 (W 0.0657266) | - | 🔵 colmat 4.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.249792 ± 0.00060575 (W 0.00144769) | 0.384078 ± 0.00316631 (W 0.00747967) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.95569 ± 0.00437703 (W 0.00291444) | 2.68511 ± 0.0603649 (W 0.047258) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 1.2152 ± 0.0129634 (W 0.00614993) | 1.44066 ± 0.00646663 (W 0.0802843) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.924041 ± 0.000890962 (W 0.00213297) | 2.72051 ± 0.0728115 (W 0.0736831) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.35862 ± 0.0063737 (W 0.0142402) | 1.33861 ± 0.0144389 (W 0.0467432) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.014039 ± 0.000216002 (W 0.000164138) | 0.01561 ± 1.00167e-05 (W 7.20784e-05) | 0.012619 ± 8.14453e-05 (W 7.98643e-05) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01316 ± 0.000170471 (W 6.91903e-05) | 0.01545 ± 0.000139141 (W 7.78222e-05) | 0.0123 ± 8.56757e-05 (W 4.79927e-05) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.036688 ± 0.000116991 (W 0.000172303) | 0.059748 ± 0.000683847 (W 0.00118877) | 0.043179 ± 0.000351141 (W 6.49323e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `triangular_solve/n513/b1` | 0.035269 ± 0.000230804 (W 0.000196901) | 0.041069 ± 0.000456892 (W 0.000231468) | 0.047319 ± 0.0012108 (W 0.000873118) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.411527 ± 0.00165432 (W 0.00270742) | 0.726136 ± 0.0096864 (W 0.0103971) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.879053 ± 0.0050521 (W 0.00348757) | 0.706168 ± 0.00901347 (W 0.00948891) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.483214 ± 0.00130465 (W 0.0017145) | 0.734147 ± 0.00468316 (W 0.0147131) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.888782 ± 0.00147445 (W 0.00263344) | 0.708208 ± 0.00625851 (W 0.00766104) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 2.07121 ± 0.00551492 (W 0.00536467) | 3.20651 ± 0.00489262 (W 0.0586615) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.6759 ± 0.0192629 (W 0.00902728) | 3.18978 ± 0.0570278 (W 0.0589847) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 2.1468 ± 0.00522282 (W 0.00315685) | 3.17645 ± 0.0244158 (W 0.0383727) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.75696 ± 0.00771911 (W 0.00699089) | 3.0983 ± 0.0632051 (W 0.0588534) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.880012 ± 0.00290326 (W 0.00364173) | 2.01486 ± 0.0106685 (W 0.00538345) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.909061 ± 0.00221056 (W 0.00182471) | 2.06636 ± 0.00183641 (W 0.00305152) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 4.13806 ± 0.0217353 (W 0.0069841) | 8.41274 ± 0.0427879 (W 0.0332321) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 4.00853 ± 0.00971183 (W 0.00660057) | 8.81478 ± 0.0384414 (W 0.0273783) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.44773 ± 0.00332542 (W 0.00344789) | 2.63486 ± 0.0123564 (W 0.00785617) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 2.09503 ± 0.00637442 (W 0.00693147) | 2.70199 ± 0.00376196 (W 0.00840938) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.50666 ± 0.0189586 (W 0.00397446) | 2.70055 ± 0.00359957 (W 0.00572233) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 2.16633 ± 0.0189866 (W 0.00545361) | 2.7351 ± 0.00689853 (W 0.00724822) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 7.98654 ± 0.00440282 (W 0.0112864) | 12.2062 ± 0.0280859 (W 0.0356944) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 10.4268 ± 0.0423768 (W 0.0114326) | 11.7695 ± 0.00859668 (W 0.0348228) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 7.96244 ± 0.0101132 (W 0.00756388) | 12.8031 ± 0.0281766 (W 0.0458958) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 10.3967 ± 0.0282925 (W 0.0124508) | 11.7496 ± 0.0374121 (W 0.0243446) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.06399 ± 0.00427448 (W 0.0077962) | 10.8658 ± 0.11088 (W 0.0645385) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 4.07948 ± 0.00514492 (W 0.00810474) | 10.9114 ± 0.0976804 (W 0.053024) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.19544 ± 0.0061333 (W 0.00486342) | 8.34392 ± 0.0708295 (W 0.064225) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 4.19556 ± 0.00199432 (W 0.00782394) | 8.4448 ± 0.104364 (W 0.0526885) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 21.0887 ± 0.0306955 (W 0.022965) | 38.5075 ± 0.123886 (W 0.0946767) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 21.0577 ± 0.0545549 (W 0.0217875) | 37.9389 ± 0.1962 (W 0.121099) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.3621 ± 0.0734328 (W 0.0175938) | 30.1576 ± 0.10662 (W 0.0712454) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 21.287 ± 0.0770608 (W 0.0135797) | 30.192 ± 0.0717688 (W 0.0567685) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.24499 ± 0.0165382 (W 0.00685353) | 13.3794 ± 0.0302495 (W 0.0909991) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 7.25969 ± 0.0071152 (W 0.00687181) | 13.4194 ± 0.0859372 (W 0.0554213) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.40019 ± 0.0139993 (W 0.00963231) | 10.1549 ± 0.169562 (W 0.0739324) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 7.42625 ± 0.0130447 (W 0.0115582) | 10.1943 ± 0.104555 (W 0.0284929) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 36.9557 ± 0.0987467 (W 0.0321062) | 51.5404 ± 0.311526 (W 0.0762432) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 37.0999 ± 0.042266 (W 0.0258354) | 51.0113 ± 0.345946 (W 0.0727731) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 37.4053 ± 0.0379629 (W 0.0285785) | 42.0566 ± 0.134673 (W 0.076035) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 37.5113 ± 0.054753 (W 0.0313874) | 42.2355 ± 0.141476 (W 0.178253) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.37961 ± 0.0174611 (W 0.00191004) | 7.03876 ± 0.0344717 (W 0.00958922) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 2.38453 ± 0.0142911 (W 0.00380627) | 7.03256 ± 0.0186301 (W 0.0136335) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.42362 ± 0.0035325 (W 0.00591756) | 7.0057 ± 0.00916616 (W 0.00749279) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 2.44449 ± 0.0181013 (W 0.00607934) | 7.03766 ± 0.0141717 (W 0.0181125) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 13.3723 ± 0.0228159 (W 0.01433) | 25.8625 ± 0.0259349 (W 0.0181342) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 13.4124 ± 0.0204282 (W 0.0125728) | 26.0446 ± 0.0667762 (W 0.103441) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 13.4174 ± 0.0320923 (W 0.0197252) | 25.9752 ± 0.0393165 (W 0.0155097) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 13.5261 ± 0.0672126 (W 0.0485894) | 26.071 ± 0.0493062 (W 0.148684) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.404157 ± 0.00247132 (W 0.00254321) | 0.6253 ± 0.00192952 (W 0.0110004) | 0.31362 ± 0.0001 (W 0.00135642) | 🔵 colmat 1.55× faster than `faer` | 🔴 colmat 1.29× slower than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.823134 ± 0.0025064 (W 0.00292873) | 0.781325 ± 0.00738106 (W 0.0111666) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.419377 ± 0.000364441 (W 0.00146175) | 0.6362 ± 0.00925033 (W 0.0149752) | 0.31844 ± 0.00203962 (W 0.00225005) | 🔵 colmat 1.52× faster than `faer` | 🔴 colmat 1.32× slower than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.830713 ± 0.00811677 (W 0.00252532) | 0.704338 ± 0.00421762 (W 0.0109189) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.91786 ± 0.00652269 (W 0.00537106) | 2.81965 ± 0.0161669 (W 0.0660741) | 1.80539 ± 0.0111852 (W 0.00298218) | 🔵 colmat 1.47× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 3.46766 ± 0.0133077 (W 0.0113807) | 3.25636 ± 0.029315 (W 0.0143357) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.9962 ± 0.00512262 (W 0.00323727) | 2.82413 ± 0.0358638 (W 0.0433649) | 1.86299 ± 0.0333104 (W 0.00158322) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 3.53067 ± 0.0062009 (W 0.00584205) | 3.08241 ± 0.041509 (W 0.0448537) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.08861 ± 0.00782341 (W 0.00220961) | 2.77523 ± 0.0188306 (W 0.0015791) | 114.604 ± 0.236044 (W 0.042237) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 105.28× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.48568 ± 0.00281941 (W 0.00426518) | 3.83732 ± 0.0274845 (W 0.00957004) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.10459 ± 0.00421947 (W 0.00358739) | 2.87626 ± 0.0156482 (W 0.00199973) | 117.394 ± 0.329503 (W 0.0588654) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 106.28× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.50899 ± 0.0160155 (W 0.00333502) | 2.87736 ± 0.0138482 (W 0.00342786) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.55785 ± 0.029465 (W 0.0162847) | 12.2525 ± 0.0399226 (W 0.00929293) | 921.859 ± 0.161476 (W 0.260917) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 140.57× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 7.88327 ± 0.0686115 (W 0.0140079) | 16.3457 ± 0.00552017 (W 0.0120662) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.58152 ± 0.0343107 (W 0.017701) | 12.3888 ± 0.0338077 (W 0.0115931) | 931.29 ± 3.39223 (W 0.233036) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 141.50× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 7.98825 ± 0.013705 (W 0.0107783) | 12.1341 ± 0.0143764 (W 0.012391) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.233822 ± 0.00188183 (W 0.000805581) | 0.353418 ± 0.0005495 (W 0.00310885) | 0.368459 ± 0.00208653 (W 0.00335211) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.275452 ± 0.00220632 (W 0.00155015) | 0.421007 ± 0.00156886 (W 0.00475837) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.214043 ± 0.000625007 (W 0.00144308) | 0.337759 ± 0.00350859 (W 0.00367501) | 0.410817 ± 0.00227847 (W 0.00221795) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.250912 ± 0.000765593 (W 0.00147674) | 0.391637 ± 0.00270308 (W 0.00644664) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.9411 ± 0.00316332 (W 0.00114769) | 1.26795 ± 0.00256841 (W 0.044813) | 1.20797 ± 0.00295955 (W 0.0111941) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 1.10191 ± 0.0112266 (W 0.00254535) | 1.46241 ± 0.0666564 (W 0.0735467) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.924509 ± 0.00300156 (W 0.00188906) | 1.22255 ± 0.0398567 (W 0.0527776) | 1.25987 ± 0.00371943 (W 0.00541955) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.23271 ± 0.00169175 (W 0.00348477) | 1.37752 ± 0.0655072 (W 0.0563574) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.015029 ± 4.74377e-05 (W 0.00020944) | 0.01652 ± 0.0005251 (W 0.000107118) | 0.01266 ± 6.02771e-05 (W 0.000108509) | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.61 of the difference) | 🔴 colmat 1.19× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.014609 ± 0.000111132 (W 0.000152968) | 0.017219 ± 0.0006644 (W 9.7925e-05) | 0.01247 ± 9.07377e-05 (W 3.95133e-05) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.041348 ± 0.000109911 (W 0.000281622) | 0.061768 ± 0.00103645 (W 0.000209404) | 0.047538 ± 4.16333e-05 (W 0.000264827) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `triangular_solve/n513/b1` | 0.040158 ± 0.00021422 (W 0.000495188) | 0.046748 ± 0.000951856 (W 0.000479117) | 0.048138 ± 0.000471721 (W 0.00102104) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.392817 ± 0.00197224 (W 0.00162907) | 0.61335 ± 0.00634115 (W 0.0108321) | 0.289831 ± 0.0011809 (W 0.00194938) | 🔵 colmat 1.56× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.809412 ± 0.00233695 (W 0.00292977) | 0.703547 ± 0.00864067 (W 0.00944305) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.408976 ± 0.000959 (W 0.00572205) | 0.63771 ± 0.00293431 (W 0.0120787) | 0.30702 ± 0.00151218 (W 0.00146643) | 🔵 colmat 1.56× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.821914 ± 0.00814051 (W 0.0028787) | 0.702648 ± 0.00659443 (W 0.012202) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.88817 ± 0.0028382 (W 0.00395424) | 2.8381 ± 0.0114057 (W 0.0576658) | 1.74004 ± 0.00455457 (W 0.00271642) | 🔵 colmat 1.50× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 3.39676 ± 0.0241019 (W 0.00696183) | 3.10499 ± 0.0134015 (W 0.0386803) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.93535 ± 0.00215533 (W 0.00355718) | 2.79351 ± 0.00990218 (W 0.0710278) | 1.78568 ± 0.0321761 (W 0.00415585) | 🔵 colmat 1.44× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `solve/n513/b1 [api-inclusive]` | 3.4977 ± 0.0160081 (W 0.00670471) | 3.05747 ± 0.020884 (W 0.0522135) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.819084 ± 0.00259481 (W 0.0018976) | 1.42965 ± 0.00387838 (W 0.00396714) | 1.40898 ± 0.00714163 (W 0.00606206) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.839623 ± 0.00074617 (W 0.00252901) | 1.45585 ± 0.00554024 (W 0.00410293) | 1.39462 ± 0.00740696 (W 0.0132647) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 3.96699 ± 0.0059207 (W 0.00442375) | 5.15418 ± 0.00768629 (W 0.00934509) | 5.65147 ± 0.0167354 (W 0.0195587) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 3.81512 ± 0.014178 (W 0.00371292) | 5.06264 ± 0.0377867 (W 0.0154232) | 5.70885 ± 0.00738068 (W 0.0131606) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.38348 ± 0.00677683 (W 0.0100092) | 2.01492 ± 0.00393447 (W 0.00306989) | 2.46462 ± 0.00841978 (W 0.00466216) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 2.02798 ± 0.0104495 (W 0.00494147) | 2.67826 ± 0.00820238 (W 0.00744349) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.42443 ± 0.00090598 (W 0.00357827) | 2.05013 ± 0.00510946 (W 0.002695) | 2.47766 ± 0.00556916 (W 0.0109945) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 2.10029 ± 0.00264442 (W 0.00676463) | 2.72384 ± 0.00828729 (W 0.00689925) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 7.75321 ± 0.00367503 (W 0.00729105) | 8.96498 ± 0.0219752 (W 0.0108095) | 10.9439 ± 0.048858 (W 0.0259472) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 10.1679 ± 0.0315808 (W 0.00678217) | 11.6135 ± 0.0589494 (W 0.0253095) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 7.71099 ± 0.00641088 (W 0.00867952) | 8.99785 ± 0.00866289 (W 0.0134048) | 11.2059 ± 0.0489767 (W 0.0167834) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 10.1221 ± 0.00947615 (W 0.0200866) | 11.5648 ± 0.446719 (W 0.0258405) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.08218 ± 0.0116667 (W 0.00450388) | 10.8959 ± 0.0755634 (W 0.0672498) | 4.54994 ± 0.0444629 (W 0.00692322) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 4.08506 ± 0.018742 (W 0.007864) | 10.8823 ± 0.0437139 (W 0.0600931) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.20253 ± 0.00297922 (W 0.0069136) | 8.50571 ± 0.113889 (W 0.0461521) | 4.58763 ± 0.0665892 (W 0.00473518) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 4.20719 ± 0.00221452 (W 0.00607973) | 8.48665 ± 0.138631 (W 0.0468423) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 21.0276 ± 0.0565935 (W 0.0108658) | 38.3385 ± 0.30298 (W 0.0946892) | 21.583 ± 0.00562976 (W 0.0202632) | 🔵 colmat 1.82× faster than `faer` | · |  |
| `svd_values/n511/b1 [api-inclusive]` | 21.0258 ± 0.0260208 (W 0.0253773) | 38.0085 ± 0.0732953 (W 0.0945262) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.3389 ± 0.0352373 (W 0.0286567) | 30.0786 ± 0.0828284 (W 0.0681035) | 21.9727 ± 0.0724032 (W 0.0208845) | 🔵 colmat 1.41× faster than `faer` | · |  |
| `svd_values/n513/b1 [api-inclusive]` | 21.2921 ± 0.0997499 (W 0.0226063) | 30.16 ± 0.0691221 (W 0.10839) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.2407 ± 0.00979196 (W 0.0131656) | 13.3776 ± 0.0375028 (W 0.0432957) | 8.39613 ± 0.0163486 (W 0.0090877) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 7.27232 ± 0.00550452 (W 0.011501) | 13.4608 ± 0.0196627 (W 0.064817) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.44443 ± 0.00679316 (W 0.00705917) | 10.4283 ± 0.052736 (W 0.083213) | 8.61802 ± 0.0334207 (W 0.0124858) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 7.47343 ± 0.00688715 (W 0.0106836) | 10.1936 ± 0.0176948 (W 0.0241325) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 36.8798 ± 0.0215031 (W 0.0326238) | 51.2705 ± 0.090176 (W 0.130527) | 39.2271 ± 0.294098 (W 0.0282692) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 36.9741 ± 0.0398276 (W 0.0408312) | 51.3369 ± 0.402178 (W 0.369079) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 37.3153 ± 0.0845216 (W 0.035972) | 41.7682 ± 0.0860793 (W 0.090295) | 39.9107 ± 0.210138 (W 0.106593) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 37.4687 ± 0.0673335 (W 0.031075) | 42.0497 ± 0.0659217 (W 0.141465) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.38827 ± 0.00844802 (W 0.00660877) | 7.01648 ± 0.0186574 (W 0.0136963) | 10.5626 ± 0.0166141 (W 0.00645751) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 4.42× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.39311 ± 0.00327509 (W 0.00478144) | 7.0065 ± 0.0238722 (W 0.00747137) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.43366 ± 0.00819571 (W 0.00911577) | 7.00728 ± 0.00789564 (W 0.0140429) | 10.4646 ± 0.0476818 (W 0.00660276) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 4.30× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.43066 ± 0.0117187 (W 0.00370149) | 7.02579 ± 0.00679832 (W 0.00805511) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 13.2515 ± 0.0257226 (W 0.00995436) | 25.7282 ± 0.0512373 (W 0.015287) | 71.0465 ± 0.826768 (W 0.140604) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 5.36× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 13.3096 ± 0.0336039 (W 0.0121185) | 25.8823 ± 0.036068 (W 0.224524) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 13.2822 ± 0.0361256 (W 0.00984029) | 25.9347 ± 0.0275115 (W 0.0200384) | 69.8626 ± 0.574106 (W 0.301868) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 5.26× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 13.4599 ± 0.0412082 (W 0.0249065) | 26.0316 ± 0.0340036 (W 0.171603) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-large-aocl-t4-c --regimes linalg-boundary,gemm-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T144221Z-p276.2-large-aocl-t4-c/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2957320.473 kHz, median 2969314.5 kHz; max 45.875 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 3487 sample(s))  **WARNING: run0-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (73 sample(s) across 6 cell(s); recorded; run kept).**
</details>

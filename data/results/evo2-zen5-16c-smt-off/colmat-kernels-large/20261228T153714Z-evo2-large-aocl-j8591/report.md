# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T16:33:26.800494Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.93%, worst 299.31% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 85 of 1020 engine cells exceed 5% and carry `!`; median within-process relative SD 0.36%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.00017 ± 0.00842698 (W 0.0184809) | 32.7309 ± 0.271056 (W 0.553033) | - | 🔵 colmat 10.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 7.52206 ± 0.240871 (W 0.0240412) | 14.8813 ± 0.168333 (W 0.0852572) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.41817 ± 0.0522658 (W 0.0208143) | 75.8103 ± 0.547593 (W 0.705841) | - | 🔵 colmat 9.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 19.4395 ± 0.411535 (W 0.153877) | 34.7996 ± 0.0567379 (W 0.0897934) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.248752 ± 0.00195321 (W 0.00177279) | 0.559402 ± 0.0145067 (W 0.0120844) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.419627 ± 0.000147886 (W 0.00199159) | 0.400108 ± 0.0159542 (W 0.00189568) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.210013 ± 0.000847294 (W 0.00180534) | 0.570082 ± 0.0214296 (W 0.0209521) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.427856 ± 0.0066394 (W 0.00342477) | 0.364248 ± 0.00202819 (W 0.0207757) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.697048 ± 0.00118898 (W 0.0015486) | 2.15366 ± 0.0479893 (W 0.0540031) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.65472 ± 0.0204264 (W 0.00544761) | 1.89545 ± 0.0232799 (W 0.0671902) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.737516 ± 0.00523657 (W 0.00423403) | 2.18851 ± 0.0122611 (W 0.050959) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.64723 ± 0.0164178 (W 0.00826283) | 1.42716 ± 0.0332159 (W 0.0288564) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 12.2199 ± 0.0863559 (W 0.0330584) | 42.8211 ± 0.823031 (W 0.0414577) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 16.3916 ± 0.496361 (W 0.0221067) | 42.0398 ± 0.446659 (W 0.0736422) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 41.5385 ± 0.252454 (W 0.0750749) | 103.855 ± 0.352939 (W 0.375906) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 48.1069 ± 0.195644 (W 0.315886) | 101.705 ± 0.306263 (W 0.114421) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.778025 ± 0.00379569 (W 0.00156268) | 1.3136 ± 0.00366968 (W 0.00289513) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.971719 ± 0.00361775 (W 0.00306977) | 1.76137 ± 0.00241634 (W 0.00916335) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.798454 ± 0.00505625 (W 0.00251725) | 1.33345 ± 0.00440535 (W 0.00376911) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.00264 ± 0.00382997 (W 0.00361755) | 1.26455 ± 0.00305923 (W 0.00411694) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 2.68285 ± 0.00659636 (W 0.00754558) | 5.49195 ± 0.0177312 (W 0.00472574) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.46571 ± 0.00795378 (W 0.00866252) | 9.31801 ± 0.0808466 (W 0.0143089) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 2.69049 ± 0.00780209 (W 0.00726218) | 5.51736 ± 0.0325913 (W 0.0112229) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.50588 ± 0.00272444 (W 0.0132782) | 5.01583 ± 0.0168861 (W 0.00911776) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.24307 ± 0.0270825 (W 0.00185313) | 3.38408 ± 0.0162565 (W 0.0420499) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.18525 ± 0.0190481 (W 0.0276486) | 5.93417 ± 0.0897394 (W 0.0208976) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.27531 ± 0.0213364 (W 0.00672595) | 6.70574 ± 0.098902 (W 0.0886512) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 6.20991 ± 0.264429 (W 0.0388823) | 13.9224 ± 0.0741239 (W 0.0498003) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.090777 ± 0.000635531 (W 0.000490408) | 0.293711 ± 0.000770059 (W 0.0163762) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.110406 ± 0.00110549 (W 0.000758515) | 0.196624 ± 0.00210053 (W 0.014297) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083628 ± 0.000337817 (W 0.000339053) | 0.30612 ± 0.00184267 (W 0.0215195) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.105977 ± 0.00137376 (W 0.0011426) | 0.183865 ± 0.0188116 (W 0.0198352) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.281891 ± 0.00701077 (W 0.00119213) | 0.808634 ± 0.0169806 (W 0.0176549) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.381518 ± 0.00123627 (W 0.00160078) | 0.670199 ± 0.0328552 (W 0.0220132) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.270641 ± 0.000727461 (W 0.00183426) | 0.835323 ± 0.0149269 (W 0.0280274) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.437326 ± 0.00901754 (W 0.0015838) | 0.559182 ± 0.00899964 (W 0.0282609) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.054609 ± 0.000714556 (W 0.000331901) | 0.056629 ± 0.00387579 (W 0.000444106) | 0.066658 ± 0.000272213 (W 0.000343001) | · | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.100727 ± 0.00950734 (W 0.00121686) | 0.106107 ± 0.00848799 (W 0.0077575) | 0.141175 ± 0.000197553 (W 0.00124436) | · | 🔵 colmat 1.40× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00796 ± 4.3589e-05 (W 5.57064e-05) | 0.00763 ± 4.93288e-05 (W 3.21294e-05) | 0.00541 ± 2.51661e-05 (W 2.53417e-05) | · | 🔴 colmat 1.47× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00851 ± 7.23418e-05 (W 0.0001073) | 0.008389 ± 3.05014e-05 (W 6.50477e-05) | 0.00542 ± 5.7735e-06 (W 2.03273e-05) | · | 🔴 colmat 1.57× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.021079 ± 0.00165757 (W 0.000210977) | 0.026639 ± 0.00232871 (W 0.000136858) | 0.01867 ± 0.000135242 (W 0.000125504) | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.76 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n513/b1` | 0.019939 ± 0.00100957 (W 0.000117644) | 0.019449 ± 3.60555e-05 (W 0.00012822) | 0.01911 ± 0.000270617 (W 0.000193146) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.83055 ± 0.00552433 (W 0.00770773) | 25.7852 ± 0.263108 (W 0.25038) | - | 🔵 colmat 9.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 4.69183 ± 0.0828636 (W 0.0248902) | 14.4839 ± 0.349398 (W 0.0858593) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 8.35144 ± 0.0210793 (W 0.0519092) | 64.9037 ± 0.394242 (W 0.672676) | - | 🔵 colmat 7.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 13.0606 ± 0.0759739 (W 0.0855883) | 33.8667 ± 0.161927 (W 0.0603641) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.196283 ± 0.00139453 (W 0.00151496) | 0.538713 ± 0.0114816 (W 0.0172165) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.258631 ± 0.00782823 (W 0.00180609) | 0.355099 ± 0.0159321 (W 0.0148675) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.206013 ± 0.000603517 (W 0.00202876) | 0.523522 ± 0.0208151 (W 0.0146986) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.432947 ± 0.00532817 (W 0.000967721) | 0.373528 ± 0.00686882 (W 0.0169909) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.664309 ± 0.00261862 (W 0.00238256) | 2.12115 ± 0.0536225 (W 0.0574841) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.63975 ± 0.00163562 (W 0.00467858) | 1.66014 ± 0.0158468 (W 0.0516013) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.723147 ± 0.00421848 (W 0.00276959) | 2.15403 ± 0.019149 (W 0.035468) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.62669 ± 0.00346551 (W 0.0078818) | 1.34199 ± 0.00281932 (W 0.0603921) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.78186 ± 0.0261836 (W 0.00567209) | 53.5441 ± 0.989522 (W 0.161545) | - | 🔵 colmat 11.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 13.7845 ± 0.0623901 (W 0.033259) | 120.462 ± 0.646116 (W 0.377111) | - | 🔵 colmat 8.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.419287 ± 0.00100486 (W 0.00157053) | 1.66621 ± 0.0116145 (W 0.011985) | - | 🔵 colmat 3.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.439006 ± 0.0017512 (W 0.00164383) | 1.72199 ± 0.0113603 (W 0.00744073) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.2393 ± 0.00043163 (W 0.00241322) | 6.24017 ± 0.0471707 (W 0.0288843) | - | 🔵 colmat 5.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.37347 ± 0.00490192 (W 0.00547691) | 5.84812 ± 0.0306231 (W 0.0283454) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 10.3379 ± 0.0304581 (W 0.0110253) | 58.3085 ± 0.284026 (W 0.146945) | - | 🔵 colmat 5.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 15.5392 ± 0.0478606 (W 0.0300298) | 27.5662 ± 0.698344 (W 1.3601) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 33.9156 ± 0.755504 (W 0.0819877) | 144.71 ± 0.855819 (W 1.1118) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 43.2394 ± 0.730264 (W 0.104236) | 71.7222 ± 3.17178 (W 3.98324) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.545202 ± 0.000394518 (W 0.00246717) | 1.90937 ± 0.0045611 (W 0.00822688) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.896822 ± 0.00329637 (W 0.00336184) | 1.35321 ± 0.0367569 (W 0.0102755) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.574022 ± 0.00318935 (W 0.00101844) | 1.99533 ± 0.0236752 (W 0.0174212) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.924641 ± 0.00689286 (W 0.00261512) | 1.37883 ± 0.0168005 (W 0.00348471) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.87897 ± 0.00319832 (W 0.00321049) | 7.41776 ± 0.0457516 (W 0.0385899) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 3.25761 ± 0.00408813 (W 0.00684271) | 4.40931 ± 0.174984 (W 0.342744) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 2.02215 ± 0.0105929 (W 0.00276355) | 6.98856 ± 0.0594972 (W 0.0399641) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 3.41043 ± 0.0057134 (W 0.0101033) | 4.13414 ± 0.0155672 (W 0.00902248) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 73.8381 ± 0.494314 (W 0.314827) | 119.377 ± 4.09099 (W 0.132452) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 76.4381 ± 2.42314 (W 1.50394) | 118.617 ± 2.75286 (W 0.169556) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 185.286 ± 0.987963 (W 0.277217) | 290.368 ± 0.833867 (W 0.249214) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 190.254 ± 0.521733 (W 0.394596) | 296.938 ± 0.273055 (W 1.48535) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.81657 ± 0.00431419 (W 0.0107918) | 7.14778 ± 0.0077301 (W 0.006357) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.81371 ± 0.0105026 (W 0.00421086) | 7.15459 ± 0.00476407 (W 0.0080961) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.91744 ± 0.00341978 (W 0.00901974) | 5.41841 ± 0.0512946 (W 0.0118308) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.91288 ± 0.00282661 (W 0.00907751) | 5.45838 ± 0.00760148 (W 0.0104825) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 11.0629 ± 0.0439673 (W 0.0144172) | 27.3109 ± 0.384626 (W 0.0204303) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 11.071 ± 0.0199558 (W 0.0183938) | 27.3065 ± 0.054538 (W 0.0274423) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.3159 ± 0.0181568 (W 0.0174454) | 18.2757 ± 0.0126507 (W 0.013158) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 11.4013 ± 0.0194622 (W 0.0155) | 18.287 ± 0.0172389 (W 0.0180728) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 95.3551 ± 0.158084 (W 0.0857484) | 150.869 ± 7.97254 (W 0.899134) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 108.885 ± 0.25714 (W 0.341282) | 165.957 ± 0.363711 (W 2.46081) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 247.133 ± 0.908268 (W 0.203051) | 378.093 ± 0.683331 (W 0.718299) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 275.501 ± 2.9221 (W 1.99436) | 401.209 ± 1.46569 (W 3.28521) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.02818 ± 0.00372048 (W 0.0114377) | 8.81844 ± 0.0274098 (W 0.0114356) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.02462 ± 0.0116901 (W 0.0067252) | 8.84059 ± 0.0163701 (W 0.00806642) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.14198 ± 0.00957633 (W 0.0115464) | 6.49081 ± 0.0308465 (W 0.0115886) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.14962 ± 0.00626258 (W 0.0108548) | 6.54555 ± 0.00512092 (W 0.0195088) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 15.7656 ± 0.0193251 (W 0.0368902) | 33.7406 ± 0.400873 (W 0.0694165) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 15.89 ± 0.0370097 (W 0.0304656) | 33.8989 ± 0.20187 (W 0.064236) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 16.0277 ± 0.0344476 (W 0.0324863) | 23.4127 ± 0.00915702 (W 0.051178) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 16.0967 ± 0.0144303 (W 0.0243006) | 23.5518 ± 0.0339497 (W 0.084017) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 22.1493 ± 0.0612982 (W 0.0690063) | 59.779 ± 0.177775 (W 0.229133) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 26.5053 ± 0.383529 (W 0.132301) | 61.1223 ± 0.472235 (W 0.291851) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 61.8455 ± 0.123877 (W 0.0808833) | 146.517 ± 0.262083 (W 0.435051) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 71.774 ± 0.358538 (W 0.28385) | 157.296 ± 0.116735 (W 0.583459) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.33458 ± 0.00890178 (W 0.00345842) | 4.58863 ± 0.03055 (W 0.0171247) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.32367 ± 0.00944183 (W 0.00214021) | 4.60476 ± 0.0240724 (W 0.0112845) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.33729 ± 0.00291528 (W 0.00349521) | 4.55164 ± 0.0184959 (W 0.0137916) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.34437 ± 0.0157562 (W 0.00554906) | 4.57649 ± 0.00247136 (W 0.0279389) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 4.76116 ± 0.00364031 (W 0.0101873) | 14.8644 ± 0.0520848 (W 0.0176873) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 4.78981 ± 0.0163179 (W 0.00938507) | 14.9099 ± 0.00738628 (W 0.0461348) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 4.84211 ± 0.00448766 (W 0.00808092) | 14.9121 ± 0.050357 (W 0.016713) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 4.87744 ± 0.015216 (W 0.00661597) | 14.9929 ± 0.0405247 (W 0.0232516) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.63137 ± 0.0066651 (W 0.0196898) | 5.96173 ± 0.0162738 (W 0.0397264) | 5.22267 ± 0.013462 (W 0.0123989) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 6.07916 ± 0.153455 (W 0.0145187) | 6.41486 ± 0.04398 (W 0.107216) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 6.67645 ± 0.0250422 (W 0.0169819) | 13.2563 ± 0.0571286 (W 0.0783421) | 12.7807 ± 0.312143 (W 0.0270472) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 15.7689 ± 0.0363012 (W 0.0829279) | 15.2653 ± 0.0237958 (W 0.139653) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.160585 ± 0.000816476 (W 0.000893877) | 0.345099 ± 0.00308851 (W 0.0167345) | 0.191744 ± 0.00116366 (W 0.00260351) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.362859 ± 0.00180413 (W 0.00248071) | 0.396877 ± 0.00306896 (W 0.0155416) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.168414 ± 0.000715472 (W 0.00162061) | 0.33097 ± 0.0175737 (W 0.0210473) | 0.212483 ± 0.00188746 (W 0.00246465) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.372109 ± 0.00254168 (W 0.00225029) | 0.354508 ± 0.018723 (W 0.0190842) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.591461 ± 0.00209479 (W 0.00247533) | 1.28964 ± 0.00641603 (W 0.0450954) | 0.798325 ± 0.0110327 (W 0.00158589) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.42898 ± 0.00952199 (W 0.0026484) | 1.84172 ± 0.0478338 (W 0.0448497) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 0.62317 ± 0.00225136 (W 0.00174562) | 1.29127 ± 0.0300944 (W 0.0463465) | 0.746346 ± 0.0089488 (W 0.00240907) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 1.4142 ± 0.0269246 (W 0.0047054) | 1.37684 ± 0.0224407 (W 0.0353295) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.2323 ± 0.0446965 (W 0.00794646) | 34.6817 ± 0.655546 (W 0.0457957) | 2508.88 ± 6.1149 (W 45.4673) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 189.60× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 15.1176 ± 0.0358289 (W 0.0660065) | 33.0123 ± 0.430287 (W 0.134063) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 40.159 ± 0.15374 (W 0.0543091) | 85.2377 ± 0.199853 (W 0.120708) | 8897.51 ± 83.7446 (W 4.44195) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 221.56× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 43.8137 ± 0.167257 (W 0.0879489) | 82.2459 ± 0.587346 (W 0.166918) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.743016 ± 0.00354717 (W 0.00114522) | 1.31382 ± 0.00261956 (W 0.00346098) | 9.13085 ± 0.0278201 (W 0.0046994) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 12.29× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.912851 ± 0.00185978 (W 0.00341966) | 1.74814 ± 0.00137584 (W 0.00553582) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.752996 ± 0.0079676 (W 0.00174416) | 1.3273 ± 0.00216431 (W 0.00513025) | 9.33815 ± 0.0170463 (W 0.00411892) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 12.40× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.936981 ± 0.00263122 (W 0.00386415) | 1.25251 ± 0.00161084 (W 0.00362664) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 2.56724 ± 0.00884061 (W 0.0085498) | 5.46698 ± 0.00763121 (W 0.00575084) | 74.239 ± 0.262391 (W 0.0262831) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 28.92× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.22089 ± 0.00777222 (W 0.00452743) | 9.24551 ± 0.0923235 (W 0.00738648) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 2.56285 ± 0.00912198 (W 0.00521497) | 5.5209 ± 0.0275924 (W 0.00595111) | 73.9311 ± 0.0165906 (W 0.0268177) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 28.85× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.26982 ± 0.00590935 (W 0.00442672) | 4.97291 ± 0.0613392 (W 0.00781385) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.2726 ± 0.0417266 (W 0.00404381) | 1.78728 ± 0.0878343 (W 0.0186631) | 1.09248 ± 0.00753282 (W 0.00601006) | 🔵 colmat 1.40× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 1.84854 ± 0.0047082 (W 0.0164965) | 1.96618 ± 0.00565164 (W 0.0405524) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.25766 ± 0.00659919 (W 0.00497001) | 4.18602 ± 0.0298577 (W 0.0390685) | 2.79614 ± 0.00883352 (W 0.00974322) | 🔵 colmat 1.28× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 4.74414 ± 0.0620456 (W 0.0220024) | 5.11024 ± 0.0272471 (W 0.066011) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.085727 ± 0.000487545 (W 0.000341657) | 0.170665 ± 0.00264182 (W 0.0158877) | 0.085827 ± 0.000209523 (W 0.000655049) | 🔵 colmat 1.99× faster than `faer` | · |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.110836 ± 0.000377651 (W 0.000420069) | 0.197644 ± 0.00125243 (W 0.0160379) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.079928 ± 0.000565715 (W 0.000553019) | 0.184854 ± 0.0227657 (W 0.0205414) | 0.109387 ± 0.00145624 (W 0.00204695) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.106487 ± 0.00139507 (W 0.000677707) | 0.185304 ± 0.0229797 (W 0.0209264) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.278901 ± 0.000923923 (W 0.00175423) | 0.510453 ± 0.0207875 (W 0.0259819) | 0.361768 ± 0.00182519 (W 0.00179875) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.385387 ± 0.00350751 (W 0.00107565) | 0.641119 ± 0.00846567 (W 0.0174387) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.281951 ± 0.00193729 (W 0.00234356) | 0.510774 ± 0.0101672 (W 0.0152041) | 0.377408 ± 0.000457639 (W 0.00351787) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.356899 ± 0.00130415 (W 0.00209913) | 0.561512 ± 0.0122733 (W 0.0262797) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.064558 ± 0.000834646 (W 0.00149641) | 0.065798 ± 0.000963967 (W 0.000371325) | 0.094067 ± 0.00256532 (W 0.0010033) | · | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `triangular_solve/n1536/b1` | 0.143866 ± 0.0018734 (W 0.00183463) | 0.110816 ± 0.000520798 (W 0.000432955) | 0.164954 ± 0.00113144 (W 0.00182421) | 🔴 colmat 1.30× slower than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00862 ± 7.05006e-05 (W 3.91433e-05) | 0.008039 ± 7.55667e-05 (W 3.81077e-05) | 0.0044 ± 2.64575e-05 (W 2.28954e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.96× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00964 ± 1.52753e-05 (W 0.000106119) | 0.009819 ± 7.35323e-05 (W 8.39542e-05) | 0.00451 ± 5.7735e-06 (W 2.37318e-05) | · | 🔴 colmat 2.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.023979 ± 0.000564476 (W 0.000278374) | 0.029969 ± 0.000557345 (W 0.000310048) | 0.018339 ± 0.00032187 (W 0.000202811) | 🔵 colmat 1.25× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` |  |
| `triangular_solve/n513/b1` | 0.021609 ± 0.000450814 (W 0.000922353) | 0.022349 ± 2.58908e-05 (W 9.49753e-05) | 0.01766 ± 0.00010583 (W 0.000303768) | · | 🔴 colmat 1.22× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.36956 ± 0.0111461 (W 0.00725401) | 5.1606 ± 0.0338547 (W 0.120438) | 2.77232 ± 0.0380523 (W 0.0119239) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.2321 ± 0.00200343 (W 0.0138003) | 5.95179 ± 0.022273 (W 0.0923156) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.53784 ± 0.0271396 (W 0.0161632) | 12.1677 ± 0.0303134 (W 0.11223) | 7.15674 ± 0.0911319 (W 0.0143646) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 8.64749 ± 0.0343243 (W 0.0311551) | 14.3502 ± 0.0689133 (W 0.135843) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.157994 ± 0.000292182 (W 0.000880057) | 0.290871 ± 0.00109777 (W 0.0123517) | 0.175014 ± 0.00019975 (W 0.00162871) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.365718 ± 0.000291902 (W 0.00285524) | 0.374668 ± 0.00436935 (W 0.016424) | - | · | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.163715 ± 0.000445421 (W 0.00145267) | 0.293891 ± 0.0190938 (W 0.0168894) | 0.176574 ± 0.00200626 (W 0.00254027) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.371458 ± 0.00129307 (W 0.00328257) | 0.327009 ± 0.0204388 (W 0.0183313) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.577701 ± 0.00289279 (W 0.00226557) | 1.15177 ± 0.0274846 (W 0.0307843) | 0.62516 ± 0.0116864 (W 0.00248631) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.40888 ± 0.00511563 (W 0.00302152) | 1.63543 ± 0.0242348 (W 0.037435) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.603441 ± 0.00544361 (W 0.00173771) | 1.20042 ± 0.0300557 (W 0.0339655) | 0.631049 ± 0.00365914 (W 0.00450623) | 🔵 colmat 1.99× faster than `faer` | · |  |
| `solve/n513/b1 [api-inclusive]` | 1.40211 ± 0.00662529 (W 0.00334723) | 1.33819 ± 0.0432904 (W 0.0507268) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.42385 ± 0.0330998 (W 0.00713462) | 10.0332 ± 0.0378609 (W 0.051724) | 8.32891 ± 0.0119898 (W 0.0209384) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 12.151 ± 0.0274296 (W 0.0147546) | 26.8602 ± 0.245543 (W 0.373129) | 20.3215 ± 0.0733377 (W 0.0384757) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.388388 ± 0.00121981 (W 0.00254521) | 1.00668 ± 0.00488301 (W 0.00788567) | 0.504853 ± 0.00239003 (W 0.0101537) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.396968 ± 0.00144904 (W 0.00139158) | 1.03748 ± 0.00140512 (W 0.00571719) | 0.533502 ± 0.00375909 (W 0.00670494) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 1.13306 ± 0.000952419 (W 0.00128145) | 2.87309 ± 0.0297288 (W 0.0133603) | 1.84424 ± 0.0129803 (W 0.0179273) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 1.24944 ± 0.00156269 (W 0.00320161) | 2.6285 ± 0.0102297 (W 0.013171) | 1.93795 ± 0.00888661 (W 0.0149765) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 8.89702 ± 0.123622 (W 0.0147994) | 16.705 ± 0.188934 (W 0.101615) | 46.2646 ± 5.10918 (W 0.517608) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 5.20× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1024/b1 [api-inclusive]` | 14.0287 ± 0.051179 (W 0.0641492) | 17.5745 ± 0.127723 (W 0.158511) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 25.887 ± 0.158764 (W 0.0443423) | 45.8284 ± 0.310398 (W 0.510566) | 99.9949 ± 0.245971 (W 0.59727) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 3.86× faster than `lapack-aocl` |  |
| `qr/n1536/b1 [api-inclusive]` | 38.3951 ± 0.132563 (W 0.061493) | 52.4559 ± 5.09944 (W 3.32219) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.506323 ± 0.00196032 (W 0.00145843) | 1.25635 ± 0.0156481 (W 0.0101796) | 1.2644 ± 0.0125666 (W 0.0167714) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.841053 ± 0.00420491 (W 0.00350188) | 1.31701 ± 0.0226001 (W 0.00512959) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.523612 ± 0.000412731 (W 0.00172937) | 1.28397 ± 0.00208949 (W 0.00946079) | 1.36993 ± 0.0180886 (W 0.00876495) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 0.857893 ± 0.00275453 (W 0.0026789) | 1.35381 ± 0.00778671 (W 0.00754628) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.7585 ± 0.00304489 (W 0.00254612) | 4.02228 ± 0.0221533 (W 0.0175204) | 4.11039 ± 0.0233409 (W 0.0215356) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.04265 ± 0.00568639 (W 0.00510215) | 4.30306 ± 0.0124948 (W 0.182002) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 1.89656 ± 0.00227966 (W 0.00562578) | 3.82969 ± 0.0265164 (W 0.0156745) | 4.27705 ± 0.0281362 (W 0.037984) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.18967 ± 0.0105008 (W 0.00739656) | 4.06451 ± 0.369163 (W 0.352542) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 62.6671 ± 0.114312 (W 0.0736288) | 110.091 ± 1.68096 (W 0.19736) | 176.104 ± 2.63914 (W 2.79031) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-aocl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 62.8468 ± 0.0627541 (W 0.0840494) | 110.774 ± 1.93063 (W 0.212791) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 163.856 ± 1.25943 (W 0.768825) | 266.32 ± 3.23151 (W 0.151291) | 347.005 ± 2.69156 (W 2.36107) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 168.269 ± 0.0962206 (W 0.442132) | 277.297 ± 0.255065 (W 0.674771) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.79963 ± 0.00718362 (W 0.00788391) | 7.18093 ± 0.00663502 (W 0.0107834) | 3.43529 ± 0.0369559 (W 0.0046662) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.80358 ± 0.00364187 (W 0.00696099) | 7.16845 ± 0.00480717 (W 0.0108686) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.91207 ± 0.00514178 (W 0.00762138) | 5.45765 ± 0.00333558 (W 0.00699078) | 3.47501 ± 0.0135033 (W 0.0113293) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.91173 ± 0.00475945 (W 0.00939093) | 5.47119 ± 0.00632684 (W 0.00579255) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 10.9622 ± 0.057294 (W 0.0109987) | 27.1927 ± 0.454535 (W 0.0265174) | 21.4869 ± 0.364176 (W 0.0408261) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 11.007 ± 0.0463383 (W 0.0203017) | 27.303 ± 0.0180293 (W 0.0316893) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.2671 ± 0.0480423 (W 0.0135328) | 18.2636 ± 0.046523 (W 0.02037) | 21.5386 ± 0.435909 (W 0.0345475) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 11.2885 ± 0.0162758 (W 0.0263765) | 18.2435 ± 0.0211856 (W 0.0160404) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 87.0271 ± 0.0896925 (W 0.0967815) | 146.589 ± 3.02895 (W 0.385879) | 255.614 ± 2.48024 (W 8.21986) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-aocl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 100.833 ± 0.190041 (W 0.209596) | 155.856 ± 3.06817 (W 3.24922) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 228.466 ± 0.472388 (W 0.161513) | 359.152 ± 1.62239 (W 0.617679) | 575.652 ± 3.16118 (W 2.4946) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 257.985 ± 1.23288 (W 0.528441) | 383.042 ± 1.61104 (W 4.39457) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.01461 ± 0.00528602 (W 0.00784293) | 8.86543 ± 0.00323124 (W 0.0170057) | 5.83706 ± 0.026093 (W 0.0120299) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.02958 ± 0.00411826 (W 0.00826737) | 8.91313 ± 0.00378692 (W 0.031468) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.13914 ± 0.00338804 (W 0.00579776) | 6.52404 ± 0.0137194 (W 0.0136723) | 5.96942 ± 0.0126953 (W 0.0104861) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.14729 ± 0.0042 (W 0.00822442) | 6.53988 ± 0.012101 (W 0.0234687) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 15.7797 ± 0.00219945 (W 0.0269596) | 33.54 ± 0.146495 (W 0.040103) | 30.2216 ± 0.154939 (W 0.0429082) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 15.7991 ± 0.0788229 (W 0.0218776) | 33.701 ± 0.0878722 (W 0.0454148) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 15.9923 ± 0.0664576 (W 0.0216981) | 23.3491 ± 0.0334745 (W 0.0155037) | 30.2521 ± 0.103522 (W 0.0364786) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 16.0384 ± 0.0478884 (W 0.0242241) | 23.4392 ± 0.0355406 (W 0.136563) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 21.6693 ± 0.0289084 (W 0.0432195) | 56.1956 ± 0.219883 (W 0.20807) | 103.948 ± 0.441759 (W 0.456636) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 4.80× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 26.0441 ± 0.0134208 (W 0.13113) | 56.6844 ± 0.391103 (W 0.456552) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 60.7162 ± 1.22983 (W 0.0447392) | 138.076 ± 0.189983 (W 0.381917) | 263.205 ± 0.850221 (W 0.51495) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 4.34× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 70.4877 ± 0.213223 (W 0.35528) | 147.969 ± 0.140153 (W 0.802249) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.32863 ± 0.0026506 (W 0.00284956) | 4.58535 ± 0.0201776 (W 0.0211704) | 3.93022 ± 0.00886497 (W 0.0166386) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.33235 ± 0.00323519 (W 0.00201194) | 4.6085 ± 0.0195177 (W 0.012239) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.33774 ± 0.00711369 (W 0.00326502) | 4.55091 ± 0.00332865 (W 0.0184776) | 3.98809 ± 0.0101099 (W 0.00526511) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 2.98× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.35577 ± 0.00970891 (W 0.00119481) | 4.58937 ± 0.0267588 (W 0.0192982) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 4.77561 ± 0.0190625 (W 0.00709172) | 14.8591 ± 0.0834064 (W 0.0140795) | 16.0612 ± 0.183776 (W 0.119149) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 4.79382 ± 0.00939133 (W 0.0102515) | 14.9289 ± 0.0430021 (W 0.0425615) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 4.71241 ± 0.00411816 (W 0.01615) | 14.9129 ± 0.0148542 (W 0.0224106) | 15.8813 ± 0.0268907 (W 0.0424686) | 🔵 colmat 3.16× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 4.73882 ± 0.00398825 (W 0.00507546) | 15.0208 ± 0.0358585 (W 0.0228186) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 8.12223 ± 0.0984708 (W 0.0206284) | 38.508 ± 3.3655 (W 0.817619) | - | 🔵 colmat 4.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 16.8257 ± 0.123073 (W 0.0562889) | 23.3003 ± 3.87576 (W 0.510492) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 29.3473 ± 0.0939153 (W 0.249303) | 87.6698 ± 0.23522 (W 0.587861) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 43.2673 ± 0.27448 (W 0.215384) | 69.3447 ± 1.19934 (W 0.33276) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.431216 ± 0.00172228 (W 0.0019327) | 0.721307 ± 0.00448238 (W 0.00889146) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.846403 ± 0.00271663 (W 0.00215179) | 0.739926 ± 0.00356586 (W 0.00743176) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.424246 ± 0.0005498 (W 0.00172742) | 0.704668 ± 0.00192592 (W 0.0225231) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.849192 ± 0.00571473 (W 0.00243632) | 0.626879 ± 0.0106807 (W 0.0101816) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.48973 ± 0.0124894 (W 0.00351388) | 2.70646 ± 0.00568511 (W 0.0225776) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.26349 ± 0.0127296 (W 0.00563542) | 2.63742 ± 0.0225365 (W 0.0115287) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.57137 ± 0.00230285 (W 0.00588094) | 2.72068 ± 0.0246149 (W 0.0241687) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.26927 ± 0.0113389 (W 0.00685049) | 2.39931 ± 0.0277887 (W 0.022924) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 26.3794 ± 0.108834 (W 0.0560902) | 60.8313 ± 3.34238 (W 0.18739) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 34.6237 ± 0.348049 (W 0.0769879) | 72.089 ± 7.26298 (W 1.70665) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 120.151 ± 0.958741 (W 0.742032) | 185.834 ± 4.13587 (W 0.432863) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 125.121 ± 0.58668 (W 0.73749) | 200.617 ± 1.69273 (W 1.54622) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.02107 ± 0.00556042 (W 0.0016605) | 2.84745 ± 0.00679508 (W 0.00611555) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.43297 ± 0.0032626 (W 0.00719858) | 3.87947 ± 0.0432496 (W 0.0101749) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.051 ± 0.00850894 (W 0.00205985) | 2.93341 ± 0.0141715 (W 0.00558942) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.47491 ± 0.00566313 (W 0.00361897) | 2.90573 ± 0.00233855 (W 0.00563105) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 4.34689 ± 0.0156248 (W 0.0236992) | 10.897 ± 0.0290501 (W 0.00767484) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 5.95514 ± 0.00799568 (W 0.0111074) | 14.7506 ± 0.0874445 (W 0.0192364) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 4.39439 ± 0.0153256 (W 0.00951885) | 10.9246 ± 0.0739005 (W 0.010357) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 5.99092 ± 0.0167071 (W 0.0147416) | 10.5852 ± 0.113945 (W 0.0203167) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.40541 ± 0.0139765 (W 0.00697627) | 6.22858 ± 0.161624 (W 0.183362) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 5.29109 ± 0.0145039 (W 0.00727844) | 9.7665 ± 1.36038 (W 0.0676912) | - | 🔵 colmat 1.85× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 9.63579 ± 0.0319729 (W 0.0107253) | 14.4222 ± 0.186191 (W 0.220077) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 21.8372 ± 0.0365943 (W 0.0609691) | 35.0439 ± 2.01555 (W 0.242205) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.219264 ± 0.00164982 (W 0.00129598) | 0.658159 ± 0.0078617 (W 0.0837882) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.252562 ± 0.00217514 (W 0.00117557) | 0.413047 ± 0.00608962 (W 0.0139053) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.195994 ± 0.0010551 (W 0.00140098) | 0.654099 ± 0.00628688 (W 0.0931162) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.228153 ± 0.00133769 (W 0.00109853) | 0.374618 ± 0.0025348 (W 0.0083798) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.702448 ± 0.00113904 (W 0.00131828) | 2.05852 ± 0.0527074 (W 0.146005) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.985839 ± 0.00470933 (W 0.00302627) | 1.2029 ± 0.0186977 (W 0.00502362) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.666289 ± 0.00162531 (W 0.00141153) | 1.97933 ± 0.0156671 (W 0.138043) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.999729 ± 0.062191 (W 0.00827181) | 1.11286 ± 0.00537814 (W 0.014416) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.096527 ± 0.00485111 (W 0.00135595) | 0.101147 ± 0.00586853 (W 0.00207251) | 0.164174 ± 0.00724021 (W 0.00130363) | · | 🔵 colmat 1.70× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1536/b1` | 0.160884 ± 0.00898631 (W 0.00777851) | 0.215223 ± 0.00657706 (W 0.00212939) | 0.366128 ± 0.00644909 (W 0.00231801) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01458 ± 4.04145e-05 (W 6.6935e-05) | 0.015849 ± 0.000225655 (W 0.000101638) | 0.012699 ± 7.0406e-05 (W 2.2832e-05) | 🔵 colmat 1.09× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01394 ± 0.000147242 (W 5.9214e-05) | 0.01544 ± 3.05505e-05 (W 8.6176e-05) | 0.012409 ± 0.000232071 (W 6.33743e-05) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.035679 ± 0.000310698 (W 0.000148567) | 0.059868 ± 0.00127265 (W 0.0003945) | 0.047118 ± 0.000296643 (W 0.000286734) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `triangular_solve/n513/b1` | 0.034599 ± 0.000712531 (W 0.00018743) | 0.038709 ± 0.000550182 (W 0.000235188) | 0.046748 ± 0.000500033 (W 0.0010353) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 8.26588 ± 0.0881717 (W 0.0313553) | 34.4711 ± 1.5657 (W 0.38935) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 12.7298 ± 0.412087 (W 0.0693162) | 24.8792 ± 41.7588 (W 1.62392) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 29.6612 ± 0.182681 (W 0.17079) | 75.8564 ± 0.395385 (W 0.29817) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 42.8897 ± 0.270068 (W 0.119631) | 78.7313 ± 6.21878 (W 0.242777) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.374308 ± 0.00145452 (W 0.00163023) | 0.716067 ± 0.0105977 (W 0.012174) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.849863 ± 0.0037013 (W 0.00279688) | 0.652149 ± 0.0032381 (W 0.00444307) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.414417 ± 0.00170273 (W 0.001439) | 0.712728 ± 0.0103312 (W 0.0152227) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.856653 ± 0.00641128 (W 0.00330325) | 0.63364 ± 0.0101876 (W 0.00772514) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.44063 ± 0.00167779 (W 0.00291734) | 2.75385 ± 0.0203789 (W 0.0262563) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.17945 ± 0.0143525 (W 0.00438169) | 2.51801 ± 0.00602591 (W 0.0125789) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.51036 ± 0.0127904 (W 0.00207186) | 2.76644 ± 0.0190054 (W 0.0241612) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.28674 ± 0.00781814 (W 0.00331462) | 2.36878 ± 0.00414769 (W 0.0235753) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 13.7981 ± 0.0172098 (W 0.0236686) | 59.8276 ± 2.67541 (W 0.585397) | - | 🔵 colmat 4.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n1536/b1` | 47.1528 ± 0.352057 (W 0.160138) | 141.633 ± 1.14868 (W 1.53363) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.853792 ± 0.00628578 (W 0.00136604) | 2.13108 ± 0.00476241 (W 0.0137918) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.881772 ± 0.00378897 (W 0.00219281) | 2.21779 ± 0.0231599 (W 0.0128071) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 2.55168 ± 0.00466443 (W 0.0055516) | 7.99903 ± 0.020867 (W 0.0586894) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 2.93972 ± 0.0044443 (W 0.00235174) | 8.011 ± 0.0389768 (W 0.0855397) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 30.3131 ± 0.751511 (W 0.139777) | 80.2706 ± 0.691853 (W 0.444357) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 41.9496 ± 0.264163 (W 0.195531) | 58.2103 ± 2.45697 (W 2.75899) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 98.8729 ± 2.3744 (W 1.47061) | 213.209 ± 2.50708 (W 2.50932) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 120.716 ± 0.442216 (W 0.286024) | 178.861 ± 0.984053 (W 2.19203) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.18769 ± 0.00324622 (W 0.00394612) | 2.74235 ± 0.0110902 (W 0.0114271) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 1.86119 ± 0.00527798 (W 0.0051494) | 2.28084 ± 0.0135259 (W 0.177964) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.22414 ± 0.00328047 (W 0.00279958) | 2.84513 ± 0.0262322 (W 0.0206058) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 1.91026 ± 0.00523388 (W 0.00418579) | 2.49854 ± 0.196002 (W 0.230667) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 4.62077 ± 0.0084142 (W 0.00627997) | 11.1634 ± 0.0555423 (W 0.0854774) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 7.22255 ± 0.0268275 (W 0.00974397) | 10.2985 ± 0.86557 (W 0.940699) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 5.05778 ± 0.0224671 (W 0.0102723) | 11.1163 ± 0.0474404 (W 0.0951701) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 7.67145 ± 0.0717508 (W 0.019165) | 10.3633 ± 1.21612 (W 0.380847) | - | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 113.094 ± 8.86003 (W 1.52308) | 168.722 ± 35.5068 (W 1.56992) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 112.841 ± 1.80817 (W 0.994141) | 168.573 ± 5.83296 (W 0.442419) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 372.043 ± 5.30817 (W 2.11192) | 470.856 ± 3.20114 (W 0.707794) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 380.103 ± 3.49612 (W 3.57393) | 480.251 ± 2.36315 (W 1.6529) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.77568 ± 0.00874385 (W 0.00899903) | 10.8749 ± 0.0326734 (W 0.0184503) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 4.76778 ± 0.00563562 (W 0.00994363) | 10.846 ± 0.126697 (W 0.0210021) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.88546 ± 0.00563685 (W 0.0121841) | 8.2486 ± 0.0643545 (W 0.0104274) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 4.87683 ± 0.0139146 (W 0.0129358) | 8.2079 ± 0.0372843 (W 0.0180697) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 21.191 ± 0.0513507 (W 0.0149029) | 33.3034 ± 0.0864253 (W 0.0410445) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 21.1941 ± 0.0207652 (W 0.0269787) | 33.3983 ± 0.126895 (W 0.0503892) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.4572 ± 0.0408813 (W 0.0231486) | 25.6267 ± 0.139422 (W 0.0210228) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 21.5155 ± 0.0172787 (W 0.0389669) | 25.5979 ± 0.0654956 (W 0.0306176) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 159.204 ± 0.355034 (W 0.173131) | 223.399 ± 33.9598 (W 0.810411) | - | 🔵 colmat 1.40× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 187.251 ± 25.3724 (W 0.487017) | 250.393 ± 1.606 (W 7.918) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1536/b1` | 510.235 ± 9.26375 (W 0.936124) | 653.503 ± 4.84487 (W 2.55855) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 562.997 ± 3.06569 (W 4.00937) | 717.116 ± 2.41575 (W 3.47064) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.57822 ± 0.0194147 (W 0.010706) | 13.3646 ± 0.0459347 (W 0.0135014) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 6.61641 ± 0.00945396 (W 0.0110341) | 13.4097 ± 0.0621806 (W 0.0461623) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.71174 ± 0.00731892 (W 0.00936828) | 9.95847 ± 0.17874 (W 0.0135962) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 6.72992 ± 0.0289558 (W 0.0111276) | 10.3139 ± 0.143975 (W 0.0478076) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 29.8765 ± 0.0371627 (W 0.0447581) | 44.5408 ± 0.137082 (W 0.0810355) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 29.8661 ± 0.0832654 (W 0.0343625) | 44.8137 ± 0.145604 (W 0.10536) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 30.1439 ± 0.0278313 (W 0.0269705) | 35.604 ± 0.11156 (W 0.0641481) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 30.2176 ± 0.129304 (W 0.0627979) | 35.737 ± 0.116667 (W 0.144067) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 51.4548 ± 0.235972 (W 0.0391549) | 101.706 ± 5.24133 (W 0.623011) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1024/b1 [api-inclusive]` | 58.024 ± 0.101569 (W 0.231388) | 105.938 ± 0.440556 (W 0.612779) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 160.815 ± 0.559421 (W 0.221341) | 263.391 ± 1.08879 (W 1.97835) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 184.495 ± 0.530033 (W 0.54691) | 289.219 ± 1.44925 (W 1.63627) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.90082 ± 0.00465631 (W 0.00388721) | 6.98873 ± 0.0225844 (W 0.0184649) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.9228 ± 0.00737326 (W 0.00204853) | 6.99017 ± 0.0329433 (W 0.00750372) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.92654 ± 0.0126444 (W 0.00230697) | 6.99303 ± 0.00562508 (W 0.00920095) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.9398 ± 0.00447674 (W 0.0053645) | 7.0001 ± 0.0207609 (W 0.0106837) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.63024 ± 0.0281143 (W 0.015967) | 23.0205 ± 0.282689 (W 0.0436642) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 8.65259 ± 0.0633239 (W 0.0143252) | 23.1789 ± 0.041835 (W 0.0529333) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.61625 ± 0.0490843 (W 0.025734) | 23.0738 ± 0.0662971 (W 0.0632931) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 8.71241 ± 0.0158021 (W 0.0167115) | 23.224 ± 0.0853864 (W 0.048311) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.99291 ± 0.0187688 (W 0.00802281) | 10.3068 ± 0.0211893 (W 0.0611065) | 8.9834 ± 0.385424 (W 0.014304) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 14.4721 ± 0.102433 (W 0.0744047) | 11.7582 ± 0.142857 (W 0.0615349) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 21.149 ± 0.0511557 (W 0.0492931) | 26.9651 ± 0.247344 (W 0.213413) | 28.5624 ± 0.0599719 (W 0.0351769) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 38.2412 ± 0.613404 (W 0.289664) | 49.4486 ± 0.902792 (W 0.572325) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.351818 ± 0.0001945 (W 0.00216642) | 0.581972 ± 0.00324726 (W 0.00841173) | 0.289001 ± 0.00549713 (W 0.00222053) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.780525 ± 0.00397772 (W 0.00285163) | 0.727746 ± 0.00616928 (W 0.00620344) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.367938 ± 0.00141226 (W 0.00256973) | 0.556312 ± 0.00349801 (W 0.00802262) | 0.30228 ± 0.00145636 (W 0.00132408) | 🔵 colmat 1.51× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.784405 ± 0.00105614 (W 0.00372372) | 0.631399 ± 0.00217723 (W 0.0051968) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.36324 ± 0.00519977 (W 0.00206) | 2.18998 ± 0.0162444 (W 0.0124595) | 1.08129 ± 0.0190537 (W 0.00446376) | 🔵 colmat 1.61× faster than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 2.97993 ± 0.0176176 (W 0.00288) | 2.62744 ± 0.00996188 (W 0.0173454) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.42837 ± 0.00156468 (W 0.00557726) | 2.19077 ± 0.0172688 (W 0.0346955) | 1.10159 ± 0.00876716 (W 0.010676) | 🔵 colmat 1.53× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 2.9897 ± 0.0253165 (W 0.00441017) | 2.41417 ± 0.0136631 (W 0.023962) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 27.5866 ± 0.0606694 (W 0.0306204) | 54.895 ± 0.851358 (W 0.0984145) | 7627.17 ± 22.9152 (W 17.5049) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 276.48× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 32.6426 ± 0.148207 (W 0.0384406) | 53.8871 ± 1.73384 (W 0.103976) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 112.332 ± 1.05341 (W 0.364412) | 162.886 ± 1.64117 (W 0.555675) | 25964.4 ± 43.4408 (W 52.5553) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 231.14× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 123.396 ± 4.25387 (W 1.7335) | 174.604 ± 2.24578 (W 1.22507) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.978039 ± 0.00409579 (W 0.00196804) | 2.84462 ± 0.0354272 (W 0.00630728) | 115.439 ± 0.0406229 (W 0.059761) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 118.03× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.35303 ± 0.00715661 (W 0.00284046) | 3.84703 ± 0.00786862 (W 0.0050208) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.985638 ± 0.00389626 (W 0.00282264) | 2.91559 ± 0.00815247 (W 0.00435101) | 118.231 ± 0.0110667 (W 0.0392397) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 119.95× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.38312 ± 0.0116352 (W 0.00411217) | 2.91491 ± 0.0403713 (W 0.00597051) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 4.17736 ± 0.0115424 (W 0.00611931) | 10.9038 ± 0.0585254 (W 0.00875603) | 927.479 ± 2.83993 (W 0.264395) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 222.03× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 5.66943 ± 0.00787801 (W 0.0109963) | 14.8679 ± 0.0232619 (W 0.021456) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 4.22339 ± 0.00631687 (W 0.0137504) | 10.9948 ± 0.0426828 (W 0.00686538) | 936.311 ± 1.53115 (W 0.931267) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 221.70× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 5.67302 ± 0.00715587 (W 0.00966168) | 10.6066 ± 0.0241466 (W 0.00747942) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.35008 ± 0.0224191 (W 0.0070247) | 4.13723 ± 0.0625497 (W 0.0812615) | 4.09543 ± 0.0362384 (W 0.0229894) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 4.52909 ± 0.17897 (W 0.0112941) | 4.80217 ± 0.0816901 (W 0.0539176) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 9.70122 ± 0.0300261 (W 0.027098) | 10.8663 ± 0.0682934 (W 0.125198) | 10.3985 ± 0.00740354 (W 0.036018) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 20.0131 ± 0.0960617 (W 0.0230365) | 22.9538 ± 0.180043 (W 0.178999) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.212013 ± 0.000946788 (W 0.00111331) | 0.353979 ± 0.0049257 (W 0.0123181) | 0.413627 ± 0.00329897 (W 0.00377954) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.256222 ± 0.00302083 (W 0.00132666) | 0.413467 ± 0.0123643 (W 0.0159824) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.192914 ± 0.000936162 (W 0.00137819) | 0.337729 ± 0.00583959 (W 0.0161068) | 0.451495 ± 0.00273329 (W 0.00373645) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-aocl` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.230892 ± 0.00226586 (W 0.00124479) | 0.375668 ± 0.000837277 (W 0.0146223) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.697568 ± 0.00308839 (W 0.00208877) | 1.01416 ± 0.00581181 (W 0.0257588) | 1.11034 ± 0.00796827 (W 0.0130168) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.866933 ± 0.00767547 (W 0.00308404) | 1.20454 ± 0.030226 (W 0.0254367) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.666489 ± 0.00333155 (W 0.00149708) | 0.974959 ± 0.00390473 (W 0.01331) | 1.14477 ± 0.0122162 (W 0.0105285) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.982229 ± 0.00624894 (W 0.00426789) | 1.09593 ± 0.00784158 (W 0.0361067) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.156685 ± 0.00843231 (W 0.00154896) | 0.104636 ± 0.00199113 (W 0.00161771) | 0.200283 ± 0.00187473 (W 0.000894355) | 🔴 colmat 1.50× slower than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.275781 ± 0.00398402 (W 0.00524142) | 0.233222 ± 0.00651844 (W 0.00178417) | 0.479084 ± 0.0122121 (W 0.00347828) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.017929 ± 0.000386536 (W 0.00107481) | 0.014899 ± 6.37207e-05 (W 8.1782e-05) | 0.01286 ± 7.50555e-05 (W 7.89132e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.017429 ± 0.000281544 (W 0.000868807) | 0.014489 ± 0.000209588 (W 5.81059e-05) | 0.01272 ± 0.000103684 (W 5.31536e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.051408 ± 0.00151335 (W 0.00147709) | 0.056618 ± 0.000204206 (W 0.00033308) | 0.048278 ± 0.000908763 (W 0.00116369) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` (marginal: spread 0.96 of the difference) | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.051639 ± 0.000545976 (W 0.00119813) | 0.040879 ± 0.000659523 (W 0.000440697) | 0.048418 ± 0.00112025 (W 0.00103467) | 🔴 colmat 1.26× slower than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` (marginal: spread 0.64 of the difference) |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 7.01305 ± 0.0138242 (W 0.0216439) | 10.0944 ± 0.019609 (W 0.0696496) | 7.36714 ± 0.169192 (W 0.0103506) | 🔵 colmat 1.44× faster than `faer` | · |  |
| `solve/n1024/b1 [api-inclusive]` | 8.90671 ± 0.0137752 (W 0.030185) | 11.6051 ± 0.143679 (W 0.0962148) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 21.3972 ± 0.0263771 (W 0.0356165) | 26.7582 ± 0.166104 (W 0.188826) | 25.2133 ± 0.150464 (W 0.038651) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 39.0387 ± 0.292889 (W 0.0620588) | 50.1822 ± 0.365406 (W 0.229225) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.350138 ± 0.00263393 (W 0.00127656) | 0.556872 ± 0.00301711 (W 0.00752519) | 0.268462 ± 0.00485423 (W 0.00228185) | 🔵 colmat 1.59× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.778235 ± 0.00382634 (W 0.00347891) | 0.651519 ± 0.0020321 (W 0.00688679) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.365159 ± 0.0014255 (W 0.00148412) | 0.556622 ± 0.010642 (W 0.00891959) | 0.30118 ± 0.0016809 (W 0.00183793) | 🔵 colmat 1.52× faster than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.777755 ± 0.00279529 (W 0.00216187) | 0.62481 ± 0.00533384 (W 0.00792261) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.35647 ± 0.00579873 (W 0.00371871) | 2.18777 ± 0.00298808 (W 0.0189324) | 1.05816 ± 0.01111 (W 0.00478747) | 🔵 colmat 1.61× faster than `faer` | 🔴 colmat 1.28× slower than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 2.88632 ± 0.0246008 (W 0.0037345) | 2.49123 ± 0.00217046 (W 0.0124547) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.40687 ± 0.00166854 (W 0.00233898) | 2.15519 ± 0.00779961 (W 0.0264249) | 1.11134 ± 0.00742538 (W 0.00561794) | 🔵 colmat 1.53× faster than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` |  |
| `solve/n513/b1 [api-inclusive]` | 2.96625 ± 0.0189743 (W 0.00471314) | 2.4153 ± 0.00435431 (W 0.0208583) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 12.7955 ± 0.169387 (W 0.0145154) | 22.8851 ± 0.206854 (W 0.271057) | 41.0599 ± 15.0152 (W 0.0792261) | 🔵 colmat 1.79× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1536/b1` | 38.6005 ± 0.182021 (W 0.0228455) | 62.9258 ± 0.538178 (W 1.52905) | 88.5141 ± 4.75268 (W 0.154308) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.808404 ± 0.00437609 (W 0.00189733) | 1.55824 ± 0.00489829 (W 0.0107113) | 1.51721 ± 0.0143218 (W 0.00835191) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.826024 ± 0.00128412 (W 0.00147558) | 1.59104 ± 0.015864 (W 0.00879801) | 1.47498 ± 0.00116605 (W 0.0126297) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 2.41806 ± 0.00701009 (W 0.00451596) | 5.05486 ± 0.0125059 (W 0.022906) | 5.18456 ± 0.0275679 (W 0.0157153) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 2.79064 ± 0.00554198 (W 0.00635539) | 4.91996 ± 0.0246629 (W 0.0292151) | 5.189 ± 0.0111709 (W 0.019701) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 27.4542 ± 0.395598 (W 0.0361156) | 43.6746 ± 0.249307 (W 0.413204) | 59.1461 ± 16.5913 (W 0.105492) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-aocl` (marginal: spread 0.93 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1024/b1 [api-inclusive]` | 38.8779 ± 0.14325 (W 0.0903879) | 49.3714 ± 3.39424 (W 3.5079) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 89.0058 ± 0.0980944 (W 0.0795882) | 125.987 ± 1.88288 (W 2.57471) | 184.167 ± 14.8836 (W 0.893095) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1536/b1 [api-inclusive]` | 115.631 ± 1.5253 (W 0.489857) | 158.96 ± 1.6128 (W 2.34903) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.14149 ± 0.00520269 (W 0.00279517) | 2.14866 ± 0.00281182 (W 0.0163726) | 2.3022 ± 0.0141436 (W 0.0113265) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 1.79927 ± 0.0148048 (W 0.00606547) | 2.25314 ± 0.0147685 (W 0.16897) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.16822 ± 0.00145189 (W 0.00158416) | 2.19104 ± 0.0113488 (W 0.00917259) | 2.32367 ± 0.000151771 (W 0.0188053) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 1.83994 ± 0.00310499 (W 0.00608152) | 2.28682 ± 0.0140327 (W 0.0100845) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 4.43024 ± 0.00852264 (W 0.0035438) | 8.10026 ± 0.0198603 (W 0.0672362) | 8.63371 ± 0.0457266 (W 0.0239729) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 6.89775 ± 0.033076 (W 0.0113549) | 10.089 ± 1.08008 (W 0.103002) | - | 🔵 colmat 1.46× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.86892 ± 0.0231364 (W 0.00867413) | 8.09908 ± 0.0142325 (W 0.0421497) | 8.83928 ± 0.103929 (W 0.0447223) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 7.37448 ± 0.0334451 (W 0.0101468) | 10.6986 ± 1.39647 (W 0.0893818) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 102.844 ± 0.0502392 (W 0.605851) | 148.301 ± 1.08136 (W 0.200483) | 152.191 ± 3.3464 (W 0.577229) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 102.851 ± 0.565486 (W 0.286316) | 150.916 ± 2.1454 (W 0.577034) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 346.95 ± 1.20029 (W 1.24149) | 449.139 ± 5.527 (W 1.0737) | 419.718 ± 5.05049 (W 1.66047) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 359.125 ± 1.53316 (W 1.31325) | 464.434 ± 1.41747 (W 1.89087) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.78881 ± 0.0110757 (W 0.0110752) | 10.859 ± 0.0886696 (W 0.0134807) | 4.39286 ± 0.0201291 (W 0.0130915) | 🔵 colmat 2.27× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 4.77951 ± 0.0138707 (W 0.0132477) | 10.834 ± 0.0749022 (W 0.0264223) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.90053 ± 0.0057889 (W 0.00895768) | 8.20579 ± 0.20329 (W 0.0106949) | 4.46651 ± 0.0144333 (W 0.00713785) | 🔵 colmat 1.67× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 4.90635 ± 0.0126945 (W 0.0125675) | 8.25182 ± 0.18051 (W 0.010038) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 21.2463 ± 0.0180814 (W 0.0328381) | 33.2991 ± 0.27331 (W 0.0453341) | 18.4463 ± 0.25022 (W 0.0371247) | 🔵 colmat 1.57× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 21.1783 ± 0.040614 (W 0.0193491) | 33.3337 ± 0.0688613 (W 0.0395317) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 21.5795 ± 0.0478036 (W 0.0134952) | 25.645 ± 0.12278 (W 0.0350526) | 18.4974 ± 0.208 (W 0.0300207) | 🔵 colmat 1.19× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 21.5334 ± 0.0822047 (W 0.0359285) | 25.6204 ± 0.0606664 (W 0.0127311) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 150.815 ± 0.292534 (W 0.209636) | 215.712 ± 14.0094 (W 0.611401) | 304.622 ± 18.1064 (W 3.54229) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 177.823 ± 0.537212 (W 0.439441) | 240.083 ± 6.53999 (W 9.93633) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 490.063 ± 3.36004 (W 1.12258) | 637.663 ± 4.06479 (W 2.03459) | 755.847 ± 18.4329 (W 1.53676) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 547.462 ± 1.14983 (W 5.15735) | 706.944 ± 6.07103 (W 7.75408) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.59946 ± 0.0119055 (W 0.0136834) | 13.3583 ± 0.0449311 (W 0.0260005) | 7.70942 ± 0.00745537 (W 0.0114957) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 6.612 ± 0.021366 (W 0.0131133) | 13.3613 ± 0.0691654 (W 0.114091) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.74236 ± 0.000686222 (W 0.0129503) | 10.0797 ± 0.0441132 (W 0.0259392) | 7.90844 ± 0.0166086 (W 0.0185669) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 6.7862 ± 0.0133589 (W 0.0156585) | 10.3456 ± 0.183595 (W 0.0650568) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 29.7866 ± 0.0331322 (W 0.0539595) | 44.306 ± 0.114467 (W 0.0629696) | 32.3598 ± 0.3244 (W 0.0841449) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 29.8939 ± 0.0561029 (W 0.0300122) | 44.6916 ± 0.292165 (W 0.278571) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 30.1631 ± 0.030227 (W 0.0431272) | 35.2779 ± 0.106387 (W 0.0942574) | 32.7323 ± 0.403015 (W 0.0351138) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 30.152 ± 0.0941849 (W 0.0534579) | 35.6659 ± 0.0210326 (W 0.0861949) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 50.4782 ± 0.0558504 (W 0.0821294) | 95.7313 ± 0.168198 (W 0.540032) | 478.958 ± 1.28464 (W 0.593774) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 9.49× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 57.6385 ± 0.233588 (W 0.159992) | 102.092 ± 0.413037 (W 0.423457) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 158.06 ± 0.242088 (W 0.15219) | 251.992 ± 2.3868 (W 1.87741) | 2010.82 ± 21.5231 (W 3.16134) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 12.72× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 181.67 ± 0.272148 (W 0.525967) | 280.345 ± 1.10461 (W 1.93144) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.91285 ± 0.00654472 (W 0.00141209) | 6.98813 ± 0.00426608 (W 0.00749194) | 10.486 ± 0.0508651 (W 0.0192706) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 5.48× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.9296 ± 0.005715 (W 0.00393982) | 6.99592 ± 0.00851885 (W 0.0158859) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.92687 ± 0.00361141 (W 0.00395246) | 7.00367 ± 0.0667418 (W 0.0107554) | 10.6827 ± 0.115404 (W 0.0166962) | 🔵 colmat 3.63× faster than `faer` | 🔵 colmat 5.54× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.94037 ± 0.00457189 (W 0.00245836) | 7.0183 ± 0.0168598 (W 0.00590276) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.49223 ± 0.111792 (W 0.0131049) | 23.0204 ± 0.0871883 (W 0.0581727) | 70.7877 ± 1.08425 (W 0.297691) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 8.34× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 8.54659 ± 0.0375411 (W 0.0209869) | 23.0874 ± 0.0246197 (W 0.0993827) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.44777 ± 0.0189473 (W 0.0227083) | 23.144 ± 0.0587048 (W 0.0421525) | 71.0874 ± 0.39868 (W 0.120345) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 8.41× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 8.59104 ± 0.0177231 (W 0.0194834) | 23.1925 ± 0.123854 (W 0.109579) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.14928 ± 0.00310644 (W 0.00697876) | 3.15591 ± 0.00275432 (W 0.00805059) | 7.12658 ± 0.0797396 (W 0.0354199) | · | 🔵 colmat 2.26× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 11.2991 ± 0.025989 (W 0.022972) | 11.3422 ± 0.0334731 (W 0.0200162) | 23.699 ± 1.65921 (W 0.437696) | · | 🔵 colmat 2.10× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.15453 ± 0.00277822 (W 0.00637949) | 3.16138 ± 0.00851808 (W 0.00636965) | 6.09497 ± 0.760547 (W 0.0245706) | · | 🔵 colmat 1.93× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 11.2745 ± 0.0347769 (W 0.021591) | 11.3428 ± 0.0382975 (W 0.0283315) | 20.6674 ± 0.49246 (W 0.356953) | · | 🔵 colmat 1.83× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0601 ± 0.0268588 (W 0.00835317) | 12.0674 ± 0.00652868 (W 0.00895497) | 16.148 ± 0.117633 (W 0.0285379) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 40.7625 ± 0.1252 (W 0.0120639) | 40.9339 ± 0.105253 (W 0.0126324) | 44.0115 ± 0.199521 (W 0.0255256) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0798 ± 0.00657133 (W 0.00803122) | 12.0801 ± 0.0104152 (W 0.00744273) | 16.06 ± 0.0112071 (W 0.011581) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 40.7227 ± 0.173343 (W 0.0195417) | 40.813 ± 0.0816158 (W 0.0163375) | 43.967 ± 0.124206 (W 0.0269752) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `3b56d80ae1d19cfe6e06465ee77d20a20c0603f941b8c1e978abe1dc82082f3c`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/extern/upstream-faer --label evo2-large-aocl-j8591 --reps 5 --aa 3 --prime-ms 250 --threads 8 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T153714Z-evo2-large-aocl-j8591/`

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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2925743.961 kHz, median 2969819.0 kHz; max 53.375 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 13312 sample(s))  **WARNING: run0-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (600 sample(s) across 9 cell(s); recorded; run kept).**
</details>

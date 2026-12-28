# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T15:37:02.566065Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.94%, worst 282.86% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 84 of 1020 engine cells exceed 5% and carry `!`; median within-process relative SD 0.29%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 4.33914 ± 0.00560247 (W 0.0281727) | 40.7807 ± 1.84846 (W 1.23085) | - | 🔵 colmat 9.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 8.12236 ± 0.131239 (W 0.0256932) | 16.5822 ± 0.697174 (W 0.105201) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 14.0314 ± 0.0541845 (W 0.130263) | 96.4776 ± 1.00979 (W 1.30686) | - | 🔵 colmat 6.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 23.3591 ± 0.336559 (W 0.060347) | 38.3547 ± 0.126876 (W 0.165234) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.245412 ± 0.00104558 (W 0.00359263) | 0.539142 ± 0.0184945 (W 0.00686382) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.438726 ± 0.00400308 (W 0.00417583) | 0.405006 ± 0.001385 (W 0.00596653) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.241443 ± 0.000218351 (W 0.00122452) | 0.529103 ± 0.0214732 (W 0.0151659) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.431856 ± 0.00218976 (W 0.00158915) | 0.363318 ± 0.00457555 (W 0.00946612) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.906482 ± 0.00448445 (W 0.00639196) | 2.04951 ± 0.0127116 (W 0.0283907) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.83186 ± 0.00931182 (W 0.00521509) | 1.91134 ± 0.0158019 (W 0.0449034) | - | · | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.981479 ± 0.00713828 (W 0.00230609) | 2.14738 ± 0.0139171 (W 0.0311517) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.8153 ± 0.00894468 (W 0.00638002) | 1.39954 ± 0.013847 (W 0.0110862) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 21.2803 ± 0.166852 (W 0.0205549) | 52.9585 ± 1.25845 (W 0.11184) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 25.1348 ± 0.303147 (W 0.18365) | 50.5088 ± 0.484412 (W 0.0699367) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 78.4322 ± 0.461484 (W 0.0974736) | 137.006 ± 0.310812 (W 0.2105) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 77.733 ± 0.316137 (W 0.145672) | 129.148 ± 0.869471 (W 0.282806) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.810624 ± 0.00231467 (W 0.0026602) | 1.3157 ± 0.000888398 (W 0.00251166) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.982489 ± 0.00617421 (W 0.0034106) | 1.76228 ± 0.089157 (W 0.00804434) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 0.823593 ± 0.00414106 (W 0.00237489) | 1.3323 ± 0.00373731 (W 0.00462342) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.00815 ± 0.0128939 (W 0.0037591) | 1.2664 ± 0.00472476 (W 0.00331066) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.66354 ± 0.0125409 (W 0.00566079) | 6.11337 ± 0.0599728 (W 0.00776671) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.2889 ± 0.00934246 (W 0.00494384) | 9.91757 ± 0.0613226 (W 0.0115381) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.73482 ± 0.0182608 (W 0.0100067) | 6.23011 ± 0.022771 (W 0.00637252) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.37365 ± 0.0130815 (W 0.00585924) | 5.61105 ± 0.0622083 (W 0.00583853) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.01679 ± 0.0271111 (W 0.0047433) | 3.94528 ± 0.0830732 (W 0.15531) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.8241 ± 0.185238 (W 0.021956) | 6.491 ± 0.0787222 (W 0.0455479) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 5.55956 ± 0.00212068 (W 0.0091248) | 9.18085 ± 0.0455254 (W 0.223852) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 7.7194 ± 0.0306232 (W 0.0224601) | 16.3424 ± 0.0350264 (W 0.0898157) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.095517 ± 0.000875043 (W 0.000248133) | 0.31596 ± 0.0322979 (W 0.0536908) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.111716 ± 0.000896899 (W 0.000721497) | 0.205294 ± 0.00221068 (W 0.00816881) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.084738 ± 0.000332366 (W 0.00103344) | 0.32377 ± 0.00301742 (W 0.0346469) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.107047 ± 0.00052829 (W 0.000661497) | 0.188774 ± 0.00374051 (W 0.00543035) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.347729 ± 0.00189412 (W 0.00125463) | 0.815113 ± 0.0550652 (W 0.0533037) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.439786 ± 0.00144503 (W 0.001736) | 0.667149 ± 0.0318415 (W 0.0225995) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.337031 ± 0.0015405 (W 0.00223138) | 0.929122 ± 0.0438898 (W 0.0753151) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.485113 ± 0.00949442 (W 0.00125305) | 0.586231 ± 0.00851843 (W 0.0176119) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.059208 ± 0.003108 (W 0.000532456) | 0.063018 ± 0.0005469 (W 0.000308917) | 0.066588 ± 0.000650069 (W 0.000218701) | · | 🔵 colmat 1.12× faster than `lapack-aocl` (marginal: spread 0.78 of the difference) | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.120626 ± 0.00337554 (W 0.000415051) | 0.131186 ± 0.0105801 (W 0.00212008) | 0.139445 ± 0.00113298 (W 0.0012081) | · | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00843 ± 0.000107751 (W 6.79573e-05) | 0.00821 ± 4.93288e-05 (W 7.41633e-05) | 0.00542 ± 1.76163e-05 (W 2.07894e-05) | · | 🔴 colmat 1.56× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00796 ± 7.50355e-05 (W 8.06424e-05) | 0.00769 ± 1e-05 (W 5.19548e-05) | 0.00541 ± 1.09697e-05 (W 2.88097e-05) | · | 🔴 colmat 1.47× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.021999 ± 0.000223681 (W 0.000118348) | 0.028649 ± 0.000311341 (W 0.000261282) | 0.018889 ± 0.000838628 (W 0.000925709) | 🔵 colmat 1.30× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.021219 ± 0.000842872 (W 9.20777e-05) | 0.021019 ± 0.000698403 (W 0.000237578) | 0.019259 ± 0.00124557 (W 0.000227814) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 4.29318 ± 0.019053 (W 0.0129787) | 28.7098 ± 0.246438 (W 0.990478) | - | 🔵 colmat 6.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 5.85144 ± 0.0880428 (W 0.0635222) | 17.1779 ± 2.18203 (W 0.393046) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 13.6948 ± 0.0694584 (W 0.0470764) | 67.9172 ± 0.721631 (W 1.8073) | - | 🔵 colmat 4.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 16.9797 ± 0.114163 (W 0.0616506) | 37.3367 ± 0.235476 (W 0.0788085) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.195444 ± 0.000964382 (W 0.00175258) | 0.494174 ± 0.0141693 (W 0.0122063) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.265671 ± 0.00420297 (W 0.00132692) | 0.370989 ± 0.00332565 (W 0.0100004) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.236613 ± 0.000985493 (W 0.00167213) | 0.511434 ± 0.00361474 (W 0.00837034) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.434406 ± 0.00146473 (W 0.00444321) | 0.34171 ± 0.0125459 (W 0.00839107) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.885231 ± 0.00239874 (W 0.00981172) | 2.02877 ± 0.0197166 (W 0.0364634) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.76409 ± 0.0132302 (W 0.00519695) | 1.67805 ± 0.0303307 (W 0.0547913) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.949561 ± 0.00598962 (W 0.00749244) | 2.03437 ± 0.0172019 (W 0.0215854) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.77461 ± 0.0236024 (W 0.00593533) | 1.33235 ± 0.00441207 (W 0.0178005) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 8.67938 ± 0.0371289 (W 0.0163245) | 53.3054 ± 0.183065 (W 0.184336) | - | 🔵 colmat 6.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 25.4804 ± 0.0465935 (W 0.0620431) | 126.751 ± 0.600804 (W 0.368084) | - | 🔵 colmat 4.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.432597 ± 0.00133781 (W 0.00197963) | 1.48434 ± 0.00699965 (W 0.00854171) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.454586 ± 0.0012155 (W 0.00157441) | 1.53844 ± 0.0114372 (W 0.00971554) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.77363 ± 0.0160811 (W 0.0034314) | 6.10322 ± 0.0332216 (W 0.0237315) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.72222 ± 0.00657627 (W 0.00396243) | 5.76192 ± 0.0240342 (W 0.0267732) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 18.3502 ± 0.830002 (W 0.0115266) | 63.0382 ± 0.675396 (W 1.06727) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 21.9768 ± 0.108267 (W 0.0342485) | 30.4721 ± 0.194387 (W 0.504729) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 60.1045 ± 0.750273 (W 0.280686) | 161.862 ± 0.730497 (W 0.376761) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 64.7869 ± 1.02387 (W 0.0628338) | 78.3415 ± 2.9947 (W 0.629234) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.6216 ± 0.002806 (W 0.00149644) | 1.68815 ± 0.00438498 (W 0.00542498) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.951219 ± 0.00209081 (W 0.00311233) | 1.34258 ± 0.00314892 (W 0.00476161) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.651809 ± 0.00280309 (W 0.0018529) | 1.75115 ± 0.00810956 (W 0.00973527) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.96379 ± 0.0289942 (W 0.00475192) | 1.38531 ± 0.00526591 (W 0.00437238) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 2.91152 ± 0.022058 (W 0.0134675) | 7.18261 ± 0.0132706 (W 0.0304166) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 4.17394 ± 0.0153305 (W 0.0142461) | 5.05703 ± 0.0215451 (W 0.0110626) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.85092 ± 0.00972873 (W 0.00542719) | 6.87729 ± 0.0298875 (W 0.0405423) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 4.1526 ± 0.0130577 (W 0.00601028) | 4.8774 ± 0.191769 (W 0.0107377) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 86.8951 ± 1.27551 (W 0.145479) | 140.454 ± 4.09731 (W 0.487102) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 84.7257 ± 0.753345 (W 0.0768019) | 136.604 ± 4.2838 (W 0.239713) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 226.338 ± 0.759511 (W 0.50282) | 349.498 ± 0.166721 (W 0.189473) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 231.35 ± 0.57221 (W 0.341692) | 355.107 ± 2.35827 (W 0.604671) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.77389 ± 0.00695811 (W 0.00980392) | 7.0947 ± 0.0078337 (W 0.0125526) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.77991 ± 0.0112041 (W 0.00870422) | 7.0868 ± 0.00514247 (W 0.0109953) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.88689 ± 0.00576649 (W 0.0084701) | 5.38923 ± 0.00880158 (W 0.00599646) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.8856 ± 0.00535378 (W 0.00945205) | 5.39941 ± 0.00854282 (W 0.0113662) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 13.8998 ± 0.0833941 (W 0.0285429) | 28.3757 ± 0.0174126 (W 0.0204649) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 13.923 ± 0.0617015 (W 0.0268141) | 28.502 ± 0.155049 (W 0.223555) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 14.1269 ± 0.0651295 (W 0.0217056) | 19.4642 ± 0.0180467 (W 0.0247164) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 14.1044 ± 0.0565606 (W 0.0164177) | 19.4519 ± 0.0225626 (W 0.017016) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 118.927 ± 2.59298 (W 0.267122) | 174.634 ± 0.818412 (W 0.327962) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 135.858 ± 2.38759 (W 1.55099) | 190.569 ± 2.57512 (W 3.44139) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 328.719 ± 0.798059 (W 0.197989) | 454.289 ± 3.10028 (W 0.426077) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 359.771 ± 2.39549 (W 1.31327) | 482.058 ± 7.48921 (W 4.46922) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.24341 ± 0.0125826 (W 0.0073625) | 8.68016 ± 0.00973388 (W 0.00877128) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.2695 ± 0.00875041 (W 0.010351) | 8.70319 ± 0.00437745 (W 0.0117183) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.39486 ± 0.0224138 (W 0.0118596) | 6.37563 ± 0.0231113 (W 0.0075154) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.40743 ± 0.0124786 (W 0.0144837) | 6.40601 ± 0.0155105 (W 0.00912099) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.386 ± 0.0549014 (W 0.0386002) | 34.9164 ± 0.0801795 (W 0.0321209) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 20.2987 ± 0.0726882 (W 0.0291889) | 35.0727 ± 0.223886 (W 0.194853) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 20.5896 ± 0.00924279 (W 0.0361262) | 24.7541 ± 0.0420312 (W 0.0268319) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 20.7363 ± 0.107544 (W 0.0359283) | 25.0002 ± 0.0731211 (W 0.137668) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 34.6787 ± 0.0432883 (W 0.0483554) | 68.8126 ± 1.00812 (W 0.190415) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 39.2672 ± 0.480178 (W 0.141569) | 70.2122 ± 2.6977 (W 0.346637) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1536/b1` | 104.042 ± 0.198803 (W 0.103272) | 179.544 ± 3.0688 (W 0.371311) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 113.598 ± 1.16157 (W 0.371963) | 191.22 ± 2.04712 (W 0.54823) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.49857 ± 0.00164371 (W 0.0021946) | 4.51937 ± 0.0062398 (W 0.00324406) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.50099 ± 0.0114497 (W 0.00372327) | 4.53258 ± 0.0146786 (W 0.00789085) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.52274 ± 0.0072165 (W 0.00412176) | 4.50649 ± 0.00790421 (W 0.00772728) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.52994 ± 0.00292031 (W 0.00323589) | 4.53349 ± 0.00230937 (W 0.0101411) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.54961 ± 0.0448 (W 0.0163218) | 15.4714 ± 0.0343713 (W 0.0244909) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 6.47517 ± 0.0315073 (W 0.0180404) | 15.6419 ± 0.04289 (W 0.00762666) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.53887 ± 0.0171882 (W 0.0103311) | 15.6384 ± 0.0633669 (W 0.0178446) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 6.5469 ± 0.0175358 (W 0.020857) | 15.6826 ± 0.0482759 (W 0.00768785) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.75913 ± 0.0147577 (W 0.00531449) | 6.92744 ± 0.0682105 (W 0.128692) | 9.5546 ± 0.0538885 (W 0.0139334) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 6.88681 ± 0.0441874 (W 0.0295031) | 7.28745 ± 0.0909911 (W 0.0951589) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 10.5955 ± 0.0272425 (W 0.0208565) | 16.7934 ± 0.185087 (W 0.112543) | 21.6872 ± 0.25028 (W 0.0273504) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 19.0955 ± 0.187582 (W 0.0691973) | 18.5084 ± 0.0891277 (W 0.0733434) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.172264 ± 0.000443223 (W 0.00106986) | 0.323339 ± 0.00191234 (W 0.0104975) | 0.219813 ± 0.000478226 (W 0.00114703) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.369498 ± 0.000921074 (W 0.0024233) | 0.393107 ± 0.004432 (W 0.0121294) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.179124 ± 0.000650139 (W 0.00167861) | 0.325229 ± 0.00524614 (W 0.00880711) | 0.224053 ± 0.00292962 (W 0.00145636) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.371288 ± 0.00195697 (W 0.00136732) | 0.355549 ± 0.00450471 (W 0.00709817) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.737386 ± 0.00591607 (W 0.00312778) | 1.24835 ± 0.0278993 (W 0.0320991) | 0.882742 ± 0.0094351 (W 0.00359535) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.58771 ± 0.00808109 (W 0.00371161) | 1.88193 ± 0.0340907 (W 0.0443903) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.794344 ± 0.00288894 (W 0.00224906) | 1.29307 ± 0.0187794 (W 0.025386) | 0.980038 ± 0.00970944 (W 0.00319039) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 1.57641 ± 0.00722866 (W 0.00291006) | 1.36922 ± 0.0115572 (W 0.0260018) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 23.7343 ± 0.1071 (W 0.0206118) | 44.0053 ± 0.225429 (W 0.0469116) | 2485.48 ± 5.44362 (W 0.572061) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 104.72× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 23.7161 ± 0.126407 (W 0.025265) | 41.1716 ± 0.482764 (W 0.135616) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 75.174 ± 1.24965 (W 0.0769754) | 119.62 ± 0.410164 (W 0.12146) | 8915.56 ± 72.3307 (W 7.41261) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 118.60× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 71.7782 ± 0.864989 (W 0.327682) | 110.025 ± 0.57141 (W 0.142714) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.751656 ± 0.00453654 (W 0.00112746) | 1.31647 ± 0.00159609 (W 0.0027469) | 9.12348 ± 0.00549768 (W 0.00484417) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 12.14× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.922341 ± 0.00103712 (W 0.00383529) | 1.90514 ± 0.0887487 (W 0.00635694) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 0.762976 ± 0.00651737 (W 0.00177593) | 1.32878 ± 0.000565058 (W 0.00258962) | 9.3451 ± 0.00267002 (W 0.00373237) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 12.25× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.942779 ± 0.00870422 (W 0.00163101) | 1.27209 ± 0.0993693 (W 0.00643548) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 3.53164 ± 0.0100906 (W 0.00405319) | 6.09915 ± 0.0104269 (W 0.0114501) | 74.0028 ± 0.177609 (W 0.0248247) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 20.95× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.1017 ± 0.016513 (W 0.00652739) | 9.87079 ± 0.0189602 (W 0.0134407) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.51178 ± 0.0066487 (W 0.00394389) | 6.14405 ± 0.0431046 (W 0.00594634) | 73.8903 ± 0.043825 (W 0.0357832) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 21.04× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.13925 ± 0.00648375 (W 0.0140194) | 5.54882 ± 0.00258578 (W 0.00689519) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.79994 ± 0.0191282 (W 0.00231458) | 2.28963 ± 0.198835 (W 0.0628721) | 1.63982 ± 0.00223217 (W 0.00571977) | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.73 of the difference) | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.46188 ± 0.0329771 (W 0.035851) | 2.59187 ± 0.0221361 (W 0.0562236) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.36181 ± 0.0519796 (W 0.00880412) | 6.18408 ± 0.0983098 (W 0.066105) | 4.96326 ± 0.0107255 (W 0.0103648) | 🔵 colmat 1.15× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 6.83906 ± 0.0207637 (W 0.0163469) | 7.2889 ± 0.0166751 (W 0.068304) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.088747 ± 0.000515869 (W 0.000920286) | 0.181604 ± 0.00395096 (W 0.00557998) | 0.092988 ± 0.00231204 (W 0.000988307) | 🔵 colmat 2.05× faster than `faer` | · |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.113696 ± 0.000394394 (W 0.000482625) | 0.208293 ± 0.00226655 (W 0.0132165) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083028 ± 0.00205567 (W 0.000909365) | 0.164655 ± 0.00502425 (W 0.0037532) | 0.099167 ± 0.00169979 (W 0.00221463) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.108287 ± 0.000852301 (W 0.000481048) | 0.183085 ± 0.000192303 (W 0.00973273) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.346149 ± 0.00275606 (W 0.00180161) | 0.536003 ± 0.0140769 (W 0.0234743) | 0.370648 ± 0.00235741 (W 0.00269785) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.440216 ± 0.0012798 (W 0.00122001) | 0.681818 ± 0.0107145 (W 0.0255097) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.340668 ± 0.0028434 (W 0.00281367) | 0.533673 ± 0.00935235 (W 0.0208025) | 0.390388 ± 0.00271325 (W 0.00386539) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.403797 ± 0.00417431 (W 0.00100066) | 0.586751 ± 0.0169922 (W 0.0222808) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.089738 ± 0.00390679 (W 0.0016084) | 0.071577 ± 0.00156479 (W 0.00124899) | 0.113566 ± 0.0012836 (W 0.00104903) | 🔴 colmat 1.25× slower than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.170105 ± 0.00236724 (W 0.00254751) | 0.135526 ± 0.00125906 (W 0.00118137) | 0.211994 ± 0.00878845 (W 0.00118293) | 🔴 colmat 1.26× slower than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.009059 ± 4.3589e-05 (W 8.75745e-05) | 0.008989 ± 4.95681e-05 (W 5.22427e-05) | 0.00437 ± 3.4641e-05 (W 2.77164e-05) | · | 🔴 colmat 2.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00859 ± 5.03322e-05 (W 9.29473e-05) | 0.0082 ± 2.82902e-05 (W 4.34879e-05) | 0.00447 ± 1.1547e-05 (W 1.73868e-05) | · | 🔴 colmat 1.92× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.025369 ± 0.000448944 (W 0.00023635) | 0.033939 ± 0.00120486 (W 0.000136034) | 0.019459 ± 0.000173312 (W 0.000250159) | 🔵 colmat 1.34× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.02407 ± 0.000372179 (W 0.000419149) | 0.025249 ± 0.000229129 (W 0.000316448) | 0.01808 ± 0.000374914 (W 0.000260052) | · | 🔴 colmat 1.33× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.63082 ± 0.000749126 (W 0.0103622) | 6.38505 ± 0.039229 (W 0.102095) | 4.5202 ± 0.413018 (W 0.00762242) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` (marginal: spread 0.91 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1024/b1 [api-inclusive]` | 4.34058 ± 0.0117807 (W 0.0251153) | 6.74403 ± 0.0865364 (W 0.0759581) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 10.1424 ± 0.0084325 (W 0.0186756) | 15.0238 ± 0.0747768 (W 0.184523) | 12.2119 ± 0.111305 (W 0.0196417) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 12.5554 ± 0.0342406 (W 0.0170026) | 17.8158 ± 0.0927286 (W 0.114184) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.169835 ± 0.0013543 (W 0.000801188) | 0.29244 ± 0.00264608 (W 0.0109313) | 0.183674 ± 0.00423907 (W 0.00236614) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` (marginal: spread 0.60 of the difference) |  |
| `solve/n255/b1 [api-inclusive]` | 0.374918 ± 0.0029754 (W 0.00255529) | 0.361158 ± 0.00568684 (W 0.00649843) | - | · | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.173115 ± 0.00116704 (W 0.00120897) | 0.300561 ± 0.00390075 (W 0.00739997) | 0.191914 ± 0.00233329 (W 0.00195401) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.370988 ± 0.00230427 (W 0.00248469) | 0.3344 ± 0.00483561 (W 0.00839695) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.719337 ± 0.00443926 (W 0.00230588) | 1.15254 ± 0.0259541 (W 0.0155571) | 0.665198 ± 0.00653071 (W 0.00211777) | 🔵 colmat 1.60× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.53433 ± 0.00630681 (W 0.00513875) | 1.64424 ± 0.00429585 (W 0.0445322) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.761275 ± 0.00205546 (W 0.00234798) | 1.20698 ± 0.0136918 (W 0.015572) | 0.755025 ± 0.00322868 (W 0.00235343) | 🔵 colmat 1.59× faster than `faer` | · |  |
| `solve/n513/b1 [api-inclusive]` | 1.54568 ± 0.00880073 (W 0.0028572) | 1.29964 ± 0.0162242 (W 0.0147263) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 7.96248 ± 0.0252525 (W 0.00271545) | 9.8186 ± 0.00386967 (W 0.0145009) | 14.2345 ± 0.0100102 (W 0.0187292) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 22.4512 ± 0.190082 (W 0.028375) | 28.1714 ± 0.226832 (W 0.0283047) | 39.2397 ± 0.0877299 (W 0.0260391) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.381688 ± 0.00149342 (W 0.00181589) | 0.811634 ± 0.00691928 (W 0.00261693) | 0.649339 ± 0.00336117 (W 0.00404205) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.391687 ± 0.0017114 (W 0.00228741) | 0.843364 ± 0.0104204 (W 0.00416249) | 0.681079 ± 0.078929 (W 0.00644246) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n511/b1` | 1.59565 ± 0.0127669 (W 0.00620168) | 2.49224 ± 0.0147039 (W 0.0140631) | 2.79425 ± 0.00667626 (W 0.0105951) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 1.53701 ± 0.00841648 (W 0.00822919) | 2.3154 ± 0.011143 (W 0.00950268) | 2.88899 ± 0.0145131 (W 0.0123849) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 15.911 ± 0.0967753 (W 0.0249588) | 17.9663 ± 0.12068 (W 0.0257111) | 52.0397 ± 0.297364 (W 0.0383262) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-aocl` |  |
| `qr/n1024/b1 [api-inclusive]` | 20.6995 ± 0.0282245 (W 0.0766592) | 21.7899 ± 0.212983 (W 0.0407326) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 47.3578 ± 0.520956 (W 0.133718) | 52.7945 ± 0.420677 (W 0.0969354) | 133.167 ± 0.702594 (W 0.0946156) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-aocl` |  |
| `qr/n1536/b1 [api-inclusive]` | 60.0947 ± 0.611212 (W 0.120308) | 64.1589 ± 0.185901 (W 0.6735) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.569542 ± 0.00154893 (W 0.00149609) | 0.994338 ± 0.00566743 (W 0.00228102) | 1.25194 ± 0.00128947 (W 0.00957828) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.884863 ± 0.00283623 (W 0.00266299) | 1.30841 ± 0.00389667 (W 0.00573907) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.584331 ± 0.00115166 (W 0.00173572) | 1.03014 ± 0.00849676 (W 0.00257011) | 1.32587 ± 0.0116761 (W 0.00999302) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 0.898281 ± 0.00516348 (W 0.00924838) | 1.3551 ± 0.00462409 (W 0.00263289) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 2.68407 ± 0.0015886 (W 0.00805884) | 3.58894 ± 0.0196951 (W 0.00926956) | 5.1506 ± 0.019123 (W 0.0194058) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.96089 ± 0.0371939 (W 0.0102524) | 4.9312 ± 0.0136602 (W 0.0127288) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.65994 ± 0.0112997 (W 0.00541458) | 3.47756 ± 0.00695135 (W 0.0121549) | 5.3311 ± 0.0102005 (W 0.0170228) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.91209 ± 0.0403596 (W 0.00768071) | 4.43125 ± 0.184669 (W 0.0139749) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 73.6706 ± 0.155151 (W 0.0671179) | 127.693 ± 1.07218 (W 0.124603) | 159.49 ± 0.988418 (W 0.412756) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-aocl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 73.7323 ± 0.27563 (W 0.0510929) | 129.503 ± 0.928201 (W 0.107256) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 204.06 ± 0.262217 (W 0.805037) | 327.901 ± 3.15009 (W 0.596527) | 365.689 ± 0.742303 (W 1.98487) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 208.578 ± 1.06884 (W 0.746447) | 334.703 ± 1.30433 (W 1.85841) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.77 ± 0.00147585 (W 0.00964706) | 7.11445 ± 0.00986523 (W 0.0104084) | 3.39475 ± 0.0254453 (W 0.00616858) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.77011 ± 0.00937711 (W 0.00850614) | 7.11668 ± 0.0170631 (W 0.0105364) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.89967 ± 0.00480803 (W 0.00795375) | 5.31377 ± 0.0130001 (W 0.00867669) | 3.50964 ± 0.0531425 (W 0.00942804) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.89254 ± 0.00536161 (W 0.00929263) | 5.38484 ± 0.00666815 (W 0.007814) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 13.887 ± 0.0513842 (W 0.0311931) | 28.3728 ± 0.391946 (W 0.0337425) | 21.4203 ± 0.0773105 (W 0.0112517) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 13.867 ± 0.0277691 (W 0.032124) | 28.4224 ± 0.0501525 (W 0.0313658) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 14.0852 ± 0.0217915 (W 0.0277298) | 19.4076 ± 0.0241703 (W 0.024707) | 21.5877 ± 0.179874 (W 0.0122233) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 14.0591 ± 0.0588037 (W 0.0330588) | 19.3502 ± 0.0445877 (W 0.0106454) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 110.018 ± 0.0449839 (W 0.0795301) | 165.995 ± 0.366505 (W 0.174603) | 265.614 ± 13.0652 (W 0.786308) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 125.001 ± 0.50168 (W 0.309902) | 183.036 ± 3.18332 (W 1.19021) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 309.402 ± 0.693324 (W 0.274599) | 438.167 ± 3.24127 (W 0.723407) | 646.757 ± 6.7032 (W 3.45141) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 340.834 ± 3.72024 (W 0.64568) | 465.843 ± 3.53625 (W 3.15302) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.25442 ± 0.00774183 (W 0.0104528) | 8.73121 ± 0.00683378 (W 0.00795029) | 5.87493 ± 0.0365185 (W 0.00908981) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.25911 ± 0.00607479 (W 0.0081234) | 8.75506 ± 0.0111249 (W 0.0200277) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.38562 ± 0.00612757 (W 0.0111434) | 6.37216 ± 0.0365856 (W 0.0085376) | 6.06708 ± 0.0447196 (W 0.0120876) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.39481 ± 0.00862123 (W 0.0100076) | 6.40705 ± 0.0115318 (W 0.0094463) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 20.2979 ± 0.0840431 (W 0.025324) | 34.8237 ± 0.129935 (W 0.0327739) | 31.2177 ± 0.0812465 (W 0.0259184) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 20.3342 ± 0.0385355 (W 0.0236345) | 34.9608 ± 0.0858049 (W 0.171665) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 20.5793 ± 0.0275395 (W 0.0235763) | 24.7414 ± 0.0504209 (W 0.0405505) | 32.4605 ± 0.387058 (W 0.060298) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 20.6095 ± 0.0608806 (W 0.0404842) | 24.8741 ± 0.0335504 (W 0.151349) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 34.2046 ± 0.0905998 (W 0.0432151) | 65.0376 ± 0.106318 (W 0.119109) | 112.812 ± 1.2927 (W 0.784522) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 38.9165 ± 0.178802 (W 0.340064) | 66.0121 ± 0.671789 (W 0.163628) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 102.835 ± 0.415729 (W 0.0517608) | 170.375 ± 0.328482 (W 0.130563) | 295.764 ± 1.73354 (W 5.04586) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 113.449 ± 0.347873 (W 0.366644) | 181.225 ± 0.659619 (W 0.487027) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.49531 ± 0.00585351 (W 0.00256175) | 4.5137 ± 0.00577809 (W 0.00712331) | 3.79024 ± 0.000451931 (W 0.00906669) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.49887 ± 0.00929026 (W 0.00270361) | 4.52159 ± 0.00255936 (W 0.00482632) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.51637 ± 0.00398223 (W 0.00942733) | 4.49882 ± 0.00927529 (W 0.00682233) | 3.85974 ± 0.00598676 (W 0.0158765) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.52403 ± 0.00353636 (W 0.00228048) | 4.54158 ± 0.0329771 (W 0.00402591) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.46118 ± 0.031257 (W 0.0196749) | 15.5197 ± 0.0301362 (W 0.0218188) | 16.359 ± 0.0241908 (W 0.0396996) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 6.48563 ± 0.0225029 (W 0.0140329) | 15.6362 ± 0.0624644 (W 0.0172386) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.42646 ± 0.0298707 (W 0.00906983) | 15.5783 ± 0.00547004 (W 0.00797101) | 16.4324 ± 0.0878615 (W 0.0489155) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 6.47874 ± 0.0261144 (W 0.0116692) | 15.6327 ± 0.0298021 (W 0.010564) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 13.266 ± 0.0644859 (W 0.0645158) | 52.8697 ± 0.439598 (W 1.82057) | - | 🔵 colmat 3.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 20.5791 ± 0.0719457 (W 0.0579383) | 24.9934 ± 0.0694283 (W 0.189424) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 45.6161 ± 0.539836 (W 0.363092) | 119.913 ± 1.10487 (W 3.43352) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 57.7286 ± 0.417163 (W 0.0914287) | 87.0471 ± 1.39001 (W 1.36778) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.476284 ± 0.00286887 (W 0.00203761) | 0.729597 ± 0.00347198 (W 0.00700153) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.901381 ± 0.00406283 (W 0.00336151) | 0.759226 ± 0.00520554 (W 0.0101975) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.500974 ± 0.000798999 (W 0.000890129) | 0.734907 ± 0.00648214 (W 0.0152037) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.90579 ± 0.00165805 (W 0.00332946) | 0.689288 ± 0.0114618 (W 0.0126547) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 2.12949 ± 0.00132516 (W 0.00483225) | 3.14335 ± 0.0982914 (W 0.0390131) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 3.7416 ± 0.00540505 (W 0.00597116) | 3.13346 ± 0.0100624 (W 0.0557144) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.24668 ± 0.0085579 (W 0.00627253) | 3.17491 ± 0.0160482 (W 0.0307237) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.87774 ± 0.0348443 (W 0.0118032) | 2.97914 ± 0.0458474 (W 0.0655842) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 48.2089 ± 0.311436 (W 0.142747) | 84.1256 ± 3.62471 (W 0.10378) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 55.1925 ± 0.20035 (W 0.10206) | 83.0522 ± 0.469217 (W 0.778275) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 238.859 ± 1.5287 (W 1.1279) | 294.491 ± 1.12608 (W 0.786891) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 228.525 ± 1.63544 (W 1.54882) | 307.284 ± 3.57596 (W 1.76939) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.24551 ± 0.0061178 (W 0.00473182) | 2.86481 ± 0.0128549 (W 0.00391348) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.61998 ± 0.00621619 (W 0.00393342) | 3.86769 ± 0.00615311 (W 0.00529814) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.28259 ± 0.00479645 (W 0.00358561) | 2.90685 ± 0.0103486 (W 0.00463434) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.66108 ± 0.00457433 (W 0.00494094) | 2.91111 ± 0.00516631 (W 0.00283861) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.99732 ± 0.0412041 (W 0.0177343) | 12.4683 ± 0.0298475 (W 0.0151156) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 8.29851 ± 0.0179907 (W 0.0180854) | 16.3483 ± 0.0105016 (W 0.0117297) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 7.0552 ± 0.0023964 (W 0.00483075) | 12.6203 ± 0.0280502 (W 0.00862955) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.47949 ± 0.031767 (W 0.0219837) | 12.2149 ± 0.0481778 (W 0.0115058) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.80917 ± 0.0353585 (W 0.00401498) | 9.72734 ± 0.181418 (W 0.154355) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 7.53589 ± 0.0883411 (W 0.0180384) | 12.6136 ± 20.2117 (W 0.177689) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 17.8558 ± 0.122724 (W 0.0306878) | 23.9983 ± 0.138448 (W 0.262561) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 29.1517 ± 0.163161 (W 0.0846337) | 40.0923 ± 2.03802 (W 0.1881) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.242373 ± 0.00104127 (W 0.00171833) | 0.975869 ± 0.00682455 (W 0.00861395) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.275321 ± 0.000640937 (W 0.00105117) | 0.417227 ± 0.00139159 (W 0.00494495) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.220873 ± 0.00032078 (W 0.00145747) | 0.983298 ± 0.000614207 (W 0.0153904) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.250062 ± 0.000455302 (W 0.00105854) | 0.387257 ± 0.00319901 (W 0.00582265) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.966529 ± 0.00490105 (W 0.00318829) | 2.67982 ± 0.00238647 (W 0.0556496) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 1.22527 ± 0.0184172 (W 0.00201645) | 1.45291 ± 0.0470115 (W 0.0765857) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.9447 ± 0.00431184 (W 0.00131679) | 2.69824 ± 0.0842277 (W 0.0591136) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.36413 ± 0.00183364 (W 0.038389) | 1.39522 ± 0.0398037 (W 0.0364487) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.114387 ± 0.00405373 (W 0.00102493) | 0.127666 ± 0.00581901 (W 0.00111103) | 0.157755 ± 0.00922004 (W 0.00141137) | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1536/b1` | 0.216803 ± 0.00388209 (W 0.00149826) | 0.272674 ± 0.00793755 (W 0.00149765) | 0.362539 ± 0.00731522 (W 0.00165449) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01442 ± 0.000142432 (W 0.000116316) | 0.015849 ± 0.000339706 (W 6.06243e-05) | 0.01241 ± 0.000190788 (W 6.77444e-05) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01399 ± 5.50757e-05 (W 5.91633e-05) | 0.015429 ± 4.04145e-05 (W 8.35841e-05) | 0.012289 ± 5.50757e-06 (W 3.12298e-05) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.039589 ± 0.00375836 (W 0.000230519) | 0.059548 ± 0.000935539 (W 0.0012834) | 0.043159 ± 0.00289335 (W 0.000186837) | 🔵 colmat 1.50× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n513/b1` | 0.036928 ± 0.000614451 (W 0.000288252) | 0.041629 ± 0.00110163 (W 0.000201639) | 0.048299 ± 0.000770487 (W 0.000243582) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 13.2605 ± 0.0993422 (W 0.0394745) | 39.028 ± 1.63166 (W 1.029) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 16.4761 ± 0.122476 (W 0.0744019) | 33.0522 ± 38.5309 (W 0.236753) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 45.4143 ± 0.203666 (W 0.494478) | 99.201 ± 1.02208 (W 1.46442) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 57.0758 ± 0.593955 (W 0.158949) | 87.4487 ± 2.06552 (W 0.634916) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.416376 ± 0.00214916 (W 0.00142887) | 0.712167 ± 0.00558013 (W 0.00657571) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.894421 ± 0.00631887 (W 0.00340792) | 0.686428 ± 0.0014216 (W 0.00965336) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.494204 ± 0.0010831 (W 0.00275714) | 0.729106 ± 0.00229266 (W 0.0114591) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.909491 ± 0.00714209 (W 0.00299982) | 0.669988 ± 0.0100448 (W 0.0145454) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 2.10425 ± 0.00437125 (W 0.00601405) | 3.12847 ± 0.0540264 (W 0.0587878) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.71967 ± 0.0124892 (W 0.00614042) | 3.03487 ± 0.0630305 (W 0.0504201) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 2.1763 ± 0.00765549 (W 0.0028246) | 3.19107 ± 0.044238 (W 0.0505026) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.84017 ± 0.0124554 (W 0.0052637) | 2.93851 ± 0.0408963 (W 0.0556651) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 25.2391 ± 0.073444 (W 0.0446661) | 65.4308 ± 1.18481 (W 0.720064) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 83.723 ± 0.357778 (W 0.268888) | 162.946 ± 1.03569 (W 0.242845) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.90475 ± 0.00278505 (W 0.00247736) | 2.01799 ± 0.00916079 (W 0.00743076) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.934699 ± 0.00353173 (W 0.00189039) | 2.07232 ± 0.00157582 (W 0.00584621) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 4.3514 ± 0.0264362 (W 0.0106778) | 8.40453 ± 0.00909992 (W 0.0340611) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 4.15932 ± 0.0261039 (W 0.00708714) | 8.84561 ± 0.0384895 (W 0.0373802) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 53.1412 ± 1.34854 (W 0.0429734) | 94.3067 ± 1.0648 (W 0.707858) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 65.191 ± 0.677358 (W 0.0537532) | 77.705 ± 15.0402 (W 2.79072) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 180.778 ± 0.377413 (W 0.900074) | 259.977 ± 0.634209 (W 0.299775) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 198.628 ± 0.351795 (W 0.381014) | 230.013 ± 0.622363 (W 0.70647) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.48071 ± 0.00489963 (W 0.00250565) | 2.64423 ± 0.0135009 (W 0.00592765) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 2.13092 ± 0.0109705 (W 0.00485181) | 2.69623 ± 0.0122744 (W 0.0133996) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.53663 ± 0.00243188 (W 0.00338699) | 2.71369 ± 0.00541905 (W 0.00701586) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 2.19736 ± 0.00277922 (W 0.00535887) | 2.74991 ± 0.0151676 (W 0.00565798) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 8.19145 ± 0.030059 (W 0.0147879) | 12.2985 ± 0.0903755 (W 0.0418503) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 10.6112 ± 0.0307215 (W 0.0159244) | 11.8085 ± 0.0869818 (W 0.0256077) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 8.11663 ± 0.0121603 (W 0.0143862) | 12.814 ± 0.0195998 (W 0.0349034) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 10.5347 ± 0.0124748 (W 0.0177065) | 11.7641 ± 0.0179945 (W 0.0165229) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 167.785 ± 38.3924 (W 0.782616) | 220.016 ± 26.9673 (W 3.939) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 141.709 ± 3.64109 (W 0.647632) | 208.772 ± 2.53056 (W 0.472835) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 558.733 ± 7.52318 (W 2.63759) | 707.113 ± 7.65128 (W 1.51883) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 571.469 ± 3.52275 (W 1.50891) | 712.26 ± 8.49495 (W 2.22093) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.7313 ± 0.0632066 (W 0.0180189) | 10.8272 ± 0.107332 (W 0.0172697) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 4.72133 ± 0.00558682 (W 0.0270653) | 10.7285 ± 0.0584242 (W 0.0131384) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.88317 ± 0.0115915 (W 0.0214935) | 8.19558 ± 0.0207807 (W 0.029746) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 4.89678 ± 0.0153216 (W 0.0128136) | 8.23023 ± 0.125348 (W 0.0100677) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 22.3095 ± 0.154289 (W 0.0687468) | 37.8102 ± 0.206956 (W 0.0797981) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 22.2815 ± 0.102432 (W 0.0635563) | 37.9656 ± 0.408792 (W 0.055235) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 22.7926 ± 0.0658891 (W 0.108951) | 29.7674 ± 0.102124 (W 0.024468) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 22.6715 ± 0.077114 (W 0.0687019) | 29.809 ± 0.0672062 (W 0.0334364) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 221.85 ± 41.2929 (W 0.144523) | 315.571 ± 14.9953 (W 0.453032) | - | 🔵 colmat 1.42× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 261.829 ± 21.0991 (W 1.6676) | 322.653 ± 18.7692 (W 7.9268) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1536/b1` | 797.692 ± 5.06166 (W 0.652198) | 946.766 ± 1.87274 (W 2.53643) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 854.351 ± 7.08858 (W 5.3925) | 1006.7 ± 3.7193 (W 4.75229) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.16904 ± 0.0333115 (W 0.0292847) | 13.3586 ± 0.107666 (W 0.0200011) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 7.18035 ± 0.0230455 (W 0.0117739) | 13.2962 ± 0.0955808 (W 0.0274948) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.36131 ± 0.0198071 (W 0.0154492) | 10.097 ± 0.0473092 (W 0.0106095) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 7.38073 ± 0.00420666 (W 0.0187487) | 10.3123 ± 0.107578 (W 0.0164862) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 35.4272 ± 0.0788806 (W 0.0837987) | 52.1188 ± 1.10714 (W 0.0881661) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 35.3665 ± 0.13986 (W 0.102667) | 50.6245 ± 0.0840059 (W 0.374418) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 35.8207 ± 0.0440581 (W 0.0593621) | 41.7024 ± 0.0759218 (W 0.0413535) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 35.9256 ± 0.199084 (W 0.110029) | 41.8758 ± 0.0111891 (W 0.0477612) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 89.6304 ± 0.150965 (W 0.0673097) | 129.611 ± 0.173878 (W 0.12921) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 96.911 ± 0.193802 (W 0.286048) | 139.446 ± 2.85367 (W 0.554065) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 290.333 ± 1.0757 (W 0.475743) | 373.451 ± 0.269293 (W 0.350301) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 313.467 ± 0.988238 (W 1.12523) | 399.431 ± 0.534563 (W 0.751705) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.44728 ± 0.00139564 (W 0.00403137) | 7.03835 ± 0.0305332 (W 0.00886104) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 2.45077 ± 0.00149142 (W 0.00607256) | 7.05585 ± 0.0165437 (W 0.00609515) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.46061 ± 0.00786394 (W 0.00516549) | 7.03233 ± 0.0032989 (W 0.00604223) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 2.47724 ± 0.00555294 (W 0.00552911) | 7.02839 ± 0.00634368 (W 0.0117653) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 13.3983 ± 0.0395684 (W 0.0110697) | 26.0184 ± 0.125744 (W 0.0240404) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 13.4551 ± 0.0258819 (W 0.0235522) | 25.9996 ± 0.115537 (W 0.205439) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 13.446 ± 0.0588739 (W 0.0461317) | 26.0091 ± 0.0660088 (W 0.0266248) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 13.5072 ± 0.0478949 (W 0.0100352) | 26.0865 ± 0.0293152 (W 0.126061) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 11.2096 ± 0.00539521 (W 0.0122775) | 14.8639 ± 0.0713288 (W 0.222481) | 19.7162 ± 0.128828 (W 0.0154037) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 18.3881 ± 0.0866796 (W 0.0528298) | 16.1808 ± 0.0774835 (W 0.220219) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 35.1966 ± 0.0382844 (W 0.0532398) | 42.7808 ± 0.465293 (W 0.736311) | 65.6535 ± 0.724677 (W 0.0692056) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 52.3102 ± 0.90362 (W 0.254488) | 65.5481 ± 0.724816 (W 0.682205) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.405687 ± 0.00303778 (W 0.00103463) | 0.60002 ± 0.00516545 (W 0.00859299) | 0.31496 ± 0.0063231 (W 0.00211834) | 🔵 colmat 1.48× faster than `faer` | 🔴 colmat 1.29× slower than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.822733 ± 0.00261881 (W 0.00427782) | 0.754135 ± 0.00137209 (W 0.0113185) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.424506 ± 0.000773908 (W 0.00168769) | 0.61076 ± 0.00374793 (W 0.0168366) | 0.32389 ± 0.00109254 (W 0.0020152) | 🔵 colmat 1.44× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.830893 ± 0.00178548 (W 0.00265467) | 0.670709 ± 0.0098355 (W 0.0119895) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.93089 ± 0.00300292 (W 0.00528789) | 2.69088 ± 0.0438526 (W 0.0581501) | 1.80907 ± 0.00375326 (W 0.00231745) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 3.46911 ± 0.0411666 (W 0.00510292) | 3.16598 ± 0.031204 (W 0.0728649) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.01157 ± 0.00120966 (W 0.00227202) | 2.76501 ± 0.0267292 (W 0.0483533) | 1.84641 ± 0.0281597 (W 0.00325704) | 🔵 colmat 1.37× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `lu/n513/b1 [api-inclusive]` | 3.57466 ± 0.0490091 (W 0.0166569) | 2.96879 ± 0.0468033 (W 0.0535531) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 51.6541 ± 0.0462258 (W 0.0359629) | 76.3093 ± 0.515643 (W 0.061289) | 7620.58 ± 10.5031 (W 4.89955) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 147.53× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 53.468 ± 0.494392 (W 0.212858) | 73.9861 ± 19.0011 (W 0.27254) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 228.917 ± 5.08507 (W 0.602082) | 279.1 ± 1.42361 (W 1.20551) | 25875.3 ± 108.107 (W 49.57) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 113.03× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 226.921 ± 0.56343 (W 0.900654) | 285.073 ± 10.9575 (W 1.07402) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.16244 ± 0.0084311 (W 0.00338679) | 2.94656 ± 0.0635604 (W 0.00509423) | 114.445 ± 0.450085 (W 0.0533751) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 98.45× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.52166 ± 0.0119754 (W 0.00495553) | 3.85927 ± 0.0163282 (W 0.00839177) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.18455 ± 0.00663007 (W 0.00221801) | 2.91368 ± 0.0130307 (W 0.0020991) | 117.408 ± 0.35377 (W 0.060646) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 99.12× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.58157 ± 0.0102108 (W 0.00365297) | 2.90681 ± 0.0483554 (W 0.00913365) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 6.71752 ± 0.0112097 (W 0.0041333) | 12.4801 ± 0.00435867 (W 0.0104694) | 926.071 ± 2.39566 (W 0.477883) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 137.86× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 7.9967 ± 0.0395603 (W 0.00989791) | 16.3836 ± 0.0412068 (W 0.0207782) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.81581 ± 0.0419798 (W 0.0103084) | 12.6045 ± 0.0529454 (W 0.0318823) | 935.874 ± 4.04086 (W 0.147989) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 137.31× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 8.14971 ± 0.0336145 (W 0.0114446) | 12.1548 ± 0.0151725 (W 0.0149723) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.55508 ± 0.00736599 (W 0.00427249) | 6.40503 ± 0.0837872 (W 0.20796) | 5.94381 ± 0.00740192 (W 0.0227895) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 6.70883 ± 0.0333576 (W 0.00850173) | 7.16003 ± 0.0545834 (W 0.103193) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 17.7101 ± 0.106312 (W 0.0404727) | 19.1505 ± 0.367479 (W 0.3185) | 17.1703 ± 0.0110617 (W 0.0309043) | 🔵 colmat 1.08× faster than `faer` | · |  |
| `cholesky/n1536/b1 [api-inclusive]` | 27.2766 ± 0.0796097 (W 0.0862319) | 30.9091 ± 0.282393 (W 0.290341) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.235073 ± 0.000719236 (W 0.00102592) | 0.351179 ± 0.001583 (W 0.00224656) | 0.366528 ± 0.00205169 (W 0.00384312) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.280111 ± 0.00281385 (W 0.00133196) | 0.417947 ± 0.00272192 (W 0.00388015) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.213883 ± 0.000735459 (W 0.00151831) | 0.340599 ± 0.00631691 (W 0.00714119) | 0.408547 ± 0.00376793 (W 0.00379763) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.251302 ± 0.00137613 (W 0.00144024) | 0.389957 ± 0.000750822 (W 0.0066501) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.94346 ± 0.00288072 (W 0.00192818) | 1.2514 ± 0.00808549 (W 0.0595414) | 1.21079 ± 0.00533978 (W 0.010979) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 1.09797 ± 0.00446337 (W 0.00186624) | 1.43936 ± 0.0114077 (W 0.0389519) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.920171 ± 0.00322949 (W 0.00157017) | 1.2405 ± 0.0343856 (W 0.0492759) | 1.25813 ± 0.0055153 (W 0.00413029) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.23219 ± 0.00826882 (W 0.00855646) | 1.34285 ± 0.0500624 (W 0.0438284) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.148275 ± 0.00645379 (W 0.00534264) | 0.120006 ± 0.00126265 (W 0.000825536) | 0.187104 ± 0.00335106 (W 0.000912915) | 🔴 colmat 1.24× slower than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.28854 ± 0.0189014 (W 0.00514953) | 0.289271 ± 0.00139841 (W 0.00155163) | 0.414396 ± 0.0116044 (W 0.00301344) | · | 🔵 colmat 1.44× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.019049 ± 0.00035473 (W 0.000942545) | 0.01657 ± 0.00016553 (W 7.4137e-05) | 0.01296 ± 0.000285132 (W 0.000113579) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.47× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01827 ± 0.000601839 (W 0.000804652) | 0.01621 ± 0.0001006 (W 6.42051e-05) | 0.01274 ± 0.000230775 (W 6.75226e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.43× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.049578 ± 0.00155788 (W 0.0028077) | 0.060489 ± 0.000200301 (W 0.000343688) | 0.046759 ± 0.000492643 (W 0.000211897) | 🔵 colmat 1.22× faster than `faer` | · | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.047659 ± 0.000547814 (W 0.00314209) | 0.046169 ± 0.000678408 (W 0.000595965) | 0.047929 ± 0.00103142 (W 0.00110622) | · | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 11.0434 ± 0.0221784 (W 0.0156882) | 14.2472 ± 0.114938 (W 0.232056) | 15.7729 ± 0.0770164 (W 0.0488534) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `solve/n1024/b1 [api-inclusive]` | 13.0707 ± 0.0136408 (W 0.0212639) | 16.1707 ± 0.0364043 (W 0.182529) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 35.294 ± 0.0561344 (W 0.0426098) | 42.3932 ± 0.270202 (W 0.434521) | 54.9906 ± 0.379113 (W 0.052515) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 52.3888 ± 0.119561 (W 0.0959367) | 64.366 ± 0.582436 (W 0.493772) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.405337 ± 0.00357747 (W 0.00389686) | 0.596471 ± 0.0047285 (W 0.0150744) | 0.284361 ± 0.00608789 (W 0.00133412) | 🔵 colmat 1.47× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-aocl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.823254 ± 0.00812008 (W 0.00226341) | 0.674748 ± 0.00705425 (W 0.00956108) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.422227 ± 0.0011664 (W 0.00151179) | 0.6181 ± 0.0101561 (W 0.0172509) | 0.30833 ± 0.00134933 (W 0.00219871) | 🔵 colmat 1.46× faster than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.838303 ± 0.00279056 (W 0.00224472) | 0.683677 ± 0.0078446 (W 0.0150278) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.92315 ± 0.00378107 (W 0.00465936) | 2.72835 ± 0.0297776 (W 0.0691099) | 1.73434 ± 0.0174722 (W 0.00182909) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 3.43888 ± 0.0143202 (W 0.0161743) | 3.03354 ± 0.0493904 (W 0.0579584) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.97809 ± 0.00416784 (W 0.00562599) | 2.7586 ± 0.0223888 (W 0.0558536) | 1.77995 ± 0.00412391 (W 0.00432049) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` |  |
| `solve/n513/b1 [api-inclusive]` | 3.54285 ± 0.0187509 (W 0.00335653) | 3.00818 ± 0.0318239 (W 0.0486532) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 23.26 ± 0.157399 (W 0.0153488) | 26.3597 ± 0.0739646 (W 0.0286298) | 57.9039 ± 4.02092 (W 0.106717) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n1536/b1` | 72.3981 ± 0.135149 (W 0.0398677) | 79.8282 ± 0.484336 (W 0.0705741) | 129.788 ± 6.26674 (W 0.207663) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.842443 ± 0.00126085 (W 0.00183979) | 1.42809 ± 0.00414074 (W 0.00360305) | 1.41479 ± 0.00823468 (W 0.00842148) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.859903 ± 0.00569522 (W 0.00157465) | 1.45824 ± 0.00954654 (W 0.0041819) | 1.40034 ± 0.00361427 (W 0.00857837) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 4.1563 ± 0.0187967 (W 0.00988568) | 5.16786 ± 0.00764941 (W 0.00920334) | 5.62467 ± 0.0230798 (W 0.0108652) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 3.9367 ± 0.0168636 (W 0.00746743) | 5.10522 ± 0.0222908 (W 0.0100028) | 5.75559 ± 0.0493458 (W 0.0173623) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 51.5732 ± 0.299593 (W 0.145668) | 54.443 ± 0.395078 (W 0.0562245) | 89.8812 ± 3.66954 (W 0.302229) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 62.5632 ± 0.17768 (W 0.198757) | 64.7963 ± 0.654297 (W 1.40831) | - | · | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 167.08 ± 1.09905 (W 0.114441) | 173.117 ± 0.610843 (W 0.268731) | 282.587 ± 13.6123 (W 1.35319) | · | 🔵 colmat 1.69× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 194.505 ± 1.49823 (W 0.34377) | 207.727 ± 1.19265 (W 1.4598) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.41483 ± 0.00547274 (W 0.00158745) | 2.03001 ± 0.00254113 (W 0.0048834) | 2.48068 ± 0.00297506 (W 0.0108297) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 2.0571 ± 0.00336471 (W 0.00578293) | 2.6565 ± 0.0042041 (W 0.00623169) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.44498 ± 0.00338387 (W 0.00121152) | 2.06652 ± 0.00238811 (W 0.00676713) | 2.48802 ± 0.011728 (W 0.0148289) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 2.1181 ± 0.00573325 (W 0.00266085) | 2.71848 ± 0.00566476 (W 0.00885415) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 7.95005 ± 0.0373211 (W 0.0158953) | 8.98711 ± 0.023516 (W 0.0143679) | 10.9239 ± 0.0165972 (W 0.0226675) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 10.3673 ± 0.0430943 (W 0.0148287) | 11.5824 ± 0.0940368 (W 0.0145651) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 7.82826 ± 0.125117 (W 0.00807172) | 9.0771 ± 0.0263801 (W 0.0265123) | 11.2026 ± 0.0439149 (W 0.0298927) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 10.2364 ± 0.0320382 (W 0.0111422) | 11.5919 ± 0.0456439 (W 0.0175769) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 132.489 ± 0.645198 (W 0.640399) | 197.693 ± 7.45973 (W 0.356415) | 167.776 ± 0.203827 (W 1.32056) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 133.061 ± 0.880859 (W 0.763081) | 197.307 ± 1.66388 (W 0.186004) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 531.436 ± 4.93891 (W 1.28739) | 671.795 ± 0.265966 (W 1.67917) | 536.972 ± 16.1606 (W 3.12031) | 🔵 colmat 1.26× faster than `faer` | · | `!` between-start range over 5% |
| `svd_values/n1536/b1 [api-inclusive]` | 542.751 ± 4.33706 (W 1.60747) | 681.389 ± 4.63301 (W 4.94306) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 4.75213 ± 0.00902018 (W 0.0248406) | 10.8274 ± 0.142523 (W 0.0174583) | 4.54385 ± 0.0381048 (W 0.0136489) | 🔵 colmat 2.28× faster than `faer` | · |  |
| `svd_values/n255/b1 [api-inclusive]` | 4.76481 ± 0.0209658 (W 0.0144378) | 10.6878 ± 0.0127541 (W 0.00989278) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.93725 ± 0.0132648 (W 0.0158864) | 8.19027 ± 0.0373398 (W 0.0104991) | 4.6038 ± 0.0561217 (W 0.00766186) | 🔵 colmat 1.66× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 4.90367 ± 0.0361638 (W 0.0253337) | 8.19987 ± 0.0231246 (W 0.013139) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 22.2262 ± 0.146101 (W 0.0447606) | 38.1621 ± 0.165418 (W 0.081053) | 21.418 ± 0.104866 (W 0.0235003) | 🔵 colmat 1.72× faster than `faer` | · |  |
| `svd_values/n511/b1 [api-inclusive]` | 22.5098 ± 0.278203 (W 0.130995) | 37.6419 ± 0.256832 (W 0.102052) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 22.7226 ± 0.0921876 (W 0.096828) | 29.7505 ± 0.147738 (W 0.0697711) | 22.253 ± 0.135786 (W 0.0187291) | 🔵 colmat 1.31× faster than `faer` | · |  |
| `svd_values/n513/b1 [api-inclusive]` | 22.9034 ± 0.252715 (W 0.0731421) | 29.8357 ± 0.0625422 (W 0.0664951) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 212.696 ± 0.427884 (W 0.228115) | 279.618 ± 30.0486 (W 0.360024) | 338.51 ± 18.6951 (W 3.47494) | 🔵 colmat 1.31× faster than `faer` (marginal: spread 0.78 of the difference) | 🔵 colmat 1.59× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 240.542 ± 1.40698 (W 0.471717) | 313.678 ± 3.87833 (W 9.58105) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 782.477 ± 5.27074 (W 0.77457) | 932.875 ± 10.7266 (W 0.96466) | 974.734 ± 15.9959 (W 2.29246) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 840.575 ± 5.22692 (W 4.51921) | 993.757 ± 1.69488 (W 4.04139) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.1853 ± 0.032524 (W 0.0224256) | 13.3529 ± 0.0434947 (W 0.016875) | 8.42701 ± 0.0260636 (W 0.00868797) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 7.1863 ± 0.0110315 (W 0.0191681) | 13.3942 ± 0.0501654 (W 0.0238084) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.35884 ± 0.0339971 (W 0.0164559) | 10.1025 ± 0.110776 (W 0.0124323) | 8.61511 ± 0.0086583 (W 0.0162148) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 7.41115 ± 0.0231415 (W 0.0174344) | 10.1267 ± 0.0222464 (W 0.0285458) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 35.3409 ± 0.186352 (W 0.0726882) | 52.3689 ± 2.85573 (W 0.104791) | 39.8377 ± 0.503014 (W 0.0478279) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n511/b1 [api-inclusive]` | 35.5781 ± 0.158008 (W 0.0880359) | 50.384 ± 0.109558 (W 0.269014) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 35.7539 ± 0.121044 (W 0.0618471) | 41.483 ± 0.133585 (W 0.0362318) | 40.6309 ± 0.0776725 (W 0.120472) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 35.92 ± 0.114625 (W 0.0521011) | 41.6351 ± 0.0440876 (W 0.0678625) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 88.9891 ± 0.1673 (W 0.10051) | 126.286 ± 0.27153 (W 0.118888) | 499.294 ± 9.77291 (W 0.497827) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 5.61× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 96.2376 ± 0.043614 (W 0.224742) | 133.459 ± 0.374693 (W 0.368165) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 287.759 ± 0.327641 (W 0.258621) | 364.218 ± 0.498311 (W 0.291928) | 2050.64 ± 7.59043 (W 3.07038) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 7.13× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 311.17 ± 0.18508 (W 0.524747) | 390.49 ± 0.563886 (W 0.661486) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.4435 ± 0.00536989 (W 0.00833496) | 7.03906 ± 0.0194531 (W 0.00603626) | 10.536 ± 0.0554819 (W 0.0157048) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 4.31× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.44776 ± 0.00895889 (W 0.0048929) | 7.06426 ± 0.0177797 (W 0.00924792) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.46505 ± 0.00887579 (W 0.00657132) | 7.03435 ± 0.00996335 (W 0.00323259) | 10.6314 ± 0.073599 (W 0.0104091) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 4.31× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.49164 ± 0.00802753 (W 0.00515607) | 7.04276 ± 0.00251123 (W 0.00624249) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 13.3053 ± 0.015872 (W 0.0149198) | 26.3845 ± 0.288114 (W 0.0244815) | 71.5936 ± 0.635917 (W 0.283555) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 5.38× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 13.4037 ± 0.0238425 (W 0.00984285) | 25.9394 ± 0.0776687 (W 0.211043) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 13.2681 ± 0.0286837 (W 0.0131198) | 25.9697 ± 0.0488627 (W 0.0165389) | 70.7539 ± 0.906722 (W 0.0766942) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 5.33× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 13.3445 ± 0.0594934 (W 0.0126044) | 26.0519 ± 0.114747 (W 0.183346) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.16497 ± 0.0100237 (W 0.00724822) | 6.1698 ± 0.00604554 (W 0.00315019) | 11.4643 ± 0.197704 (W 0.0633521) | · | 🔵 colmat 1.86× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 21.6309 ± 1.05039 (W 0.0310398) | 21.9142 ± 1.14829 (W 0.0139884) | 41.1362 ± 0.275956 (W 0.104077) | · | 🔵 colmat 1.90× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.16814 ± 0.0176495 (W 0.0108019) | 6.16794 ± 0.0286408 (W 0.00638987) | 11.4141 ± 0.362079 (W 0.0484214) | · | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 21.8183 ± 0.0821622 (W 0.0127185) | 21.7883 ± 0.212323 (W 0.0200945) | 40.8715 ± 0.456015 (W 0.101419) | · | 🔵 colmat 1.87× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.7757 ± 0.074665 (W 0.0125055) | 23.8058 ± 0.00984617 (W 0.0178085) | 31.9855 ± 0.422373 (W 0.0274489) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 80.3285 ± 0.0759128 (W 0.0384779) | 80.3803 ± 0.267503 (W 0.0380281) | 83.1564 ± 0.173114 (W 0.0507812) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.8526 ± 0.072199 (W 0.0166884) | 23.849 ± 0.0581779 (W 0.0106441) | 31.8362 ± 0.935277 (W 0.0174373) | · | 🔵 colmat 1.33× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 80.6384 ± 0.408827 (W 0.0476227) | 80.391 ± 0.197693 (W 0.0572877) | 83.2056 ± 0.0137027 (W 0.0418859) | · | · |  |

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
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/extern/upstream-faer --label evo2-large-aocl-j8590 --reps 5 --aa 3 --prime-ms 250 --threads 4 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T135405Z-evo2-large-aocl-j8590/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2939946.783 kHz, median 2968658.0 kHz; max 71.85 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 16060 sample(s))  **WARNING: run0-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (595 sample(s) across 9 cell(s); recorded; run kept).**
</details>

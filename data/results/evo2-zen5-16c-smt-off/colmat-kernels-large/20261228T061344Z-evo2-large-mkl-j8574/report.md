# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T06:55:48.777871Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.83%, worst 58.83% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 70 of 1020 engine cells exceed 5% and carry `!`; median within-process relative SD 0.34%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.03783 ± 0.0187485 (W 0.0134079) | 32.1216 ± 0.12537 (W 0.260337) | - | 🔵 colmat 10.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 7.09297 ± 0.0289959 (W 0.0214563) | 14.8119 ± 0.338679 (W 0.0651536) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 8.62327 ± 0.0386472 (W 0.0325445) | 75.9429 ± 0.501936 (W 0.449384) | - | 🔵 colmat 8.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 19.1567 ± 0.291142 (W 0.124263) | 34.6685 ± 0.0386254 (W 0.0902981) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.249262 ± 0.000463069 (W 0.00158878) | 0.567442 ± 0.020351 (W 0.0139115) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.426127 ± 0.00344013 (W 0.00168756) | 0.412897 ± 0.0210394 (W 0.0154278) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.211843 ± 0.000308275 (W 0.00175479) | 0.560972 ± 0.0145008 (W 0.023518) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.426516 ± 0.00149125 (W 0.00230904) | 0.358889 ± 0.0192251 (W 0.0181551) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.701548 ± 0.000932166 (W 0.00467191) | 2.13995 ± 0.0193773 (W 0.0436547) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.66511 ± 0.00599968 (W 0.00455015) | 1.87635 ± 0.0304395 (W 0.0403141) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.736227 ± 0.00168832 (W 0.00256028) | 2.24913 ± 0.0150722 (W 0.0577952) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.6535 ± 0.00719779 (W 0.00541137) | 1.40654 ± 0.0249748 (W 0.0475994) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.001 ± 0.026098 (W 0.0122998) | 43.8529 ± 0.615555 (W 0.0520629) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 15.7803 ± 0.150001 (W 0.0287309) | 43.3063 ± 1.22154 (W 1.05592) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 41.0356 ± 0.0845501 (W 0.0626669) | 103.902 ± 0.505895 (W 0.157611) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 46.8769 ± 0.171534 (W 0.136382) | 102.163 ± 0.113687 (W 0.131163) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.740137 ± 0.00595015 (W 0.00278186) | 1.31367 ± 0.00293666 (W 0.0020568) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.918741 ± 0.0071537 (W 0.0022278) | 1.90622 ± 0.0865686 (W 0.00720068) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 0.752306 ± 0.00346585 (W 0.00199356) | 1.33322 ± 0.00377879 (W 0.00216274) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.94452 ± 0.00889185 (W 0.00376038) | 1.2713 ± 0.100126 (W 0.00246534) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 2.54323 ± 0.0113143 (W 0.00716671) | 5.53228 ± 0.0108963 (W 0.00477904) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.3647 ± 0.0144526 (W 0.0076019) | 9.30569 ± 0.029957 (W 0.0170154) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 2.62871 ± 0.0140815 (W 0.0100832) | 5.49404 ± 0.0303786 (W 0.00458221) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.39222 ± 0.0149053 (W 0.00778253) | 5.0618 ± 0.0446771 (W 0.0124793) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.24317 ± 0.007317 (W 0.00544253) | 3.26192 ± 0.0374191 (W 0.0588917) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.19086 ± 0.00929333 (W 0.0516301) | 5.85065 ± 0.0254139 (W 0.0222928) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.18909 ± 0.00992374 (W 0.00666264) | 6.42621 ± 0.0528781 (W 0.0818653) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 6.19654 ± 0.292086 (W 0.0458648) | 14.085 ± 0.0690824 (W 0.0553508) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.091867 ± 0.000720717 (W 0.00044195) | 0.289001 ± 0.00301822 (W 0.0239499) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.108717 ± 0.000256957 (W 0.000576762) | 0.192254 ± 0.00235332 (W 0.0120882) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083017 ± 0.000737496 (W 0.000312618) | 0.3057 ± 0.00560087 (W 0.0197519) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.104316 ± 0.00110222 (W 0.000925936) | 0.176735 ± 0.00269557 (W 0.0178806) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.282901 ± 0.00096566 (W 0.00105638) | 0.818274 ± 0.00150653 (W 0.0237084) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.381008 ± 0.000878085 (W 0.00106222) | 0.673289 ± 0.0186116 (W 0.0236908) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.268491 ± 0.00138353 (W 0.00188388) | 0.850953 ± 0.0108938 (W 0.0532079) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.450146 ± 0.00933896 (W 0.00148592) | 0.571092 ± 0.0108097 (W 0.0217794) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.052968 ± 0.00358505 (W 0.000568502) | 0.054228 ± 0.00395807 (W 0.000712593) | 0.088588 ± 0.00891504 (W 0.000588107) | · | 🔵 colmat 1.67× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1536/b1` | 0.096647 ± 0.00650018 (W 0.00754061) | 0.088877 ± 0.000623084 (W 0.00905075) | 0.160865 ± 0.000432474 (W 0.0011341) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.66× faster than `lapack-mkl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00796 ± 7.02377e-05 (W 0.000115443) | 0.0075 ± 6.95725e-05 (W 5.46553e-05) | 0.00573 ± 1.52753e-05 (W 3.94233e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.0079 ± 0.000110151 (W 9.79194e-05) | 0.00769 ± 3.55949e-05 (W 5.74917e-05) | 0.00583 ± 2.09841e-05 (W 1.48054e-05) | · | 🔴 colmat 1.36× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.020539 ± 0.000228983 (W 0.000140126) | 0.03011 ± 0.00265181 (W 0.000216056) | 0.022389 ± 0.000866326 (W 0.000234293) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` (marginal: spread 0.94 of the difference) | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.01936 ± 0.000301717 (W 0.000299607) | 0.018969 ± 0.00040764 (W 0.000207683) | 0.02146 ± 0.000249393 (W 0.00018703) | · | 🔵 colmat 1.11× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.87379 ± 0.01352 (W 0.017646) | 25.2969 ± 0.176925 (W 0.277809) | - | 🔵 colmat 8.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 4.66186 ± 0.134198 (W 0.0547609) | 14.4158 ± 0.101078 (W 0.0885108) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 8.45553 ± 0.0269604 (W 0.0352166) | 59.1718 ± 0.261814 (W 0.527893) | - | 🔵 colmat 7.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 12.7212 ± 0.0383186 (W 0.0604535) | 33.8253 ± 0.110569 (W 0.0784473) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.197254 ± 0.000895621 (W 0.00121411) | 0.534944 ± 0.0200284 (W 0.0156749) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.254152 ± 0.00444869 (W 0.00241887) | 0.386628 ± 0.00338274 (W 0.0148644) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.209473 ± 0.000933836 (W 0.00167784) | 0.534543 ± 0.0138781 (W 0.0178334) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.428346 ± 0.000153971 (W 0.00169299) | 0.350939 ± 0.0160522 (W 0.0192553) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.667109 ± 0.00371982 (W 0.00488363) | 2.07902 ± 0.0404759 (W 0.0476946) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.65965 ± 0.00807075 (W 0.00340417) | 1.68299 ± 0.0126003 (W 0.0619383) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.720577 ± 0.00557392 (W 0.00280516) | 2.13788 ± 0.0325261 (W 0.0432867) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.63361 ± 0.00384958 (W 0.00467843) | 1.31382 ± 0.0194915 (W 0.062272) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.8285 ± 0.00826869 (W 0.0190147) | 51.7889 ± 0.379145 (W 0.136094) | - | 🔵 colmat 10.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 13.9219 ± 0.0384183 (W 0.0272564) | 120.485 ± 0.0837568 (W 0.346921) | - | 🔵 colmat 8.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.420977 ± 0.00279451 (W 0.00229538) | 1.64528 ± 0.00418999 (W 0.0104411) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.442876 ± 0.000523737 (W 0.00100393) | 1.70985 ± 0.0124933 (W 0.0113047) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.25965 ± 0.00864309 (W 0.00167018) | 6.29515 ± 0.016903 (W 0.0455532) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.39178 ± 0.00156939 (W 0.00288979) | 5.85166 ± 0.00653916 (W 0.0388674) | - | 🔵 colmat 4.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 10.2693 ± 0.0691254 (W 0.0157362) | 58.2573 ± 0.710977 (W 0.230186) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 15.5168 ± 0.180914 (W 0.0230391) | 26.4901 ± 2.33358 (W 0.712761) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 36.2304 ± 0.233306 (W 0.0345145) | 145.387 ± 0.716143 (W 1.27372) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 43.9266 ± 0.0957604 (W 0.0857984) | 73.8531 ± 1.44553 (W 4.30699) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.548542 ± 0.00065069 (W 0.00194356) | 1.91084 ± 0.0220343 (W 0.01661) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 0.899911 ± 0.0014638 (W 0.0029815) | 1.42613 ± 0.120093 (W 0.0160307) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 0.580662 ± 0.00117222 (W 0.00244345) | 1.99794 ± 0.0193814 (W 0.0135163) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 0.921971 ± 0.00282037 (W 0.00338582) | 1.38354 ± 0.0171602 (W 0.00905034) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.90163 ± 0.00130664 (W 0.0183119) | 7.44983 ± 0.0129247 (W 0.0405142) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 3.29199 ± 0.022962 (W 0.00721368) | 4.42085 ± 0.00790284 (W 0.0205374) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.05152 ± 0.0258021 (W 0.00384714) | 7.01534 ± 0.0484063 (W 0.0468377) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 3.43854 ± 0.00110775 (W 0.0108686) | 4.14244 ± 0.0357854 (W 0.0276139) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 75.8088 ± 1.94306 (W 0.163813) | 120.855 ± 1.35167 (W 0.315752) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1024/b1 [api-inclusive]` | 75.0001 ± 1.14709 (W 1.19231) | 119.612 ± 0.650781 (W 0.384494) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 185.17 ± 0.306835 (W 0.342037) | 291.563 ± 0.257761 (W 0.213028) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 189.952 ± 0.77534 (W 0.929499) | 297.699 ± 0.566236 (W 1.05339) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.79358 ± 0.00900192 (W 0.0048179) | 7.13933 ± 0.0094655 (W 0.00984178) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.79751 ± 0.00321129 (W 0.00780233) | 7.14361 ± 0.0225495 (W 0.0080324) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.88414 ± 0.00773784 (W 0.00858055) | 5.46481 ± 0.00462076 (W 0.0084673) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 2.88648 ± 0.00455109 (W 0.0098726) | 5.46463 ± 0.00129317 (W 0.00856269) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 10.9339 ± 0.0150872 (W 0.0103522) | 27.9044 ± 0.199644 (W 0.0373469) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 10.9667 ± 0.0502781 (W 0.0217811) | 27.3076 ± 0.0508724 (W 0.0386412) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.2904 ± 0.0467411 (W 0.0121305) | 18.2904 ± 0.0791286 (W 0.0156952) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 11.2121 ± 0.117269 (W 0.0214065) | 18.2934 ± 0.0163034 (W 0.030603) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 94.7292 ± 0.0506592 (W 0.0627725) | 151.441 ± 1.54701 (W 0.294658) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 109.678 ± 0.176587 (W 0.279399) | 163.8 ± 0.590933 (W 2.38059) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 247.843 ± 0.401537 (W 0.178347) | 378.446 ± 2.77612 (W 0.886099) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 279.098 ± 0.792651 (W 1.33854) | 403.951 ± 2.78397 (W 4.59251) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 3.97173 ± 0.0239244 (W 0.00928641) | 8.78759 ± 0.00347927 (W 0.0158045) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 3.99931 ± 0.00456382 (W 0.0118318) | 8.8356 ± 0.0133103 (W 0.0232987) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.09828 ± 0.00602347 (W 0.00988448) | 6.5056 ± 0.00899259 (W 0.0115062) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.11524 ± 0.0100049 (W 0.0125717) | 6.5346 ± 0.00774603 (W 0.0174188) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 15.6155 ± 0.0572998 (W 0.0286786) | 33.7726 ± 0.380194 (W 0.0466921) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 15.6663 ± 0.0668801 (W 0.0329404) | 34.4777 ± 0.434396 (W 0.282827) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 15.7781 ± 0.0525153 (W 0.0290731) | 23.4083 ± 0.0219984 (W 0.0442765) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 15.8745 ± 0.0238297 (W 0.021404) | 23.543 ± 0.0632053 (W 0.0743196) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 21.927 ± 0.0592897 (W 0.0360837) | 60.084 ± 0.0774458 (W 0.186682) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 26.7764 ± 0.140465 (W 0.177621) | 60.2738 ± 0.157028 (W 0.28815) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 61.5678 ± 0.0109944 (W 0.0975176) | 146.683 ± 0.0267636 (W 0.549011) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 71.7402 ± 0.417362 (W 0.202738) | 157.599 ± 0.25036 (W 0.667954) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.33756 ± 0.0073158 (W 0.00194478) | 4.58641 ± 0.0131175 (W 0.0183891) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.33572 ± 0.00533238 (W 0.00360638) | 4.60813 ± 0.0154985 (W 0.015232) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.35111 ± 0.00846755 (W 0.00359212) | 4.55536 ± 0.0192671 (W 0.0170659) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.35548 ± 0.00986697 (W 0.00164215) | 4.58507 ± 0.00680267 (W 0.0105658) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 4.74162 ± 0.0253991 (W 0.0119095) | 15.1879 ± 0.014798 (W 0.023536) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 4.74339 ± 0.0175857 (W 0.0135678) | 15.2142 ± 0.0558887 (W 0.0969091) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 4.81005 ± 0.00581928 (W 0.00733573) | 14.9631 ± 0.0615223 (W 0.0197043) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 4.83932 ± 0.00335822 (W 0.00955425) | 14.9877 ± 0.0221403 (W 0.0215981) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.62948 ± 0.0148637 (W 0.00660093) | 5.99527 ± 0.0233113 (W 0.0944785) | 3.37671 ± 0.0159165 (W 0.0167838) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 5.90682 ± 0.0292817 (W 0.0106244) | 6.33186 ± 0.0333256 (W 0.0578714) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 6.69316 ± 0.00431589 (W 0.0176957) | 13.2129 ± 0.035107 (W 0.156034) | 10.2865 ± 0.0209961 (W 0.0220722) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `lu/n1536/b1 [api-inclusive]` | 15.5616 ± 0.234919 (W 0.0337674) | 15.152 ± 0.153484 (W 0.135417) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.161925 ± 0.000546168 (W 0.000911571) | 0.327869 ± 0.0103973 (W 0.014068) | 0.183194 ± 0.00255048 (W 0.00225544) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.366928 ± 0.00226769 (W 0.00178208) | 0.416117 ± 0.0145652 (W 0.0135691) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.170095 ± 0.0005705 (W 0.00061351) | 0.32073 ± 0.00468541 (W 0.0160913) | 0.185704 ± 0.00128939 (W 0.0021092) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.367439 ± 0.00262692 (W 0.00237467) | 0.353029 ± 0.018954 (W 0.0180242) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.594471 ± 0.0017362 (W 0.0020349) | 1.24705 ± 0.0317899 (W 0.0406378) | 0.657599 ± 0.00635843 (W 0.00352147) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.43585 ± 0.00609156 (W 0.00269556) | 1.84812 ± 0.0431199 (W 0.0351575) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.62632 ± 0.00111389 (W 0.0027744) | 1.28901 ± 0.00173186 (W 0.02664) | 0.680679 ± 0.00483349 (W 0.0045464) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 1.42893 ± 0.00881898 (W 0.00363106) | 1.39183 ± 0.0131489 (W 0.0330152) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 12.8252 ± 0.00687068 (W 0.0303553) | 35.2011 ± 0.804863 (W 0.059515) | 551.336 ± 0.231179 (W 0.136724) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 42.99× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 14.4218 ± 0.0742627 (W 0.0212526) | 33.1294 ± 0.0439204 (W 0.0475845) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 39.5699 ± 0.0276519 (W 0.0442082) | 86.5382 ± 0.464472 (W 0.0780932) | 1841.77 ± 1.18924 (W 0.677437) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 46.54× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 42.4504 ± 0.348675 (W 0.131123) | 82.4301 ± 0.337117 (W 0.190028) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.700028 ± 0.00310671 (W 0.00199578) | 1.3073 ± 0.0015495 (W 0.00213829) | 8.22733 ± 0.0180424 (W 0.0172968) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 11.75× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.860742 ± 0.00400431 (W 0.00395732) | 1.75029 ± 0.0955302 (W 0.00541844) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 0.707737 ± 0.0109864 (W 0.00269386) | 1.33557 ± 0.00120648 (W 0.00413642) | 8.40605 ± 0.0102951 (W 0.0204152) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 11.88× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.886282 ± 0.0147931 (W 0.00188517) | 1.25563 ± 0.00127105 (W 0.00367877) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 2.46741 ± 0.025289 (W 0.00880642) | 5.50561 ± 0.0339478 (W 0.0046735) | 66.6435 ± 0.0273275 (W 0.0342401) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 27.01× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 3.11527 ± 0.0245186 (W 0.00415411) | 9.18948 ± 0.0123961 (W 0.00980003) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 2.52668 ± 0.0236472 (W 0.0121253) | 5.51504 ± 0.0481971 (W 0.0129958) | 67.5986 ± 0.296099 (W 0.0590636) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 26.75× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 3.15696 ± 0.0230596 (W 0.00767629) | 4.99201 ± 0.0222441 (W 0.0112864) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.23082 ± 0.0048706 (W 0.00251645) | 1.71057 ± 0.048931 (W 0.0412735) | 2.30494 ± 0.0197818 (W 0.0182294) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 1.83283 ± 0.0131683 (W 0.0263183) | 1.99929 ± 0.0329733 (W 0.0264226) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.24208 ± 0.01222 (W 0.0066134) | 3.95945 ± 0.0257165 (W 0.0643062) | 5.76159 ± 0.00954692 (W 0.0373092) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 4.71691 ± 0.0182896 (W 0.0121892) | 5.12736 ± 0.0262837 (W 0.0415703) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.085587 ± 0.000150111 (W 0.000464764) | 0.165904 ± 0.00247786 (W 0.0121061) | 0.140035 ± 0.00253355 (W 0.00255307) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.108356 ± 0.000324777 (W 0.0012675) | 0.195144 ± 0.00163349 (W 0.0079593) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.080288 ± 0.00106659 (W 0.000706166) | 0.151475 ± 0.00333474 (W 0.0175991) | 0.148195 ± 0.00184011 (W 0.00183959) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.102797 ± 2.3094e-05 (W 0.000504103) | 0.174195 ± 0.00635284 (W 0.0168787) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.276951 ± 0.00162814 (W 0.000813402) | 0.528594 ± 0.0165731 (W 0.0218353) | 0.531733 ± 0.00202289 (W 0.00572246) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.376058 ± 0.00115547 (W 0.00218139) | 0.681948 ± 0.00950267 (W 0.0243266) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.279191 ± 0.00181151 (W 0.00142297) | 0.519674 ± 0.0080696 (W 0.0326605) | 0.543142 ± 0.0023669 (W 0.00699231) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.348669 ± 0.00216509 (W 0.00211586) | 0.572402 ± 0.0102823 (W 0.0162879) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.071897 ± 0.0077124 (W 0.00127381) | 0.063088 ± 0.00100072 (W 0.000984642) | 0.092618 ± 0.00341095 (W 0.000807577) | · | 🔵 colmat 1.29× faster than `lapack-mkl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1536/b1` | 0.148526 ± 0.00585328 (W 0.00169727) | 0.109887 ± 0.000621246 (W 0.00049203) | 0.160045 ± 0.0148602 (W 0.00103086) | 🔴 colmat 1.35× slower than `faer` | · | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.008489 ± 6.51178e-05 (W 7.37306e-05) | 0.008089 ± 2.52389e-05 (W 4.74363e-05) | 0.00543 ± 1.18462e-05 (W 2.34137e-05) | · | 🔴 colmat 1.56× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00857 ± 4e-05 (W 9.21043e-05) | 0.00822 ± 6.18897e-05 (W 7.8443e-05) | 0.00554 ± 2.3094e-05 (W 1.36821e-05) | · | 🔴 colmat 1.55× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.024109 ± 0.00025697 (W 0.000734703) | 0.030409 ± 0.000553384 (W 0.000223627) | 0.023369 ± 0.000235344 (W 0.000269509) | 🔵 colmat 1.26× faster than `faer` | · |  |
| `triangular_solve/n513/b1` | 0.021709 ± 0.000692917 (W 0.000254402) | 0.022349 ± 7.57188e-05 (W 0.000269192) | 0.02102 ± 0.000211842 (W 0.000159688) | · | · | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.49522 ± 0.00713724 (W 0.00650426) | 5.14952 ± 0.0445288 (W 0.0993899) | 3.37088 ± 0.0243343 (W 0.00413834) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.2002 ± 0.00961789 (W 0.0121644) | 5.95445 ± 0.0133888 (W 0.0780774) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.53414 ± 0.0117681 (W 0.012235) | 11.6754 ± 0.0618502 (W 0.117091) | 10.294 ± 0.0252274 (W 0.0121305) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 8.81376 ± 0.0909796 (W 0.0189869) | 14.3194 ± 0.0650366 (W 0.136431) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.159655 ± 0.00044411 (W 0.000953688) | 0.292061 ± 0.00247024 (W 0.0126881) | 0.177955 ± 0.00172075 (W 0.00198049) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.366638 ± 0.000309015 (W 0.00196846) | 0.352558 ± 0.0149212 (W 0.0157053) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.166165 ± 0.000867051 (W 0.0012786) | 0.29512 ± 0.00395102 (W 0.0191516) | 0.183554 ± 0.000775005 (W 0.00193109) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.372168 ± 0.00217093 (W 0.00371344) | 0.335779 ± 0.0191824 (W 0.01591) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.582332 ± 0.00548209 (W 0.00273065) | 1.1471 ± 0.0160731 (W 0.0573304) | 0.642319 ± 0.0092188 (W 0.0037746) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.41117 ± 0.00821935 (W 0.00437373) | 1.59515 ± 0.00754275 (W 0.0436858) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.607991 ± 0.00279701 (W 0.00246929) | 1.18726 ± 0.0367909 (W 0.0261675) | 0.667959 ± 0.00787302 (W 0.0019683) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n513/b1 [api-inclusive]` | 1.41128 ± 0.00976459 (W 0.00295777) | 1.30073 ± 0.0118659 (W 0.0437501) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.43277 ± 0.0549014 (W 0.00571161) | 9.94788 ± 0.0162229 (W 0.0810379) | 8.04006 ± 0.0133842 (W 0.0122845) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 12.2202 ± 0.144921 (W 0.0152107) | 26.6712 ± 0.383137 (W 0.293973) | 21.289 ± 0.0833367 (W 0.212471) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.388568 ± 0.00195432 (W 0.00173552) | 0.999979 ± 0.00545763 (W 0.00650441) | 0.32738 ± 0.00204219 (W 0.00260497) | 🔵 colmat 2.57× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.400278 ± 0.00212878 (W 0.00173045) | 1.02897 ± 0.00494835 (W 0.00255187) | 0.337979 ± 0.00224166 (W 0.00226796) | 🔵 colmat 2.57× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 1.14356 ± 0.00565234 (W 0.00220881) | 2.86401 ± 0.018479 (W 0.0195131) | 1.35958 ± 0.00368586 (W 0.00565506) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 1.26889 ± 0.00252572 (W 0.00246288) | 2.62309 ± 0.0198562 (W 0.0138471) | 1.38968 ± 0.00176359 (W 0.00286374) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 8.99748 ± 0.122984 (W 0.0101368) | 16.8737 ± 0.0624146 (W 0.0981916) | 21.4283 ± 1.12034 (W 0.0399309) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 13.8481 ± 0.0228077 (W 0.0387409) | 17.8958 ± 0.830413 (W 1.14198) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 25.8247 ± 0.0894087 (W 0.0190271) | 46.1457 ± 0.568353 (W 0.459887) | 54.6146 ± 0.196739 (W 0.257413) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 39.1803 ± 0.767217 (W 0.0686663) | 53.0862 ± 0.469185 (W 0.781887) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.508654 ± 0.000560387 (W 0.0017368) | 1.23607 ± 0.024104 (W 0.0111654) | 0.599341 ± 0.000456399 (W 0.00335513) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.836553 ± 0.00254211 (W 0.00472837) | 1.31604 ± 0.0273891 (W 0.0157179) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.523554 ± 0.0023792 (W 0.00164087) | 1.27903 ± 0.00442671 (W 0.00712811) | 0.64149 ± 0.00248303 (W 0.00177005) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 0.863393 ± 0.00460973 (W 0.00289829) | 1.34312 ± 0.016046 (W 0.0126909) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.76898 ± 0.00609266 (W 0.00463931) | 3.98801 ± 0.0199345 (W 0.0189136) | 2.73532 ± 0.00193658 (W 0.00461395) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.0637 ± 0.0124669 (W 0.00736098) | 4.25355 ± 0.622688 (W 0.227168) | - | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 1.91347 ± 0.00143281 (W 0.001461) | 3.82204 ± 0.0197351 (W 0.0148534) | 2.8683 ± 0.00549739 (W 0.00524887) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.21487 ± 0.0116926 (W 0.00379688) | 4.02749 ± 0.202202 (W 0.0140674) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 62.6175 ± 0.0526564 (W 0.0806651) | 110.79 ± 0.445326 (W 0.221853) | 65.997 ± 1.02359 (W 0.0647785) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 62.5896 ± 0.0844826 (W 0.0609086) | 111.246 ± 0.233063 (W 0.14381) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 163.2 ± 0.953246 (W 0.893412) | 271.16 ± 0.563397 (W 0.289064) | 169.837 ± 1.00413 (W 0.898208) | 🔵 colmat 1.66× faster than `faer` | · |  |
| `svd_values/n1536/b1 [api-inclusive]` | 168.39 ± 0.364262 (W 0.412491) | 278.956 ± 2.02245 (W 1.52626) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.78465 ± 0.0073917 (W 0.00508703) | 7.16108 ± 0.00374687 (W 0.00927586) | 3.23291 ± 0.00627062 (W 0.00783232) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.78258 ± 0.0052797 (W 0.00821136) | 7.1852 ± 0.0163981 (W 0.00917974) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 2.88909 ± 0.00496347 (W 0.00796103) | 5.46115 ± 0.0341769 (W 0.00678224) | 3.30151 ± 0.00945246 (W 0.00472379) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 2.88818 ± 0.0017589 (W 0.009447) | 5.46287 ± 0.0660022 (W 0.00993676) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 10.9386 ± 0.0532443 (W 0.0169479) | 27.3814 ± 0.141066 (W 0.0215848) | 10.5852 ± 0.0677744 (W 0.00899948) | 🔵 colmat 2.50× faster than `faer` | · |  |
| `svd_values/n511/b1 [api-inclusive]` | 10.9011 ± 0.0848533 (W 0.0223121) | 27.3276 ± 0.465626 (W 0.0367839) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 11.2339 ± 0.0317834 (W 0.011589) | 18.2364 ± 0.0256359 (W 0.0165692) | 10.585 ± 0.0208319 (W 0.0158716) | 🔵 colmat 1.62× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-mkl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 11.1839 ± 0.03399 (W 0.0275033) | 18.2429 ± 0.0104352 (W 0.00678378) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 86.6454 ± 0.0945623 (W 0.0797307) | 142.14 ± 1.24171 (W 0.220839) | 163.613 ± 0.691689 (W 0.270658) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 101.532 ± 0.322723 (W 0.308543) | 158.279 ± 1.10739 (W 3.0009) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 228.784 ± 0.461524 (W 0.289478) | 359.117 ± 0.581408 (W 1.52895) | 400.432 ± 0.204824 (W 0.486546) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 260.761 ± 0.862616 (W 0.517331) | 386.053 ± 3.04917 (W 4.5392) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 3.98393 ± 0.00941998 (W 0.00434562) | 8.83622 ± 0.00442415 (W 0.023373) | 5.90619 ± 0.00277127 (W 0.00794665) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 3.9913 ± 0.00734766 (W 0.00849932) | 8.91139 ± 0.0184043 (W 0.0147352) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.09173 ± 0.00928007 (W 0.0100327) | 6.52661 ± 0.00716566 (W 0.0102794) | 6.10775 ± 0.000545353 (W 0.0182416) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.09676 ± 0.00912029 (W 0.00939948) | 6.54344 ± 0.004147 (W 0.0187423) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 15.496 ± 0.0249359 (W 0.020338) | 33.6009 ± 0.0109836 (W 0.0476542) | 21.0374 ± 0.0983832 (W 0.0178884) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 15.6431 ± 0.051806 (W 0.0174022) | 33.929 ± 0.334579 (W 0.131625) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 15.7833 ± 0.0364922 (W 0.0186091) | 23.3338 ± 0.026534 (W 0.0372109) | 21.5443 ± 0.0693074 (W 0.0142279) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 15.8625 ± 0.0443618 (W 0.0251822) | 23.5038 ± 0.0336726 (W 0.148351) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 21.4872 ± 0.0762572 (W 0.0216974) | 56.9322 ± 0.297545 (W 0.220622) | 50.2021 ± 0.412464 (W 0.173628) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 26.3013 ± 0.0355406 (W 0.268156) | 56.5581 ± 0.275787 (W 0.531755) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 60.7906 ± 0.275792 (W 0.0751339) | 139.967 ± 1.36746 (W 0.544951) | 134.88 ± 1.16269 (W 0.143227) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 70.6818 ± 0.333548 (W 0.39112) | 148.936 ± 0.0938364 (W 0.664972) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.32888 ± 0.00983356 (W 0.0026351) | 4.58916 ± 0.0164043 (W 0.00890791) | 2.48721 ± 0.0078892 (W 0.00413515) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.34439 ± 0.00984935 (W 0.00469782) | 4.59611 ± 0.0196574 (W 0.0146033) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.34379 ± 0.00596446 (W 0.003919) | 4.57345 ± 0.0109703 (W 0.0192511) | 2.5391 ± 0.00959275 (W 0.00423523) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.35427 ± 0.00395042 (W 0.00545189) | 4.57251 ± 0.010975 (W 0.0129775) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 4.75315 ± 0.0133408 (W 0.00769962) | 15.1598 ± 0.00962471 (W 0.0260453) | 8.46759 ± 0.0156623 (W 0.0120587) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 4.73803 ± 0.00324623 (W 0.00927199) | 15.1884 ± 0.0782935 (W 0.0244863) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 4.69663 ± 0.0100172 (W 0.00954604) | 14.9301 ± 0.0300406 (W 0.0235958) | 8.63659 ± 0.0489164 (W 0.00684063) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 4.73785 ± 0.00644605 (W 0.00806599) | 14.9337 ± 0.0393203 (W 0.0146635) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 8.24464 ± 0.0972533 (W 0.0133422) | 38.2621 ± 0.597371 (W 0.677818) | - | 🔵 colmat 4.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 16.9239 ± 0.14173 (W 0.0462875) | 20.4116 ± 1.32613 (W 0.0987461) | - | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 29.8248 ± 0.211945 (W 0.121981) | 87.7346 ± 0.405531 (W 0.402639) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 43.0905 ± 0.471237 (W 0.21776) | 73.1046 ± 3.75211 (W 0.746025) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.427046 ± 0.000601321 (W 0.00132007) | 0.717048 ± 0.00481883 (W 0.0143697) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.830624 ± 0.00305608 (W 0.00300737) | 0.737957 ± 0.00870795 (W 0.00843541) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.421697 ± 0.00174683 (W 0.00204428) | 0.705687 ± 0.00944529 (W 0.0130874) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.834043 ± 0.00203672 (W 0.0029065) | 0.62744 ± 0.00943801 (W 0.00845038) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.49125 ± 0.00172557 (W 0.00327036) | 2.67886 ± 0.00407163 (W 0.0359173) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.2195 ± 0.0718515 (W 0.00498864) | 2.63149 ± 0.00192731 (W 0.0210922) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.57758 ± 0.00530935 (W 0.00488757) | 2.71933 ± 0.0226587 (W 0.0294851) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.24776 ± 0.0154322 (W 0.00414914) | 2.44928 ± 0.0295326 (W 0.019456) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 28.0314 ± 0.0625232 (W 0.0268547) | 61.8625 ± 7.41921 (W 0.219932) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 34.3584 ± 0.160932 (W 0.048909) | 63.8731 ± 1.31735 (W 0.723473) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 118.053 ± 0.336762 (W 0.74597) | 187.445 ± 4.76064 (W 0.361286) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 123.894 ± 0.927866 (W 0.558638) | 197.628 ± 3.38395 (W 0.673947) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.999258 ± 0.00571754 (W 0.00224917) | 2.82524 ± 0.00882575 (W 0.00815524) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.40027 ± 0.00394872 (W 0.00308558) | 3.86991 ± 0.0361587 (W 0.0101177) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.03665 ± 0.00353696 (W 0.00222817) | 2.89687 ± 0.00817889 (W 0.00178736) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.43081 ± 0.0050725 (W 0.00456615) | 2.90294 ± 0.00799705 (W 0.00597169) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 4.22943 ± 0.0145509 (W 0.00456093) | 10.7957 ± 0.0539058 (W 0.0100676) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 5.81022 ± 0.0233171 (W 0.0088271) | 14.8427 ± 0.0169926 (W 0.0101033) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 4.2968 ± 0.00708409 (W 0.00605171) | 10.8728 ± 0.0376148 (W 0.00909573) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 5.88345 ± 0.0179087 (W 0.0114852) | 10.588 ± 0.0409984 (W 0.00676192) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.36353 ± 0.00927382 (W 0.0073747) | 6.31448 ± 0.0513622 (W 0.13032) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.33272 ± 0.0461735 (W 0.0246845) | 9.20149 ± 0.724277 (W 0.0854501) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 9.63889 ± 0.00955785 (W 0.0165564) | 14.4538 ± 0.257642 (W 0.149011) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 21.5985 ± 0.234523 (W 0.0311864) | 32.8787 ± 1.55766 (W 0.200877) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.222683 ± 0.000753016 (W 0.00075316) | 0.784306 ± 0.0929349 (W 0.0899638) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.255402 ± 7.2111e-05 (W 0.00124879) | 0.416936 ± 0.0026164 (W 0.0144885) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.196664 ± 0.00178653 (W 0.00117771) | 0.809695 ± 0.00718839 (W 0.095629) | - | 🔵 colmat 4.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.229493 ± 0.000597637 (W 0.000841192) | 0.379698 ± 0.00874439 (W 0.0131295) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.710227 ± 0.00174334 (W 0.00114906) | 1.97287 ± 0.0498351 (W 0.127251) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.979689 ± 0.00198767 (W 0.00129701) | 1.21036 ± 0.00658757 (W 0.0166675) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.670379 ± 0.0021102 (W 0.0014728) | 1.98499 ± 0.186294 (W 0.112441) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.11068 ± 0.00198643 (W 0.0144464) | 1.11435 ± 0.00927679 (W 0.0166679) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.094367 ± 0.00136176 (W 0.00097962) | 0.103487 ± 0.00169542 (W 0.00109225) | 0.248742 ± 0.00135707 (W 0.00116961) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.170785 ± 0.00913523 (W 0.00141796) | 0.212983 ± 0.0156002 (W 0.0013477) | 0.605322 ± 0.00422865 (W 0.00362319) | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 3.54× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01444 ± 0.000145248 (W 0.000133219) | 0.015939 ± 0.000469926 (W 9.77972e-05) | 0.017419 ± 0.000184636 (W 4.8952e-05) | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 1.21× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01394 ± 0.000223108 (W 7.69825e-05) | 0.015509 ± 6.37207e-05 (W 6.21394e-05) | 0.01743 ± 0.000315326 (W 7.12552e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.035079 ± 0.000262127 (W 0.000147241) | 0.059148 ± 0.00120193 (W 0.000845074) | 0.064418 ± 0.000172143 (W 0.000307197) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.034659 ± 0.000783071 (W 0.000219841) | 0.038218 ± 0.000508567 (W 0.000332532) | 0.064517 ± 5.53203e-05 (W 0.000169762) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 8.22759 ± 0.0545714 (W 0.0288709) | 31.5632 ± 0.376717 (W 0.293034) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 12.2383 ± 0.0589161 (W 0.0331139) | 20.3103 ± 6.84012 (W 0.0777879) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 30.0422 ± 0.0637478 (W 0.347972) | 75.8609 ± 0.260465 (W 0.294192) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 42.7983 ± 0.20409 (W 0.200635) | 71.1042 ± 3.94222 (W 1.39606) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.367979 ± 0.0002505 (W 0.00194673) | 0.719717 ± 0.00152358 (W 0.0152266) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.831284 ± 0.003336 (W 0.00319454) | 0.65109 ± 0.0109988 (W 0.0061841) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.408307 ± 0.00113642 (W 0.00169877) | 0.709517 ± 0.00228048 (W 0.0183386) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.840213 ± 0.00653011 (W 0.00229181) | 0.6277 ± 0.00591509 (W 0.00620049) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.44727 ± 0.0121585 (W 0.00351898) | 2.76096 ± 0.0310251 (W 0.0368252) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.0952 ± 0.00154965 (W 0.00461486) | 2.51846 ± 0.0197395 (W 0.0207071) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.50623 ± 0.0189116 (W 0.00361406) | 2.70659 ± 0.0398878 (W 0.0286499) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.20528 ± 0.0275186 (W 0.00341224) | 2.42759 ± 0.0139202 (W 0.0262276) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 13.7094 ± 0.218146 (W 0.0190837) | 59.7338 ± 0.483582 (W 0.332952) | - | 🔵 colmat 4.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 48.0157 ± 0.0940575 (W 0.223566) | 144.107 ± 2.27789 (W 1.02679) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.859243 ± 0.00495519 (W 0.00241661) | 2.13229 ± 0.0234055 (W 0.010334) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.887912 ± 0.00333249 (W 0.00216941) | 2.1813 ± 0.0161845 (W 0.0161687) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 2.55967 ± 0.00787031 (W 0.00551132) | 8.00683 ± 0.0145328 (W 0.077726) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 2.94826 ± 0.0226143 (W 0.00328071) | 8.03075 ± 0.0474432 (W 0.0632221) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 29.9664 ± 1.49668 (W 0.109306) | 79.1873 ± 0.946254 (W 0.62573) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 42.4475 ± 0.307391 (W 0.219018) | 60.5344 ± 4.50854 (W 5.54104) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 106.376 ± 6.41306 (W 2.18325) | 211.692 ± 4.03917 (W 1.75709) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 119.94 ± 1.30231 (W 0.198111) | 184.768 ± 1.92864 (W 1.92742) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.19171 ± 0.00464964 (W 0.0015284) | 2.73382 ± 0.00905879 (W 0.0165494) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 1.84532 ± 0.00164778 (W 0.00509593) | 2.2815 ± 0.304329 (W 0.0171672) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 1.23665 ± 0.00297841 (W 0.0018329) | 2.82214 ± 0.0106073 (W 0.0205737) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 1.90949 ± 0.00314317 (W 0.00532779) | 2.30464 ± 0.00679171 (W 0.014679) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 4.62826 ± 0.0028062 (W 0.0101269) | 11.1307 ± 0.0172971 (W 0.0703341) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 7.2708 ± 0.0483719 (W 0.026872) | 11.0811 ± 0.366193 (W 0.446788) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 5.10098 ± 0.0102596 (W 0.00768226) | 11.1437 ± 0.0325118 (W 0.0778893) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 7.65131 ± 0.044289 (W 0.00886403) | 8.68728 ± 1.0265 (W 0.0521282) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 105.455 ± 1.08299 (W 0.680408) | 159.485 ± 3.87785 (W 0.262655) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1024/b1 [api-inclusive]` | 102.263 ± 0.473957 (W 0.405725) | 164.362 ± 3.29583 (W 1.19401) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 353.63 ± 0.904315 (W 1.65307) | 466.294 ± 3.45949 (W 1.44765) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 364.615 ± 2.72654 (W 1.86053) | 481.926 ± 3.33965 (W 1.48609) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.97731 ± 0.0226584 (W 0.0373329) | 11.0929 ± 0.0220546 (W 0.0162908) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 3.95417 ± 0.0153079 (W 0.012236) | 11.1412 ± 0.144519 (W 0.0196675) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.04971 ± 0.0144201 (W 0.0127919) | 8.5955 ± 0.0351388 (W 0.0146091) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 4.05484 ± 0.0104421 (W 0.0102798) | 8.61074 ± 0.21993 (W 0.0172684) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 17.2493 ± 0.0547863 (W 0.0911567) | 34.0137 ± 0.00618192 (W 0.0497553) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 17.1126 ± 0.0257897 (W 0.0647879) | 34.0039 ± 0.0426461 (W 0.0377804) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 17.4645 ± 0.0859551 (W 0.0602385) | 26.1212 ± 0.141077 (W 0.0226459) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 17.5245 ± 0.21583 (W 0.0583185) | 26.1476 ± 0.179205 (W 0.0187713) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 150.286 ± 0.762546 (W 0.341517) | 222.136 ± 2.58744 (W 0.934422) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 179.475 ± 1.98776 (W 0.397527) | 247.576 ± 1.16591 (W 2.87937) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 497.473 ± 0.98985 (W 0.418345) | 662.465 ± 4.09295 (W 3.05436) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 557.294 ± 2.23959 (W 1.8792) | 725.847 ± 1.51643 (W 2.08443) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 5.77094 ± 0.0147064 (W 0.0172406) | 13.7028 ± 0.0809068 (W 0.0238467) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 5.77946 ± 0.0193961 (W 0.0227602) | 13.8386 ± 0.123093 (W 0.0342033) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 5.86179 ± 0.014529 (W 0.0203146) | 10.4338 ± 0.00270289 (W 0.0191134) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 5.88691 ± 0.0053692 (W 0.0271786) | 10.4602 ± 0.011251 (W 0.0188888) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 25.9718 ± 0.134186 (W 0.0604256) | 45.0418 ± 0.0974068 (W 0.12859) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 25.8629 ± 0.101233 (W 0.0603902) | 45.4385 ± 0.117539 (W 0.243629) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 26.0479 ± 0.108412 (W 0.0811483) | 36.1471 ± 0.080667 (W 0.0572143) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 26.1161 ± 0.104054 (W 0.0685436) | 36.5383 ± 0.0743969 (W 0.133216) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 51.4788 ± 0.0144074 (W 0.103736) | 99.8115 ± 0.338088 (W 0.493507) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 58.5663 ± 0.442149 (W 0.235249) | 106.384 ± 0.701726 (W 0.725313) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 160.393 ± 0.323708 (W 0.0825609) | 264.643 ± 3.60747 (W 2.65814) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 184.139 ± 0.507611 (W 0.248079) | 289.229 ± 0.445183 (W 1.46144) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.90348 ± 0.0031014 (W 0.0033616) | 6.96469 ± 0.00498404 (W 0.0114174) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.92582 ± 0.000853616 (W 0.00327684) | 6.99014 ± 0.0170675 (W 0.0120932) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.925 ± 0.00272484 (W 0.00281838) | 6.99472 ± 0.0398797 (W 0.0100425) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.93882 ± 0.00608849 (W 0.00287102) | 7.00786 ± 0.00772771 (W 0.0101859) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.57465 ± 0.0319106 (W 0.0202309) | 22.8731 ± 0.0788844 (W 0.0538064) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 8.63304 ± 0.0144631 (W 0.0149876) | 23.1554 ± 0.0616409 (W 0.0762451) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.56211 ± 0.0125625 (W 0.0141115) | 23.037 ± 0.0528856 (W 0.0641696) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 8.6675 ± 0.00533339 (W 0.0335834) | 23.2507 ± 0.034457 (W 0.0538079) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.95926 ± 0.0158203 (W 0.0104999) | 10.3136 ± 0.213235 (W 0.0899449) | 13.4483 ± 0.114086 (W 0.00814734) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `lu/n1024/b1 [api-inclusive]` | 15.2404 ± 0.0546824 (W 0.0450612) | 11.7137 ± 0.0388868 (W 0.0628171) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 21.0122 ± 0.0702044 (W 0.067213) | 27.2282 ± 0.146646 (W 0.241852) | 42.8158 ± 1.32099 (W 0.159558) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n1536/b1 [api-inclusive]` | 39.1907 ± 0.58398 (W 0.161989) | 50.7949 ± 0.848376 (W 0.289859) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.350099 ± 0.000937353 (W 0.00156681) | 0.581971 ± 0.00425782 (W 0.00833556) | 0.368388 ± 0.00190356 (W 0.00397945) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-mkl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.775016 ± 0.0043689 (W 0.00183744) | 0.732537 ± 0.0049837 (W 0.010042) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.364359 ± 0.00152172 (W 0.000885019) | 0.568622 ± 0.00727174 (W 0.00879097) | 0.374698 ± 0.00049686 (W 0.00231512) | 🔵 colmat 1.56× faster than `faer` | · |  |
| `lu/n257/b1 [api-inclusive]` | 0.779666 ± 0.00440494 (W 0.00294182) | 0.63039 ± 0.00778777 (W 0.00968267) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.36863 ± 0.00393638 (W 0.00202621) | 2.17555 ± 0.0263286 (W 0.023106) | 1.78806 ± 0.00485561 (W 0.00425647) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `lu/n511/b1 [api-inclusive]` | 2.96647 ± 0.0271817 (W 0.00356953) | 2.64045 ± 0.00608738 (W 0.0234296) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.42 ± 0.0022849 (W 0.00313647) | 2.15491 ± 0.0256754 (W 0.0231729) | 1.81186 ± 0.00301446 (W 0.00607322) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 2.97298 ± 0.0194881 (W 0.00595378) | 2.42879 ± 0.0125556 (W 0.021079) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 27.1922 ± 0.0738703 (W 0.066289) | 52.9531 ± 0.854374 (W 0.0834505) | 381.184 ± 6.98285 (W 0.438383) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 14.02× faster than `lapack-mkl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 32.3739 ± 0.159396 (W 0.229164) | 51.6282 ± 0.720316 (W 0.10399) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 112.029 ± 0.924784 (W 0.166647) | 160.887 ± 1.40815 (W 0.318084) | 1729.94 ± 10.2906 (W 3.03305) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 15.44× faster than `lapack-mkl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 120.366 ± 0.654538 (W 0.568928) | 175.604 ± 0.215548 (W 0.755004) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.934201 ± 0.00293542 (W 0.00127308) | 2.8256 ± 0.014843 (W 0.00705784) | 5.52824 ± 0.0179481 (W 0.0163132) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 5.92× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.33511 ± 0.00189922 (W 0.00521783) | 3.84571 ± 0.0207874 (W 0.0129091) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.96497 ± 0.00728377 (W 0.00234758) | 2.8999 ± 0.0221761 (W 0.00620216) | 5.67052 ± 0.0147756 (W 0.0174922) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 5.88× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.35639 ± 0.0083014 (W 0.00330726) | 2.89344 ± 0.0283878 (W 0.00620176) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 4.08664 ± 0.0162209 (W 0.00320985) | 10.7991 ± 0.0744213 (W 0.0112749) | 44.5234 ± 0.0295166 (W 0.0390179) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 10.89× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 5.51958 ± 0.0261605 (W 0.0124003) | 14.8649 ± 0.0261806 (W 0.0217017) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 4.14697 ± 0.00860054 (W 0.00610989) | 10.8763 ± 0.0202849 (W 0.0120882) | 45.1317 ± 0.0412203 (W 0.0298977) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 10.88× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 5.61321 ± 0.00770665 (W 0.00797729) | 10.5961 ± 0.0279371 (W 0.029731) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.39516 ± 0.0480966 (W 0.00423602) | 4.02961 ± 0.0122888 (W 0.0438977) | 7.46683 ± 0.30796 (W 0.0261026) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 4.51271 ± 0.0301642 (W 0.0160716) | 4.75553 ± 0.037473 (W 0.0690733) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 9.76844 ± 0.0207849 (W 0.0172768) | 10.7528 ± 0.0394294 (W 0.0809849) | 24.1066 ± 1.124 (W 0.044857) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 20.0265 ± 0.0300988 (W 0.0383897) | 23.1474 ± 0.0851228 (W 0.130362) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.211633 ± 0.00174431 (W 0.00122431) | 0.352859 ± 0.000979302 (W 0.013298) | 0.197653 ± 0.00147842 (W 0.00360357) | 🔵 colmat 1.67× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.255002 ± 0.000465725 (W 0.000895892) | 0.418157 ± 0.00379596 (W 0.00785302) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.191704 ± 0.00034356 (W 0.000838588) | 0.3314 ± 0.0111795 (W 0.0134474) | 0.199173 ± 0.00143288 (W 0.00308837) | 🔵 colmat 1.73× faster than `faer` | · | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.229733 ± 0.0006278 (W 0.000756914) | 0.384048 ± 0.000933024 (W 0.00698751) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.705697 ± 0.00194163 (W 0.00196665) | 1.01557 ± 0.00200782 (W 0.00401019) | 0.897892 ± 0.00218431 (W 0.00709718) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.874662 ± 0.00337817 (W 0.000844437) | 1.21584 ± 0.00650747 (W 0.0291286) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.669279 ± 0.00360501 (W 0.00246405) | 0.987349 ± 0.0204757 (W 0.0294965) | 0.932631 ± 0.00425653 (W 0.00644287) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.985878 ± 0.00254448 (W 0.00101393) | 1.10584 ± 0.0188059 (W 0.0194467) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.117377 ± 0.00202698 (W 0.00194928) | 0.108366 ± 0.00138592 (W 0.00125104) | 0.253902 ± 0.000901554 (W 0.00133931) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `triangular_solve/n1536/b1` | 0.221643 ± 0.0087517 (W 0.00289654) | 0.229602 ± 0.0106337 (W 0.00199362) | 0.612371 ± 0.0275227 (W 0.00208043) | · | 🔵 colmat 2.76× faster than `lapack-mkl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01367 ± 0.000268887 (W 0.00023113) | 0.01684 ± 0.000214314 (W 0.00012067) | 0.017619 ± 0.000321077 (W 3.88368e-05) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01343 ± 0.000121244 (W 0.000245738) | 0.01679 ± 0.000101933 (W 3.31104e-05) | 0.01779 ± 0.000120956 (W 2.54814e-05) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.040059 ± 0.0015306 (W 0.0010952) | 0.060688 ± 0.000516721 (W 0.000562055) | 0.067907 ± 0.000217279 (W 0.000241521) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.039939 ± 0.00118284 (W 0.0015861) | 0.042538 ± 0.00032532 (W 0.000379217) | 0.066428 ± 0.000117189 (W 0.000117558) | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 1.66× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.93992 ± 0.00751742 (W 0.00986531) | 10.0517 ± 0.0384599 (W 0.0707917) | 12.6628 ± 0.0108147 (W 0.0146077) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `solve/n1024/b1 [api-inclusive]` | 8.80214 ± 0.020051 (W 0.019248) | 11.4982 ± 0.0605542 (W 0.0872838) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 21.2475 ± 0.0101784 (W 0.0316794) | 26.8859 ± 0.0938293 (W 0.210065) | 42.0678 ± 0.249998 (W 0.150169) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `solve/n1536/b1 [api-inclusive]` | 39.7498 ± 0.315939 (W 0.0822743) | 51.3558 ± 0.318396 (W 0.443784) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.346029 ± 0.00149923 (W 0.00105322) | 0.566212 ± 0.00688629 (W 0.00995027) | 0.365319 ± 0.00134156 (W 0.0017485) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.769736 ± 0.00447997 (W 0.0028003) | 0.65204 ± 0.00311299 (W 0.00562602) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.358709 ± 0.00220167 (W 0.0020193) | 0.565182 ± 0.002435 (W 0.00987902) | 0.371198 ± 0.000690396 (W 0.00288161) | 🔵 colmat 1.58× faster than `faer` | · |  |
| `solve/n257/b1 [api-inclusive]` | 0.776856 ± 0.000945146 (W 0.00219781) | 0.62392 ± 0.00518651 (W 0.0102241) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.34323 ± 0.00286447 (W 0.00316193) | 2.19384 ± 0.00849057 (W 0.0164863) | 1.76578 ± 0.00543076 (W 0.00554576) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 2.87299 ± 0.0175322 (W 0.00316031) | 2.49982 ± 0.0171605 (W 0.0164479) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.38788 ± 0.00290803 (W 0.00310857) | 2.17826 ± 0.0182659 (W 0.0281755) | 1.79852 ± 0.00383938 (W 0.00442918) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 2.96243 ± 0.0105134 (W 0.00482045) | 2.41296 ± 0.0132412 (W 0.0209183) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 12.6635 ± 0.070945 (W 0.00970107) | 22.4346 ± 0.236327 (W 0.285531) | 25.984 ± 0.050305 (W 0.0338749) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `qr_factor/n1536/b1` | 39.1629 ± 0.0972681 (W 0.0346124) | 62.422 ± 0.928381 (W 1.47504) | 81.1139 ± 0.18414 (W 0.453219) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.815104 ± 0.00339728 (W 0.002862) | 1.56561 ± 0.0123826 (W 0.00497509) | 0.9291 ± 0.00101644 (W 0.00184526) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.832844 ± 0.00380028 (W 0.00185447) | 1.58841 ± 0.0141139 (W 0.0101397) | 0.9651 ± 0.00158587 (W 0.0010794) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 2.43954 ± 0.00475759 (W 0.00679689) | 5.06285 ± 0.0105342 (W 0.0323924) | 3.54951 ± 0.00551005 (W 0.00576136) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `qr_factor/n513/b1` | 2.80734 ± 0.024984 (W 0.00917683) | 4.88241 ± 0.0196467 (W 0.020248) | 3.62289 ± 0.00439014 (W 0.00517556) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 27.8329 ± 0.588691 (W 0.0255845) | 43.1721 ± 0.601296 (W 0.504) | 62.6305 ± 0.671149 (W 0.0634184) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `qr/n1024/b1 [api-inclusive]` | 39.2467 ± 0.289223 (W 0.0702289) | 50.0027 ± 0.651691 (W 3.05653) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 88.4576 ± 0.415921 (W 0.182911) | 128.898 ± 0.399802 (W 1.81575) | 201.373 ± 0.950549 (W 0.443398) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `qr/n1536/b1 [api-inclusive]` | 115.792 ± 0.332345 (W 0.196712) | 164.542 ± 0.789053 (W 1.60299) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.14423 ± 0.000619785 (W 0.00112368) | 2.16646 ± 0.0150564 (W 0.00837883) | 1.79768 ± 0.00151269 (W 0.00229661) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |
| `qr/n255/b1 [api-inclusive]` | 1.78563 ± 0.00578117 (W 0.00229757) | 2.27945 ± 0.00352326 (W 0.0109489) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.17128 ± 0.0016206 (W 0.00214031) | 2.19301 ± 0.0110772 (W 0.0142466) | 1.87404 ± 0.00219519 (W 0.00377827) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 1.84829 ± 0.00865152 (W 0.00689825) | 2.30763 ± 0.00425405 (W 0.175409) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 4.46328 ± 0.00775019 (W 0.00646362) | 8.02615 ± 0.0731602 (W 0.0485338) | 8.5916 ± 0.0068597 (W 0.0130861) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 7.02896 ± 0.0278706 (W 0.00570987) | 8.70526 ± 1.23134 (W 1.1814) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.86942 ± 0.019798 (W 0.0217359) | 8.02501 ± 0.102281 (W 0.0794924) | 8.84627 ± 0.0086333 (W 0.0204618) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 7.36832 ± 0.0155295 (W 0.0165402) | 8.45111 ± 1.30773 (W 0.0739737) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 94.0663 ± 0.200971 (W 0.29455) | 149.438 ± 0.0466418 (W 0.187573) | 177.338 ± 0.31533 (W 0.16254) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 94.0449 ± 0.254506 (W 0.288468) | 148.724 ± 0.378892 (W 0.284846) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 331.364 ± 1.7485 (W 1.77211) | 446.825 ± 1.6243 (W 0.550207) | 502.027 ± 0.672075 (W 0.714124) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 342.273 ± 2.13989 (W 0.902605) | 460.986 ± 1.56974 (W 1.46029) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.9712 ± 0.0144105 (W 0.0143828) | 11.193 ± 0.0169727 (W 0.0312891) | 3.97167 ± 0.00982961 (W 0.00414482) | 🔵 colmat 2.82× faster than `faer` | · |  |
| `svd_values/n255/b1 [api-inclusive]` | 3.97087 ± 0.0134696 (W 0.014957) | 11.3345 ± 0.074064 (W 0.0255693) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 4.07303 ± 0.0255549 (W 0.0102568) | 8.60753 ± 0.193887 (W 0.0107594) | 4.04812 ± 0.00789225 (W 0.0139633) | 🔵 colmat 2.11× faster than `faer` | · |  |
| `svd_values/n257/b1 [api-inclusive]` | 4.06773 ± 0.0142714 (W 0.0235285) | 8.63249 ± 0.00595399 (W 0.018263) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 17.3088 ± 0.0533953 (W 0.086841) | 34.5575 ± 0.393937 (W 0.0292886) | 17.7591 ± 0.0211915 (W 0.0137494) | 🔵 colmat 2.00× faster than `faer` | · |  |
| `svd_values/n511/b1 [api-inclusive]` | 17.2047 ± 0.0745456 (W 0.0318805) | 34.0356 ± 0.274092 (W 0.0203325) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 17.4091 ± 0.0366721 (W 0.0948989) | 26.1753 ± 0.128112 (W 0.032823) | 18.042 ± 0.00629681 (W 0.0153949) | 🔵 colmat 1.50× faster than `faer` | · |  |
| `svd_values/n513/b1 [api-inclusive]` | 17.5185 ± 0.129664 (W 0.086553) | 26.1055 ± 0.0739557 (W 0.026591) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 142.774 ± 0.254899 (W 0.140326) | 214.13 ± 0.935805 (W 0.81577) | 337.879 ± 7.70553 (W 4.24135) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 170.996 ± 0.529356 (W 0.34375) | 239.762 ± 1.71082 (W 2.44733) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 480.694 ± 1.07025 (W 0.464131) | 638.184 ± 8.40516 (W 1.7889) | 944.599 ± 12.0589 (W 1.20598) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 539.199 ± 1.85834 (W 1.45742) | 706.457 ± 2.21369 (W 2.56822) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 5.77796 ± 0.00894724 (W 0.027738) | 13.8384 ± 0.0368062 (W 0.0225558) | 7.80679 ± 0.010653 (W 0.0204955) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 5.8044 ± 0.0143455 (W 0.0175836) | 13.9073 ± 0.0990774 (W 0.0978073) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 5.87793 ± 0.00790646 (W 0.0266517) | 10.533 ± 0.00901302 (W 0.0147361) | 7.9827 ± 0.0141531 (W 0.012497) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 5.87542 ± 0.0321902 (W 0.0134733) | 10.5125 ± 0.0273658 (W 0.0727207) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 25.8132 ± 0.0689389 (W 0.0763171) | 44.9098 ± 0.397042 (W 0.0751802) | 35.6595 ± 0.0610084 (W 0.0450939) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 25.6512 ± 0.0844556 (W 0.0763273) | 45.4216 ± 0.173163 (W 0.210823) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 25.8719 ± 0.0264213 (W 0.08366) | 36.0109 ± 0.148724 (W 0.0828823) | 36.0775 ± 0.0516305 (W 0.0261739) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 25.9967 ± 0.0872703 (W 0.104087) | 36.1416 ± 0.180319 (W 0.105481) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 50.6145 ± 0.0885944 (W 0.0394622) | 96.0643 ± 0.629959 (W 0.337553) | 125.453 ± 1.35419 (W 0.168257) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 57.9743 ± 0.145577 (W 0.2332) | 102.815 ± 0.150997 (W 0.500472) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 157.518 ± 0.334512 (W 0.156243) | 255.996 ± 0.485741 (W 1.22013) | 374.21 ± 1.64789 (W 0.562795) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 182.925 ± 0.74338 (W 0.447585) | 279.075 ± 1.38495 (W 1.78569) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.91588 ± 0.00834467 (W 0.00650353) | 6.95963 ± 0.00281619 (W 0.014104) | 4.74005 ± 0.00855832 (W 0.0110448) | 🔵 colmat 3.63× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.92198 ± 0.0129515 (W 0.00502428) | 7.03563 ± 0.0260405 (W 0.0149502) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.9299 ± 0.00604586 (W 0.00480842) | 6.97378 ± 0.0133924 (W 0.00925482) | 4.81068 ± 0.00740979 (W 0.00703917) | 🔵 colmat 3.61× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.93715 ± 0.00970834 (W 0.00455527) | 7.002 ± 0.0202366 (W 0.011817) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.44355 ± 0.0106622 (W 0.0143677) | 22.8979 ± 0.0340184 (W 0.035522) | 20.7696 ± 0.0157835 (W 0.0375721) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 8.5152 ± 0.0116833 (W 0.0155273) | 23.1024 ± 0.104114 (W 0.0809255) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.45019 ± 0.0227004 (W 0.0155932) | 23.026 ± 0.033387 (W 0.0670347) | 20.8605 ± 0.0270122 (W 0.0325793) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 8.57578 ± 0.0204795 (W 0.0188694) | 23.1602 ± 0.0430538 (W 0.106282) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.15708 ± 0.00179793 (W 0.00877119) | 3.1474 ± 0.00487645 (W 0.00890214) | 7.43603 ± 0.00975733 (W 0.00793319) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 11.3022 ± 0.0116896 (W 0.0342294) | 11.3078 ± 0.0207764 (W 0.0222861) | 22.0117 ± 0.100897 (W 0.0403578) | · | 🔵 colmat 1.95× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.16172 ± 0.00382736 (W 0.00658288) | 3.14806 ± 0.00341872 (W 0.00790488) | 7.3894 ± 0.0293206 (W 0.00830144) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 11.2947 ± 0.0434433 (W 0.016612) | 11.3237 ± 0.0176229 (W 0.0296575) | 21.9398 ± 0.0221895 (W 0.0307407) | · | 🔵 colmat 1.94× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0675 ± 0.00622881 (W 0.00757057) | 12.0526 ± 0.0067049 (W 0.00677536) | 28.3455 ± 0.0605197 (W 0.0509324) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 40.8681 ± 0.0283628 (W 0.015913) | 40.7083 ± 0.0242429 (W 0.0298908) | 94.9804 ± 2.79288 (W 0.137586) | · | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0694 ± 0.00630438 (W 0.00827103) | 12.0635 ± 0.017848 (W 0.00942618) | 28.2707 ± 0.0374683 (W 0.0554291) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 40.7677 ± 0.0372198 (W 0.0337038) | 40.836 ± 0.0228822 (W 0.0419353) | 94.7526 ± 0.167072 (W 0.136426) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `f7dbd45eadc05dc09be24f07822ecbabe7c2cc40b28f87a52c5adda6ce350c5c`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-mkl/extern/upstream-faer --label evo2-large-mkl-j8574 --reps 5 --aa 3 --prime-ms 250 --threads 8 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T061344Z-evo2-large-mkl-j8574/`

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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2929185.005 kHz, median 2969625.0 kHz; max 53.5 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 9736 sample(s))  **WARNING: run0-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (562 sample(s) across 9 cell(s); recorded; run kept).**
</details>

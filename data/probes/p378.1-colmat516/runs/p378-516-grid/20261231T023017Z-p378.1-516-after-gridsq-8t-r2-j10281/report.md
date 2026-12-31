# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T02:41:00.959783Z`
- colmat (fork, measured) commit: `61c0d883cf7136b6ee652a2a534ac361fc388966`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.00%, worst 21.87% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 21 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049609 ± 0.000166494 (W 0.00028457) | 0.069607 ± 0.000470596 (W 0.00122471) | 0.078608 ± 0.000316223 (W 9.50852e-05) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.056768 ± 0.000339628 (W 0.000316783) | 0.079077 ± 0.00032261 (W 0.000532786) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.173944 ± 0.000448059 (W 0.00134926) | 0.392438 ± 0.0149774 (W 0.0153619) | 0.214164 ± 0.000982729 (W 0.00131703) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.371349 ± 0.00442672 (W 0.00210723) | 0.405187 ± 0.00917431 (W 0.0145946) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00357 ± 4.93288e-05 (W 4.29092e-05) | 0.00394 ± 2e-05 (W 1.76409e-05) | 0.00481 ± 2.3094e-05 (W 9.71813e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00459 ± 2.51661e-05 (W 6.41872e-05) | 0.00477 ± 4.07063e-05 (W 4.51907e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.64884 ± 0.00213804 (W 0.00251613) | 1.77624 ± 0.0130635 (W 0.0317932) | 0.828312 ± 0.00500762 (W 0.00528941) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.42597 ± 0.0049461 (W 0.00414009) | 1.8533 ± 0.0399628 (W 0.0345072) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01421 ± 9.13072e-05 (W 0.000103827) | 0.01625 ± 3.52184e-05 (W 0.000168473) | 0.018369 ± 7.50555e-05 (W 0.000105035) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016319 ± 0.000145946 (W 0.000108965) | 0.019179 ± 0.000277705 (W 0.000129566) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026869 ± 8.14453e-05 (W 0.000228626) | 0.037798 ± 0.000200001 (W 0.000334918) | 0.040688 ± 0.00013593 (W 0.000110133) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031809 ± 9.53939e-05 (W 0.000133154) | 0.047698 ± 0.000240105 (W 0.000568556) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.189554 ± 0.000893159 (W 0.00161553) | 0.199353 ± 0.00156869 (W 0.00142644) | 0.887523 ± 0.0228416 (W 0.00507385) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 4.68× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.216924 ± 0.0020754 (W 0.00121028) | 0.190244 ± 0.000793032 (W 0.000829325) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.692457 ± 0.00172741 (W 0.00176459) | 1.85782 ± 0.0037064 (W 0.00489593) | 9.65152 ± 0.00310136 (W 0.011299) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 13.94× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.857893 ± 0.00198706 (W 0.0017134) | 1.73977 ± 0.000343955 (W 0.00456819) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00638 ± 3.05505e-05 (W 4.62731e-05) | 0.00595 ± 4e-05 (W 4.86128e-05) | 0.014309 ± 6.05833e-05 (W 2.83954e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 2.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0074 ± 3.17857e-05 (W 4.61107e-05) | 0.00685 ± 7.23418e-05 (W 8.98849e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.46663 ± 0.0095675 (W 0.00769544) | 9.7072 ± 0.0975016 (W 0.0134253) | 279.763 ± 1.54941 (W 0.0842945) | 🔵 colmat 3.94× faster than `faer` | 🔵 colmat 113.42× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.09561 ± 0.00581617 (W 0.00748913) | 9.37562 ± 0.00456848 (W 0.0237572) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029679 ± 0.000257747 (W 5.43139e-05) | 0.028509 ± 0.000181934 (W 7.90139e-05) | 0.095797 ± 7.93725e-05 (W 0.000138672) | · | 🔵 colmat 3.23× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031849 ± 0.00032078 (W 7.48412e-05) | 0.030179 ± 0.000115902 (W 0.000126768) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.101227 ± 0.000700381 (W 0.000150094) | 0.084907 ± 0.000207846 (W 9.50279e-05) | 0.308271 ± 0.000675009 (W 0.000929522) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 3.05× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.111146 ± 0.00123961 (W 0.000564467) | 0.087197 ± 0.00019468 (W 0.00145146) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051618 ± 0.000506686 (W 0.000311055) | 0.067798 ± 0.000332866 (W 0.000389525) | 0.087997 ± 0.00111807 (W 0.00071995) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057428 ± 0.000294449 (W 0.000234387) | 0.074717 ± 0.00050322 (W 0.000617857) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.164774 ± 0.000481432 (W 0.00097104) | 0.314659 ± 0.0155535 (W 0.0150751) | 0.229233 ± 0.00173194 (W 0.00253157) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.198564 ± 0.000540648 (W 0.00182322) | 0.350939 ± 0.0056219 (W 0.0142819) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004389 ± 2.51064e-05 (W 2.9853e-05) | 0.0042 ± 2.3094e-05 (W 4.10999e-05) | 0.00483 ± 4.58258e-05 (W 4.43847e-05) | · | 🔵 colmat 1.10× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005429 ± 2.09841e-05 (W 3.55275e-05) | 0.0052 ± 5.08626e-05 (W 6.32155e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.601552 ± 0.00117393 (W 0.00184748) | 1.47489 ± 0.0171412 (W 0.0440421) | 0.830834 ± 0.00557565 (W 0.0050043) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 0.729658 ± 0.00302572 (W 0.00162332) | 1.59611 ± 0.0260183 (W 0.0188537) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.015069 ± 2.46374e-05 (W 9.34468e-05) | 0.016549 ± 8.90524e-05 (W 0.000137569) | 0.017969 ± 0.000136504 (W 4.71094e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01747 ± 0.000135758 (W 0.000153265) | 0.019019 ± 0.000193132 (W 0.000201889) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029259 ± 0.000182748 (W 9.93444e-05) | 0.035539 ± 0.000364737 (W 0.000171959) | 0.040408 ± 0.000253792 (W 9.85967e-05) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033809 ± 0.000214174 (W 0.000126965) | 0.045759 ± 0.000172917 (W 0.000372422) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077617 ± 0.00112429 (W 0.00187119) | 0.175664 ± 0.00030148 (W 0.00186982) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070138 ± 0.000838928 (W 0.000533049) | 0.092747 ± 0.00108214 (W 0.000907692) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.192583 ± 0.000411089 (W 0.00134295) | 1.50165 ± 0.0108747 (W 0.0172111) | - | 🔵 colmat 7.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.421247 ± 0.00520161 (W 0.00210451) | 0.502944 ± 0.01274 (W 0.015041) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.0045 ± 1e-05 (W 4.46341e-05) | 0.0052 ± 1.73205e-05 (W 4.14729e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00571 ± 3.78594e-05 (W 5.46004e-05) | 0.004879 ± 3.82143e-05 (W 7.26581e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.740517 ± 0.00258391 (W 0.00312097) | 8.5193 ± 0.0222862 (W 0.135534) | - | 🔵 colmat 11.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.6969 ± 0.0283193 (W 0.0132392) | 3.89696 ± 0.0128714 (W 0.0519267) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.017409 ± 0.000228423 (W 0.000234127) | 0.02396 ± 0.000208303 (W 0.000200978) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.019959 ± 9.70069e-05 (W 0.000126096) | 0.01974 ± 0.000296766 (W 0.000249145) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042069 ± 0.000698088 (W 0.000720329) | 0.058368 ± 2.47049e-05 (W 0.000517188) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040319 ± 0.000262869 (W 0.000190969) | 0.049088 ± 0.000154942 (W 0.000188598) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.186435 ± 0.00162633 (W 0.00100398) | 0.205214 ± 0.000817617 (W 0.00152437) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.229713 ± 0.00217965 (W 0.00161442) | 0.206124 ± 0.000857666 (W 0.00153653) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.721928 ± 0.00286936 (W 0.00229157) | 2.05727 ± 0.00181107 (W 0.00588196) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.906022 ± 0.00735241 (W 0.00277943) | 1.82722 ± 0.00438588 (W 0.00281062) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00675 ± 2.46374e-05 (W 2.94822e-05) | 0.005919 ± 3.9879e-05 (W 2.59654e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00845 ± 2.95014e-05 (W 5.55806e-05) | 0.00713 ± 6.50641e-05 (W 0.000126879) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.38419 ± 0.0112947 (W 0.00662985) | 11.5315 ± 0.0082468 (W 0.0142707) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.36553 ± 0.0196154 (W 0.00764602) | 12.573 ± 0.769334 (W 0.0299859) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.030109 ± 9.53939e-05 (W 5.43139e-05) | 0.028599 ± 0.000168028 (W 4.72229e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035479 ± 0.000207445 (W 8.74426e-05) | 0.03086 ± 0.000127555 (W 0.000187287) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100436 ± 0.00116453 (W 0.000302424) | 0.085207 ± 0.000145717 (W 6.88491e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.119337 ± 0.000504133 (W 0.00119185) | 0.089127 ± 0.000464579 (W 0.00146341) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.061458 ± 0.000386829 (W 0.000676199) | 0.143226 ± 0.00215252 (W 0.000926688) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.070928 ± 0.000551392 (W 0.000339117) | 0.089537 ± 0.000431548 (W 0.00177653) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.198244 ± 0.00146462 (W 0.00140076) | 1.10559 ± 0.0181362 (W 0.0177768) | - | 🔵 colmat 5.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.253182 ± 0.00128412 (W 0.000981573) | 0.448537 ± 0.0158832 (W 0.014552) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00489 ± 2.51661e-05 (W 4.219e-05) | 0.00553 ± 2.64575e-05 (W 3.04828e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00671 ± 3.751e-05 (W 4.29441e-05) | 0.00538 ± 2e-05 (W 9.31665e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.687599 ± 0.000616572 (W 0.00336032) | 7.1705 ± 0.346746 (W 0.0730985) | - | 🔵 colmat 10.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.944658 ± 0.00264112 (W 0.00189904) | 3.63789 ± 0.0154894 (W 0.0274344) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.016979 ± 0.000437984 (W 0.000306206) | 0.025009 ± 0.000268576 (W 0.000200348) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021429 ± 0.000175415 (W 7.21131e-05) | 0.020079 ± 0.000207606 (W 0.000336024) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.035199 ± 0.000269629 (W 0.0005678) | 0.055848 ± 0.0004494 (W 0.00029229) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042309 ± 0.000110726 (W 0.00018625) | 0.047149 ± 0.000246408 (W 0.000430778) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.107267 ± 0.000127307 (W 0.000686775) | 0.137896 ± 0.000420762 (W 0.002214) | 0.121816 ± 0.000456326 (W 0.00175806) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.202574 ± 0.00222947 (W 0.00153701) | 0.150165 ± 0.000574996 (W 0.000739489) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.390338 ± 0.000591805 (W 0.00184519) | 0.690998 ± 0.0107523 (W 0.0107455) | 0.447456 ± 0.00480944 (W 0.00234675) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.794635 ± 0.00421243 (W 0.00351132) | 0.744957 ± 0.00554781 (W 0.00920358) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00854 ± 7.02377e-05 (W 6.60242e-05) | 0.00634 ± 1e-05 (W 4.40023e-05) | 0.00674 ± 3.4641e-05 (W 6.88273e-05) | 🔴 colmat 1.35× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01003 ± 4.89932e-05 (W 5.531e-05) | 0.00761 ± 2.13776e-05 (W 7.44325e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.45419 ± 0.00263058 (W 0.0034198) | 2.44427 ± 0.00874966 (W 0.0141742) | 1.37046 ± 0.00297365 (W 0.00334828) | 🔵 colmat 1.68× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 2.98834 ± 0.0223205 (W 0.00952226) | 2.64496 ± 0.00729243 (W 0.00633826) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.031409 ± 0.000204206 (W 0.00019601) | 0.026139 ± 5.54106e-05 (W 8.44287e-05) | 0.02998 ± 8.52467e-05 (W 0.000122267) | 🔴 colmat 1.20× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.03518 ± 0.000125898 (W 0.000236958) | 0.029449 ± 4.3589e-05 (W 8.95003e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062438 ± 0.000440038 (W 0.000387595) | 0.069108 ± 0.000193477 (W 0.000213939) | 0.076818 ± 0.000275893 (W 0.000147062) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.109207 ± 0.00143012 (W 0.000771916) | 0.076558 ± 0.000361156 (W 0.000158891) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.276761 ± 0.000914965 (W 0.00203385) | 0.488595 ± 0.00247569 (W 0.00351414) | 13.7454 ± 0.0032235 (W 0.010293) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 49.67× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.357509 ± 0.00137468 (W 0.00255299) | 0.488915 ± 0.0032099 (W 0.00314374) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.947731 ± 0.00780209 (W 0.00174339) | 3.87555 ± 0.0231604 (W 0.00721008) | 109.749 ± 0.153636 (W 0.0614911) | 🔵 colmat 4.09× faster than `faer` | 🔵 colmat 115.80× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.32687 ± 0.0061064 (W 0.00467485) | 3.86354 ± 0.0422631 (W 0.0141856) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01032 ± 8.66025e-05 (W 3.06969e-05) | 0.00928 ± 2.08167e-05 (W 3.62808e-05) | 0.080887 ± 0.00106277 (W 7.37923e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 7.84× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011929 ± 0.000140607 (W 9.66297e-05) | 0.01049 ± 4.00042e-05 (W 0.000119521) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.14987 ± 0.014338 (W 0.00579282) | 15.6437 ± 0.290936 (W 0.0177762) | 902.879 ± 1.54769 (W 2.35578) | 🔵 colmat 3.77× faster than `faer` | 🔵 colmat 217.57× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.53545 ± 0.0695461 (W 0.044745) | 14.7105 ± 0.146131 (W 0.0100858) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.068568 ± 0.000262869 (W 0.00024407) | 0.056508 ± 0.00019955 (W 0.000204037) | 1.67561 ± 0.00309403 (W 0.00258528) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 24.44× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.072878 ± 0.0004145 (W 0.000429256) | 0.059179 ± 0.000420032 (W 0.000301652) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.171874 ± 0.000760369 (W 0.000497108) | 0.170225 ± 0.000245561 (W 0.000266299) | 5.71966 ± 0.000799444 (W 0.00417986) | · | 🔵 colmat 33.28× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.215723 ± 0.00186764 (W 0.00183084) | 0.173654 ± 0.000805506 (W 0.000923212) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.105467 ± 0.000241109 (W 0.000570324) | 0.130466 ± 0.000615873 (W 0.00124281) | 0.121067 ± 0.000231726 (W 0.00148144) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.202834 ± 0.000868355 (W 0.00149067) | 0.143375 ± 0.000831427 (W 0.000774116) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.372968 ± 0.00157963 (W 0.00105477) | 0.612821 ± 0.00240364 (W 0.00604613) | 0.433317 ± 0.00181299 (W 0.00182588) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.795755 ± 0.00234248 (W 0.0027229) | 0.65156 ± 0.00299772 (W 0.00778881) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00937 ± 8.7178e-05 (W 3.93472e-05) | 0.006899 ± 2.09841e-05 (W 4.63487e-05) | 0.007679 ± 2.85832e-05 (W 5.32748e-05) | 🔴 colmat 1.36× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010799 ± 9.34719e-05 (W 5.15878e-05) | 0.008279 ± 1.70392e-05 (W 8.59023e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.41374 ± 0.0107535 (W 0.00412479) | 2.30862 ± 0.00403683 (W 0.0164154) | 1.36559 ± 0.00429508 (W 0.00294706) | 🔵 colmat 1.63× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.91625 ± 0.0270299 (W 0.00410921) | 2.474 ± 0.0150374 (W 0.0196902) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032689 ± 0.000126623 (W 0.000161028) | 0.027979 ± 2.64575e-05 (W 2.77489e-05) | 0.032509 ± 9.29157e-05 (W 9.81326e-05) | 🔴 colmat 1.17× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035759 ± 8.0829e-05 (W 0.00021265) | 0.030749 ± 0.000190875 (W 7.85315e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062888 ± 0.000280238 (W 0.000264298) | 0.071988 ± 7.53459e-05 (W 0.00101251) | 0.082248 ± 0.000218518 (W 0.000134467) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.070258 ± 0.0006205 (W 0.000326356) | 0.078247 ± 0.000268788 (W 0.00059505) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.133786 ± 0.000325167 (W 0.000998459) | 0.360548 ± 0.000617398 (W 0.00153879) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.216163 ± 0.000320734 (W 0.0013954) | 0.170895 ± 0.000485428 (W 0.00150498) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.438606 ± 0.00287085 (W 0.00269154) | 2.74186 ± 0.0119739 (W 0.0464764) | - | 🔵 colmat 6.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.860764 ± 0.00209371 (W 0.00405534) | 1.05094 ± 0.0157668 (W 0.0115745) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00934 ± 6.65833e-05 (W 5.99692e-05) | 0.007149 ± 6.60076e-05 (W 3.94867e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.011069 ± 6.05007e-05 (W 4.54885e-05) | 0.00751 ± 3.19427e-05 (W 7.41903e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.57214 ± 0.00365854 (W 0.00380534) | 9.27029 ± 0.129919 (W 0.145663) | - | 🔵 colmat 5.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.28278 ± 0.0110518 (W 0.00590365) | 4.49909 ± 0.0954093 (W 0.0231838) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.038129 ± 0.000294845 (W 0.000578616) | 0.032139 ± 0.000480729 (W 0.00015678) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038778 ± 0.00019486 (W 0.000171044) | 0.030559 ± 0.000170098 (W 0.000172974) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.082808 ± 0.000915504 (W 0.000829798) | 0.079677 ± 0.000697825 (W 0.000287175) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.120156 ± 0.00074446 (W 0.00097701) | 0.077988 ± 0.000313077 (W 0.000341957) | - | 🔴 colmat 1.54× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.269771 ± 0.00203963 (W 0.00172349) | 0.518794 ± 0.00135079 (W 0.00270448) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.376389 ± 0.00179715 (W 0.00213975) | 0.506685 ± 0.00336342 (W 0.00380068) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.988519 ± 0.01194 (W 0.00232386) | 4.24123 ± 0.0426113 (W 0.00980273) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.39506 ± 0.0126693 (W 0.00230916) | 4.11304 ± 0.188021 (W 0.00694133) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n32/b1` | 0.01006 ± 0.000112694 (W 3.76855e-05) | 0.00926 ± 0.000138349 (W 4.71094e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01292 ± 1.76163e-05 (W 7.94185e-05) | 0.010509 ± 6.56531e-05 (W 4.51254e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.10617 ± 0.00627097 (W 0.00360834) | 17.2686 ± 0.199541 (W 0.00861129) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.81042 ± 0.00620355 (W 0.0141556) | 17.2374 ± 0.451925 (W 0.27819) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.067388 ± 0.000283902 (W 0.000341541) | 0.056689 ± 7.10422e-05 (W 0.00025413) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077388 ± 0.000437984 (W 0.000356832) | 0.060308 ± 0.000133167 (W 0.000282433) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.166545 ± 0.000600444 (W 0.00138329) | 0.170854 ± 0.000349915 (W 0.00116224) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.225653 ± 0.000988989 (W 0.00218139) | 0.175005 ± 0.000290947 (W 0.00112581) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.109887 ± 0.000492247 (W 0.000499583) | 0.242362 ± 0.000489895 (W 0.00159864) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.136405 ± 0.000141952 (W 0.000386191) | 0.164315 ± 0.000284488 (W 0.00138713) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.425227 ± 0.00319625 (W 0.00180684) | 2.10099 ± 0.0336166 (W 0.0175727) | - | 🔵 colmat 4.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.511114 ± 0.006371 (W 0.00241987) | 1.08105 ± 0.0567637 (W 0.00789258) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00965 ± 7.0946e-05 (W 3.60735e-05) | 0.007609 ± 4.0501e-05 (W 1.48054e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01212 ± 3.21455e-05 (W 9.52066e-05) | 0.008269 ± 1.48436e-05 (W 9.13964e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.52527 ± 0.00239955 (W 0.00269798) | 7.90062 ± 0.236873 (W 0.0280142) | - | 🔵 colmat 5.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.33231 ± 0.0328797 (W 0.00851728) | 4.3318 ± 0.0183347 (W 0.0283986) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.033559 ± 0.000125033 (W 0.000200574) | 0.032879 ± 0.00019 (W 0.000145017) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040488 ± 0.000213776 (W 0.000353426) | 0.031909 ± 0.000136504 (W 0.000149733) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.071428 ± 0.000512152 (W 0.0010301) | 0.081418 ± 0.000348684 (W 0.000900237) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079177 ± 0.000272636 (W 0.000313074) | 0.080177 ± 0.000255846 (W 0.00106654) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039219 ± 0.0004531 (W 0.000368496) | 0.063868 ± 0.000855102 (W 0.000577772) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043799 ± 0.000397157 (W 0.000348859) | 0.070778 ± 0.000733235 (W 0.00083287) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.127096 ± 0.000657951 (W 0.000700176) | 0.291131 ± 0.00278311 (W 0.00492979) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.221813 ± 0.000990096 (W 0.0017397) | 0.311361 ± 0.00229284 (W 0.00706777) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00328 ± 1.95021e-05 (W 3.1305e-05) | 0.00368 ± 3.56417e-05 (W 3.31994e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00414 ± 1.52753e-05 (W 6.05822e-05) | 0.0045 ± 1.1547e-05 (W 6.59545e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.455816 ± 0.000823671 (W 0.000938685) | 1.20415 ± 0.0733763 (W 0.0825628) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.850343 ± 0.00459003 (W 0.00273073) | 1.29309 ± 0.0154538 (W 0.0538384) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01152 ± 1e-05 (W 0.000110142) | 0.01443 ± 0.000213378 (W 0.000154827) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.012999 ± 8.1304e-05 (W 0.000167461) | 0.016319 ± 8.77515e-05 (W 0.00017162) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023829 ± 2.88675e-05 (W 0.00020955) | 0.035809 ± 0.000191398 (W 0.000425486) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026339 ± 0.000137961 (W 0.00019508) | 0.038909 ± 0.000375868 (W 0.000353808) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136635 ± 0.00178378 (W 0.000233361) | 0.122917 ± 0.000548316 (W 0.000507705) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.143096 ± 0.0174701 (W 0.000615913) | 0.127466 ± 0.000595007 (W 0.000196253) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.549133 ± 0.00209848 (W 0.00386517) | 0.816845 ± 0.000919638 (W 0.00294741) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.617791 ± 0.00488657 (W 0.00375651) | 0.770836 ± 0.000928287 (W 0.00595331) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006379 ± 2.52389e-05 (W 3.22831e-05) | 0.0056 ± 0.000208087 (W 4.03733e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00727 ± 3.78594e-05 (W 5.44995e-05) | 0.00651 ± 4.50925e-05 (W 4.35798e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.85942 ± 0.0368629 (W 0.0101976) | 5.56124 ± 0.0265782 (W 0.0113032) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.13632 ± 0.0126029 (W 0.00724219) | 5.38817 ± 0.0184086 (W 0.00615672) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024179 ± 0.000296446 (W 2.64802e-05) | 0.023119 ± 8e-05 (W 4.23001e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025899 ± 0.000186602 (W 0.000123512) | 0.02482 ± 0.000126532 (W 5.40204e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.058798 ± 0.000502673 (W 0.000738635) | 0.057958 ± 2.6839e-05 (W 8.31517e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061508 ± 0.000667757 (W 0.000353299) | 0.060388 ± 0.000285832 (W 0.000256476) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040429 ± 0.00078385 (W 0.000242137) | 0.060618 ± 0.000764286 (W 0.000528999) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045248 ± 0.000330192 (W 0.00053281) | 0.068388 ± 0.00114251 (W 0.000461064) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.129306 ± 0.00141888 (W 0.000633561) | 0.275832 ± 0.00288124 (W 0.00974476) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.220454 ± 0.000313938 (W 0.0026177) | 0.29636 ± 0.00300123 (W 0.00544395) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00429 ± 2.64575e-05 (W 2.795e-05) | 0.00398 ± 3.60555e-05 (W 3.31089e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00522 ± 3.46458e-05 (W 4.38201e-05) | 0.00495 ± 4.16333e-05 (W 5.81378e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.424027 ± 0.0015647 (W 0.00138404) | 1.09911 ± 0.0396077 (W 0.0599138) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.841854 ± 0.000896722 (W 0.00347005) | 1.23595 ± 0.0422221 (W 0.0549936) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.01218 ± 0.000147412 (W 6.35869e-05) | 0.01459 ± 8.0829e-05 (W 0.000129897) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01371 ± 0.000127307 (W 6.12315e-05) | 0.01673 ± 0.000119654 (W 0.00066972) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024909 ± 8.73689e-05 (W 0.000223632) | 0.033619 ± 0.000378726 (W 0.000304549) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028109 ± 0.000147309 (W 0.000203365) | 0.037719 ± 9.53939e-05 (W 0.000459232) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056808 ± 0.00110699 (W 0.0010669) | 0.114447 ± 0.0007726 (W 0.00122866) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.060118 ± 0.000557165 (W 0.000358667) | 0.075218 ± 0.000103923 (W 0.000645986) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.153725 ± 0.000556166 (W 0.000785126) | 0.96043 ± 0.00815499 (W 0.0108082) | - | 🔵 colmat 6.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289601 ± 0.000417892 (W 0.00175444) | 0.379448 ± 0.00251106 (W 0.00573035) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00418 ± 4.3589e-05 (W 3.78048e-05) | 0.00509 ± 1.73205e-05 (W 4.74573e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0055 ± 4.93288e-05 (W 5.38164e-05) | 0.00485 ± 2.51661e-05 (W 6.61075e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.528814 ± 0.00208545 (W 0.00220132) | 4.84941 ± 0.0401519 (W 0.110126) | - | 🔵 colmat 9.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13463 ± 0.00278508 (W 0.00212369) | 1.99035 ± 0.035272 (W 0.0838313) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.013039 ± 6.28517e-05 (W 4.06485e-05) | 0.023289 ± 7.3328e-05 (W 8.40131e-05) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017279 ± 0.000122202 (W 0.000161847) | 0.017329 ± 8.46778e-05 (W 0.000283794) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035408 ± 0.000373292 (W 0.000413627) | 0.059228 ± 0.000261598 (W 0.000545075) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036308 ± 0.00013604 (W 0.00018063) | 0.040949 ± 0.000464898 (W 0.000316147) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.133586 ± 0.00176625 (W 0.0006) | 0.124037 ± 0.00119256 (W 0.000392326) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.161615 ± 0.00174268 (W 0.000680734) | 0.133026 ± 0.000207926 (W 0.000292865) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.577982 ± 0.00337699 (W 0.00138945) | 0.866753 ± 0.00121919 (W 0.0109661) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.687329 ± 0.0206395 (W 0.002819) | 0.837874 ± 0.00250528 (W 0.00622673) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n32/b1` | 0.00697 ± 2.47049e-05 (W 2.15453e-05) | 0.00558 ± 1.52753e-05 (W 3.56371e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008449 ± 8.90524e-05 (W 5.84662e-05) | 0.006779 ± 4.33628e-05 (W 6.9794e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.84684 ± 0.00838916 (W 0.0110163) | 6.51829 ± 0.0543936 (W 0.0101342) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.44761 ± 0.0113149 (W 0.00669213) | 6.01891 ± 0.0105227 (W 0.0128619) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.025669 ± 0.000251197 (W 3.60721e-05) | 0.023159 ± 7e-05 (W 4.64026e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030299 ± 5e-05 (W 0.000104738) | 0.02561 ± 8.63153e-05 (W 9.90212e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062018 ± 0.00018628 (W 0.000986854) | 0.057728 ± 0.000373229 (W 0.000106683) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071338 ± 0.000258134 (W 0.000208708) | 0.061798 ± 0.000397157 (W 9.85901e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045749 ± 0.000555533 (W 0.000608599) | 0.107417 ± 0.000996511 (W 0.00120447) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062758 ± 0.000636579 (W 0.000357813) | 0.073388 ± 0.000591805 (W 0.000384047) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.150945 ± 0.00155859 (W 0.000472737) | 0.698998 ± 0.0140323 (W 0.00831179) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.210393 ± 0.000416221 (W 0.000816821) | 0.359499 ± 0.00356922 (W 0.0134375) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00487 ± 6.08276e-05 (W 3.75926e-05) | 0.00549 ± 1.52753e-05 (W 3.85642e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00654 ± 3e-05 (W 4.24641e-05) | 0.00544 ± 3.51188e-05 (W 6.04334e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.516814 ± 0.00136181 (W 0.00262803) | 4.00849 ± 0.0825587 (W 0.0602277) | - | 🔵 colmat 7.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.775836 ± 0.000761402 (W 0.00573118) | 1.89458 ± 0.163063 (W 0.0731874) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.01294 ± 0.000106209 (W 7.23277e-05) | 0.024119 ± 0.000147422 (W 0.000146578) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018569 ± 9.05373e-05 (W 0.000103977) | 0.017629 ± 0.000215446 (W 0.000210134) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029839 ± 0.000525579 (W 0.000401285) | 0.056778 ± 0.000292632 (W 0.000322677) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037889 ± 0.00028 (W 0.000121367) | 0.039279 ± 0.000255799 (W 0.000291644) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073957 ± 0.000681628 (W 0.000561683) | 0.093997 ± 0.000292632 (W 0.000531253) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.081618 ± 0.000603001 (W 0.000317026) | 0.104657 ± 0.000531162 (W 0.00065848) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.265022 ± 0.00103087 (W 0.00107563) | 0.418457 ± 0.00147229 (W 0.0028434) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.456776 ± 0.00297029 (W 0.00206755) | 0.473406 ± 0.0119327 (W 0.0136037) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00607 ± 1.18462e-05 (W 6.06811e-05) | 0.005369 ± 6.35085e-06 (W 3.36155e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00717 ± 5.31068e-05 (W 8.08839e-05) | 0.00634 ± 4.57202e-05 (W 0.000116018) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.00927 ± 0.00377947 (W 0.00211383) | 1.80744 ± 0.016111 (W 0.0347831) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.82385 ± 0.0123532 (W 0.00283444) | 1.86554 ± 0.0266128 (W 0.0352475) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.02166 ± 0.000110726 (W 0.00022124) | 0.022219 ± 9.84886e-05 (W 0.000233204) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023879 ± 6.35085e-05 (W 0.000149074) | 0.0251 ± 8.41249e-05 (W 0.000193456) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044439 ± 0.000193477 (W 0.000774927) | 0.051248 ± 8.32666e-05 (W 0.000224758) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048659 ± 0.00026096 (W 0.000251884) | 0.061778 ± 0.000212211 (W 0.00139727) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.216333 ± 0.000972939 (W 0.00138254) | 0.230863 ± 0.000430929 (W 0.00115472) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.243782 ± 0.00241576 (W 0.00187702) | 0.236092 ± 0.000363649 (W 0.00183433) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.769116 ± 0.00491514 (W 0.00195769) | 2.06853 ± 0.014097 (W 0.00851233) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.941211 ± 0.00338839 (W 0.00392735) | 2.06557 ± 0.0166359 (W 0.00656508) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00838 ± 5.19615e-05 (W 2.70056e-05) | 0.007119 ± 5.67186e-05 (W 4.69808e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00941 ± 7.50555e-05 (W 6.32155e-05) | 0.008029 ± 0.000293309 (W 6.01274e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.75433 ± 0.0143316 (W 0.004163) | 10.5627 ± 0.0587912 (W 0.0169372) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.49931 ± 0.0134447 (W 0.00773095) | 10.3585 ± 0.0205235 (W 0.0126294) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.038149 ± 0.000345012 (W 5.37327e-05) | 0.035009 ± 0.000183576 (W 5.54977e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040208 ± 7.22519e-05 (W 7.52409e-05) | 0.037559 ± 0.000477214 (W 5.87367e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.119596 ± 0.000101489 (W 0.000783779) | 0.100907 ± 2.3094e-05 (W 4.88692e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.130716 ± 0.000646091 (W 0.00164738) | 0.107997 ± 0.000243023 (W 0.00143142) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.075977 ± 0.00060025 (W 0.000376548) | 0.093767 ± 0.000437759 (W 0.000802016) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.081558 ± 0.000390026 (W 0.00022667) | 0.101736 ± 0.000420615 (W 0.000624758) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.251573 ± 0.000538424 (W 0.00110059) | 0.383158 ± 0.00172703 (W 0.0139906) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.286521 ± 0.00319444 (W 0.00175631) | 0.443406 ± 0.00446598 (W 0.0130205) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00682 ± 2.5632e-05 (W 4.29791e-05) | 0.005969 ± 7.95634e-05 (W 6.10262e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.008 ± 5.7735e-06 (W 5.97512e-05) | 0.00712 ± 3.56417e-05 (W 3.44848e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.916112 ± 0.00362004 (W 0.00261701) | 1.51918 ± 0.0288537 (W 0.0366005) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.76096 ± 0.0107201 (W 0.00274878) | 1.68212 ± 0.0214438 (W 0.0296814) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.022779 ± 0.000120085 (W 0.000116535) | 0.02294 ± 5.87963e-05 (W 0.000171954) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025379 ± 5.03322e-05 (W 0.000103374) | 0.025999 ± 0.000251064 (W 0.000601762) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045249 ± 0.00022745 (W 0.000203709) | 0.051328 ± 0.000267975 (W 0.000174391) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056988 ± 0.000155854 (W 0.00189387) | 0.062078 ± 0.000232881 (W 0.000485314) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.102817 ± 0.00113103 (W 0.00102434) | 0.195264 ± 0.000359597 (W 0.00146773) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100187 ± 0.000320468 (W 0.000538767) | 0.118017 ± 0.000285062 (W 0.00105871) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.3034 ± 0.000951122 (W 0.00171508) | 1.54378 ± 0.0163002 (W 0.0178909) | - | 🔵 colmat 5.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.535354 ± 0.00337285 (W 0.00250195) | 0.554784 ± 0.0144349 (W 0.0171935) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00697 ± 3.56417e-05 (W 4.19917e-05) | 0.00672 ± 3.05505e-05 (W 3.38703e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00845 ± 7e-05 (W 4.56311e-05) | 0.00639 ± 8.7178e-05 (W 0.000109184) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.13688 ± 0.00445795 (W 0.00516402) | 8.4156 ± 0.0261733 (W 0.0855874) | - | 🔵 colmat 7.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.15693 ± 0.00460967 (W 0.00489366) | 3.88271 ± 0.035309 (W 0.0414564) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.028739 ± 0.000174356 (W 0.000946293) | 0.030409 ± 0.000298385 (W 9.33809e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029149 ± 9.29157e-05 (W 0.000210879) | 0.0261 ± 0.000145535 (W 0.00031845) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061788 ± 0.00160896 (W 0.00114067) | 0.073888 ± 0.000411084 (W 0.000732526) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.060308 ± 0.000431448 (W 0.000186339) | 0.063648 ± 0.0001253 (W 0.00148091) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.206674 ± 0.00320426 (W 0.00121607) | 0.233453 ± 0.000420159 (W 0.0015052) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.262752 ± 0.001739 (W 0.00231617) | 0.252392 ± 0.00107587 (W 0.00120183) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.799506 ± 0.0049242 (W 0.00193846) | 2.25172 ± 0.0181397 (W 0.0092256) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.01887 ± 0.00313818 (W 0.0022416) | 2.16646 ± 0.00352871 (W 0.00867511) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00822 ± 0.000105453 (W 3.76723e-05) | 0.00702 ± 2.08167e-05 (W 4.18593e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01081 ± 4.52806e-05 (W 6.14915e-05) | 0.008259 ± 0.00011185 (W 5.11977e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.78744 ± 0.00176873 (W 0.00455792) | 12.1167 ± 0.136174 (W 0.0113258) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.8471 ± 0.00400722 (W 0.00953696) | 12.3477 ± 0.0414214 (W 0.00996293) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037329 ± 0.000247857 (W 0.00011887) | 0.034809 ± 0.000136137 (W 0.000913428) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045829 ± 0.000193477 (W 0.000114614) | 0.037619 ± 4.6188e-05 (W 8.44287e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.114976 ± 0.00138407 (W 0.0006178) | 0.101337 ± 0.000156813 (W 0.000114775) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.140476 ± 0.000289367 (W 0.00162015) | 0.108326 ± 9.09414e-05 (W 0.00151487) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.088868 ± 0.000889521 (W 0.00105499) | 0.157755 ± 0.000360416 (W 0.00092851) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.100897 ± 0.000465761 (W 0.000293513) | 0.116586 ± 0.000738986 (W 0.00128173) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.289321 ± 0.000761993 (W 0.00149969) | 1.1729 ± 0.00990843 (W 0.0147778) | - | 🔵 colmat 4.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.362949 ± 0.00332931 (W 0.00194874) | 0.506694 ± 0.0190878 (W 0.0108878) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.007879 ± 0.000244909 (W 9.21097e-05) | 0.00727 ± 6.35085e-06 (W 3.09386e-05) | - | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00953 ± 0.000107858 (W 6.25076e-05) | 0.007399 ± 2.5697e-05 (W 0.000118272) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.03069 ± 0.00152218 (W 0.00398956) | 7.046 ± 0.0561724 (W 0.0757526) | - | 🔵 colmat 6.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.41466 ± 0.0018482 (W 0.00244904) | 3.70726 ± 0.0104345 (W 0.0324828) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.028789 ± 5.45008e-05 (W 0.000422179) | 0.031449 ± 6.65833e-05 (W 0.000165469) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030729 ± 7.02377e-05 (W 0.000139026) | 0.026779 ± 0.000131149 (W 0.00018607) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.055578 ± 0.000767224 (W 0.000436944) | 0.071948 ± 0.000795047 (W 0.00107056) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068228 ± 0.000435775 (W 0.00163423) | 0.063028 ± 9.53939e-05 (W 0.0017461) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `a5295a04167f058429b92d047168e0f8ea4c0345`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `8e9b3404b5af6c915b0f43ce7e40a4011cd727c42d105b58fecc62414b6492d0`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridsq-8t-r2-j10281 --job-id 10281 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T023017Z-p378.1-516-after-gridsq-8t-r2-j10281/`

**What was measured**

The `colmat-rs#516 lu/full_piv_lu/solve 4T/8T declared grid, order f and c, four native dtypes, ABBA 3 rounds` workload, declared in `benchmarks/suites/p378-516-grid.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2929317.684 kHz, median 2968072.0 kHz; max 43.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2388 sample(s))  **WARNING: run0-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (216 sample(s) across 3 cell(s); recorded; run kept).**
</details>

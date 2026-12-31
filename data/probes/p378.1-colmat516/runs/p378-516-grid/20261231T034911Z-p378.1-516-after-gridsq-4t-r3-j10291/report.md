# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T04:00:54.706509Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.06%, worst 26.80% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 16 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.63%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049748 ± 0.000377422 (W 0.000343287) | 0.071058 ± 0.00138717 (W 0.00166229) | 0.078078 ± 0.000640495 (W 0.000242211) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.056938 ± 9.29157e-05 (W 0.00024529) | 0.080908 ± 0.002045 (W 0.00268487) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.189154 ± 0.000403609 (W 0.00103663) | 0.377198 ± 0.00809318 (W 0.010943) | 0.236443 ± 0.0014763 (W 0.0011498) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.375618 ± 0.00246598 (W 0.00195485) | 0.402908 ± 0.00664562 (W 0.0036932) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00362 ± 4.04145e-05 (W 5.56705e-05) | 0.00392 ± 2.51661e-05 (W 3.28634e-05) | 0.00486 ± 5.45924e-05 (W 6.12634e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004669 ± 6.02246e-05 (W 4.97715e-05) | 0.00478 ± 3.51188e-05 (W 4.26052e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.792485 ± 0.00401326 (W 0.00248481) | 1.83858 ± 0.032971 (W 0.0277558) | 1.166 ± 0.000475195 (W 0.0021377) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.59144 ± 0.00769972 (W 0.00396731) | 1.91874 ± 0.0200379 (W 0.0566779) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01414 ± 5.25389e-05 (W 0.000126453) | 0.016419 ± 0.000198973 (W 0.000216359) | 0.018319 ± 2.85832e-05 (W 7.74874e-05) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01628 ± 0.000105311 (W 0.000125751) | 0.018649 ± 0.000245017 (W 0.000870295) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026759 ± 9.95004e-05 (W 0.000255608) | 0.035718 ± 0.000275621 (W 0.00121977) | 0.040559 ± 0.000170978 (W 0.000103515) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031369 ± 0.000225079 (W 9.03881e-05) | 0.045668 ± 0.000356427 (W 0.00178082) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.183294 ± 0.00548361 (W 0.00192739) | 0.199663 ± 0.000490816 (W 0.00156954) | 0.903682 ± 0.00475486 (W 0.00187081) | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 4.93× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.185004 ± 0.00181981 (W 0.00121236) | 0.191244 ± 0.00111912 (W 0.00130063) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.711988 ± 0.0062075 (W 0.00244622) | 1.85771 ± 0.00336397 (W 0.00605123) | 9.6554 ± 0.00978021 (W 0.0168625) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 13.56× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.847704 ± 0.00278804 (W 0.00445401) | 1.73985 ± 0.00499966 (W 0.00555996) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.0065 ± 1e-05 (W 3.95626e-05) | 0.00587 ± 3.21455e-05 (W 1.88733e-05) | 0.014249 ± 0.000147988 (W 3.83314e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 2.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007589 ± 4.39356e-05 (W 7.30972e-05) | 0.00695 ± 0.000128415 (W 0.000111338) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.35411 ± 0.00962946 (W 0.00967919) | 10.425 ± 0.0227782 (W 0.0224079) | 429.151 ± 4.62166 (W 1.50192) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 127.95× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.84551 ± 0.0358155 (W 0.0074625) | 9.89136 ± 0.0641392 (W 0.00827468) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029539 ± 1e-05 (W 5.77062e-05) | 0.027619 ± 8.69502e-05 (W 5.44977e-05) | 0.095997 ± 0.00139948 (W 0.000384018) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 3.25× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031769 ± 8.62168e-05 (W 9.13783e-05) | 0.030159 ± 0.000204042 (W 0.000180887) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100367 ± 0.000501199 (W 0.000285359) | 0.079517 ± 0.000145935 (W 0.000664993) | 0.3089 ± 0.000382205 (W 0.00140221) | 🔴 colmat 1.26× slower than `faer` | 🔵 colmat 3.08× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.109037 ± 0.000793818 (W 0.000339423) | 0.087277 ± 0.000115326 (W 0.00134506) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047008 ± 3.00056e-05 (W 0.000308717) | 0.070368 ± 0.000272269 (W 0.0016333) | 0.061679 ± 0.000385837 (W 0.000232773) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.058408 ± 0.000540278 (W 0.000403179) | 0.077977 ± 0.000256925 (W 0.00203563) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.165155 ± 0.0012155 (W 0.000925444) | 0.332289 ± 0.00532532 (W 0.00523494) | 0.229653 ± 0.00146787 (W 0.0012942) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.377368 ± 0.00325229 (W 0.00251511) | 0.366378 ± 0.0019838 (W 0.00237321) | - | · | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00433 ± 1.52753e-05 (W 3.20936e-05) | 0.00442 ± 2.88675e-05 (W 3.53016e-05) | 0.00489 ± 1.53948e-05 (W 3.83953e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00544 ± 3.55949e-05 (W 3.50714e-05) | 0.00519 ± 5.56776e-05 (W 3.89872e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.691228 ± 0.00260105 (W 0.00237661) | 1.58937 ± 0.0691917 (W 0.0502148) | 1.14665 ± 0.00803191 (W 0.00229667) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.53828 ± 0.0177671 (W 0.00359789) | 1.67751 ± 0.0406954 (W 0.0568297) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01505 ± 6.08276e-05 (W 6.97151e-05) | 0.016399 ± 2.09841e-05 (W 0.000375749) | 0.017979 ± 0.000115326 (W 5.86541e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01774 ± 8.46778e-05 (W 8.66793e-05) | 0.018929 ± 0.000236348 (W 0.000472064) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028919 ± 4.16333e-05 (W 0.000117813) | 0.034949 ± 0.000181475 (W 0.000374206) | 0.040538 ± 0.000466798 (W 0.000167458) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040799 ± 0.000129152 (W 0.00150304) | 0.044269 ± 0.000167033 (W 0.0017989) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074448 ± 0.00195629 (W 0.00138776) | 0.179275 ± 0.000796718 (W 0.00249505) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.070018 ± 0.000333467 (W 0.000377363) | 0.096156 ± 0.00230927 (W 0.00210931) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.237553 ± 0.000745775 (W 0.00150492) | 1.53533 ± 0.00850174 (W 0.0441861) | - | 🔵 colmat 6.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.430847 ± 0.00271206 (W 0.0038744) | 0.498164 ± 0.00762662 (W 0.00800522) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00453 ± 7.0406e-05 (W 3.28207e-05) | 0.00515 ± 2.08167e-05 (W 5.4159e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00574 ± 4.50925e-05 (W 8.12785e-05) | 0.00481 ± 4.64794e-05 (W 8.39119e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.967769 ± 0.00126928 (W 0.00263773) | 9.78253 ± 0.127603 (W 0.333947) | - | 🔵 colmat 10.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.80655 ± 0.00665356 (W 0.0109424) | 3.86811 ± 0.0360928 (W 0.047608) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01765 ± 0.00028 (W 0.000311021) | 0.023519 ± 0.000222636 (W 0.000400589) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01984 ± 3.61985e-05 (W 0.000134604) | 0.01948 ± 0.000918858 (W 0.000817499) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042739 ± 0.00027984 (W 0.000470128) | 0.057338 ± 0.000487203 (W 0.000806513) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.039968 ± 0.000189869 (W 0.000178523) | 0.047318 ± 0.000340265 (W 0.00110021) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.182354 ± 0.00219678 (W 0.00138925) | 0.204834 ± 0.000691123 (W 0.000988033) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.201444 ± 0.00158035 (W 0.00166071) | 0.206044 ± 0.00148735 (W 0.00179866) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.753666 ± 0.0118863 (W 0.00279675) | 2.05811 ± 0.00659762 (W 0.00504634) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.906512 ± 0.00296235 (W 0.00288434) | 1.82998 ± 0.0342607 (W 0.00437279) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006749 ± 4.57202e-05 (W 3.39146e-05) | 0.00586 ± 2.64575e-05 (W 3.56371e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00865 ± 4.59384e-05 (W 6.74626e-05) | 0.007059 ± 3.80832e-05 (W 0.000100793) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.51331 ± 0.0166125 (W 0.00786723) | 12.2101 ± 0.0429741 (W 0.0134849) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.11724 ± 0.0195053 (W 0.0132378) | 13.1095 ± 0.0540265 (W 0.0598037) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.030429 ± 0.000196723 (W 7.4027e-05) | 0.027689 ± 0.000467761 (W 4.72038e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035669 ± 9.86577e-05 (W 9.52365e-05) | 0.030909 ± 0.000197315 (W 0.000146048) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099667 ± 0.000650267 (W 0.000393673) | 0.079748 ± 0.000383002 (W 0.0008862) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.116806 ± 0.000408697 (W 0.00175862) | 0.088338 ± 5.17397e-05 (W 0.000202932) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.052398 ± 7.54983e-05 (W 0.000368892) | 0.141565 ± 0.0012638 (W 0.00246985) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071278 ± 0.00052115 (W 0.000287769) | 0.092787 ± 0.000930537 (W 0.00246776) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.230893 ± 0.00178456 (W 0.00110782) | 1.1017 ± 0.0120368 (W 0.0244178) | - | 🔵 colmat 4.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.265632 ± 0.00174872 (W 0.00145349) | 0.457635 ± 0.00361366 (W 0.00980883) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00486 ± 1.52753e-05 (W 3.44267e-05) | 0.005599 ± 6.46555e-05 (W 4.2145e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00669 ± 2.88675e-05 (W 4.03138e-05) | 0.00548 ± 2.6839e-05 (W 0.000156161) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.908752 ± 0.0112612 (W 0.00297605) | 7.64474 ± 0.220574 (W 0.148774) | - | 🔵 colmat 8.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.0836 ± 0.00221709 (W 0.00230394) | 3.65379 ± 0.011834 (W 0.0313963) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01713 ± 0.000161401 (W 0.000244905) | 0.024569 ± 0.000144222 (W 0.000420288) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021779 ± 3.64737e-05 (W 6.94924e-05) | 0.019789 ± 0.000106068 (W 0.000693366) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034459 ± 0.000355575 (W 0.000579494) | 0.055708 ± 0.000787141 (W 0.000299383) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049349 ± 0.000947963 (W 0.00171299) | 0.045329 ± 4.72582e-05 (W 0.000495728) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.112966 ± 0.00114136 (W 0.000566851) | 0.143466 ± 0.000399541 (W 0.00383436) | 0.115016 ± 0.000362791 (W 0.000661731) | 🔵 colmat 1.27× faster than `faer` | · |  |
| `lu/n128/b1 [api-inclusive]` | 0.203363 ± 0.001215 (W 0.00142867) | 0.158755 ± 0.0022799 (W 0.00167584) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.441547 ± 0.00142891 (W 0.00185576) | 0.709537 ± 0.00608501 (W 0.00864862) | 0.561912 ± 0.00207876 (W 0.00130586) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.839784 ± 0.00509905 (W 0.00342907) | 0.758266 ± 0.0041736 (W 0.00958281) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.008609 ± 0.000147988 (W 5.33038e-05) | 0.00636 ± 7.0946e-05 (W 6.83242e-05) | 0.00685 ± 5.7735e-05 (W 8.43101e-05) | 🔴 colmat 1.35× slower than `faer` | 🔴 colmat 1.26× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01001 ± 2.66521e-05 (W 7.02588e-05) | 0.007519 ± 3.4356e-05 (W 8.43801e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.00589 ± 0.00660934 (W 0.00462123) | 2.97984 ± 0.027661 (W 0.0498077) | 2.22843 ± 0.00134281 (W 0.00411541) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.46934 ± 0.0283735 (W 0.00642246) | 3.17427 ± 0.00298624 (W 0.0601689) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.030999 ± 0.000188237 (W 0.000166343) | 0.026039 ± 5.89661e-05 (W 3.36482e-05) | 0.030029 ± 0.000128582 (W 0.000153558) | 🔴 colmat 1.19× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.035198 ± 0.000107643 (W 0.00023265) | 0.029499 ± 1.52753e-05 (W 5.5805e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.063648 ± 0.000136504 (W 0.000324392) | 0.067698 ± 0.000977667 (W 0.000702802) | 0.076528 ± 0.000113931 (W 0.00017026) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.109567 ± 0.0014708 (W 0.00130249) | 0.073987 ± 0.0012439 (W 0.00134439) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.265191 ± 0.00108144 (W 0.00228423) | 0.484275 ± 0.00203484 (W 0.00338637) | 13.6802 ± 0.00528561 (W 0.00862687) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 51.59× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.349989 ± 0.000781294 (W 0.00226673) | 0.487075 ± 0.00337743 (W 0.00289596) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.13224 ± 0.00718631 (W 0.00151409) | 3.87788 ± 0.00988204 (W 0.00603968) | 109.428 ± 0.568313 (W 0.0911945) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 96.65× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.49678 ± 0.00223247 (W 0.00349303) | 3.83719 ± 0.0196203 (W 0.00542066) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01032 ± 7.14866e-05 (W 4.61443e-05) | 0.009289 ± 6.51178e-05 (W 4.84593e-05) | 0.080527 ± 0.00012108 (W 3.94246e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 7.80× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011799 ± 2.00083e-05 (W 8.03884e-05) | 0.010369 ± 5.74195e-05 (W 8.9807e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.71978 ± 0.0109609 (W 0.00914669) | 17.1603 ± 0.0113024 (W 0.0263166) | 898.603 ± 6.44929 (W 1.74911) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 133.73× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.83016 ± 0.0493228 (W 0.0317467) | 16.2574 ± 0.0535233 (W 0.0297623) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.067398 ± 0.000417457 (W 0.000377187) | 0.056068 ± 0.000293995 (W 0.000242157) | 1.67565 ± 0.00159532 (W 0.00266454) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 24.86× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071248 ± 0.000222336 (W 0.000298337) | 0.058868 ± 0.000122517 (W 0.000195436) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.168035 ± 0.000653083 (W 0.000999367) | 0.170355 ± 0.000135303 (W 0.000564453) | 5.72019 ± 0.00374153 (W 0.00737272) | · | 🔵 colmat 34.04× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.212723 ± 0.00121865 (W 0.0013873) | 0.173214 ± 0.000185518 (W 0.000229916) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.113426 ± 0.00039879 (W 0.000370692) | 0.135835 ± 0.00207226 (W 0.00204527) | 0.113277 ± 0.000418462 (W 0.000984571) | 🔵 colmat 1.20× faster than `faer` | · |  |
| `solve/n128/b1 [api-inclusive]` | 0.203264 ± 0.000315959 (W 0.00162688) | 0.153676 ± 0.00183379 (W 0.00131221) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.425407 ± 0.000455818 (W 0.0027248) | 0.608171 ± 0.00727919 (W 0.00787787) | 0.563723 ± 0.00257209 (W 0.00199593) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.842783 ± 0.00445672 (W 0.00285653) | 0.688978 ± 0.0123695 (W 0.0137168) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.0093 ± 2.51661e-05 (W 3.91561e-05) | 0.006909 ± 5.87963e-05 (W 2.41495e-05) | 0.00757 ± 4.04145e-05 (W 3.91574e-05) | 🔴 colmat 1.35× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010939 ± 3.05505e-05 (W 6.63717e-05) | 0.00832 ± 6.95725e-05 (W 9.9294e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.95145 ± 0.00180756 (W 0.00545395) | 2.73638 ± 0.0244681 (W 0.0385882) | 2.2396 ± 0.00151023 (W 0.00473666) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.43944 ± 0.0236552 (W 0.00574641) | 2.99916 ± 0.0364747 (W 0.0613896) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032479 ± 0.000245425 (W 0.000206567) | 0.027719 ± 8.68351e-05 (W 5.19615e-05) | 0.032629 ± 0.000137477 (W 7.30068e-05) | 🔴 colmat 1.17× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.036139 ± 0.000183394 (W 0.000146899) | 0.030989 ± 8.32666e-05 (W 0.000112027) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.063858 ± 0.000539011 (W 0.000878704) | 0.069498 ± 0.000980459 (W 0.000830379) | 0.082027 ± 0.000424571 (W 0.000106959) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.108967 ± 0.000723817 (W 0.00173046) | 0.076208 ± 0.00109001 (W 0.00115295) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.134805 ± 0.00115317 (W 0.00180995) | 0.367338 ± 0.00148299 (W 0.00348877) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.220963 ± 0.00173943 (W 0.00134244) | 0.180604 ± 0.00125005 (W 0.0036299) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.482875 ± 0.00183295 (W 0.00272592) | 2.73302 ± 0.0610945 (W 0.0830364) | - | 🔵 colmat 5.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.910182 ± 0.0026577 (W 0.00355469) | 1.07163 ± 0.161288 (W 0.0115395) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.0095 ± 4.95008e-05 (W 2.71901e-05) | 0.00688 ± 5.50757e-05 (W 5.5857e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01102 ± 4.38216e-05 (W 8.22575e-05) | 0.00748 ± 0.000115036 (W 5.4637e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.1687 ± 0.0216467 (W 0.00464229) | 11.1329 ± 0.192815 (W 0.600281) | - | 🔵 colmat 5.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.7491 ± 0.00957275 (W 0.00791741) | 5.00604 ± 0.041484 (W 0.0658043) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.037939 ± 0.000487955 (W 0.000333651) | 0.03158 ± 0.000944023 (W 7.92225e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.038749 ± 0.000206995 (W 0.000265115) | 0.030859 ± 0.00087892 (W 0.000233088) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.080828 ± 0.00117507 (W 0.000938772) | 0.079198 ± 0.000242693 (W 0.000468125) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119656 ± 0.000630582 (W 0.000969935) | 0.075427 ± 0.000165227 (W 0.00140374) | - | 🔴 colmat 1.59× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.258472 ± 0.00127804 (W 0.00184455) | 0.518914 ± 0.00358139 (W 0.00408232) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.367138 ± 2.52389e-05 (W 0.00206337) | 0.511204 ± 0.00265034 (W 0.00290268) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.19792 ± 0.0059214 (W 0.00204225) | 4.24244 ± 0.0262083 (W 0.00447791) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.56857 ± 0.00469717 (W 0.00275561) | 4.1695 ± 0.11864 (W 0.00673985) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n32/b1` | 0.009939 ± 0.000162759 (W 3.48468e-05) | 0.009289 ± 7.91854e-05 (W 5.28034e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.012999 ± 3.46458e-05 (W 0.000106251) | 0.01043 ± 9.89966e-05 (W 8.33625e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.88704 ± 0.060707 (W 0.00664788) | 18.8085 ± 0.0414504 (W 0.0258852) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.15464 ± 0.0181861 (W 0.0105532) | 19.456 ± 0.07126 (W 0.0188198) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.065318 ± 0.000577264 (W 0.00029077) | 0.055959 ± 0.000147956 (W 0.000850368) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076857 ± 0.000434856 (W 0.000244193) | 0.060368 ± 0.000178979 (W 0.000205493) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.162235 ± 0.000885118 (W 0.000966388) | 0.170765 ± 0.0003095 (W 0.000287964) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.221673 ± 0.000665307 (W 0.00164473) | 0.175044 ± 0.000185689 (W 0.000624738) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.114697 ± 0.000602852 (W 0.000506852) | 0.248892 ± 0.00186259 (W 0.00298023) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.142006 ± 0.0005407 (W 0.000419313) | 0.176265 ± 0.00236481 (W 0.00136146) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.491135 ± 0.00341972 (W 0.00153933) | 2.13923 ± 0.0204248 (W 0.0380489) | - | 🔵 colmat 4.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.562103 ± 0.00142001 (W 0.00166806) | 0.94016 ± 0.0252296 (W 0.00472996) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00965 ± 3e-05 (W 3.64184e-05) | 0.007629 ± 3.56417e-05 (W 3.82649e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01228 ± 5.50757e-05 (W 5.88243e-05) | 0.00835 ± 2.3094e-05 (W 8.13892e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 2.17079 ± 0.0164319 (W 0.00832912) | 8.52042 ± 0.166372 (W 0.209864) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.85253 ± 0.00838826 (W 0.0221149) | 4.86992 ± 0.0539661 (W 0.0611041) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.033249 ± 0.00013 (W 0.000146526) | 0.032909 ± 0.000633167 (W 0.000103586) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040278 ± 0.000155232 (W 0.000366819) | 0.032249 ± 0.000811193 (W 0.00016288) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068928 ± 0.000226053 (W 0.000483228) | 0.079607 ± 0.000422067 (W 0.000825834) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080438 ± 0.000140119 (W 0.000306237) | 0.077747 ± 0.00121562 (W 0.00151883) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.038968 ± 0.000446214 (W 0.000393084) | 0.064538 ± 0.000135769 (W 0.00113364) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.042899 ± 0.000711822 (W 0.000310782) | 0.071368 ± 0.00186822 (W 0.00106293) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.129076 ± 0.000667757 (W 0.00113412) | 0.284161 ± 0.00385314 (W 0.00312777) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.223313 ± 0.0010251 (W 0.00311367) | 0.309411 ± 0.000372519 (W 0.00669515) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00323 ± 3.49333e-05 (W 4.03733e-05) | 0.0036 ± 2.88675e-05 (W 3.85513e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00418 ± 4.58258e-05 (W 5.63134e-05) | 0.00446 ± 7.2111e-05 (W 7.15206e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.547323 ± 0.0029489 (W 0.00261045) | 1.1698 ± 0.0493765 (W 0.0214153) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.94347 ± 0.00762099 (W 0.00388728) | 1.28667 ± 0.0105961 (W 0.0332803) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01137 ± 0.000112947 (W 0.000124134) | 0.01398 ± 6.95006e-05 (W 0.000118963) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.012959 ± 0.000106397 (W 0.0001368) | 0.015899 ± 0.000355949 (W 0.000435862) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023719 ± 0.000145717 (W 0.00020232) | 0.033169 ± 0.000238118 (W 0.000256027) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.02632 ± 0.000144212 (W 0.000222585) | 0.036939 ± 0.000182008 (W 0.000552557) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136286 ± 0.00100344 (W 0.000538609) | 0.123196 ± 0.000699357 (W 0.000892121) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.139825 ± 0.00115132 (W 0.00060388) | 0.127796 ± 0.000844531 (W 0.0002805) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.532814 ± 0.000983992 (W 0.00147876) | 0.817234 ± 0.00252974 (W 0.00316549) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.600342 ± 0.00112801 (W 0.00276991) | 0.771365 ± 0.00452776 (W 0.00474232) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00641 ± 4.39356e-05 (W 2.19591e-05) | 0.00558 ± 7.93725e-05 (W 3.33047e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007319 ± 2.0502e-05 (W 5.795e-05) | 0.00648 ± 7.81025e-05 (W 7.04713e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.1732 ± 0.00974391 (W 0.00987582) | 5.90922 ± 0.0148155 (W 0.0112433) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.40907 ± 0.0087347 (W 0.0058173) | 5.70776 ± 0.0731294 (W 0.00822242) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024489 ± 0.000173205 (W 4.65102e-05) | 0.022979 ± 5.70117e-05 (W 3.55289e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.026269 ± 7.81025e-05 (W 7.30767e-05) | 0.024729 ± 0.000161658 (W 3.92326e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.058948 ± 0.000313422 (W 0.000196545) | 0.056318 ± 0.000135277 (W 8.0661e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061818 ± 0.000435546 (W 0.000228408) | 0.060498 ± 5.03322e-05 (W 0.000459997) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040408 ± 0.000158925 (W 0.000172709) | 0.061368 ± 0.000675352 (W 0.000926483) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045298 ± 4.12351e-05 (W 0.000341244) | 0.068278 ± 0.00181023 (W 0.0011726) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.124256 ± 0.000609289 (W 0.00108232) | 0.269072 ± 0.00619324 (W 0.00803503) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.224053 ± 0.00173329 (W 0.00101169) | 0.294051 ± 0.00509515 (W 0.00608566) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004069 ± 4.00042e-05 (W 3.87582e-05) | 0.00396 ± 4.50925e-05 (W 5.15771e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00519 ± 4.3589e-05 (W 4.06719e-05) | 0.00494 ± 2.51661e-05 (W 3.06627e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.488714 ± 0.000905848 (W 0.00171083) | 1.09264 ± 0.0239123 (W 0.0326347) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.930332 ± 0.00313683 (W 0.00284115) | 1.20446 ± 0.00508273 (W 0.0239453) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.012279 ± 0.000181761 (W 7.61728e-05) | 0.01457 ± 6.02771e-05 (W 0.000315335) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01398 ± 4.17971e-05 (W 0.000142651) | 0.016289 ± 5.82266e-05 (W 0.000405109) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02477 ± 8.50314e-05 (W 0.00010437) | 0.032159 ± 5.68624e-05 (W 0.000285885) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028599 ± 3.05505e-05 (W 0.00020389) | 0.035789 ± 0.000202362 (W 0.000285782) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056098 ± 0.000565361 (W 0.00135289) | 0.114897 ± 0.000853083 (W 0.00111455) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059648 ± 0.000307463 (W 0.000475262) | 0.074818 ± 0.00199699 (W 0.000594227) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.176894 ± 0.000737111 (W 0.00286887) | 0.9737 ± 0.00570807 (W 0.0271048) | - | 🔵 colmat 5.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.290941 ± 0.000920996 (W 0.00293925) | 0.376008 ± 0.00272883 (W 0.00621456) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00418 ± 4.3589e-05 (W 3.54711e-05) | 0.00507 ± 2.08167e-05 (W 2.61954e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005499 ± 5.18684e-05 (W 4.44882e-05) | 0.00477 ± 2.64575e-05 (W 5.6745e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.682948 ± 0.00163265 (W 0.00407392) | 5.33885 ± 0.133891 (W 0.142525) | - | 🔵 colmat 7.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.2261 ± 0.00273973 (W 0.00440494) | 1.92388 ± 0.0457871 (W 0.056135) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.013049 ± 8.10987e-05 (W 6.56833e-05) | 0.02293 ± 0.000237803 (W 0.000370673) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01726 ± 4.04145e-05 (W 0.000142532) | 0.01687 ± 5.2915e-05 (W 0.000207883) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.034929 ± 0.000228408 (W 0.000560831) | 0.058228 ± 0.000515073 (W 0.000440908) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036378 ± 0.000322594 (W 0.000194338) | 0.038509 ± 3.05505e-05 (W 0.000441518) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.132876 ± 0.000634516 (W 0.0010034) | 0.123606 ± 0.000430155 (W 0.000206809) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.158695 ± 0.00168218 (W 0.000769266) | 0.133086 ± 0.000636344 (W 0.000266871) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.591342 ± 0.000570097 (W 0.00413689) | 0.861203 ± 0.00292842 (W 0.00334528) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.673148 ± 0.00337523 (W 0.00296738) | 0.841523 ± 0.0048767 (W 0.00649936) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00704 ± 5.7735e-06 (W 2.80036e-05) | 0.00557 ± 3.4641e-05 (W 1.89526e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00847 ± 6.37992e-05 (W 4.48353e-05) | 0.00669 ± 4.72582e-05 (W 6.99943e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.35706 ± 0.00697383 (W 0.00769936) | 6.84837 ± 0.0118954 (W 0.010042) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.70047 ± 0.00502397 (W 0.0112491) | 6.65676 ± 0.222009 (W 0.00811672) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.025589 ± 0.000111132 (W 3.9512e-05) | 0.02303 ± 0.00059485 (W 8.24882e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030399 ± 0.00024173 (W 9.20869e-05) | 0.025429 ± 2.08167e-05 (W 6.205e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062278 ± 0.000240069 (W 7.12741e-05) | 0.056148 ± 0.000125033 (W 0.000130281) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071418 ± 0.00010116 (W 0.000312615) | 0.061958 ± 9.53939e-05 (W 0.000415295) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045639 ± 0.000635164 (W 0.000627909) | 0.107756 ± 0.00172275 (W 0.00129279) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063268 ± 0.000272091 (W 0.000204622) | 0.076567 ± 0.00201205 (W 0.000773775) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.174175 ± 0.000536849 (W 0.000701995) | 0.685848 ± 0.0101199 (W 0.00798983) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.212243 ± 0.000498899 (W 0.00156755) | 0.361849 ± 0.0021246 (W 0.00483935) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00489 ± 4.56107e-05 (W 2.23652e-05) | 0.00547 ± 2.51661e-05 (W 2.01296e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006639 ± 1.51767e-05 (W 5.46278e-05) | 0.00544 ± 4.6188e-05 (W 0.000109019) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.67236 ± 0.000626677 (W 0.00509198) | 4.07986 ± 0.00429913 (W 0.0762295) | - | 🔵 colmat 6.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.857113 ± 0.00337897 (W 0.00455016) | 1.86485 ± 0.153251 (W 0.0257145) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.012919 ± 5.51392e-05 (W 2.83249e-05) | 0.023809 ± 0.000147751 (W 0.000340701) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018499 ± 5.03322e-05 (W 4.9682e-05) | 0.017259 ± 6.80686e-05 (W 0.000209514) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029439 ± 0.000245832 (W 0.000539379) | 0.055758 ± 0.000942974 (W 0.000270943) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038288 ± 8.5049e-05 (W 0.000206272) | 0.038009 ± 0.00012644 (W 0.000271415) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075007 ± 0.000196978 (W 0.000281592) | 0.097757 ± 0.00117798 (W 0.00176122) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.083328 ± 0.000778955 (W 0.000367578) | 0.108267 ± 6.86319e-05 (W 0.000841121) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.286361 ± 0.00100145 (W 0.0018375) | 0.426487 ± 0.00377413 (W 0.00631447) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.480104 ± 0.00233252 (W 0.00635262) | 0.464345 ± 0.00357017 (W 0.00517592) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00608 ± 6.0803e-05 (W 4.91447e-05) | 0.00532 ± 1.52753e-05 (W 4.00649e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0071 ± 4.72582e-05 (W 6.56826e-05) | 0.00627 ± 6.15386e-05 (W 8.32538e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.31908 ± 0.0139799 (W 0.00255825) | 1.92603 ± 0.0433247 (W 0.0473741) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.12877 ± 0.00842961 (W 0.00467886) | 1.97962 ± 0.0212019 (W 0.0418829) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.021369 ± 0.000185635 (W 0.000238701) | 0.02192 ± 9.59184e-05 (W 0.000620329) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.0239 ± 2.28108e-05 (W 0.000113248) | 0.0248 ± 0.000182392 (W 0.000740249) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.045118 ± 0.000228014 (W 0.00032713) | 0.049408 ± 0.000733649 (W 0.00093569) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056328 ± 0.000224982 (W 0.00165531) | 0.060078 ± 0.000606817 (W 0.00178026) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.207694 ± 0.000840417 (W 0.00101334) | 0.232733 ± 0.000869617 (W 0.00160296) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.210793 ± 0.000772975 (W 0.0015417) | 0.236382 ± 0.000254657 (W 0.00095298) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.788105 ± 0.0130916 (W 0.00284779) | 2.07193 ± 0.000120001 (W 0.0080156) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.94376 ± 0.011358 (W 0.00146928) | 2.05977 ± 0.00621099 (W 0.00445872) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00839 ± 5.68624e-05 (W 3.45427e-05) | 0.00707 ± 8.62168e-05 (W 4.15355e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009689 ± 0.00019432 (W 6.25803e-05) | 0.00798 ± 7.49689e-05 (W 6.3539e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.82965 ± 0.00368443 (W 0.00697764) | 11.3482 ± 0.0437041 (W 0.00961815) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.50048 ± 0.0101431 (W 0.0126751) | 11.012 ± 0.074774 (W 0.00759407) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.038089 ± 0.000239792 (W 5.69052e-05) | 0.034569 ± 3.4641e-05 (W 3.07278e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040358 ± 0.000277519 (W 4.60239e-05) | 0.036869 ± 5.0797e-05 (W 7.68453e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.118166 ± 0.00113767 (W 0.000548333) | 0.099346 ± 5.87963e-05 (W 8.1659e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127916 ± 0.000991363 (W 0.000612968) | 0.107477 ± 0.000191443 (W 0.00146888) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.073718 ± 0.00120914 (W 0.000404527) | 0.098827 ± 0.000932166 (W 0.00235789) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.083127 ± 0.000366924 (W 0.000253101) | 0.106977 ± 0.000406875 (W 0.00139024) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.261912 ± 0.00126242 (W 0.000994082) | 0.398418 ± 0.00230472 (W 0.0052541) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30563 ± 0.00174696 (W 0.00149115) | 0.431857 ± 0.0012454 (W 0.00778771) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00679 ± 1.52753e-05 (W 4.78665e-05) | 0.00628 ± 3.09892e-05 (W 7.10366e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00794 ± 2.64575e-05 (W 5.32569e-05) | 0.00712 ± 3.05505e-05 (W 4.79708e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.17795 ± 0.00311043 (W 0.0101387) | 1.62329 ± 0.01879 (W 0.0469034) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.04131 ± 0.0123004 (W 0.00307669) | 1.78629 ± 0.00575581 (W 0.0271896) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.02291 ± 9.61787e-05 (W 0.000189307) | 0.022819 ± 0.000412836 (W 0.000106208) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025559 ± 9.53939e-05 (W 8.76995e-05) | 0.026029 ± 7.91854e-05 (W 0.000172992) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045109 ± 0.0003646 (W 0.000235175) | 0.050428 ± 0.000145029 (W 0.000375945) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056989 ± 0.000129152 (W 0.000228454) | 0.059628 ± 8.5049e-05 (W 0.00180761) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.102716 ± 0.00105093 (W 0.00161948) | 0.198713 ± 0.00147582 (W 0.00213525) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.101997 ± 0.000468388 (W 0.000378217) | 0.121636 ± 0.00137858 (W 0.000717129) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.350819 ± 0.00164301 (W 0.00193865) | 1.57741 ± 0.0428198 (W 0.0401091) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.558272 ± 0.00452654 (W 0.0022412) | 0.558652 ± 0.00046289 (W 0.00682086) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00702 ± 4.6188e-05 (W 4.84582e-05) | 0.00671 ± 1.52753e-05 (W 3.44558e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00849 ± 4e-05 (W 6.52242e-05) | 0.006559 ± 9.65764e-05 (W 9.40277e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.48673 ± 0.00326959 (W 0.00226844) | 9.837 ± 0.244566 (W 0.358475) | - | 🔵 colmat 6.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.47853 ± 0.0215654 (W 0.00598864) | 4.00752 ± 0.0178325 (W 0.0367517) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.029639 ± 0.00042004 (W 0.000395221) | 0.030009 ± 0.000161658 (W 0.000154693) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029269 ± 0.000156312 (W 0.000169803) | 0.025649 ± 0.000261598 (W 0.000742425) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061248 ± 0.000830181 (W 0.000880585) | 0.073428 ± 0.000457581 (W 0.000854538) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.068058 ± 9.92321e-05 (W 0.000271218) | 0.061148 ± 0.000342101 (W 0.000817515) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.199464 ± 0.00163084 (W 0.00175987) | 0.233763 ± 0.000708125 (W 0.00187248) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.231363 ± 0.00196784 (W 0.00116987) | 0.253692 ± 0.000519711 (W 0.00244895) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.845303 ± 0.0111437 (W 0.00165553) | 2.25292 ± 0.00664893 (W 0.0049142) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.02761 ± 0.00148162 (W 0.00151006) | 2.16729 ± 0.00467162 (W 0.00502085) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00819 ± 5.68624e-05 (W 3.23914e-05) | 0.00694 ± 4.93288e-05 (W 2.83055e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01087 ± 0.000113578 (W 6.08958e-05) | 0.00805 ± 1e-05 (W 3.79895e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.03738 ± 0.04122 (W 0.00318596) | 12.965 ± 0.0421731 (W 0.017697) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.85065 ± 0.0501292 (W 0.0133771) | 14.2056 ± 0.74691 (W 0.0184008) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.037189 ± 0.000205905 (W 5.62423e-05) | 0.034559 ± 3e-05 (W 3.11448e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045639 ± 0.000231733 (W 0.000159713) | 0.037628 ± 5.87963e-05 (W 8.8686e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.113337 ± 0.00106608 (W 0.000503529) | 0.099497 ± 0.00072473 (W 7.42509e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.137735 ± 0.000463315 (W 0.0014924) | 0.108297 ± 6.6335e-05 (W 0.00146075) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.083048 ± 0.000694327 (W 0.000976794) | 0.164925 ± 0.00233093 (W 0.00268927) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.102537 ± 0.000421228 (W 0.000311933) | 0.121546 ± 0.000512282 (W 0.00098948) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.334559 ± 0.000162891 (W 0.00201168) | 1.17177 ± 0.00267863 (W 0.0243185) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.386818 ± 0.00293653 (W 0.00200465) | 0.525213 ± 0.00438395 (W 0.0046351) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00786 ± 6.87047e-05 (W 8.35242e-05) | 0.0073 ± 3.751e-05 (W 2.36072e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00953 ± 3e-05 (W 7.0379e-05) | 0.00731 ± 5.03322e-05 (W 0.000150723) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.40593 ± 0.00627779 (W 0.0055343) | 7.19703 ± 0.0291165 (W 0.139971) | - | 🔵 colmat 5.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.7008 ± 0.00421973 (W 0.00224467) | 3.78566 ± 0.0396497 (W 0.0416154) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.028299 ± 8.02081e-05 (W 0.00024052) | 0.030969 ± 0.000341223 (W 0.000394487) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.031039 ± 0.000181751 (W 0.000157258) | 0.026869 ± 0.00025865 (W 0.000145293) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.054689 ± 0.00054 (W 0.000515593) | 0.072108 ± 0.000246644 (W 0.000456332) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068398 ± 0.000209841 (W 0.000313529) | 0.060928 ± 0.000382797 (W 0.00162755) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridsq-4t-r3-j10291 --job-id 10291 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T034911Z-p378.1-516-after-gridsq-4t-r3-j10291/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2934091.333 kHz, median 2971531.0 kHz; max 42 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2362 sample(s))  **WARNING: run0-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (190 sample(s) across 3 cell(s); recorded; run kept).**
</details>

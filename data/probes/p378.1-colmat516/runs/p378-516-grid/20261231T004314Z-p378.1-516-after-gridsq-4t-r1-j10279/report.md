# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T00:53:51.566035Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.04%, worst 29.40% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 19 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050298 ± 0.000391544 (W 0.000366946) | 0.070298 ± 0.00152915 (W 0.00300551) | 0.078138 ± 5.64535e-05 (W 0.000208078) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.056889 ± 8.90524e-05 (W 0.000330919) | 0.081098 ± 0.00105722 (W 0.00201302) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.188816 ± 0.000280086 (W 0.000721713) | 0.392311 ± 0.0011484 (W 0.00713176) | 0.236164 ± 0.00137847 (W 0.00143622) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.374701 ± 0.00387288 (W 0.00185401) | 0.408878 ± 0.0021363 (W 0.00544928) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00363 ± 6.50641e-05 (W 3.253e-05) | 0.00394 ± 2.64575e-05 (W 1.94936e-05) | 0.00488 ± 9.64365e-05 (W 9.2845e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004699 ± 4.33628e-05 (W 6.84631e-05) | 0.00477 ± 1.1547e-05 (W 4.92869e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.796185 ± 0.00115484 (W 0.00244458) | 1.7947 ± 0.0322854 (W 0.0353323) | 1.1651 ± 0.00277072 (W 0.00465573) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.58511 ± 0.0168428 (W 0.00610422) | 1.90936 ± 0.0329069 (W 0.0301505) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01423 ± 7.54983e-05 (W 0.000125799) | 0.01615 ± 7.26659e-05 (W 0.000150533) | 0.018639 ± 0.000148763 (W 8.84325e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016249 ± 9.09414e-05 (W 0.000175389) | 0.01892 ± 0.000114136 (W 0.000235893) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026819 ± 5.02693e-05 (W 0.000200891) | 0.036198 ± 0.000107037 (W 0.000993875) | 0.040689 ± 9.60902e-05 (W 9.64479e-05) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031689 ± 0.000285132 (W 0.000225322) | 0.045549 ± 0.000370446 (W 0.000926612) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.185354 ± 0.00489087 (W 0.00156448) | 0.199214 ± 0.000634114 (W 0.00116638) | 0.894591 ± 0.00697429 (W 0.00519259) | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.67 of the difference) | 🔵 colmat 4.83× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.185984 ± 0.00881503 (W 0.000539102) | 0.191434 ± 0.000955981 (W 0.00103241) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.704628 ± 0.00319597 (W 0.00223728) | 1.85863 ± 0.00280581 (W 0.00263136) | 9.66462 ± 0.0208691 (W 0.010018) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 13.72× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.843083 ± 0.00771967 (W 0.00261026) | 1.7458 ± 0.0226825 (W 0.00617745) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.0064 ± 4.6694e-05 (W 3.73791e-05) | 0.00588 ± 0.000106444 (W 3.80789e-05) | 0.01429 ± 0.000111312 (W 3.50328e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00751 ± 0.000196977 (W 5.72381e-05) | 0.00691 ± 8.7178e-05 (W 0.00010034) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.37117 ± 0.00681981 (W 0.00623316) | 10.3919 ± 0.0329524 (W 0.0196357) | 426.874 ± 2.99391 (W 1.81306) | 🔵 colmat 3.08× faster than `faer` | 🔵 colmat 126.62× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.8343 ± 0.00564219 (W 0.00703998) | 9.82958 ± 0.052087 (W 0.029359) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029549 ± 0.00010116 (W 6.46529e-05) | 0.02768 ± 6.5041e-05 (W 5.6745e-05) | 0.096328 ± 0.000295737 (W 7.27131e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 3.26× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031699 ± 0.00023482 (W 7.19027e-05) | 0.03023 ± 0.000362726 (W 0.000212829) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.098807 ± 0.000226407 (W 0.000672198) | 0.079868 ± 0.000342486 (W 0.000622993) | 0.30989 ± 0.00132691 (W 0.00864137) | 🔴 colmat 1.24× slower than `faer` | 🔵 colmat 3.14× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.109238 ± 0.000143841 (W 0.00129141) | 0.087268 ± 6.97639e-05 (W 0.00143461) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047139 ± 0.000545008 (W 0.000215971) | 0.070778 ± 0.00155809 (W 0.00150798) | 0.062148 ± 0.00020502 (W 0.000269592) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057329 ± 9.84226e-05 (W 0.000319664) | 0.079978 ± 0.00139576 (W 0.00226571) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.164995 ± 0.000835225 (W 0.00114436) | 0.339999 ± 0.00295424 (W 0.00522213) | 0.229323 ± 0.000781729 (W 0.00105131) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.379057 ± 0.00309194 (W 0.00348833) | 0.363269 ± 0.00212764 (W 0.00474934) | - | · | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00436 ± 3.05505e-05 (W 6.81909e-05) | 0.00442 ± 3.21455e-05 (W 4.22989e-05) | 0.00495 ± 2.51661e-05 (W 4.0917e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00547 ± 2.08167e-05 (W 3.04335e-05) | 0.00521 ± 5.2915e-05 (W 7.47676e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.687449 ± 0.000582204 (W 0.00238685) | 1.57778 ± 0.0408511 (W 0.0187112) | 1.13649 ± 0.00557222 (W 0.00243314) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.55396 ± 0.00638502 (W 0.00485093) | 1.65609 ± 0.0179288 (W 0.0523253) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.015049 ± 8.66622e-05 (W 6.11253e-05) | 0.016519 ± 8.45596e-05 (W 0.000127296) | 0.018289 ± 0.000244404 (W 5.37522e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017599 ± 0.000108076 (W 9.17349e-05) | 0.01913 ± 0.000214189 (W 9.21971e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028809 ± 6.65833e-05 (W 0.000110318) | 0.035319 ± 0.000179862 (W 0.000129492) | 0.040728 ± 0.000193667 (W 7.36566e-05) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040758 ± 0.000134537 (W 0.00158037) | 0.044508 ± 5.89661e-05 (W 0.00148355) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074047 ± 0.000764773 (W 0.000865398) | 0.176626 ± 0.00130929 (W 0.00254124) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070228 ± 0.0001249 (W 0.000384861) | 0.095707 ± 0.000559533 (W 0.00252605) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.236553 ± 0.000403796 (W 0.00173618) | 1.52813 ± 0.0349401 (W 0.0301022) | - | 🔵 colmat 6.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.432096 ± 0.00592219 (W 0.00498128) | 0.500264 ± 0.00377194 (W 0.00711527) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.004499 ± 5.02693e-05 (W 4.64349e-05) | 0.00517 ± 5.2915e-05 (W 3.59054e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005719 ± 4.53909e-05 (W 8.68343e-05) | 0.004889 ± 6.68356e-05 (W 6.09196e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.967228 ± 0.00914338 (W 0.00164739) | 9.83568 ± 0.174941 (W 0.415495) | - | 🔵 colmat 10.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.80472 ± 0.0323199 (W 0.00395267) | 3.93481 ± 0.00806433 (W 0.0387634) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01748 ± 5.7735e-05 (W 0.000200824) | 0.023629 ± 2.3094e-05 (W 0.00020109) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020029 ± 5.55908e-05 (W 0.000132447) | 0.019449 ± 9.07377e-05 (W 0.000244762) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042579 ± 0.000351834 (W 0.00109494) | 0.057168 ± 0.000728396 (W 0.00043884) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.039878 ± 0.000100351 (W 0.000221987) | 0.047509 ± 0.000414219 (W 0.00128433) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.181755 ± 0.0024202 (W 0.00162282) | 0.206063 ± 0.00127345 (W 0.0014729) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.201433 ± 0.000689706 (W 0.0013441) | 0.206106 ± 0.000588308 (W 0.00223989) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.763166 ± 0.0086111 (W 0.0020146) | 2.06102 ± 0.0038422 (W 0.00671231) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.91324 ± 0.0131656 (W 0.0025985) | 1.83632 ± 0.0104652 (W 0.00592128) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00669 ± 5.25389e-05 (W 2.97187e-05) | 0.00586 ± 1e-05 (W 4.43531e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008529 ± 4.74377e-05 (W 4.94297e-05) | 0.00706 ± 9.07377e-05 (W 3.77915e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.53292 ± 0.00540774 (W 0.00565002) | 12.2541 ± 0.0678364 (W 0.0123101) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.0865 ± 0.0122144 (W 0.0118469) | 13.0352 ± 0.671709 (W 0.0152992) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.029949 ± 0.000385911 (W 6.37966e-05) | 0.027699 ± 0.000115326 (W 5.96003e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035428 ± 0.00017094 (W 9.21954e-05) | 0.031049 ± 0.000167661 (W 0.00013975) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.098767 ± 0.000383393 (W 0.000491813) | 0.079748 ± 0.000147309 (W 0.000139439) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.117957 ± 0.00037602 (W 0.000454113) | 0.088618 ± 3.25115e-05 (W 0.00149482) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.052348 ± 0.000186083 (W 0.000313495) | 0.140526 ± 0.00243406 (W 0.00277117) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071858 ± 0.000141539 (W 0.00037371) | 0.093337 ± 0.000919039 (W 0.00224404) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.229653 ± 0.000752317 (W 0.00177134) | 1.11731 ± 0.0175162 (W 0.0180282) | - | 🔵 colmat 4.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.269202 ± 0.00327402 (W 0.00118368) | 0.459566 ± 0.0127798 (W 0.00604654) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00485 ± 3.05014e-05 (W 2.31776e-05) | 0.00557 ± 2.64575e-05 (W 5.23183e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006729 ± 1.12694e-05 (W 4.01148e-05) | 0.0055 ± 6.65833e-05 (W 7.26512e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.901832 ± 0.00302303 (W 0.00309545) | 7.16082 ± 0.262665 (W 0.157939) | - | 🔵 colmat 7.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.07871 ± 0.00420395 (W 0.00166779) | 3.6039 ± 0.0374588 (W 0.0470101) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.017159 ± 0.00034356 (W 0.000231556) | 0.024609 ± 3.46458e-05 (W 7.07121e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02177 ± 5.07642e-05 (W 7.15283e-05) | 0.020009 ± 4.93288e-05 (W 0.000218104) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034699 ± 0.000267644 (W 0.00035557) | 0.055938 ± 7.81025e-05 (W 0.000202507) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.051109 ± 0.0012131 (W 0.000378363) | 0.045528 ± 0.000205395 (W 0.00179082) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.113216 ± 0.00012822 (W 0.000359511) | 0.147155 ± 0.000371735 (W 0.00217694) | 0.115756 ± 0.000995505 (W 0.00115945) | 🔵 colmat 1.30× faster than `faer` | · |  |
| `lu/n128/b1 [api-inclusive]` | 0.204043 ± 0.00121881 (W 0.00188915) | 0.159565 ± 0.00152504 (W 0.00178025) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.442006 ± 0.00137041 (W 0.00238981) | 0.714427 ± 0.00525702 (W 0.0116944) | 0.564922 ± 0.0030595 (W 0.00183501) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.845414 ± 0.00680287 (W 0.00444615) | 0.758306 ± 0.00612965 (W 0.00720722) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00858 ± 5.68624e-05 (W 3.24376e-05) | 0.00638 ± 2.08167e-05 (W 2.955e-05) | 0.006909 ± 6.45523e-05 (W 7.74158e-05) | 🔴 colmat 1.34× slower than `faer` | 🔴 colmat 1.24× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009939 ± 6.82422e-05 (W 9.85403e-05) | 0.0075 ± 3.51188e-05 (W 6.3073e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.01055 ± 0.00848078 (W 0.00330485) | 2.9592 ± 0.0732254 (W 0.049318) | 2.22788 ± 0.00252898 (W 0.00382948) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.46577 ± 0.00969663 (W 0.00887218) | 3.20502 ± 0.0283669 (W 0.0522354) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.031159 ± 0.000215019 (W 0.000119248) | 0.026099 ± 0.000123423 (W 7.34316e-05) | 0.029949 ± 0.000147309 (W 0.000127182) | 🔴 colmat 1.19× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034859 ± 0.000105987 (W 0.000334619) | 0.029619 ± 0.00012741 (W 0.000116705) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.063688 ± 0.000336056 (W 0.00041913) | 0.068838 ± 0.0008177 (W 0.000349204) | 0.077067 ± 0.000205013 (W 0.00015955) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.109017 ± 0.000738776 (W 0.00128742) | 0.075207 ± 0.0011503 (W 0.00134009) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.268272 ± 0.00289643 (W 0.00204108) | 0.491725 ± 0.0021624 (W 0.00469787) | 13.7002 ± 0.0333021 (W 0.0131497) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 51.07× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.34888 ± 0.00103529 (W 0.00145495) | 0.490454 ± 0.00280104 (W 0.00257577) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.1378 ± 0.0107207 (W 0.00229905) | 3.88637 ± 0.0327914 (W 0.00606441) | 109.53 ± 0.238559 (W 0.0819604) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 96.26× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.50566 ± 0.00424255 (W 0.00468701) | 3.85019 ± 0.0221791 (W 0.0060445) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.010329 ± 4.03361e-05 (W 4.4624e-05) | 0.00923 ± 7.53459e-05 (W 7.45875e-05) | 0.080578 ± 0.000153657 (W 4.886e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 7.80× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0118 ± 9.29157e-05 (W 8.07112e-05) | 0.01055 ± 0.000130512 (W 7.50813e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.73442 ± 0.0396238 (W 0.0127183) | 17.095 ± 0.236517 (W 0.0342239) | 900.071 ± 20.1855 (W 0.213808) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 133.65× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.84452 ± 0.0646042 (W 0.00720561) | 16.3292 ± 0.0889159 (W 0.0251648) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.067098 ± 0.000309559 (W 0.000357178) | 0.056398 ± 0.000409598 (W 0.000759694) | 1.68257 ± 0.00689681 (W 0.00267446) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 25.08× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071687 ± 0.000190238 (W 0.00049634) | 0.059138 ± 5.62168e-05 (W 0.000177998) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.167555 ± 0.000177371 (W 0.000962492) | 0.170525 ± 0.000366074 (W 0.000730952) | 5.73129 ± 0.0127937 (W 0.00683868) | · | 🔵 colmat 34.21× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.211643 ± 0.00104195 (W 0.00177736) | 0.173555 ± 0.00065122 (W 0.000211226) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.112716 ± 0.000276298 (W 0.000293405) | 0.134786 ± 0.00209653 (W 0.00211591) | 0.113926 ± 0.000320916 (W 0.000332686) | 🔵 colmat 1.20× faster than `faer` | · |  |
| `solve/n128/b1 [api-inclusive]` | 0.203684 ± 0.000927822 (W 0.00158841) | 0.152405 ± 0.000960646 (W 0.0015024) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.426858 ± 0.000179534 (W 0.00185585) | 0.600533 ± 0.00629971 (W 0.00899577) | 0.564904 ± 0.00148617 (W 0.00173009) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.842869 ± 0.00487512 (W 0.0036326) | 0.695484 ± 0.00839549 (W 0.00854058) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.0093 ± 6e-05 (W 2.50659e-05) | 0.00694 ± 5.7735e-06 (W 2.07171e-05) | 0.00768 ± 8.73689e-05 (W 4.48018e-05) | 🔴 colmat 1.34× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010899 ± 4.50925e-05 (W 6.22591e-05) | 0.00844 ± 8.00021e-05 (W 8.48834e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.95154 ± 0.0016827 (W 0.00524421) | 2.75799 ± 0.0287958 (W 0.0521672) | 2.24446 ± 0.00306829 (W 0.0135551) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.45217 ± 0.00375556 (W 0.00499742) | 2.99385 ± 0.00378052 (W 0.0601505) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032409 ± 0.000208087 (W 0.000194037) | 0.027949 ± 4.04145e-05 (W 9.62808e-05) | 0.032629 ± 0.000113578 (W 7.31437e-05) | 🔴 colmat 1.16× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035848 ± 0.000240576 (W 0.000238512) | 0.031389 ± 0.000741912 (W 0.000192432) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.064259 ± 0.000370654 (W 0.000359402) | 0.069368 ± 0.000436157 (W 0.000934994) | 0.082118 ± 0.000111879 (W 8.21967e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.109137 ± 0.000744272 (W 0.00156546) | 0.078127 ± 5.63057e-05 (W 0.00113655) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.135306 ± 0.000965783 (W 0.000926515) | 0.368488 ± 0.00327532 (W 0.00294579) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.220893 ± 0.00123387 (W 0.00341605) | 0.180534 ± 0.00166824 (W 0.00245239) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.483595 ± 0.00176952 (W 0.00243103) | 2.87479 ± 0.0718306 (W 0.0647877) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.916331 ± 0.00391324 (W 0.00315903) | 1.04609 ± 0.173916 (W 0.0105742) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00953 ± 0.000153396 (W 4.35569e-05) | 0.00696 ± 7.68136e-05 (W 5.13634e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.011109 ± 3.09892e-05 (W 6.13946e-05) | 0.00743 ± 1.73205e-05 (W 2.91067e-05) | - | 🔴 colmat 1.50× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.17053 ± 0.0157263 (W 0.00573763) | 11.3922 ± 0.13056 (W 0.440139) | - | 🔵 colmat 5.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.76386 ± 0.00780804 (W 0.00618172) | 4.99515 ± 0.0470079 (W 0.0629199) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.037969 ± 0.000434319 (W 0.00042267) | 0.031179 ± 0.000288848 (W 8.96103e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038929 ± 0.000175784 (W 0.000242139) | 0.030849 ± 0.000856096 (W 0.000202929) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.080407 ± 0.00183209 (W 0.000784439) | 0.079037 ± 0.000727936 (W 0.000917436) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.121356 ± 0.00145204 (W 0.000869534) | 0.077927 ± 0.000550854 (W 0.00107265) | - | 🔴 colmat 1.56× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.257171 ± 0.00220435 (W 0.00108921) | 0.520845 ± 0.00167959 (W 0.00547955) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.365969 ± 0.00210955 (W 0.00179377) | 0.514284 ± 0.00310015 (W 0.00269133) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.18757 ± 0.0154536 (W 0.00316294) | 4.26904 ± 0.00960918 (W 0.0106437) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.56972 ± 0.00369615 (W 0.0111686) | 4.23657 ± 0.117106 (W 0.00702176) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n32/b1` | 0.010019 ± 0.000230847 (W 4.05253e-05) | 0.009279 ± 2.66521e-05 (W 4.11376e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01303 ± 5.50757e-05 (W 7.5712e-05) | 0.010579 ± 0.00011358 (W 7.80212e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.91831 ± 0.0213026 (W 0.00614412) | 18.8715 ± 0.513789 (W 0.0241278) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.16906 ± 0.0204796 (W 0.0163205) | 19.4946 ± 0.0487649 (W 0.0169313) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.065168 ± 0.000126623 (W 0.000457286) | 0.056228 ± 3.64737e-05 (W 0.000375341) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076687 ± 0.000484345 (W 0.000393565) | 0.060508 ± 4.6694e-05 (W 0.000196774) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.163035 ± 0.000323616 (W 0.000810388) | 0.170305 ± 0.000351611 (W 0.000700481) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.222163 ± 0.000754343 (W 0.00252532) | 0.175164 ± 0.000603073 (W 0.000410268) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.114997 ± 0.000337861 (W 0.000573428) | 0.251822 ± 0.000420847 (W 0.00251698) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.142736 ± 0.000555992 (W 0.000413074) | 0.173404 ± 0.000889045 (W 0.0025029) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.494734 ± 0.00236524 (W 0.00110823) | 2.14251 ± 0.0345905 (W 0.0443319) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.564609 ± 0.00109163 (W 0.00187215) | 0.917527 ± 0.0317561 (W 0.00695513) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00967 ± 5.51392e-05 (W 2.78622e-05) | 0.00755 ± 4e-05 (W 3.17364e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0123 ± 6.87047e-05 (W 5.90618e-05) | 0.00851 ± 6.9282e-05 (W 9.9976e-05) | - | 🔴 colmat 1.45× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 2.18067 ± 0.00907309 (W 0.00474031) | 8.87025 ± 0.259895 (W 0.179321) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.86814 ± 0.0272238 (W 0.00564029) | 4.86429 ± 0.0317513 (W 0.0511964) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.033379 ± 9.0185e-05 (W 0.000195525) | 0.032349 ± 0.000427707 (W 0.000104547) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040218 ± 0.000239702 (W 7.25686e-05) | 0.032319 ± 0.000215019 (W 0.000108306) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.069028 ± 0.00038175 (W 0.000769243) | 0.078998 ± 0.00112817 (W 0.0009916) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080388 ± 0.000244296 (W 0.000245092) | 0.079388 ± 0.000503554 (W 0.0010912) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.038329 ± 0.000610194 (W 0.000291201) | 0.064208 ± 8.14269e-05 (W 0.000996619) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043348 ± 0.00051 (W 0.000333227) | 0.073107 ± 0.00067134 (W 0.00112894) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.129266 ± 0.00127033 (W 0.000917388) | 0.284681 ± 0.00140238 (W 0.00502741) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222743 ± 0.00167381 (W 0.00132154) | 0.30758 ± 0.000968246 (W 0.00639259) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00324 ± 2.08167e-05 (W 2.36897e-05) | 0.00366 ± 2e-05 (W 3.60555e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004189 ± 1.95021e-05 (W 4.85819e-05) | 0.00448 ± 1.78979e-05 (W 8.26934e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.548722 ± 0.00123437 (W 0.00427601) | 1.16766 ± 0.0124447 (W 0.0455215) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.936011 ± 0.000942736 (W 0.0032056) | 1.25787 ± 0.0171055 (W 0.0430545) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01143 ± 4.20357e-05 (W 0.000145686) | 0.014099 ± 0.000101933 (W 0.000350673) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013099 ± 0.000160936 (W 0.000132775) | 0.01614 ± 0.000216796 (W 0.000169199) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023579 ± 0.000260628 (W 0.00012921) | 0.033349 ± 0.000323161 (W 0.00029278) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026599 ± 0.000106927 (W 0.000317336) | 0.037069 ± 0.000335012 (W 0.000508463) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.135186 ± 0.000256145 (W 0.00046895) | 0.122776 ± 0.0003245 (W 0.000750195) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.140075 ± 0.000823408 (W 0.000458044) | 0.127816 ± 0.00016563 (W 0.000742846) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.538263 ± 0.00126012 (W 0.00295025) | 0.816594 ± 0.00331556 (W 0.00397505) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.603671 ± 0.0017617 (W 0.00266269) | 0.770256 ± 0.0029656 (W 0.00421807) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00638 ± 8.41843e-05 (W 3.50029e-05) | 0.00557 ± 2.08167e-05 (W 4.46341e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00743 ± 7.20208e-05 (W 5.88065e-05) | 0.00647 ± 4.16333e-05 (W 4.47683e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.17158 ± 0.0072912 (W 0.0144297) | 5.8991 ± 0.0249783 (W 0.00769248) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.39725 ± 0.00665872 (W 0.00381753) | 5.64256 ± 0.0149417 (W 0.0088635) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024289 ± 0.000330606 (W 3.08577e-05) | 0.023079 ± 7.0946e-05 (W 4.41837e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.026049 ± 1.67432e-05 (W 8.06052e-05) | 0.024829 ± 5e-05 (W 6.88418e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.058908 ± 0.000140119 (W 0.00043903) | 0.056198 ± 0.000130908 (W 0.000392305) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061918 ± 0.000200749 (W 0.000359759) | 0.060508 ± 8e-05 (W 0.000481593) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040519 ± 0.000445459 (W 0.000386297) | 0.062718 ± 0.000629312 (W 0.000516982) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045488 ± 0.000871556 (W 0.000149737) | 0.068458 ± 0.000316439 (W 0.00067404) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.124786 ± 0.00022942 (W 0.000700563) | 0.274211 ± 0.00107565 (W 0.00644771) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.222713 ± 0.00144627 (W 0.00169352) | 0.296721 ± 0.00246575 (W 0.00508219) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004089 ± 7.55667e-05 (W 3.26221e-05) | 0.00399 ± 5.19615e-06 (W 3.7272e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00519 ± 5.7735e-06 (W 4.219e-05) | 0.00495 ± 2.08167e-05 (W 3.88356e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.489075 ± 0.00119264 (W 0.00186704) | 1.08356 ± 0.0127506 (W 0.0302567) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.926131 ± 0.0012987 (W 0.00418294) | 1.2144 ± 0.00896523 (W 0.0314206) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.012199 ± 3.98372e-05 (W 7.10303e-05) | 0.01489 ± 0.00014526 (W 0.000378834) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01387 ± 7.2111e-05 (W 8.02452e-05) | 0.01656 ± 9.30609e-05 (W 0.000221543) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024679 ± 6.7159e-05 (W 0.000138182) | 0.032429 ± 0.000118462 (W 0.000306219) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028509 ± 0.000120554 (W 0.000232278) | 0.036189 ± 0.000200749 (W 0.000172236) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.054719 ± 0.000411461 (W 0.00060091) | 0.115046 ± 0.000305151 (W 0.00161457) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059368 ± 0.000434856 (W 0.000316177) | 0.078308 ± 0.000321481 (W 0.00170179) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.176744 ± 0.000982446 (W 0.000825009) | 0.96808 ± 0.00793262 (W 0.026083) | - | 🔵 colmat 5.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.291581 ± 0.00124589 (W 0.00155037) | 0.376328 ± 0.00200327 (W 0.0045656) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00418 ± 3.98372e-05 (W 1.64317e-05) | 0.0051 ± 2.08167e-05 (W 2.88097e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00551 ± 1.95021e-05 (W 4.43982e-05) | 0.00481 ± 5.7735e-06 (W 8.11554e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.681999 ± 0.00405501 (W 0.0045101) | 5.13612 ± 0.248111 (W 0.190091) | - | 🔵 colmat 7.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.22319 ± 0.000711266 (W 0.00309452) | 1.88696 ± 0.0577244 (W 0.0416804) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.01305 ± 4.93288e-05 (W 4.81373e-05) | 0.02311 ± 0.000126716 (W 0.000221105) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017259 ± 2.02567e-05 (W 0.000103336) | 0.01695 ± 0.000147988 (W 0.000512975) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035129 ± 0.000295127 (W 0.000477211) | 0.058458 ± 0.000352326 (W 0.000425243) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036359 ± 0.000193132 (W 0.000201321) | 0.039119 ± 0.000402616 (W 0.000755585) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.133686 ± 0.000856546 (W 0.000509985) | 0.123796 ± 0.00020232 (W 0.000199424) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.157855 ± 0.00104567 (W 0.000475889) | 0.133506 ± 0.00126477 (W 0.000243592) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.589461 ± 0.00243631 (W 0.00279733) | 0.876783 ± 0.00617408 (W 0.0169535) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.672059 ± 0.00491785 (W 0.00269182) | 0.841424 ± 0.00159612 (W 0.00540096) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.007039 ± 4.59021e-05 (W 2.53417e-05) | 0.00557 ± 3.45977e-05 (W 2.955e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00845 ± 1e-05 (W 4.50033e-05) | 0.00669 ± 5.80259e-05 (W 0.000135448) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.35157 ± 0.0429795 (W 0.00614129) | 6.86352 ± 0.0232125 (W 0.00782165) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.70889 ± 0.00506887 (W 0.0122918) | 6.33911 ± 0.178051 (W 0.00850277) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.025839 ± 0.000274287 (W 5.26308e-05) | 0.02291 ± 8.12219e-05 (W 2.88843e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030209 ± 4.58258e-05 (W 3.94614e-05) | 0.02581 ± 0.000242385 (W 7.93675e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.063698 ± 0.00105368 (W 0.000228626) | 0.056118 ± 0.000137961 (W 9.00955e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071698 ± 7.59627e-05 (W 0.000358518) | 0.062058 ± 9.07377e-05 (W 0.000406263) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.044808 ± 0.00022926 (W 0.000744838) | 0.108547 ± 0.00066337 (W 0.00135739) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062998 ± 0.000130512 (W 0.000471254) | 0.074508 ± 0.0016672 (W 0.000755914) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.173084 ± 0.000468861 (W 0.00163032) | 0.679729 ± 0.0215828 (W 0.0117804) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.213693 ± 0.000850431 (W 0.00149567) | 0.363638 ± 0.00660827 (W 0.007031) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00485 ± 2.3094e-05 (W 3.14038e-05) | 0.00548 ± 2.51661e-05 (W 3.36779e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00655 ± 1.52753e-05 (W 6.41342e-05) | 0.00548 ± 3.78594e-05 (W 0.000105817) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.677569 ± 0.00280891 (W 0.00204341) | 4.08888 ± 0.0823861 (W 0.0745124) | - | 🔵 colmat 6.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.854733 ± 0.00264388 (W 0.00307097) | 1.83294 ± 0.0328117 (W 0.0335594) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01296 ± 0.000109531 (W 3.00716e-05) | 0.023719 ± 0.000160531 (W 0.000303427) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018629 ± 0.000142945 (W 8.7237e-05) | 0.017399 ± 7.17658e-05 (W 0.000476672) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029459 ± 0.000285132 (W 0.000609593) | 0.056898 ± 0.000134797 (W 0.000306433) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038569 ± 0.000338428 (W 0.000160624) | 0.037709 ± 0.000345312 (W 0.000274037) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075507 ± 0.000300511 (W 0.000520416) | 0.097257 ± 0.0001253 (W 0.00271446) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.082418 ± 0.000554834 (W 0.000294588) | 0.108917 ± 0.00104368 (W 0.00133428) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.285622 ± 0.00159611 (W 0.00192649) | 0.422617 ± 0.00254375 (W 0.00933168) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.478175 ± 0.00174053 (W 0.00185974) | 0.466406 ± 0.00271288 (W 0.00313932) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00606 ± 1.52753e-05 (W 4.26615e-05) | 0.00536 ± 2.94449e-05 (W 3.49457e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00712 ± 2.08167e-05 (W 6.85142e-05) | 0.00631 ± 1e-05 (W 8.39059e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.31763 ± 0.00228249 (W 0.00262073) | 1.92788 ± 0.0172703 (W 0.0441475) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.13336 ± 0.00446217 (W 0.00933142) | 2.00061 ± 0.0033105 (W 0.0465356) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.02145 ± 0.000212784 (W 0.000122018) | 0.021909 ± 0.000596306 (W 0.000538702) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.023909 ± 6.37992e-05 (W 0.000134723) | 0.024819 ± 0.000146868 (W 0.000706392) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.045229 ± 0.000249092 (W 0.00039659) | 0.050099 ± 0.000470117 (W 0.000385775) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056208 ± 0.000412868 (W 0.000221719) | 0.059868 ± 0.000581062 (W 0.0008116) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.206073 ± 0.000754387 (W 0.00059175) | 0.231943 ± 0.000637778 (W 0.00118901) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.212034 ± 0.00608561 (W 0.000950509) | 0.235532 ± 0.000609352 (W 0.00144407) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.786345 ± 0.00317643 (W 0.00181636) | 2.06642 ± 0.00418009 (W 0.0051282) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.95232 ± 0.00431471 (W 0.00360785) | 2.06347 ± 0.00555525 (W 0.00349209) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.008419 ± 6.64605e-05 (W 3.07782e-05) | 0.00709 ± 6.65833e-05 (W 2.88652e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00959 ± 9.66971e-05 (W 4.59804e-05) | 0.00817 ± 3.27159e-05 (W 4.94186e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.83522 ± 0.0503024 (W 0.00585493) | 11.3671 ± 0.0979665 (W 0.0295403) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.52034 ± 0.0242659 (W 0.00703817) | 11.006 ± 0.0403136 (W 0.0186855) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.038149 ± 0.0002 (W 7.12404e-05) | 0.034629 ± 0.000144684 (W 5.54977e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040349 ± 0.000177858 (W 6.43452e-05) | 0.036959 ± 3.21455e-05 (W 5.42421e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.117546 ± 0.00131215 (W 0.000420621) | 0.099567 ± 8.62168e-05 (W 8.86002e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.128676 ± 0.00040464 (W 0.000529216) | 0.107347 ± 0.000100167 (W 9.72332e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.072418 ± 0.00120666 (W 0.000241407) | 0.097837 ± 0.00107361 (W 0.00198767) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.082738 ± 0.000328923 (W 0.000317101) | 0.107026 ± 0.000406124 (W 0.00113732) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.262022 ± 0.000739297 (W 0.00103818) | 0.398608 ± 0.00379099 (W 0.00639744) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30624 ± 7.45453e-05 (W 0.00148461) | 0.429547 ± 0.00203099 (W 0.00703315) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00677 ± 2.51661e-05 (W 2.69481e-05) | 0.00622 ± 4.50925e-05 (W 5.82941e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00798 ± 2.47049e-05 (W 4.45668e-05) | 0.00716 ± 5.50757e-05 (W 3.60999e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.17709 ± 0.00549106 (W 0.00142583) | 1.6678 ± 0.0111174 (W 0.049973) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.0423 ± 0.00667807 (W 0.00290974) | 1.81467 ± 0.0322644 (W 0.0310273) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.022769 ± 0.000207558 (W 0.000108159) | 0.022949 ± 6.5041e-05 (W 0.000109573) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025589 ± 7.2111e-05 (W 0.000128919) | 0.026019 ± 0.000100167 (W 0.00048849) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045069 ± 0.000165107 (W 0.000190616) | 0.050658 ± 0.000339898 (W 0.000325368) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056888 ± 0.00157348 (W 0.00143069) | 0.060528 ± 0.000302303 (W 0.00155746) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100946 ± 0.00177412 (W 0.00219694) | 0.200464 ± 0.0013537 (W 0.00197047) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.101167 ± 0.000110151 (W 0.000222208) | 0.122247 ± 0.00100277 (W 0.00196119) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.349369 ± 0.00105973 (W 0.00182699) | 1.57086 ± 0.0291864 (W 0.0340489) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.557753 ± 0.00215753 (W 0.00171825) | 0.556683 ± 0.00589981 (W 0.00706379) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00701 ± 1.52753e-05 (W 5.19837e-05) | 0.00673 ± 5.7735e-06 (W 3.99775e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00845 ± 4.20357e-05 (W 7.71699e-05) | 0.00643 ± 9.16515e-05 (W 0.000105741) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.4904 ± 0.0011925 (W 0.00353769) | 9.52453 ± 0.216758 (W 0.370502) | - | 🔵 colmat 6.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.4732 ± 0.00651581 (W 0.00390024) | 4.01159 ± 0.00934936 (W 0.028132) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.029469 ± 0.000417892 (W 0.000413727) | 0.030039 ± 0.000125033 (W 0.000136125) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029119 ± 3.4641e-05 (W 0.000101587) | 0.02569 ± 0.000205808 (W 0.000701166) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060419 ± 0.000457348 (W 0.00115639) | 0.073347 ± 0.0005545 (W 0.00106196) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.067808 ± 3.78594e-05 (W 0.00157823) | 0.061878 ± 0.000334066 (W 0.00158646) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.200614 ± 0.00144252 (W 0.00128975) | 0.234492 ± 0.000335619 (W 0.00136193) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.230483 ± 0.000857496 (W 0.00135916) | 0.252223 ± 0.000528141 (W 0.00110456) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.851714 ± 0.00415356 (W 0.00139344) | 2.25037 ± 0.0100254 (W 0.00984568) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.02224 ± 0.00132776 (W 0.00354329) | 2.16715 ± 0.015231 (W 0.00628629) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00817 ± 7.57188e-05 (W 5.60107e-05) | 0.006979 ± 2.0664e-05 (W 3.10838e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01094 ± 6.48614e-05 (W 7.19319e-05) | 0.008159 ± 7.55667e-05 (W 5.04698e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.04734 ± 0.0178544 (W 0.00809445) | 12.8681 ± 0.0226496 (W 0.0211046) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.86591 ± 0.0154593 (W 0.00665694) | 14.2331 ± 0.730865 (W 0.0175229) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.037479 ± 0.000138684 (W 0.00010145) | 0.034919 ± 0.000319531 (W 8.44393e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045819 ± 8.5049e-05 (W 0.000120799) | 0.037889 ± 0.000219317 (W 5.6411e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.112297 ± 0.000690181 (W 0.000740254) | 0.099707 ± 0.000184481 (W 0.000126195) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.138036 ± 0.00108044 (W 0.000659851) | 0.108506 ± 1.78979e-05 (W 0.00141049) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.082447 ± 0.000394394 (W 0.0011135) | 0.163175 ± 0.000105987 (W 0.00202295) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.102656 ± 0.000645064 (W 0.000278635) | 0.123076 ± 0.000806608 (W 0.0014636) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.335999 ± 0.00156569 (W 0.0019457) | 1.16223 ± 0.00529395 (W 0.00903636) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.385328 ± 0.00425589 (W 0.00138987) | 0.527474 ± 0.00699481 (W 0.00508087) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00762 ± 0.00019955 (W 0.000157716) | 0.00731 ± 1.1547e-05 (W 4.39807e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00953 ± 2.64575e-05 (W 4.2228e-05) | 0.00737 ± 5.7735e-06 (W 6.44298e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.40604 ± 0.0028677 (W 0.00299054) | 6.99444 ± 0.158293 (W 0.163789) | - | 🔵 colmat 4.97× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.70454 ± 0.00183517 (W 0.00243908) | 3.86423 ± 0.0406406 (W 0.0375197) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.02833 ± 0.000203929 (W 0.000360572) | 0.031219 ± 7.05006e-05 (W 7.46994e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.031019 ± 8.544e-05 (W 0.000147885) | 0.026849 ± 0.000154371 (W 0.000650419) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053918 ± 0.00124578 (W 0.000544741) | 0.072328 ± 6.7159e-05 (W 0.000285475) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068457 ± 0.000417313 (W 0.00158369) | 0.061378 ± 0.000249065 (W 0.00049967) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridsq-4t-r1-j10279 --job-id 10279 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T004314Z-p378.1-516-after-gridsq-4t-r1-j10279/`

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
  - 4T: min 2000000 kHz, mean 2933373.931 kHz, median 2968499.0 kHz; max 40.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2360 sample(s))  **WARNING: run0-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (174 sample(s) across 3 cell(s); recorded; run kept).**
</details>

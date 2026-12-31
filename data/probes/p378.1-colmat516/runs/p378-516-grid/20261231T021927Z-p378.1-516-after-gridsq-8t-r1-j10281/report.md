# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T02:30:09.852555Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.97%, worst 19.02% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 19 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.58%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049809 ± 0.000264456 (W 0.000257428) | 0.069578 ± 0.000598777 (W 0.0010622) | 0.078427 ± 0.000160935 (W 0.00015272) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.056738 ± 0.0003245 (W 0.000415229) | 0.078407 ± 0.000385249 (W 0.000693794) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.174355 ± 0.00113063 (W 0.000908794) | 0.408245 ± 0.0146869 (W 0.0139374) | 0.214984 ± 0.000923674 (W 0.00180875) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.372339 ± 0.00403189 (W 0.00186929) | 0.423247 ± 0.00247586 (W 0.0166589) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.0036 ± 4.0501e-05 (W 5.46553e-05) | 0.00394 ± 1.48436e-05 (W 4.75416e-05) | 0.0048 ± 3.21455e-05 (W 8.86002e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00456 ± 4.16333e-05 (W 9.04434e-05) | 0.004809 ± 5.55908e-05 (W 4.39682e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.646917 ± 0.00151599 (W 0.00149593) | 1.77846 ± 0.0181836 (W 0.0435731) | 0.831074 ± 0.00140722 (W 0.00476952) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.43064 ± 0.00550862 (W 0.00415819) | 1.86534 ± 0.00408978 (W 0.0409005) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.014169 ± 0.000110151 (W 0.000127539) | 0.01626 ± 9.55528e-05 (W 0.000185449) | 0.018349 ± 0.000153731 (W 0.000101535) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01629 ± 0.000230651 (W 0.000176514) | 0.019139 ± 0.000180436 (W 0.000327428) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027049 ± 0.000248261 (W 0.000172772) | 0.037499 ± 0.000277369 (W 0.000248418) | 0.040608 ± 4.17971e-05 (W 0.000164108) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031869 ± 8.62168e-05 (W 0.000222329) | 0.047769 ± 6.69104e-05 (W 0.00151048) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.190403 ± 0.00123906 (W 0.000928208) | 0.200044 ± 0.00101953 (W 0.00142075) | 0.903528 ± 0.00698597 (W 0.00464923) | · | 🔵 colmat 4.75× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.215172 ± 0.00231195 (W 0.00214968) | 0.190864 ± 0.000913866 (W 0.0010637) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.703398 ± 0.00454415 (W 0.00253843) | 1.87003 ± 0.0128982 (W 0.00446488) | 9.64321 ± 0.00672103 (W 0.0083118) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 13.71× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.854314 ± 0.00686375 (W 0.00204311) | 1.74801 ± 0.00371294 (W 0.0118652) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00641 ± 5.03322e-05 (W 3.46439e-05) | 0.0059 ± 4.07063e-05 (W 3.28207e-05) | 0.01425 ± 7.63763e-05 (W 3.64459e-05) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 2.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0074 ± 2.60832e-05 (W 6.44926e-05) | 0.00694 ± 4.3589e-05 (W 3.54725e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.46638 ± 0.0158588 (W 0.00658625) | 9.73414 ± 0.023891 (W 0.0158359) | 281.871 ± 3.19521 (W 0.0732544) | 🔵 colmat 3.95× faster than `faer` | 🔵 colmat 114.29× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.10827 ± 0.00706678 (W 0.00446345) | 9.34412 ± 0.0469284 (W 0.00877896) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029659 ± 0.000180278 (W 7.84219e-05) | 0.028309 ± 0.000121244 (W 5.71839e-05) | 0.096137 ± 0.000282194 (W 0.000739919) | · | 🔵 colmat 3.24× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031929 ± 7.37111e-05 (W 0.000110091) | 0.029979 ± 4e-05 (W 0.000105972) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100477 ± 0.000236432 (W 0.00030749) | 0.084977 ± 0.000192563 (W 7.10866e-05) | 0.30891 ± 0.000780349 (W 0.00124879) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 3.07× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.110236 ± 0.000723395 (W 0.001581) | 0.087207 ± 0.000234379 (W 0.000208878) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051618 ± 0.000111805 (W 0.000364611) | 0.067548 ± 9.89966e-05 (W 0.000319076) | 0.088326 ± 0.000739516 (W 0.00116656) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057218 ± 0.000382797 (W 0.000267167) | 0.074278 ± 0.000520032 (W 0.000372633) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.165775 ± 0.000471222 (W 0.00142256) | 0.31455 ± 0.00249882 (W 0.0164051) | 0.231213 ± 0.00056907 (W 0.00153513) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.198043 ± 0.000958702 (W 0.00164242) | 0.348177 ± 0.0135633 (W 0.0166967) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00436 ± 3.25115e-05 (W 1.96774e-05) | 0.00421 ± 5.03322e-05 (W 4.12698e-05) | 0.00489 ± 5.18684e-05 (W 3.69486e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00543 ± 5.56776e-05 (W 3.07766e-05) | 0.00517 ± 4.50925e-05 (W 3.54429e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.596651 ± 0.00506983 (W 0.00224589) | 1.46134 ± 0.0072153 (W 0.0492462) | 0.826491 ± 0.00189284 (W 0.00578879) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 0.729198 ± 0.00165931 (W 0.00139796) | 1.60819 ± 0.0113119 (W 0.0246476) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.015059 ± 7.0946e-05 (W 0.000100401) | 0.016479 ± 7.62911e-05 (W 0.000123508) | 0.017789 ± 0.000244759 (W 6.30658e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017339 ± 2.3094e-05 (W 0.000136559) | 0.018949 ± 0.000236432 (W 0.000177469) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029299 ± 1.73205e-05 (W 0.000156748) | 0.035798 ± 8.87149e-05 (W 0.000278477) | 0.040819 ± 0.000152317 (W 7.13737e-05) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033959 ± 0.000134288 (W 0.000142478) | 0.045948 ± 0.00019218 (W 0.00036507) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.076657 ± 0.00105645 (W 0.00164774) | 0.175834 ± 0.000718401 (W 0.00127148) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.069447 ± 0.000320791 (W 0.000318498) | 0.092307 ± 0.000579885 (W 0.00101547) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.191744 ± 0.000842413 (W 0.000734813) | 1.49209 ± 0.00715653 (W 0.0135603) | - | 🔵 colmat 7.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.419527 ± 0.00382302 (W 0.00221907) | 0.498355 ± 0.00705946 (W 0.0170616) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00451 ± 3.80832e-05 (W 4.50688e-05) | 0.00514 ± 5.7735e-06 (W 4.43193e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00566 ± 3.51188e-05 (W 7.17635e-05) | 0.00488 ± 2.08167e-05 (W 6.58027e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.741794 ± 0.00166196 (W 0.00185963) | 8.55814 ± 0.0596698 (W 0.154168) | - | 🔵 colmat 11.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.70178 ± 0.00408783 (W 0.00294791) | 3.88429 ± 0.013277 (W 0.0207184) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01746 ± 0.000153396 (W 0.000214763) | 0.023839 ± 8.5049e-05 (W 0.00014121) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.019989 ± 5.57704e-05 (W 0.000119655) | 0.019779 ± 0.000311341 (W 0.000258848) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.043449 ± 0.000852098 (W 0.00116331) | 0.058898 ± 0.000400541 (W 0.000387683) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040129 ± 0.0001506 (W 0.000183159) | 0.049309 ± 0.000153526 (W 0.00176124) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.185874 ± 0.00285933 (W 0.000881632) | 0.205224 ± 0.000417273 (W 0.00106093) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.231833 ± 0.00248855 (W 0.00177146) | 0.206964 ± 0.000784817 (W 0.00121443) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.722177 ± 0.00252121 (W 0.00296346) | 2.05532 ± 0.0174888 (W 0.00570672) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.914838 ± 0.00273201 (W 0.00375038) | 1.84209 ± 0.00520087 (W 0.00474967) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00674 ± 0.000181017 (W 2.30261e-05) | 0.005929 ± 4.17971e-05 (W 3.34694e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00847 ± 5.56776e-05 (W 9.29048e-05) | 0.00703 ± 1.58219e-05 (W 7.94053e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.37498 ± 0.00581159 (W 0.00693421) | 11.5504 ± 0.0327062 (W 0.00777839) | - | 🔵 colmat 4.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.38174 ± 0.0347573 (W 0.0063405) | 12.6555 ± 0.171988 (W 0.0756658) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029939 ± 0.000158745 (W 6.10737e-05) | 0.028509 ± 7.76745e-05 (W 7.4364e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035319 ± 0.000163851 (W 8.73338e-05) | 0.031029 ± 0.000213854 (W 9.39149e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100457 ± 0.000483032 (W 0.000338596) | 0.085218 ± 0.000119081 (W 0.00010379) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.119476 ± 0.00053001 (W 0.000885994) | 0.088417 ± 0.000157735 (W 0.000209364) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.061358 ± 0.000474697 (W 0.000611801) | 0.141695 ± 0.00198023 (W 0.00203941) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071267 ± 0.000384162 (W 0.000417686) | 0.090028 ± 6.64605e-05 (W 0.000294041) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.196494 ± 0.000385509 (W 0.00104377) | 1.10653 ± 0.0034593 (W 0.0187868) | - | 🔵 colmat 5.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.253622 ± 0.000601022 (W 0.00137578) | 0.441025 ± 0.0173494 (W 0.0137768) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.004869 ± 4.03361e-05 (W 2.86042e-05) | 0.00557 ± 4.16333e-05 (W 2.91925e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00669 ± 9.50438e-06 (W 5.23183e-05) | 0.00545 ± 8.88819e-05 (W 0.000134927) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.688776 ± 0.000232027 (W 0.00152157) | 7.17752 ± 0.0383907 (W 0.0328338) | - | 🔵 colmat 10.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.94604 ± 0.00267608 (W 0.00325249) | 3.64577 ± 0.0262101 (W 0.0468299) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01704 ± 0.000211014 (W 0.000244923) | 0.024809 ± 0.000118462 (W 0.00014121) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02152 ± 9.50438e-06 (W 8.43107e-05) | 0.019839 ± 0.000179528 (W 0.000172984) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.035109 ± 0.000804135 (W 0.00060685) | 0.056038 ± 0.000497594 (W 0.000351781) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042329 ± 0.000244336 (W 0.000146189) | 0.046899 ± 0.000322082 (W 0.00165555) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.107046 ± 0.000155232 (W 0.000542463) | 0.138006 ± 0.000497263 (W 0.00163258) | 0.122077 ± 0.000422469 (W 0.00122383) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.200543 ± 0.000677097 (W 0.00180005) | 0.149766 ± 0.000688361 (W 0.000394788) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.390567 ± 0.00231921 (W 0.00158393) | 0.696959 ± 0.00696273 (W 0.00625025) | 0.445894 ± 0.0065435 (W 0.00192603) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.796173 ± 0.00304668 (W 0.00311182) | 0.744417 ± 0.00175779 (W 0.00463476) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.0085 ± 4.50925e-05 (W 2.59865e-05) | 0.00636 ± 3.51188e-05 (W 2.94483e-05) | 0.00681 ± 2.08167e-05 (W 6.05326e-05) | 🔴 colmat 1.34× slower than `faer` | 🔴 colmat 1.25× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009969 ± 6.55006e-05 (W 8.41326e-05) | 0.00762 ± 1.52753e-05 (W 7.81997e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.44623 ± 0.00383034 (W 0.00207201) | 2.45463 ± 0.00960379 (W 0.0068578) | 1.3716 ± 0.00811082 (W 0.00485071) | 🔵 colmat 1.70× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.03233 ± 0.00648252 (W 0.00783384) | 2.63048 ± 0.0224391 (W 0.0175541) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.031529 ± 0.000157162 (W 0.000313975) | 0.026149 ± 7e-05 (W 5.21555e-05) | 0.029949 ± 7.54983e-05 (W 8.10555e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.05× slower than `lapack-openblas` |  |
| `lu/n64/b1 [api-inclusive]` | 0.035149 ± 0.000175784 (W 0.000182127) | 0.029479 ± 6.69104e-05 (W 0.000119791) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062128 ± 0.000240069 (W 0.000481425) | 0.069438 ± 0.000270062 (W 0.000161726) | 0.077098 ± 0.000102504 (W 0.00010271) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108967 ± 0.000746686 (W 0.00111511) | 0.076238 ± 0.000193236 (W 0.000316993) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.27794 ± 0.000550255 (W 0.00173892) | 0.485535 ± 0.0013316 (W 0.00375272) | 13.7621 ± 0.0318661 (W 0.017692) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 49.51× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.360717 ± 0.0051175 (W 0.00274858) | 0.481933 ± 0.00702123 (W 0.00456459) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.95356 ± 0.00870999 (W 0.00201583) | 3.87021 ± 0.0259262 (W 0.00622834) | 109.245 ± 0.407938 (W 0.0751685) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 114.57× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.32943 ± 0.00629376 (W 0.00344062) | 3.88715 ± 0.0427776 (W 0.0077513) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01035 ± 2.3388e-05 (W 3.94753e-05) | 0.009319 ± 8.99463e-05 (W 6.54767e-05) | 0.080948 ± 0.000698992 (W 5.46562e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 7.82× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011939 ± 7.35323e-05 (W 6.48868e-05) | 0.01051 ± 6.18897e-05 (W 6.52786e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.16045 ± 0.00937617 (W 0.00655309) | 15.4034 ± 0.175713 (W 0.0176824) | 868.102 ± 3.17787 (W 0.788449) | 🔵 colmat 3.70× faster than `faer` | 🔵 colmat 208.66× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.53005 ± 0.0226409 (W 0.00545711) | 14.8643 ± 0.281919 (W 0.0560279) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.068198 ± 0.000107751 (W 0.000444989) | 0.056699 ± 0.000190474 (W 0.000174815) | 1.6754 ± 0.00132161 (W 0.00349808) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 24.57× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.072378 ± 0.000119654 (W 0.000282036) | 0.058778 ± 0.000158745 (W 0.000103185) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.173484 ± 0.0011805 (W 0.00139017) | 0.170014 ± 0.000348282 (W 0.000715912) | 5.71977 ± 0.00898828 (W 0.00551774) | · | 🔵 colmat 32.97× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.217494 ± 0.00323434 (W 0.00229635) | 0.173315 ± 0.000174127 (W 0.000198238) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.105437 ± 0.0005609 (W 0.000541473) | 0.129866 ± 0.000306472 (W 0.000299883) | 0.121086 ± 0.000549241 (W 0.00121809) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.198314 ± 0.000596677 (W 0.00180609) | 0.142825 ± 6.78012e-05 (W 0.0010403) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.371669 ± 0.00138125 (W 0.00144027) | 0.613231 ± 0.0056271 (W 0.0117288) | 0.432861 ± 0.00564987 (W 0.00199323) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.795635 ± 0.00275347 (W 0.00403949) | 0.65824 ± 0.00706398 (W 0.0105653) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.009389 ± 1.12694e-05 (W 0.000100723) | 0.00693 ± 4.04145e-05 (W 2.6025e-05) | 0.007669 ± 0.000101425 (W 3.27597e-05) | 🔴 colmat 1.35× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010829 ± 7.03586e-05 (W 8.47833e-05) | 0.00826 ± 2.36714e-05 (W 8.25421e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.41211 ± 0.00487252 (W 0.00444139) | 2.29203 ± 0.0162414 (W 0.0216815) | 1.36594 ± 0.00462061 (W 0.00840873) | 🔵 colmat 1.62× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.89417 ± 0.0137323 (W 0.00533695) | 2.48725 ± 0.023052 (W 0.0204313) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032719 ± 2.36714e-05 (W 0.000317459) | 0.028009 ± 0.000211732 (W 5.41295e-05) | 0.032539 ± 6.30106e-05 (W 6.83974e-05) | 🔴 colmat 1.17× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.036058 ± 0.000219933 (W 0.000169553) | 0.030729 ± 0.000163467 (W 0.000129372) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062658 ± 0.00024071 (W 0.000507868) | 0.071905 ± 0.000636362 (W 0.000235863) | 0.082094 ± 0.000220037 (W 0.000101677) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.069827 ± 0.00022055 (W 0.000287279) | 0.078265 ± 0.000270689 (W 0.000273392) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.133196 ± 0.000716868 (W 0.000859526) | 0.360129 ± 0.00252296 (W 0.00291509) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.216804 ± 0.00163438 (W 0.00194535) | 0.170765 ± 0.00148168 (W 0.00157114) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.436105 ± 0.00247486 (W 0.00114588) | 2.72941 ± 0.0075909 (W 0.0223701) | - | 🔵 colmat 6.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.860294 ± 0.00490161 (W 0.00290835) | 0.99426 ± 0.0315739 (W 0.00724406) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00942 ± 6.50641e-05 (W 3.58218e-05) | 0.00709 ± 7.50555e-05 (W 3.53553e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.011109 ± 4.10731e-05 (W 8.79108e-05) | 0.0075 ± 2.3094e-05 (W 7.67932e-05) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.58142 ± 0.00645454 (W 0.00385659) | 9.29795 ± 0.0390266 (W 0.113097) | - | 🔵 colmat 5.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.25712 ± 0.0267239 (W 0.00402435) | 4.49047 ± 0.00676221 (W 0.019429) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.037329 ± 0.000120968 (W 0.000340087) | 0.031689 ± 0.000193477 (W 0.000152578) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038798 ± 0.000334884 (W 0.000200687) | 0.030579 ± 4.04145e-05 (W 7.81025e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.082088 ± 0.000146936 (W 0.00053376) | 0.079828 ± 0.000210832 (W 0.000567929) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.121636 ± 0.00151856 (W 0.00107109) | 0.078377 ± 0.000153731 (W 0.000224197) | - | 🔴 colmat 1.55× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.273032 ± 0.00262402 (W 0.00187301) | 0.515554 ± 0.00407688 (W 0.00388062) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.377117 ± 0.000298431 (W 0.00216952) | 0.508462 ± 0.00107867 (W 0.00307157) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.997785 ± 0.00952437 (W 0.00217089) | 4.25026 ± 0.0204424 (W 0.00755014) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.40274 ± 0.000559506 (W 0.00211149) | 4.38117 ± 0.122118 (W 0.0120947) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01012 ± 4.6188e-05 (W 4.92981e-05) | 0.00928 ± 4.93288e-05 (W 4.15114e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01292 ± 0.000140429 (W 7.70733e-05) | 0.01049 ± 4.62637e-05 (W 7.68128e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.10271 ± 0.0187516 (W 0.00648715) | 17.8303 ± 0.535925 (W 0.0281563) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.81475 ± 0.00667717 (W 0.00547264) | 17.8101 ± 0.306297 (W 0.0301342) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.066668 ± 9.29157e-05 (W 0.000543139) | 0.056598 ± 8.32666e-05 (W 0.00020866) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077377 ± 0.000123005 (W 0.000554257) | 0.060448 ± 0.000122202 (W 0.000309813) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.166425 ± 0.00172621 (W 0.000851381) | 0.170554 ± 0.000563214 (W 0.000682006) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.226173 ± 0.00109983 (W 0.00188786) | 0.174744 ± 0.000356791 (W 0.000312047) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.109927 ± 0.000141189 (W 0.000695063) | 0.243522 ± 0.00104417 (W 0.00149692) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.136525 ± 0.000594551 (W 0.000453927) | 0.163459 ± 0.00135603 (W 0.00163235) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.425051 ± 0.00204047 (W 0.00179689) | 2.08987 ± 0.018363 (W 0.0181292) | - | 🔵 colmat 4.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.510335 ± 0.0045609 (W 0.00628715) | 0.989922 ± 0.0913752 (W 0.0111794) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00965 ± 9.58662e-05 (W 3.94487e-05) | 0.00765 ± 3.21455e-05 (W 3.82256e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01208 ± 5.7735e-07 (W 6.67331e-05) | 0.008289 ± 1.52753e-05 (W 6.99664e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.52519 ± 0.000990022 (W 0.00396074) | 7.62027 ± 0.187796 (W 0.0444009) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.33735 ± 0.00815949 (W 0.0243881) | 4.35087 ± 0.0471861 (W 0.0244193) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.033559 ± 0.000232181 (W 0.000225211) | 0.032469 ± 0.000101786 (W 0.000169234) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040449 ± 2.41109e-05 (W 0.000128422) | 0.031879 ± 0.000919663 (W 0.000131477) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.070558 ± 0.000282456 (W 0.000507139) | 0.080587 ± 0.000782027 (W 0.000780124) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079208 ± 0.000101717 (W 0.000233941) | 0.079858 ± 8.85569e-05 (W 0.000490786) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039089 ± 0.00038 (W 0.000147109) | 0.064168 ± 0.000330807 (W 0.000599066) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043779 ± 0.000520039 (W 0.000249319) | 0.071058 ± 0.000476578 (W 0.000450752) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.125956 ± 0.000614356 (W 0.00126461) | 0.292841 ± 0.00858249 (W 0.00799487) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.220703 ± 0.000845833 (W 0.00119999) | 0.30622 ± 0.00466668 (W 0.00770156) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00327 ± 2.51661e-05 (W 2.96513e-05) | 0.00367 ± 2e-05 (W 2.58844e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00413 ± 3.76431e-05 (W 5.46644e-05) | 0.00451 ± 7.80833e-05 (W 6.95068e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.456886 ± 0.00215509 (W 0.00228017) | 1.21733 ± 0.0219941 (W 0.0512916) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.846014 ± 0.00688577 (W 0.00260649) | 1.30232 ± 0.0469206 (W 0.0663432) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.01142 ± 6.02522e-05 (W 0.000103011) | 0.014339 ± 0.000113931 (W 0.000143636) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01304 ± 0.000178429 (W 0.000133181) | 0.016659 ± 0.00017706 (W 0.000207885) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023829 ± 0.000376342 (W 0.0002447) | 0.035679 ± 0.000580888 (W 0.000394855) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.02652 ± 7.26659e-05 (W 0.000217697) | 0.038899 ± 0.000517001 (W 0.000519053) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136105 ± 0.000755665 (W 0.000709788) | 0.122446 ± 0.000817985 (W 0.000925287) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.140536 ± 0.000384275 (W 0.000774827) | 0.127036 ± 0.000723971 (W 0.000353074) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.547953 ± 0.00709885 (W 0.00224952) | 0.817525 ± 0.00108039 (W 0.00261902) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.620101 ± 0.00550819 (W 0.00413333) | 0.772226 ± 0.00466004 (W 0.00320703) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00638 ± 1.73205e-05 (W 3.42958e-05) | 0.00559 ± 2.51661e-05 (W 3.28055e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007309 ± 8.41249e-05 (W 3.60999e-05) | 0.0065 ± 3.25115e-05 (W 6.19048e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.84918 ± 0.00811112 (W 0.00496069) | 5.56732 ± 0.0283124 (W 0.0143426) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.15404 ± 0.00881577 (W 0.00737707) | 5.38431 ± 0.00966869 (W 0.0108349) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024139 ± 0.000313741 (W 5.13731e-05) | 0.02302 ± 3.64737e-05 (W 4.32585e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.02575 ± 5.16753e-05 (W 0.000154943) | 0.024859 ± 0.000173062 (W 8.08715e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.058878 ± 0.00016447 (W 0.000778082) | 0.057599 ± 0.000574741 (W 6.97582e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061368 ± 0.00026727 (W 0.000388218) | 0.060329 ± 3.5171e-05 (W 0.000354058) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040658 ± 0.000300467 (W 0.000312042) | 0.060818 ± 0.000295014 (W 0.000361071) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045088 ± 0.000390897 (W 0.000352779) | 0.067048 ± 0.000766877 (W 0.000493224) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.129526 ± 0.000472476 (W 0.000508262) | 0.272572 ± 0.00268753 (W 0.00871627) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.221694 ± 0.00200784 (W 0.00169731) | 0.289292 ± 0.00337436 (W 0.00522516) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00427 ± 1.52753e-05 (W 2.65932e-05) | 0.003949 ± 1.18462e-05 (W 4.56421e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00518 ± 2.3094e-05 (W 4.96105e-05) | 0.00497 ± 6.30106e-05 (W 0.000746036) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.425547 ± 0.000755937 (W 0.00252725) | 1.11384 ± 0.034751 (W 0.0565358) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.842924 ± 0.00597227 (W 0.00391245) | 1.22905 ± 0.01739 (W 0.0337309) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01224 ± 0.000110666 (W 3.19734e-05) | 0.014619 ± 0.000112694 (W 0.000140461) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.013769 ± 0.000243414 (W 0.000116676) | 0.01677 ± 0.000184752 (W 0.000174219) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024789 ± 0.00034667 (W 0.000138551) | 0.033939 ± 0.000266646 (W 0.000237634) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027829 ± 3.21455e-05 (W 0.000162542) | 0.037799 ± 0.000244199 (W 0.000525176) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.057308 ± 0.00100123 (W 0.00154358) | 0.114486 ± 0.000880492 (W 0.000901217) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059499 ± 0.000877643 (W 0.000290866) | 0.075268 ± 0.000650154 (W 0.000761756) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.152735 ± 0.00171267 (W 0.00108416) | 0.97227 ± 0.0125739 (W 0.01608) | - | 🔵 colmat 6.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.287991 ± 0.000115902 (W 0.00158303) | 0.382789 ± 0.00562648 (W 0.00641305) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.004189 ± 2.52389e-05 (W 2.99366e-05) | 0.00506 ± 1.18462e-05 (W 4.1415e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00543 ± 0.000104403 (W 7.41903e-05) | 0.00482 ± 3.15753e-05 (W 0.000114286) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.528093 ± 0.00172407 (W 0.00305985) | 4.89964 ± 0.0293748 (W 0.0824518) | - | 🔵 colmat 9.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13773 ± 0.00356197 (W 0.00328687) | 2.02172 ± 0.152513 (W 0.0553398) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.01306 ± 7.71168e-05 (W 5.8432e-05) | 0.023369 ± 2.47049e-05 (W 0.00012667) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017439 ± 0.000156174 (W 0.000184655) | 0.0174 ± 6e-05 (W 0.000233644) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035649 ± 0.0005866 (W 0.000683542) | 0.059618 ± 0.00050086 (W 0.000446509) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036289 ± 9.64365e-05 (W 0.000148389) | 0.040878 ± 0.00028536 (W 0.000262858) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134716 ± 0.000975551 (W 0.00092915) | 0.124596 ± 0.000696252 (W 0.000861899) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.160415 ± 0.00144212 (W 0.000377651) | 0.133106 ± 0.000244404 (W 0.000420916) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.574533 ± 0.000658787 (W 0.00302898) | 0.863343 ± 0.0121977 (W 0.0148104) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.68322 ± 0.0021021 (W 0.00350532) | 0.835305 ± 0.00196531 (W 0.00389383) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00698 ± 2.95014e-05 (W 4.14512e-05) | 0.005559 ± 2.09841e-05 (W 2.86217e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00847 ± 6.5041e-05 (W 6.85215e-05) | 0.00673 ± 4.52806e-05 (W 4.17516e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.84223 ± 0.00310345 (W 0.010858) | 6.50896 ± 0.0114204 (W 0.0090648) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.44436 ± 0.00903323 (W 0.00607033) | 6.06853 ± 0.0152879 (W 0.0137736) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024759 ± 0.000431533 (W 5.79068e-05) | 0.023019 ± 8.03762e-05 (W 4.94196e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030089 ± 7.57188e-05 (W 0.000138258) | 0.025499 ± 7.2111e-05 (W 7.40081e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062258 ± 4.52806e-05 (W 0.000429511) | 0.058149 ± 0.000510275 (W 0.00101415) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.070998 ± 0.000112694 (W 0.000217876) | 0.061878 ± 5.50757e-05 (W 0.000446205) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046149 ± 0.000280416 (W 0.000670487) | 0.108147 ± 0.002565 (W 0.000886788) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062578 ± 0.000549029 (W 0.0004004) | 0.073218 ± 6.65833e-05 (W 0.000371702) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.150426 ± 0.000308275 (W 0.00112263) | 0.703979 ± 0.00938862 (W 0.0121423) | - | 🔵 colmat 4.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.210814 ± 0.00140415 (W 0.00115005) | 0.361499 ± 0.00303902 (W 0.0059325) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00486 ± 2.51661e-05 (W 2.88132e-05) | 0.005479 ± 9.32577e-05 (W 3.16259e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00654 ± 3.60555e-05 (W 3.94487e-05) | 0.00544 ± 5.56776e-05 (W 9.29849e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.515404 ± 0.00127923 (W 0.00279791) | 3.96303 ± 0.0808629 (W 0.0472268) | - | 🔵 colmat 7.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.774708 ± 0.00101847 (W 0.00223225) | 2.13462 ± 0.21165 (W 0.0660917) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.013029 ± 2.46374e-05 (W 4.87883e-05) | 0.023969 ± 0.000395095 (W 0.000243317) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01841 ± 1.78979e-05 (W 6.57898e-05) | 0.017579 ± 0.000149366 (W 0.000204368) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029419 ± 0.000470404 (W 0.000527679) | 0.056258 ± 0.000809115 (W 0.000615684) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037959 ± 0.000235867 (W 0.000202146) | 0.039469 ± 0.000138924 (W 0.000557781) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073858 ± 0.000271048 (W 0.0003968) | 0.093607 ± 0.000510524 (W 0.000347956) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.081478 ± 0.000490058 (W 0.000444898) | 0.103756 ± 0.000375576 (W 0.000807775) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.262332 ± 0.0021583 (W 0.00169646) | 0.441383 ± 0.0158195 (W 0.016908) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.457307 ± 0.00553997 (W 0.00201259) | 0.451497 ± 0.00240165 (W 0.0148227) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00614 ± 1.52753e-05 (W 3.57799e-05) | 0.00537 ± 1.47309e-05 (W 2.29608e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00716 ± 4.56107e-05 (W 9.35478e-05) | 0.006289 ± 1.0504e-05 (W 6.64093e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.01096 ± 0.000748213 (W 0.00203986) | 1.80093 ± 0.0292648 (W 0.0336663) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.80744 ± 0.015085 (W 0.00253557) | 1.88678 ± 0.0328364 (W 0.0400589) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.02154 ± 6.15386e-05 (W 0.000140411) | 0.021989 ± 0.000160936 (W 0.000181511) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02393 ± 7.01926e-05 (W 7.70208e-05) | 0.02504 ± 0.000268366 (W 0.000123997) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044658 ± 0.000443543 (W 0.000193534) | 0.051229 ± 0.000196105 (W 0.000342155) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048688 ± 9.86425e-05 (W 0.000221403) | 0.062158 ± 0.000530786 (W 0.000865149) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.210924 ± 0.00151145 (W 0.00111661) | 0.231643 ± 0.0011637 (W 0.00125826) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.242553 ± 0.0018854 (W 0.00217275) | 0.235441 ± 0.000427178 (W 0.00164516) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.766017 ± 0.00454087 (W 0.00189947) | 2.06221 ± 0.0114195 (W 0.0079945) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.939185 ± 0.00168276 (W 0.00176922) | 2.06095 ± 0.00532283 (W 0.00480925) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00842 ± 3.09892e-05 (W 4.30035e-05) | 0.00706 ± 1.1547e-05 (W 3.58636e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0094 ± 4.07063e-05 (W 8.68061e-05) | 0.00805 ± 6.245e-05 (W 5.2983e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.7546 ± 0.00627252 (W 0.00552728) | 10.5492 ± 0.0730757 (W 0.0158654) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.47856 ± 0.00798085 (W 0.0059201) | 10.3741 ± 0.0295353 (W 0.0200294) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037909 ± 0.000195952 (W 6.73817e-05) | 0.034749 ± 0.000112398 (W 6.62435e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040279 ± 0.000125033 (W 0.000105855) | 0.036929 ± 6.30106e-05 (W 8.8291e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.119466 ± 0.000448937 (W 0.000374337) | 0.100867 ± 0.000376829 (W 0.000102695) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.129637 ± 0.000129503 (W 0.00139949) | 0.107636 ± 0.000799562 (W 0.000103199) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.075737 ± 0.00062482 (W 0.000658354) | 0.094297 ± 0.000533292 (W 0.00129596) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.081887 ± 0.000341536 (W 0.000323915) | 0.101536 ± 0.000479802 (W 0.000572845) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.249971 ± 0.0008248 (W 0.00178072) | 0.377288 ± 0.0138948 (W 0.0175716) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.286219 ± 0.000334815 (W 0.000796358) | 0.442276 ± 0.000756484 (W 0.014394) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00681 ± 5.7735e-06 (W 4.83963e-05) | 0.00607 ± 7.20208e-05 (W 2.80927e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.007929 ± 2.60832e-05 (W 4.98227e-05) | 0.007099 ± 2.95014e-05 (W 4.0917e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.917652 ± 0.00512734 (W 0.00270045) | 1.49983 ± 0.0344129 (W 0.0414861) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.7613 ± 0.0099036 (W 0.00354407) | 1.72692 ± 0.0387892 (W 0.0354512) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.022729 ± 8.18535e-05 (W 7.57377e-05) | 0.022939 ± 5.08953e-05 (W 0.000140955) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025439 ± 9.83379e-05 (W 0.000101559) | 0.025859 ± 0.000185562 (W 0.000123872) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045089 ± 0.000338083 (W 6.42674e-05) | 0.050838 ± 0.000157162 (W 0.000435007) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057248 ± 0.00160028 (W 0.0017877) | 0.061777 ± 0.000168395 (W 0.00172814) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104087 ± 0.0014026 (W 0.00190305) | 0.194675 ± 0.000634795 (W 0.000904247) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100267 ± 0.000405378 (W 0.000439284) | 0.117627 ± 0.000296144 (W 0.00106364) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.302001 ± 0.000576358 (W 0.00181749) | 1.52269 ± 0.0136527 (W 0.0173179) | - | 🔵 colmat 5.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.538044 ± 0.00194151 (W 0.00271555) | 0.566864 ± 0.0121902 (W 0.0158213) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.007 ± 0.000109697 (W 5.32278e-05) | 0.00673 ± 2.08167e-05 (W 3.91944e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00853 ± 6.55515e-05 (W 4.75941e-05) | 0.006389 ± 0.000112385 (W 0.00014622) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.14197 ± 0.00256789 (W 0.00222934) | 8.48743 ± 0.0276858 (W 0.140773) | - | 🔵 colmat 7.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.18283 ± 0.00678147 (W 0.00360309) | 3.8925 ± 0.0220955 (W 0.0408504) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.02885 ± 6.82422e-05 (W 0.00106649) | 0.030389 ± 0.000122202 (W 0.000194736) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029149 ± 0.000140119 (W 0.00021078) | 0.026209 ± 0.000163707 (W 0.000209929) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061988 ± 0.000955632 (W 0.00124981) | 0.074168 ± 0.000596322 (W 0.00102013) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.060149 ± 0.000164895 (W 0.000247575) | 0.063738 ± 0.000117189 (W 0.00148658) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.203044 ± 0.00348711 (W 0.00073954) | 0.232752 ± 0.00012079 (W 0.00144429) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.262852 ± 0.00115442 (W 0.00195685) | 0.251693 ± 0.000826769 (W 0.00137559) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.79747 ± 0.00435184 (W 0.00222243) | 2.25054 ± 0.0193765 (W 0.00670281) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.02055 ± 0.0067399 (W 0.00240716) | 2.16781 ± 0.00283626 (W 0.00518254) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00815 ± 6.35085e-05 (W 4.313e-05) | 0.00705 ± 4.93288e-05 (W 2.60615e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01093 ± 0.000145717 (W 0.000110626) | 0.00816 ± 4.72582e-05 (W 7.16184e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.79855 ± 0.00593532 (W 0.00449209) | 12.1049 ± 0.0595298 (W 0.0179387) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.85566 ± 0.0087011 (W 0.00696917) | 12.3718 ± 0.71988 (W 0.0204229) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.037199 ± 0.000101573 (W 0.000938866) | 0.034869 ± 7e-05 (W 6.81043e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045809 ± 0.000161967 (W 9.44044e-05) | 0.037639 ± 7.76745e-05 (W 4.63681e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.114327 ± 0.000295382 (W 0.000505041) | 0.101057 ± 0.000269735 (W 0.000107667) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.140686 ± 0.000944776 (W 0.000660458) | 0.108386 ± 0.000117772 (W 0.00144579) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.089247 ± 0.00140302 (W 0.000545252) | 0.158504 ± 0.000767659 (W 0.000945294) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.101146 ± 0.0003002 (W 0.000306665) | 0.116746 ± 5.50485e-05 (W 0.00121995) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.289311 ± 0.00236349 (W 0.00111459) | 1.17071 ± 0.0337444 (W 0.0220801) | - | 🔵 colmat 4.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.362389 ± 0.000721898 (W 0.00110124) | 0.506254 ± 0.0177091 (W 0.0133701) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.007689 ± 0.000166644 (W 0.000191223) | 0.007269 ± 4.59384e-05 (W 3.56959e-05) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00953 ± 0.000120403 (W 0.000168488) | 0.00736 ± 4.56107e-05 (W 0.000125296) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.03084 ± 0.00152861 (W 0.00240912) | 6.9736 ± 0.092818 (W 0.265095) | - | 🔵 colmat 6.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.40816 ± 0.00293312 (W 0.00211631) | 3.72784 ± 0.0106465 (W 0.032889) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.028509 ± 0.000134288 (W 0.00049552) | 0.031559 ± 6.87047e-05 (W 0.000110318) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030709 ± 0.000164895 (W 0.000130105) | 0.026779 ± 0.000115326 (W 0.000628371) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.056548 ± 0.00031628 (W 0.000448992) | 0.072027 ± 0.000335485 (W 0.000244576) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068778 ± 0.00145895 (W 0.00169139) | 0.062618 ± 0.000219317 (W 0.000303146) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridsq-8t-r1-j10281 --job-id 10281 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T021927Z-p378.1-516-after-gridsq-8t-r1-j10281/`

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
  - 8T: min 2000000 kHz, mean 2929728.196 kHz, median 2968014.5 kHz; max 43 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2385 sample(s))  **WARNING: run0-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (205 sample(s) across 3 cell(s); recorded; run kept).**
</details>

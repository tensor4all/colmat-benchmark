# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T01:26:37.852293Z`
- colmat (fork, measured) commit: `460d103b6dafff60850a99233decaecf7a1550cf`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.01%, worst 24.78% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 22 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.62%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050339 ± 4.08697e-05 (W 0.00127719) | 0.070748 ± 0.00283121 (W 0.00345819) | 0.078187 ± 0.000122639 (W 0.000143532) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.057048 ± 0.000274651 (W 0.00033151) | 0.082508 ± 0.000156845 (W 0.00171472) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.189524 ± 0.00102617 (W 0.000922887) | 0.389588 ± 0.00503538 (W 0.00904257) | 0.239403 ± 0.00100539 (W 0.000983143) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.376348 ± 0.00179238 (W 0.0027499) | 0.401097 ± 0.00399948 (W 0.00971235) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00372 ± 5.56776e-05 (W 5.64641e-05) | 0.00398 ± 4.16333e-05 (W 2.96007e-05) | 0.00487 ± 1.18462e-05 (W 7.5863e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00472 ± 5.45008e-05 (W 2.65744e-05) | 0.004819 ± 3.04467e-05 (W 5.07563e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.787975 ± 0.00483028 (W 0.00123545) | 1.82432 ± 0.0499781 (W 0.0565438) | 1.16318 ± 0.00235425 (W 0.0024002) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.59635 ± 0.00792686 (W 0.00458149) | 1.88158 ± 0.0130696 (W 0.0340281) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.014289 ± 2.94449e-05 (W 0.000162118) | 0.0164 ± 0.000170871 (W 0.00061233) | 0.018379 ± 2.36714e-05 (W 8.67081e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01629 ± 9.96009e-05 (W 0.000190077) | 0.01899 ± 0.000170871 (W 0.000273156) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027059 ± 0.000240624 (W 0.000151723) | 0.036239 ± 0.000171561 (W 0.000344747) | 0.040559 ± 3.51188e-05 (W 0.000106199) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031989 ± 0 (W 9.47629e-05) | 0.046228 ± 0.0010366 (W 0.00227973) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.182684 ± 0.000626051 (W 0.000700539) | 0.200743 ± 0.000629119 (W 0.000917849) | 0.895562 ± 0.0020591 (W 0.002802) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 4.90× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.184974 ± 0.000814985 (W 0.000772904) | 0.193304 ± 0.00173656 (W 0.00141185) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.707718 ± 0.00199872 (W 0.00275894) | 1.85359 ± 0.000992752 (W 0.00462941) | 9.67983 ± 0.0533694 (W 0.00833128) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 13.68× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.847144 ± 0.00302552 (W 0.00146666) | 1.7466 ± 0.0159888 (W 0.014251) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00646 ± 5.2915e-05 (W 3.38851e-05) | 0.005809 ± 2.85832e-05 (W 2.0005e-05) | 0.014469 ± 6.02522e-05 (W 2.42136e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 2.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007479 ± 3.09892e-05 (W 5.9935e-05) | 0.00694 ± 0.000145029 (W 8.15672e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.3543 ± 0.00780173 (W 0.00988671) | 10.485 ± 0.0420498 (W 0.0189872) | 430.587 ± 6.29171 (W 1.29224) | 🔵 colmat 3.13× faster than `faer` | 🔵 colmat 128.37× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.83718 ± 0.00358168 (W 0.00772398) | 9.90519 ± 0.0723318 (W 0.0184385) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029409 ± 0.000285832 (W 5.14782e-05) | 0.02763 ± 3.49333e-05 (W 4.77724e-05) | 0.095907 ± 0.000855005 (W 0.000472948) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 3.26× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031699 ± 0.000438444 (W 6.57267e-05) | 0.030339 ± 0.000186815 (W 8.43801e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099397 ± 0.000778267 (W 0.000331919) | 0.080018 ± 0.00036731 (W 0.000780656) | 0.309181 ± 0.00170422 (W 0.000540552) | 🔴 colmat 1.24× slower than `faer` | 🔵 colmat 3.11× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.109166 ± 0.000310704 (W 0.00155176) | 0.087657 ± 0.000334863 (W 0.00142309) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047209 ± 0.000288497 (W 0.000216579) | 0.069888 ± 0.00132238 (W 0.00192284) | 0.062728 ± 0.000204476 (W 0.000359166) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057748 ± 0.000253246 (W 0.000230441) | 0.077338 ± 0.000898994 (W 0.0022154) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.164724 ± 0.000100351 (W 0.000998954) | 0.33017 ± 0.00758001 (W 0.00795244) | 0.229983 ± 0.000706442 (W 0.0013484) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.378868 ± 0.00352145 (W 0.00295795) | 0.365968 ± 0.00420311 (W 0.00683728) | - | · | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00432 ± 1.57162e-05 (W 3.17522e-05) | 0.00449 ± 1.0504e-05 (W 2.09093e-05) | 0.00491 ± 5.56776e-05 (W 3.50714e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00547 ± 3.4641e-05 (W 4.56749e-05) | 0.00529 ± 1.1547e-05 (W 2.5223e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.688338 ± 0.00524783 (W 0.00175706) | 1.56578 ± 0.0559334 (W 0.0456043) | 1.13575 ± 0.00237471 (W 0.00186298) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.54351 ± 0.00661425 (W 0.00712974) | 1.65553 ± 0.0359223 (W 0.0530553) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.015229 ± 2.25167e-05 (W 9.47961e-05) | 0.016409 ± 8.07486e-05 (W 0.000148008) | 0.017889 ± 0.000273008 (W 5.39657e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01762 ± 0.00029896 (W 0.000171978) | 0.019179 ± 0.0001 (W 0.000592132) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028909 ± 0.000130767 (W 0.000129345) | 0.035229 ± 0.00018735 (W 0.000286932) | 0.040828 ± 0.000225027 (W 8.10012e-05) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040769 ± 0.000382388 (W 0.00150584) | 0.044429 ± 0.000465758 (W 0.00169208) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074948 ± 0.000990673 (W 0.00113738) | 0.178665 ± 0.0012752 (W 0.00321825) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070138 ± 0.000480979 (W 0.000350456) | 0.092027 ± 0.0025923 (W 0.00199335) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.237223 ± 0.000304714 (W 0.00109677) | 1.47942 ± 0.0310168 (W 0.0372339) | - | 🔵 colmat 6.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.433646 ± 0.00247308 (W 0.00431237) | 0.513394 ± 0.0192555 (W 0.00988905) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00463 ± 2.64575e-05 (W 3.2453e-05) | 0.00521 ± 2.08167e-05 (W 1.71231e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00579 ± 3.4641e-05 (W 7.31314e-05) | 0.00496 ± 9.29157e-05 (W 7.36695e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.96825 ± 0.00386897 (W 0.00256458) | 9.95414 ± 0.703777 (W 0.313577) | - | 🔵 colmat 10.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.80653 ± 0.00374267 (W 0.00648317) | 3.9014 ± 0.00440483 (W 0.051032) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.017769 ± 0.000205029 (W 0.000316888) | 0.023709 ± 0.000373457 (W 0.00011209) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020259 ± 9.49052e-05 (W 0.000119984) | 0.019879 ± 0.000217371 (W 0.000268547) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042548 ± 0.000493447 (W 0.000769692) | 0.056918 ± 0.000552208 (W 0.000946103) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040068 ± 2.28108e-05 (W 0.000210398) | 0.047629 ± 0.000354458 (W 0.00148131) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.181415 ± 0.00221437 (W 0.000990266) | 0.204784 ± 0.000525411 (W 0.00119495) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.200444 ± 0.00234399 (W 0.00112711) | 0.206904 ± 0.0005805 (W 0.00162082) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.749286 ± 0.0021161 (W 0.00197543) | 2.04583 ± 0.00186693 (W 0.00372747) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.907781 ± 0.00653833 (W 0.00411812) | 1.83769 ± 0.0066493 (W 0.00645516) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006769 ± 3.61985e-05 (W 4.05006e-05) | 0.00577 ± 1.58219e-05 (W 2.88097e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00854 ± 7e-05 (W 5.86541e-05) | 0.007019 ± 6.32218e-05 (W 0.000121038) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.51904 ± 0.0220026 (W 0.00620351) | 12.2617 ± 0.00688627 (W 0.0153589) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.09592 ± 0.0222134 (W 0.0119312) | 12.0521 ± 0.653728 (W 0.0195768) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.030009 ± 0.000122202 (W 6.95644e-05) | 0.027819 ± 0.000138564 (W 2.96648e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035419 ± 8.14453e-05 (W 8.79204e-05) | 0.030959 ± 0.000162891 (W 8.26438e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099036 ± 0.00056333 (W 0.000776383) | 0.080008 ± 0.00032663 (W 0.00018302) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.116797 ± 0.000622605 (W 0.00185154) | 0.088467 ± 0.000160416 (W 0.000203301) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.052519 ± 0.000241868 (W 0.000311259) | 0.142405 ± 0.000173926 (W 0.00166171) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.070818 ± 0.000439853 (W 0.000318558) | 0.093937 ± 0.00165228 (W 0.0012949) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.230693 ± 0.00165987 (W 0.0016579) | 1.09562 ± 0.0339524 (W 0.0302896) | - | 🔵 colmat 4.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.271071 ± 0.00355628 (W 0.00142475) | 0.457496 ± 0.01618 (W 0.00601385) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00486 ± 2.3094e-05 (W 1.49064e-05) | 0.00568 ± 1.12694e-05 (W 4.28626e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006669 ± 2.62742e-05 (W 4.65961e-05) | 0.005609 ± 1.67432e-05 (W 0.000106528) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.908401 ± 0.00339577 (W 0.00240747) | 7.27134 ± 0.408232 (W 0.21678) | - | 🔵 colmat 8.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.07665 ± 0.0404303 (W 0.00197663) | 3.67304 ± 0.0476137 (W 0.0674888) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.016959 ± 0.000114806 (W 0.000169771) | 0.024979 ± 0.000141234 (W 0.000401583) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021999 ± 9.0185e-05 (W 9.15549e-05) | 0.020129 ± 0.000130679 (W 0.000629528) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034809 ± 0.00019624 (W 0.000430006) | 0.055258 ± 0.000162143 (W 0.000418944) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049238 ± 0.000306649 (W 0.00167155) | 0.045769 ± 0.000129642 (W 0.00135157) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.109617 ± 0.000513758 (W 0.000311433) | 0.148575 ± 0.00119069 (W 0.00224304) | 0.115897 ± 0.000652278 (W 0.000776591) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.200623 ± 0.000376816 (W 0.00215777) | 0.158315 ± 0.000887299 (W 0.00171359) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.425466 ± 0.00136793 (W 0.00168815) | 0.720047 ± 0.00389845 (W 0.00414415) | 0.564122 ± 0.000644541 (W 0.00228752) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.827544 ± 0.00108146 (W 0.00247931) | 0.775545 ± 0.00793744 (W 0.0143092) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00829 ± 4.46132e-05 (W 3.55837e-05) | 0.00674 ± 1.58219e-05 (W 5.2098e-05) | 0.00684 ± 0.000109119 (W 5.88065e-05) | 🔴 colmat 1.23× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009699 ± 2.95014e-05 (W 6.27081e-05) | 0.00792 ± 2.51661e-05 (W 0.00010832) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.98407 ± 0.012246 (W 0.00398402) | 3.00503 ± 0.0345754 (W 0.0818563) | 2.23711 ± 0.00616985 (W 0.00570015) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.41663 ± 0.00888623 (W 0.00707554) | 3.21935 ± 0.0356804 (W 0.0657037) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.030339 ± 0.000212211 (W 0.000174213) | 0.026479 ± 0.000177305 (W 0.000183946) | 0.029849 ± 0.00019218 (W 6.44205e-05) | 🔴 colmat 1.15× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034419 ± 0.000165227 (W 0.00019532) | 0.030279 ± 2.3094e-05 (W 0.000207966) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061778 ± 0.000265141 (W 0.000845713) | 0.069728 ± 0.000430968 (W 0.00118478) | 0.076627 ± 0.000325115 (W 0.000162967) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107237 ± 0.000545445 (W 0.00100966) | 0.075348 ± 0.000910476 (W 0.00112393) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.265452 ± 0.00131975 (W 0.00205315) | 0.483315 ± 0.00314797 (W 0.00531805) | 13.6939 ± 0.0245359 (W 0.0127323) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 51.59× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.349779 ± 0.00750975 (W 0.00281008) | 0.487674 ± 0.00139306 (W 0.0046084) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.12571 ± 0.00422152 (W 0.00236725) | 3.87063 ± 0.0308468 (W 0.00476533) | 109.08 ± 0.333212 (W 0.109337) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 96.90× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.50216 ± 0.0053716 (W 0.00358406) | 3.82652 ± 0.0335939 (W 0.00313798) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01033 ± 7.02875e-05 (W 5.09931e-05) | 0.00931 ± 3.10966e-05 (W 5.09823e-05) | 0.081317 ± 0.000450622 (W 7.05004e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 7.87× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01173 ± 6.02246e-05 (W 5.72215e-05) | 0.01052 ± 0.00014167 (W 6.00442e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.65732 ± 0.0147289 (W 0.0104861) | 17.2096 ± 0.156901 (W 0.017779) | 897.651 ± 49.7186 (W 0.170627) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 134.84× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.88561 ± 0.0345196 (W 0.0154884) | 16.3489 ± 0.0289978 (W 0.0166266) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.067428 ± 0.00028536 (W 0.000281928) | 0.055948 ± 0.000739617 (W 0.000146612) | 1.67986 ± 0.00182539 (W 0.00320669) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 24.91× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071858 ± 0.000392726 (W 0.000300234) | 0.059039 ± 0.000152895 (W 0.000109093) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.166805 ± 0.000494874 (W 0.000716263) | 0.170854 ± 0.000329404 (W 0.000894662) | 5.71505 ± 0.011322 (W 0.0043156) | · | 🔵 colmat 34.26× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.210973 ± 0.00148536 (W 0.00180158) | 0.173964 ± 1.48436e-05 (W 0.00102083) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108327 ± 0.000453982 (W 0.000565542) | 0.137046 ± 0.00161504 (W 0.00254765) | 0.114607 ± 0.000502534 (W 0.00105957) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.199443 ± 0.000941664 (W 0.00158398) | 0.154925 ± 0.000883974 (W 0.00156419) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.411437 ± 0.000635164 (W 0.00180914) | 0.611651 ± 0.0046564 (W 0.0114278) | 0.564892 ± 0.00352549 (W 0.00201074) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.828954 ± 0.00207913 (W 0.00269731) | 0.702527 ± 0.00604105 (W 0.010988) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.009009 ± 2.47049e-05 (W 4.25699e-05) | 0.00717 ± 5.7735e-06 (W 2.35627e-05) | 0.00763 ± 5.17397e-05 (W 3.73658e-05) | 🔴 colmat 1.26× slower than `faer` | 🔴 colmat 1.18× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01059 ± 8.50706e-05 (W 5.59223e-05) | 0.00876 ± 4.52806e-05 (W 5.52567e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.90944 ± 0.000874887 (W 0.00699606) | 2.77679 ± 0.0536716 (W 0.0451807) | 2.24504 ± 0.004613 (W 0.00384785) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.39236 ± 0.00346227 (W 0.00801262) | 3.06513 ± 0.0413672 (W 0.0646715) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.031529 ± 0.000145029 (W 0.000180638) | 0.028179 ± 0.000204042 (W 4.9295e-05) | 0.032498 ± 9.17624e-05 (W 6.57815e-05) | 🔴 colmat 1.12× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035159 ± 0.000320468 (W 0.000158965) | 0.031549 ± 0.000145717 (W 6.7082e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061948 ± 0.000488774 (W 0.000276893) | 0.070567 ± 0.00121153 (W 0.00129973) | 0.081917 ± 0.000228546 (W 7.07616e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.106376 ± 0.00222347 (W 0.00184637) | 0.077158 ± 0.00156814 (W 0.00150526) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.131396 ± 0.00116116 (W 0.000901843) | 0.370619 ± 0.00196806 (W 0.00307848) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.217513 ± 0.000900907 (W 0.00138191) | 0.182054 ± 0.000732416 (W 0.00316304) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.472525 ± 0.00043589 (W 0.00237224) | 2.77193 ± 0.0784192 (W 0.0770986) | - | 🔵 colmat 5.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.907001 ± 0.00231647 (W 0.00241803) | 1.2222 ± 0.151699 (W 0.0117677) | - | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.009419 ± 0.000194372 (W 5.41507e-05) | 0.00715 ± 3.21455e-05 (W 2.40832e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010949 ± 0.000115154 (W 8.85003e-05) | 0.00774 ± 2.5632e-05 (W 0.000134116) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.12822 ± 0.00493301 (W 0.00802735) | 10.8864 ± 0.477153 (W 0.396562) | - | 🔵 colmat 5.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.742 ± 0.0142564 (W 0.00993799) | 5.05792 ± 0.0326755 (W 0.0720005) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.037098 ± 0.000190001 (W 0.000317357) | 0.032139 ± 0.000168028 (W 0.000347749) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038929 ± 0.000200749 (W 0.000184429) | 0.031449 ± 0.000263122 (W 0.000264102) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.078048 ± 0.00054099 (W 0.000617684) | 0.080667 ± 0.00101719 (W 0.00113115) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.118906 ± 0.00114481 (W 0.000751567) | 0.078687 ± 0.00131397 (W 0.00114691) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.258252 ± 0.000459384 (W 0.00169322) | 0.517383 ± 0.00193296 (W 0.00388806) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.368248 ± 0.000863198 (W 0.00131055) | 0.509424 ± 0.00247371 (W 0.00275709) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.19938 ± 0.00752735 (W 0.00329025) | 4.22059 ± 0.000751312 (W 0.00615236) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.58414 ± 0.00535055 (W 0.0044775) | 4.1908 ± 0.103649 (W 0.00858804) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01006 ± 1.0504e-05 (W 5.80801e-05) | 0.0093 ± 9.33292e-05 (W 5.58588e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01318 ± 0.000149332 (W 0.000102695) | 0.01061 ± 0.000144535 (W 4.61985e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.89618 ± 0.00672665 (W 0.00652926) | 18.9 ± 0.0745355 (W 0.0133504) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.19003 ± 0.00711589 (W 0.0160991) | 19.5262 ± 0.0289147 (W 0.0154088) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.065848 ± 0.000628649 (W 0.000534116) | 0.056268 ± 0.000208167 (W 0.000161862) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077357 ± 0.000320952 (W 0.000176046) | 0.060378 ± 3.51188e-05 (W 0.000322244) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.163335 ± 0.000927955 (W 0.000735842) | 0.170885 ± 0.000320204 (W 0.00105599) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.225333 ± 0.00168136 (W 0.00179423) | 0.176005 ± 0.000468391 (W 0.000795477) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.111506 ± 0.000553203 (W 0.000555348) | 0.255132 ± 0.00111099 (W 0.00254142) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.140965 ± 0.00018284 (W 0.000438019) | 0.176624 ± 0.00154533 (W 0.00250312) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.475635 ± 0.00303895 (W 0.00177669) | 2.11577 ± 0.0245999 (W 0.0437957) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.557923 ± 0.00152261 (W 0.00275729) | 0.93692 ± 0.0243152 (W 0.00970378) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.009419 ± 3.09892e-05 (W 3.57113e-05) | 0.007879 ± 0.000163117 (W 0.000157281) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.012079 ± 4.00042e-05 (W 5.92478e-05) | 0.00879 ± 1.73205e-05 (W 7.54135e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 2.14297 ± 0.0138202 (W 0.00468536) | 8.29717 ± 0.411291 (W 0.144075) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.80894 ± 0.0155102 (W 0.0148466) | 4.88928 ± 0.0279989 (W 0.0710206) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032839 ± 0.000270247 (W 0.000291942) | 0.033479 ± 0.000355059 (W 0.000386626) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040108 ± 0.00016137 (W 0.000239579) | 0.032869 ± 3.78594e-05 (W 0.000222531) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.067818 ± 0.000827184 (W 0.00065553) | 0.080878 ± 0.000829138 (W 0.000746662) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079867 ± 0.00037027 (W 0.000188118) | 0.080038 ± 0.00129542 (W 0.000979606) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039589 ± 0.000529755 (W 0.000366981) | 0.064428 ± 0.000424421 (W 0.00106772) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044228 ± 0.000599158 (W 0.000449552) | 0.070278 ± 0.00181934 (W 0.00105461) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.129876 ± 0.000353129 (W 0.000551407) | 0.286301 ± 0.0067575 (W 0.00683782) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222403 ± 0.00104139 (W 0.00160898) | 0.31135 ± 0.00234873 (W 0.00577357) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00338 ± 2.64575e-05 (W 4.3589e-05) | 0.00364 ± 2.51661e-05 (W 3.70135e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00433 ± 3.82143e-05 (W 3.67423e-05) | 0.00447 ± 2.6839e-05 (W 6.43988e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.545483 ± 0.00375011 (W 0.00286294) | 1.20368 ± 0.0410425 (W 0.0533725) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.935164 ± 0.0103465 (W 0.00427788) | 1.2483 ± 0.0265559 (W 0.0387107) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.011689 ± 0.0002418 (W 0.000146155) | 0.01401 ± 9.75551e-05 (W 0.000323707) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01311 ± 4.95008e-05 (W 8.79278e-05) | 0.01608 ± 0.000343948 (W 0.00013578) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023729 ± 0.000221886 (W 0.000208246) | 0.033509 ± 0.000487887 (W 0.000792698) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026599 ± 6.69104e-05 (W 0.000187204) | 0.037579 ± 0.000514231 (W 0.00045194) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.135866 ± 0.000288675 (W 0.000645715) | 0.121446 ± 0.000734055 (W 0.000943404) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.140406 ± 0.000400563 (W 0.000455778) | 0.126756 ± 0.000433013 (W 0.00018913) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.533633 ± 0.00515863 (W 0.00285996) | 0.814854 ± 0.00641823 (W 0.00376969) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.606271 ± 0.000670025 (W 0.00249575) | 0.771526 ± 0.000242693 (W 0.00394988) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006419 ± 2.51064e-05 (W 2.35627e-05) | 0.00552 ± 5.97523e-05 (W 3.82256e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00734 ± 0.000109697 (W 6.3065e-05) | 0.00638 ± 6.55744e-05 (W 7.20014e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.18147 ± 0.0189725 (W 0.00854733) | 5.90502 ± 0.0157177 (W 0.00981429) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.39817 ± 0.0158495 (W 0.01195) | 5.62482 ± 0.0305727 (W 0.00883632) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.023949 ± 0.000158219 (W 3.11448e-05) | 0.022489 ± 0.000111505 (W 4.98417e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025639 ± 0.000145717 (W 4.3934e-05) | 0.024329 ± 9.53939e-05 (W 0.00011927) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.060038 ± 0.000277849 (W 0.000770656) | 0.055408 ± 0.000251595 (W 0.000917807) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061868 ± 0.000403122 (W 0.000234371) | 0.058838 ± 7.81025e-05 (W 0.000116619) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040319 ± 0.000294738 (W 0.000326707) | 0.062068 ± 2.64575e-05 (W 0.0010647) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045749 ± 0.000150444 (W 0.00032777) | 0.068198 ± 0.00023388 (W 0.00115189) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.123166 ± 0.000272213 (W 0.000649621) | 0.272373 ± 0.00673923 (W 0.00557761) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.222014 ± 0.000757027 (W 0.00128206) | 0.294151 ± 0.00359823 (W 0.00498276) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00413 ± 2.04206e-05 (W 4.0351e-05) | 0.00403 ± 2.62742e-05 (W 3.20936e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00528 ± 1.52753e-05 (W 4.31648e-05) | 0.005029 ± 9.55528e-05 (W 7.45466e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.480975 ± 0.000892652 (W 0.00180282) | 1.11273 ± 0.0143743 (W 0.0395285) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.922864 ± 0.000133553 (W 0.00432082) | 1.21453 ± 0.0184938 (W 0.0290215) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.012 ± 4.58258e-05 (W 5.61364e-05) | 0.01487 ± 0.00010602 (W 0.000290559) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01384 ± 8.49725e-05 (W 8.18004e-05) | 0.01667 ± 0.000212211 (W 0.000149984) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024889 ± 7.83603e-05 (W 0.000132133) | 0.032399 ± 0.000205994 (W 0.000264821) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028499 ± 4.72582e-05 (W 0.000272269) | 0.036199 ± 0.000177858 (W 0.00040131) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056698 ± 0.000611583 (W 0.000781684) | 0.115965 ± 0.00139857 (W 0.0008589) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.060058 ± 0.000315753 (W 0.000335976) | 0.074537 ± 0.000853366 (W 0.00114623) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.183014 ± 0.000882119 (W 0.000821736) | 0.973509 ± 0.0260052 (W 0.0188614) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289121 ± 0.00165003 (W 0.00145091) | 0.374128 ± 0.00363594 (W 0.00359346) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00426 ± 4.04145e-05 (W 2.68924e-05) | 0.00509 ± 3.05505e-05 (W 2.84289e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005579 ± 1.51767e-05 (W 4.4025e-05) | 0.004629 ± 0.000112962 (W 0.000119139) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.690039 ± 0.00254547 (W 0.00263924) | 5.17408 ± 0.102042 (W 0.156051) | - | 🔵 colmat 7.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.21453 ± 0.00295712 (W 0.00155056) | 1.98607 ± 0.152265 (W 0.0586423) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.0131 ± 1.52753e-05 (W 3.97907e-05) | 0.023099 ± 0.000329379 (W 0.00025066) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017289 ± 0.000174041 (W 7.72159e-05) | 0.01703 ± 3.751e-05 (W 0.000183628) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035319 ± 0.000406735 (W 0.00069378) | 0.058019 ± 0.000266478 (W 0.000546089) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036529 ± 0.000200749 (W 0.000215824) | 0.038639 ± 0.000467761 (W 0.000612748) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.132325 ± 0.000171572 (W 0.000325008) | 0.122655 ± 0.000733819 (W 0.000560821) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.158114 ± 0.000452965 (W 0.000632795) | 0.132885 ± 0.000576195 (W 0.000380596) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.591161 ± 0.000648673 (W 0.00262228) | 0.862103 ± 0.00330683 (W 0.00997234) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.668369 ± 0.00162659 (W 0.00265231) | 0.840043 ± 0.00213732 (W 0.00409571) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006919 ± 4.03361e-05 (W 2.50639e-05) | 0.00555 ± 9.45357e-05 (W 3.51881e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00855 ± 6.65833e-05 (W 4.51807e-05) | 0.00662 ± 6.02771e-05 (W 6.90891e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.36177 ± 0.0136561 (W 0.00623617) | 6.84166 ± 0.00612396 (W 0.0138178) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.69622 ± 0.011753 (W 0.00413326) | 6.60589 ± 0.203635 (W 0.0143113) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.0258 ± 0.000272446 (W 2.38579e-05) | 0.022579 ± 7.76745e-05 (W 2.18678e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030129 ± 0.000145029 (W 7.00014e-05) | 0.025059 ± 6.1101e-05 (W 0.000101657) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062768 ± 0.000935361 (W 6.04152e-05) | 0.055548 ± 0.00017 (W 0.00130898) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.070997 ± 0.000345876 (W 0.000109102) | 0.060408 ± 0.000188237 (W 7.88048e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045649 ± 0.000265393 (W 0.000529658) | 0.111136 ± 0.000602445 (W 0.0013428) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062978 ± 0.000246307 (W 0.00034843) | 0.077308 ± 0.0018593 (W 0.00103695) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.175035 ± 0.000570553 (W 0.00100745) | 0.687251 ± 0.00163708 (W 0.0107308) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.212184 ± 0.00066565 (W 0.00108768) | 0.36209 ± 0.00133772 (W 0.00678708) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004899 ± 4.2194e-05 (W 3.20656e-05) | 0.005609 ± 1.70392e-05 (W 3.64582e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00662 ± 3.51188e-05 (W 4.57515e-05) | 0.00545 ± 3.4641e-05 (W 0.000112827) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.679898 ± 0.00119625 (W 0.00162812) | 4.13764 ± 0.104302 (W 0.123807) | - | 🔵 colmat 6.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.847464 ± 0.00344053 (W 0.00208021) | 1.83645 ± 0.173765 (W 0.0880615) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.01297 ± 4.16333e-05 (W 9.36552e-05) | 0.023789 ± 8.88819e-05 (W 0.000108772) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018419 ± 9.02053e-05 (W 6.36891e-05) | 0.01749 ± 0.000231561 (W 0.000272406) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029499 ± 0.000210079 (W 0.000432932) | 0.056528 ± 0.000435454 (W 0.00056967) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038219 ± 0.000306649 (W 0.000223204) | 0.037999 ± 0.000248114 (W 0.000265624) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075777 ± 0.000335872 (W 0.000315142) | 0.099407 ± 0.00154502 (W 0.00153891) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.083278 ± 0.000292632 (W 0.000258862) | 0.108986 ± 0.00122153 (W 0.00164856) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.288621 ± 0.00134589 (W 0.00123679) | 0.436816 ± 0.00368875 (W 0.00405796) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.479885 ± 0.00039281 (W 0.00156748) | 0.470325 ± 0.00516073 (W 0.00880656) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00627 ± 5.50757e-05 (W 4.52769e-05) | 0.00538 ± 2.51661e-05 (W 3.16101e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.007409 ± 3.15753e-05 (W 8.31757e-05) | 0.00637 ± 2.08167e-05 (W 4.16437e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.3217 ± 0.00300209 (W 0.00328974) | 1.98798 ± 0.0197919 (W 0.0466482) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.11026 ± 0.0104178 (W 0.00466345) | 2.04306 ± 0.0342755 (W 0.0239669) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.021859 ± 8e-05 (W 0.000119826) | 0.021919 ± 0.000105357 (W 9.35051e-05) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.024239 ± 0.000124231 (W 0.000196955) | 0.024779 ± 7.23418e-05 (W 0.000679554) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.045609 ± 0.000161298 (W 0.000176026) | 0.050309 ± 0.000489078 (W 0.00103727) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056658 ± 0.000563235 (W 0.000373885) | 0.060768 ± 0.000165973 (W 0.00162335) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.205183 ± 0.00165048 (W 0.00152671) | 0.231433 ± 0.00057977 (W 0.00126442) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.207723 ± 0.00228094 (W 0.00124273) | 0.235832 ± 0.00061845 (W 0.000828032) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.774255 ± 0.00666073 (W 0.00160755) | 2.0652 ± 0.00754959 (W 0.00773362) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.94212 ± 0.00438791 (W 0.00211978) | 2.06817 ± 0.00590088 (W 0.00360311) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00834 ± 1.58219e-05 (W 3.16101e-05) | 0.00701 ± 0.000122202 (W 3.72183e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00947 ± 2.08167e-05 (W 4.15608e-05) | 0.00808 ± 1.52753e-05 (W 5.43719e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.79709 ± 0.0245259 (W 0.00485608) | 11.3202 ± 0.0560294 (W 0.01468) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.49272 ± 0.0369598 (W 0.00731746) | 11.034 ± 0.0306967 (W 0.0223862) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037749 ± 3.49333e-05 (W 0.000134882) | 0.034669 ± 5.19615e-05 (W 3.56371e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040559 ± 0.000380175 (W 6.22519e-05) | 0.037029 ± 0.000271846 (W 5.14218e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.116406 ± 0.000136346 (W 0.000349092) | 0.099377 ± 9.29157e-05 (W 0.000901066) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.126446 ± 0.000832126 (W 0.00166062) | 0.107356 ± 8.12219e-05 (W 0.00143288) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.073638 ± 0.000413135 (W 0.000212017) | 0.098697 ± 0.000261534 (W 0.00146431) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.083727 ± 0.000187431 (W 0.000230153) | 0.108326 ± 0.000686076 (W 0.00107849) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.265242 ± 0.000534706 (W 0.000831402) | 0.402807 ± 0.00583422 (W 0.00728449) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.309319 ± 0.00153444 (W 0.00103417) | 0.441026 ± 0.00245569 (W 0.0102003) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00705 ± 2.08167e-05 (W 7.45138e-05) | 0.00621 ± 2.3094e-05 (W 4.42403e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00817 ± 4.72582e-05 (W 7.544e-05) | 0.00703 ± 2.64575e-05 (W 2.57721e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.17574 ± 0.00655237 (W 0.00299333) | 1.68364 ± 0.0241254 (W 0.0365581) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.04492 ± 0.00842914 (W 0.00393305) | 1.85968 ± 0.0541553 (W 0.0422831) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.02314 ± 3.99625e-05 (W 0.000146302) | 0.0229 ± 9.54481e-05 (W 0.000247829) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025779 ± 0.000215174 (W 0.000138731) | 0.025939 ± 0.000732264 (W 0.000636382) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.045719 ± 0.000263231 (W 0.000193562) | 0.050798 ± 0.000146401 (W 0.000270533) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057328 ± 0.0012298 (W 0.00171597) | 0.060108 ± 0.000215716 (W 0.00151706) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100437 ± 0.000426654 (W 0.00108641) | 0.198614 ± 0.000176116 (W 0.00187029) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100206 ± 0.000392029 (W 0.000326552) | 0.122786 ± 0.000673003 (W 0.00231574) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.348419 ± 0.00111969 (W 0.00183786) | 1.56939 ± 0.00798474 (W 0.0340313) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.552073 ± 0.000258709 (W 0.00137896) | 0.567333 ± 0.00482423 (W 0.00665175) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00727 ± 7.3328e-05 (W 0.000110486) | 0.00677 ± 2.51661e-05 (W 3.3003e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00865 ± 5.56507e-05 (W 9.81489e-05) | 0.00641 ± 3.00056e-05 (W 5.52558e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.48051 ± 0.00271268 (W 0.00368654) | 9.89267 ± 0.15911 (W 0.382674) | - | 🔵 colmat 6.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.45655 ± 0.0192878 (W 0.00822023) | 4.06533 ± 0.00893149 (W 0.0450926) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.029689 ± 0.000180093 (W 0.000413134) | 0.029989 ± 0.000253837 (W 0.00035819) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029159 ± 0.000117189 (W 9.1214e-05) | 0.025759 ± 0.000137961 (W 0.000100246) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060118 ± 0.000260571 (W 0.0012549) | 0.073697 ± 0.000933456 (W 0.000726356) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.067168 ± 0.000443772 (W 0.00152883) | 0.061608 ± 0.000225167 (W 0.000944521) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.198254 ± 0.000522351 (W 0.00144556) | 0.233033 ± 0.002843 (W 0.00102749) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.226333 ± 0.000535195 (W 0.00128903) | 0.251582 ± 0.000759408 (W 0.00144097) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.832514 ± 0.00264651 (W 0.00337449) | 2.24794 ± 0.00795876 (W 0.0110224) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.01889 ± 0.00779541 (W 0.00398704) | 2.16571 ± 0.028939 (W 0.00670668) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00824 ± 4.16333e-05 (W 3.09225e-05) | 0.00699 ± 3.21455e-05 (W 3.58357e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01076 ± 0.000118731 (W 7.48352e-05) | 0.008229 ± 0.0001155 (W 6.34917e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.98539 ± 0.000977147 (W 0.00796087) | 12.9363 ± 0.0397464 (W 0.0235759) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.77895 ± 0.0016205 (W 0.010473) | 14.2679 ± 0.0290592 (W 0.0660676) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037369 ± 0.00023029 (W 7.41836e-05) | 0.034729 ± 0.000367151 (W 7.38241e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045078 ± 0.000369089 (W 7.5745e-05) | 0.037868 ± 0.000110546 (W 8.39476e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.112866 ± 0.000454962 (W 0.000606061) | 0.099387 ± 0.000151327 (W 8.60233e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.137425 ± 0.000719236 (W 0.00178887) | 0.108726 ± 0.000159813 (W 0.00146084) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.079467 ± 0.000409695 (W 0.000698751) | 0.165524 ± 0.0025445 (W 0.00259322) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.100947 ± 0.000407799 (W 0.000272872) | 0.123576 ± 0.000991682 (W 0.00156149) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.3328 ± 0.000298865 (W 0.00218716) | 1.18556 ± 0.00351738 (W 0.0240746) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.379198 ± 0.00102287 (W 0.0016949) | 0.532883 ± 0.00034 (W 0.00626003) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00785 ± 3.21455e-05 (W 6.37981e-05) | 0.00737 ± 1.52753e-05 (W 4.77211e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00958 ± 3e-05 (W 9.47539e-05) | 0.007319 ± 2.51064e-05 (W 7.27269e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.39499 ± 0.00414845 (W 0.00355561) | 7.0137 ± 0.00754105 (W 0.222353) | - | 🔵 colmat 5.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.67372 ± 0.000892644 (W 0.00304971) | 3.83637 ± 0.0332094 (W 0.0563981) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.027429 ± 0.000146868 (W 0.00051342) | 0.031129 ± 0.000327159 (W 0.000266233) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030739 ± 7.76745e-05 (W 0.000173983) | 0.026719 ± 0.000648445 (W 0.000610918) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053018 ± 8.56757e-05 (W 0.000647255) | 0.072508 ± 0.000464579 (W 0.000281965) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067767 ± 0.000777591 (W 0.00165759) | 0.061288 ± 0.000406768 (W 0.00192824) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `88b0cb4b5113b998a7ff22fe98bfb0a15584790388db971692d3c73061d654d3`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridsq-4t-r3-j10279 --job-id 10279 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T011600Z-p378.1-516-before-gridsq-4t-r3-j10279/`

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
  - 4T: min 2000000 kHz, mean 2929586.732 kHz, median 2969462.5 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2363 sample(s))  **WARNING: run0-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (204 sample(s) across 3 cell(s); recorded; run kept).**
</details>

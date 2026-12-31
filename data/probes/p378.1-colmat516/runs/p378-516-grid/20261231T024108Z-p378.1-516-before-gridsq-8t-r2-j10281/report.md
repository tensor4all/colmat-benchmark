# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T02:51:51.571991Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.03%, worst 35.93% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 19 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049988 ± 0.000208087 (W 0.000473951) | 0.069368 ± 0.000306159 (W 0.00141867) | 0.078707 ± 0.000460551 (W 9.11718e-05) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057169 ± 0.000175034 (W 0.000350614) | 0.078377 ± 0.00057239 (W 0.000506201) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.174525 ± 0.000994861 (W 0.00100324) | 0.387318 ± 0.0018718 (W 0.0145836) | 0.215303 ± 0.000295619 (W 0.00194389) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.369199 ± 0.0044714 (W 0.00215844) | 0.404077 ± 0.0131037 (W 0.0146801) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.003729 ± 7.6922e-05 (W 3.91561e-05) | 0.00395 ± 1e-05 (W 2.77489e-05) | 0.00473 ± 2.91605e-05 (W 7.31314e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 1.27× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00466 ± 2.08167e-05 (W 4.9295e-05) | 0.00487 ± 2.51661e-05 (W 0.000114805) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.64432 ± 0.00442698 (W 0.00212087) | 1.78087 ± 0.0200535 (W 0.0307453) | 0.831844 ± 0.000998532 (W 0.00234607) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.43046 ± 0.0124831 (W 0.00265602) | 1.86216 ± 0.0147348 (W 0.0484019) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01457 ± 0.00021166 (W 0.000161772) | 0.01643 ± 0.000160104 (W 0.000132606) | 0.01805 ± 0.000182237 (W 6.58734e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01647 ± 0.000155242 (W 0.000202293) | 0.019249 ± 0.000473019 (W 0.000302401) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027229 ± 0.000291433 (W 0.000152545) | 0.038149 ± 0.000314701 (W 0.000286723) | 0.040569 ± 3.78594e-05 (W 9.24624e-05) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032129 ± 8.14453e-05 (W 0.000231236) | 0.047898 ± 0.000184752 (W 0.00146184) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.187854 ± 0.0023108 (W 0.00131952) | 0.199733 ± 0.00113161 (W 0.00092506) | 0.901929 ± 0.0125871 (W 0.00152915) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 4.80× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.215613 ± 0.00153367 (W 0.00136297) | 0.190954 ± 0.00083716 (W 0.000783836) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.704446 ± 0.00930867 (W 0.00299225) | 1.8607 ± 0.00752876 (W 0.00471997) | 9.64647 ± 0.00971193 (W 0.0103487) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 13.69× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.851384 ± 0.00320772 (W 0.00266426) | 1.74087 ± 0.00207624 (W 0.00596799) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00645 ± 5.03322e-05 (W 2.70961e-05) | 0.00588 ± 5.50757e-05 (W 2.0693e-05) | 0.01438 ± 0.000120625 (W 4.62742e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00755 ± 1e-05 (W 5.31996e-05) | 0.00681 ± 0.000132035 (W 4.73096e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.44121 ± 0.0041854 (W 0.00695121) | 9.73177 ± 0.0421404 (W 0.0130555) | 281.264 ± 2.0077 (W 0.0827655) | 🔵 colmat 3.99× faster than `faer` | 🔵 colmat 115.22× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.11647 ± 0.0131159 (W 0.0070621) | 9.41974 ± 0.0175905 (W 0.0123183) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029609 ± 0.000160935 (W 9.23861e-05) | 0.02839 ± 5.67186e-05 (W 3.34664e-05) | 0.095727 ± 0.000473811 (W 0.000150067) | · | 🔵 colmat 3.23× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031659 ± 0.000217371 (W 6.01664e-05) | 0.030279 ± 0.000110604 (W 8.49706e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100937 ± 0.000603517 (W 0.000316338) | 0.085167 ± 0.000265142 (W 0.000111149) | 0.308289 ± 0.000652036 (W 0.000881048) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 3.05× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.112167 ± 0.000655078 (W 0.00164089) | 0.087207 ± 0.00010583 (W 0.00144382) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.052048 ± 0.000494749 (W 0.000389854) | 0.067828 ± 0.000458258 (W 0.000521009) | 0.087768 ± 0.000530874 (W 0.000931598) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057588 ± 0.000472779 (W 0.00023014) | 0.074708 ± 0.000582323 (W 0.000468756) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.165445 ± 0.000340735 (W 0.00163216) | 0.312969 ± 0.016886 (W 0.0157693) | 0.232683 ± 0.00516155 (W 0.0036183) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.199424 ± 0.0010078 (W 0.00138594) | 0.349999 ± 0.00538802 (W 0.0125016) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004329 ± 4.74377e-05 (W 5.80517e-05) | 0.00423 ± 5.7735e-06 (W 3.78312e-05) | 0.004839 ± 4.2194e-05 (W 4.96608e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00541 ± 7.81025e-05 (W 3.90666e-05) | 0.00522 ± 4.04145e-05 (W 3.82387e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.5978 ± 0.00597011 (W 0.00436307) | 1.45702 ± 0.0129627 (W 0.0598679) | 0.830365 ± 0.00290781 (W 0.00466238) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 0.724188 ± 0.000816807 (W 0.00158884) | 1.61558 ± 0.0295868 (W 0.0390292) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01514 ± 3.61985e-05 (W 7.6937e-05) | 0.016629 ± 8.41843e-05 (W 0.000170453) | 0.017819 ± 0.000235479 (W 5.9618e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01746 ± 0.000172143 (W 0.000105301) | 0.019099 ± 0.000140678 (W 0.000462921) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029359 ± 9.71253e-05 (W 0.000128725) | 0.035918 ± 0.000135832 (W 0.000256652) | 0.040538 ± 7.35323e-05 (W 6.80309e-05) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.034009 ± 0.000106927 (W 0.000214824) | 0.046008 ± 0.000142339 (W 0.00126224) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077708 ± 0.00194023 (W 0.0012018) | 0.176135 ± 0.000759287 (W 0.00179885) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.069877 ± 0.000244043 (W 0.000225367) | 0.093907 ± 0.00113663 (W 0.000877969) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.193313 ± 0.00109002 (W 0.000848675) | 1.50796 ± 0.000730154 (W 0.0142326) | - | 🔵 colmat 7.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.423637 ± 0.00300928 (W 0.00313957) | 0.489805 ± 0.0020391 (W 0.0134284) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00458 ± 7.23418e-05 (W 4.30256e-05) | 0.00522 ± 1.73205e-05 (W 2.49239e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00571 ± 9.45163e-05 (W 7.31861e-05) | 0.00511 ± 5.50757e-06 (W 0.000128686) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.740747 ± 0.00112201 (W 0.00261326) | 8.87341 ± 0.259984 (W 0.137579) | - | 🔵 colmat 11.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.66004 ± 0.0358388 (W 0.00946085) | 3.88129 ± 0.014552 (W 0.0332937) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.017329 ± 0.000222464 (W 0.000279317) | 0.024109 ± 0.000115443 (W 0.000164412) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.02045 ± 0.000461823 (W 0.00015056) | 0.020009 ± 0.000111505 (W 0.000199011) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.043748 ± 0.000317522 (W 0.000673768) | 0.059648 ± 0.00020502 (W 0.000398033) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040608 ± 0.000306105 (W 0.000208342) | 0.049318 ± 0.000185041 (W 0.0017168) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.184744 ± 0.00227997 (W 0.00118003) | 0.203543 ± 0.00032532 (W 0.00117683) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.230163 ± 0.00137764 (W 0.00113824) | 0.205204 ± 0.000487268 (W 0.00159097) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.723815 ± 0.00122655 (W 0.00200011) | 2.04878 ± 0.00618938 (W 0.00499586) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.908802 ± 0.00688681 (W 0.00402689) | 1.83132 ± 0.0135208 (W 0.00695619) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00674 ± 4.50925e-05 (W 4.69489e-05) | 0.00584 ± 7.63763e-05 (W 2.6119e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00865 ± 0.000126242 (W 7.25003e-05) | 0.007089 ± 8.66045e-05 (W 0.00014955) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.37831 ± 0.0110157 (W 0.00414793) | 11.5739 ± 0.0593588 (W 0.0185389) | - | 🔵 colmat 4.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.3795 ± 0.0287993 (W 0.0130678) | 11.388 ± 0.745511 (W 0.0230801) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.02984 ± 8.36082e-05 (W 8.44393e-05) | 0.028639 ± 0.000166533 (W 6.53452e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035369 ± 0.00010055 (W 0.000135016) | 0.030599 ± 0.000238132 (W 9.95992e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099297 ± 0.000845376 (W 0.000636636) | 0.085387 ± 0.000380706 (W 0.000105024) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.119866 ± 0.000900296 (W 0.00152465) | 0.088427 ± 0.000570024 (W 0.000564883) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.062088 ± 0.000621638 (W 0.000675226) | 0.142965 ± 0.000300883 (W 0.0012031) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.070898 ± 0.00037099 (W 0.000354017) | 0.090167 ± 0.00035543 (W 0.00152391) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.196644 ± 0.000648699 (W 0.000905766) | 1.09515 ± 0.0152852 (W 0.0171356) | - | 🔵 colmat 5.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.253412 ± 0.00754037 (W 0.0018102) | 0.466445 ± 0.0155599 (W 0.0126358) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00487 ± 9.32577e-05 (W 2.94958e-05) | 0.00562 ± 2.3094e-05 (W 3.49285e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00669 ± 7.29178e-05 (W 3.44558e-05) | 0.00557 ± 4.72582e-05 (W 7.67542e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.685089 ± 0.00119576 (W 0.00175093) | 7.18556 ± 0.118464 (W 0.067529) | - | 🔵 colmat 10.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.941281 ± 0.0219441 (W 0.00160521) | 3.66851 ± 0.0217405 (W 0.0344401) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01695 ± 0.000204378 (W 0.000224041) | 0.025089 ± 0.000180093 (W 0.000157797) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02149 ± 0.000115717 (W 8.72307e-05) | 0.020159 ± 2.13776e-05 (W 0.000211954) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034929 ± 0.000155242 (W 0.000300004) | 0.056089 ± 7.20902e-05 (W 0.000331628) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042309 ± 7.93725e-05 (W 0.000162248) | 0.047169 ± 0.000311994 (W 0.00150292) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103337 ± 0.000553384 (W 0.000472324) | 0.140075 ± 0.000386536 (W 0.00142282) | 0.122306 ± 0.000715146 (W 0.00111255) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.197963 ± 0.00137693 (W 0.00199912) | 0.151355 ± 0.00105377 (W 0.000990943) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.377368 ± 0.00169408 (W 0.0016089) | 0.693068 ± 0.00388177 (W 0.00785426) | 0.438156 ± 0.0026576 (W 0.00202497) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.785265 ± 0.00111485 (W 0.0027747) | 0.746667 ± 0.00294625 (W 0.00503542) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00818 ± 2e-05 (W 5.47376e-05) | 0.0067 ± 4.2194e-05 (W 3.52732e-05) | 0.006839 ± 3.23574e-05 (W 7.26443e-05) | 🔴 colmat 1.22× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009629 ± 5.50757e-05 (W 3.67451e-05) | 0.00795 ± 5.72742e-05 (W 0.000115348) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.4124 ± 0.00143366 (W 0.00483765) | 2.46869 ± 0.0169162 (W 0.0201136) | 1.38091 ± 0.00923448 (W 0.00352662) | 🔵 colmat 1.75× faster than `faer` | · |  |
| `lu/n512/b1 [api-inclusive]` | 2.94982 ± 0.0130107 (W 0.00385115) | 2.664 ± 0.0163466 (W 0.0207199) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.030809 ± 9.53939e-05 (W 0.000251635) | 0.026929 ± 0.000439966 (W 0.000334888) | 0.029879 ± 0.000120139 (W 5.85167e-05) | 🔴 colmat 1.14× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034319 ± 0.000232594 (W 0.000259557) | 0.030169 ± 0.000155349 (W 0.000127789) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060298 ± 0.00012897 (W 0.000458999) | 0.069888 ± 0.000280951 (W 0.00105738) | 0.076827 ± 0.000101589 (W 7.14927e-05) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107166 ± 0.0014948 (W 0.00117437) | 0.077378 ± 0.000518353 (W 0.00041293) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.279482 ± 0.00389233 (W 0.0012653) | 0.489733 ± 0.00232309 (W 0.00472127) | 13.7378 ± 0.00118723 (W 0.00993628) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 49.15× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.359851 ± 0.00267555 (W 0.00221851) | 0.486285 ± 0.0037272 (W 0.00605197) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.946215 ± 0.0102707 (W 0.00304657) | 3.93861 ± 0.025116 (W 0.00809508) | 109.739 ± 0.10423 (W 0.0382574) | 🔵 colmat 4.16× faster than `faer` | 🔵 colmat 115.98× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.32443 ± 0.00505053 (W 0.00249704) | 3.86118 ± 0.0101675 (W 0.0102221) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.010349 ± 5.50485e-05 (W 4.76151e-05) | 0.0093 ± 4.3589e-05 (W 3.1469e-05) | 0.080307 ± 0.00061125 (W 5.84055e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 7.76× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011709 ± 3.51188e-05 (W 7.12615e-05) | 0.01044 ± 5.45619e-05 (W 5.75526e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.1394 ± 0.00549014 (W 0.00703993) | 15.424 ± 0.0143073 (W 0.0188521) | 864.049 ± 21.982 (W 0.117392) | 🔵 colmat 3.73× faster than `faer` | 🔵 colmat 208.74× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.54735 ± 0.019879 (W 0.0115367) | 14.8052 ± 0.165341 (W 0.0209163) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.068038 ± 0.000438289 (W 0.000232584) | 0.056459 ± 0.000145225 (W 0.000184158) | 1.6732 ± 0.00181331 (W 0.00241134) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 24.59× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.072267 ± 0.000756113 (W 0.000347733) | 0.059039 ± 0.00021394 (W 0.000183137) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.171205 ± 4.06735e-05 (W 0.000781978) | 0.170894 ± 0.000721772 (W 0.000191494) | 5.72126 ± 0.00330858 (W 0.00682388) | · | 🔵 colmat 33.42× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.215873 ± 0.00112199 (W 0.00181178) | 0.173695 ± 1.58219e-05 (W 0.000179112) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.101586 ± 0.000571347 (W 0.000357644) | 0.130906 ± 0.000414138 (W 0.00138726) | 0.121406 ± 0.0011048 (W 0.00178044) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.196353 ± 0.00145163 (W 0.00136884) | 0.143865 ± 0.00036771 (W 0.00115723) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.361058 ± 0.000663318 (W 0.0017146) | 0.611851 ± 0.00364571 (W 0.00920072) | 0.429327 ± 0.00173221 (W 0.00306434) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.779563 ± 0.00461951 (W 0.00313619) | 0.66113 ± 0.00287292 (W 0.00726352) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.008959 ± 8.05005e-05 (W 2.75191e-05) | 0.00714 ± 4.16333e-05 (W 3.51454e-05) | 0.007649 ± 3.99625e-05 (W 6.32005e-05) | 🔴 colmat 1.25× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010409 ± 5.74195e-05 (W 4.40829e-05) | 0.008579 ± 2.66521e-05 (W 6.82298e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.37876 ± 0.0125415 (W 0.00367059) | 2.31029 ± 0.00662502 (W 0.0210388) | 1.36536 ± 0.00519246 (W 0.00194836) | 🔵 colmat 1.68× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.87632 ± 0.0153061 (W 0.00667331) | 2.50107 ± 0.00671908 (W 0.0104664) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032049 ± 8.7178e-05 (W 0.00016453) | 0.028629 ± 0.000241475 (W 0.00014543) | 0.032449 ± 8.3865e-05 (W 7.4364e-05) | 🔴 colmat 1.12× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035419 ± 7.63763e-05 (W 0.000187963) | 0.031239 ± 9.0185e-05 (W 5.85662e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061179 ± 0.000171222 (W 0.000234184) | 0.072888 ± 0.000395769 (W 0.000195006) | 0.082028 ± 8.95005e-05 (W 0.000102967) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.068218 ± 0.000490079 (W 0.00040877) | 0.078608 ± 0.000254952 (W 0.000544605) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.129615 ± 0.000866701 (W 0.000826333) | 0.361359 ± 0.000889592 (W 0.00288276) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.213853 ± 0.000789958 (W 0.00112803) | 0.171004 ± 0.000816882 (W 0.00180682) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.422657 ± 0.00197646 (W 0.00189659) | 2.71488 ± 0.0269502 (W 0.014398) | - | 🔵 colmat 6.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.858383 ± 0.00210483 (W 0.00185689) | 1.31044 ± 0.0257426 (W 0.00732781) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.009329 ± 0.00010583 (W 4.12104e-05) | 0.00729 ± 0.000166694 (W 2.94822e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01094 ± 3.99625e-05 (W 7.54268e-05) | 0.007789 ± 0.000100732 (W 0.000144254) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.55154 ± 0.0027045 (W 0.00384839) | 9.18276 ± 0.178995 (W 0.0424091) | - | 🔵 colmat 5.92× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.27679 ± 0.00693088 (W 0.00565785) | 4.50656 ± 0.527994 (W 0.0250183) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.037079 ± 0.000245832 (W 0.000616239) | 0.032509 ± 0.000165227 (W 0.000204299) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038499 ± 0.000239013 (W 0.000274332) | 0.031349 ± 0.000141892 (W 0.000336274) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.080077 ± 0.000861185 (W 0.0007968) | 0.081917 ± 0.00033 (W 0.000601432) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119846 ± 0.000855726 (W 0.00105761) | 0.078698 ± 0.000325515 (W 0.000519395) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.269172 ± 0.00501291 (W 0.00109608) | 0.517913 ± 0.00146073 (W 0.00371026) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.381341 ± 0.00125044 (W 0.00229506) | 0.508847 ± 0.00393111 (W 0.00316306) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.981715 ± 0.00868089 (W 0.001969) | 4.21122 ± 0.0288741 (W 0.0111518) | - | 🔵 colmat 4.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.41186 ± 0.00261867 (W 0.00354187) | 4.32756 ± 0.159354 (W 0.00820729) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n32/b1` | 0.01009 ± 4.72582e-05 (W 5.493e-05) | 0.0093 ± 1.1547e-05 (W 5.02613e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01316 ± 0.000100167 (W 0.000104835) | 0.010469 ± 0.000137078 (W 4.49477e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.10638 ± 0.00774979 (W 0.00411435) | 17.0269 ± 0.350831 (W 0.0247069) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.84889 ± 0.0415513 (W 0.0121877) | 16.6302 ± 0.112217 (W 0.0186622) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.066418 ± 0.000513907 (W 0.000416907) | 0.056798 ± 0.00018037 (W 0.000298798) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077607 ± 0.000133418 (W 0.000291987) | 0.060288 ± 7.23418e-05 (W 0.000161493) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.166624 ± 0.000647377 (W 0.000658509) | 0.170324 ± 0.000518093 (W 0.000854617) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.227832 ± 0.00110066 (W 0.00184083) | 0.175464 ± 0.000351834 (W 0.000409251) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.106466 ± 0.000801443 (W 0.000366921) | 0.245763 ± 0.00188444 (W 0.0013264) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.134995 ± 0.000823201 (W 0.000568747) | 0.165075 ± 0.00157992 (W 0.00125878) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.410237 ± 0.00127787 (W 0.00180329) | 2.10926 ± 0.0193654 (W 0.0153075) | - | 🔵 colmat 5.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.506004 ± 0.00203924 (W 0.00116507) | 0.910932 ± 0.188791 (W 0.00933521) | - | 🔵 colmat 1.80× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.009449 ± 1.70392e-05 (W 2.98714e-05) | 0.0081 ± 0.000124688 (W 0.000180694) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01189 ± 8.02932e-05 (W 3.55696e-05) | 0.00863 ± 2.02567e-05 (W 5.48015e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.4991 ± 0.0125924 (W 0.00332195) | 7.73568 ± 0.177687 (W 0.0760328) | - | 🔵 colmat 5.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.24969 ± 0.00892978 (W 0.00463328) | 4.347 ± 0.424208 (W 0.0202796) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.032989 ± 0.000146401 (W 0.000220323) | 0.033319 ± 0.000372335 (W 0.000395765) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040399 ± 0.000219393 (W 0.000127613) | 0.032459 ± 1.95021e-05 (W 0.000121778) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.069558 ± 0.0004389 (W 0.000562521) | 0.083828 ± 0.000702223 (W 0.000758174) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.078927 ± 0.000144431 (W 0.00022) | 0.080908 ± 0.000452924 (W 0.0011989) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039919 ± 0.000200899 (W 0.000244453) | 0.064757 ± 0.000551525 (W 0.000994094) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044798 ± 0.000439811 (W 0.000330869) | 0.069958 ± 0.000323316 (W 0.00081211) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.127026 ± 0.000718424 (W 0.000663988) | 0.28862 ± 0.00208095 (W 0.00650914) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222413 ± 0.00231733 (W 0.00120948) | 0.310249 ± 0.001642 (W 0.00646292) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00334 ± 3.55012e-05 (W 2.37318e-05) | 0.00366 ± 1.52753e-05 (W 4.03733e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004299 ± 1.48436e-05 (W 5.83541e-05) | 0.00446 ± 2.88675e-05 (W 7.05422e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.456734 ± 0.00131958 (W 0.00152353) | 1.21813 ± 0.0210589 (W 0.0834196) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.853983 ± 0.00245286 (W 0.00362988) | 1.30163 ± 0.0348021 (W 0.0546127) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.011549 ± 1e-05 (W 5.22044e-05) | 0.01423 ± 0.000195533 (W 0.00016168) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013179 ± 2.91605e-05 (W 0.000131842) | 0.016579 ± 0.000236341 (W 0.00022192) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023979 ± 0.000177858 (W 0.000147557) | 0.035639 ± 0.000167432 (W 0.000473392) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026609 ± 0.000108721 (W 0.00016411) | 0.038869 ± 9.71253e-05 (W 0.000371275) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137575 ± 0.00223475 (W 0.000771282) | 0.121533 ± 0.000271139 (W 0.000236485) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.141765 ± 0.000285132 (W 0.000704891) | 0.126556 ± 0.000322168 (W 0.000734493) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.552693 ± 0.00667962 (W 0.00217662) | 0.814572 ± 0.00524759 (W 0.00541004) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.624962 ± 0.00588684 (W 0.00177896) | 0.774723 ± 0.00168042 (W 0.00397059) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00638 ± 3.05505e-05 (W 3.07766e-05) | 0.005489 ± 3.5171e-05 (W 3.36779e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007319 ± 1.70392e-05 (W 8.32724e-05) | 0.00639 ± 9.07377e-05 (W 4.92768e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.84755 ± 0.0148232 (W 0.00362486) | 5.54452 ± 0.0393795 (W 0.0117128) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.15142 ± 0.00556534 (W 0.00541381) | 5.39432 ± 0.0341971 (W 0.00556559) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.023918 ± 1.59478e-05 (W 9.60635e-05) | 0.022639 ± 9.53939e-05 (W 3.72048e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025599 ± 0.0001105 (W 0.000112916) | 0.024319 ± 2.74044e-05 (W 9.12973e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059488 ± 9.33881e-05 (W 0.000890972) | 0.057368 ± 0.000192511 (W 0.000120334) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061458 ± 0.000255189 (W 0.000151592) | 0.058677 ± 0.000429182 (W 0.000100598) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040618 ± 0.00057342 (W 0.000388537) | 0.061348 ± 0.000581585 (W 0.00114103) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045439 ± 0.000267291 (W 0.000367437) | 0.067828 ± 0.000687329 (W 0.000504833) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.129006 ± 0.00049211 (W 0.000938513) | 0.274071 ± 0.00174214 (W 0.0100293) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.219863 ± 0.00172571 (W 0.00159872) | 0.291381 ± 0.00267388 (W 0.00465255) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00429 ± 2.51661e-05 (W 3.43511e-05) | 0.00398 ± 2.08167e-05 (W 2.77489e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005279 ± 4.10731e-05 (W 4.46565e-05) | 0.005049 ± 0.000135044 (W 0.000117772) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.422354 ± 0.00134499 (W 0.00145634) | 1.12637 ± 0.0128926 (W 0.0574932) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.840349 ± 0.00566052 (W 0.00990082) | 1.24166 ± 0.0166582 (W 0.0714679) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01216 ± 1.58219e-05 (W 6.09934e-05) | 0.014669 ± 0.000123654 (W 0.000176865) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01373 ± 5.05008e-05 (W 0.000116886) | 0.017019 ± 0.000104548 (W 0.000240716) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024759 ± 0.000150111 (W 0.000163903) | 0.033619 ± 0.000222029 (W 0.000378616) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027859 ± 0.000199826 (W 0.000153525) | 0.037599 ± 0.000309823 (W 0.000434684) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.057088 ± 0.00150877 (W 0.0013235) | 0.114736 ± 0.00118331 (W 0.000746378) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.060378 ± 0.000640234 (W 0.000386225) | 0.075017 ± 0.000475917 (W 0.000541327) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.153515 ± 0.000401684 (W 0.000908247) | 0.962707 ± 0.00968891 (W 0.00786793) | - | 🔵 colmat 6.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.287811 ± 0.00261708 (W 0.00166423) | 0.370179 ± 0.0022775 (W 0.00338937) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.004269 ± 6.05558e-05 (W 2.5499e-05) | 0.00509 ± 2.47049e-05 (W 3.60555e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00559 ± 1.52753e-05 (W 6.98942e-05) | 0.00482 ± 2.04206e-05 (W 0.000166217) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.533321 ± 0.00272651 (W 0.00160102) | 4.80953 ± 0.00997041 (W 0.0726595) | - | 🔵 colmat 9.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13296 ± 0.00578397 (W 0.00338773) | 2.15923 ± 0.0717567 (W 0.0605251) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.01318 ± 9.50438e-05 (W 5.97352e-05) | 0.023479 ± 7.42765e-05 (W 0.00013564) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01721 ± 0.000188725 (W 9.38312e-05) | 0.01731 ± 0.000112694 (W 0.00016927) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.036019 ± 0.000492443 (W 0.000698835) | 0.058718 ± 0.000219317 (W 0.000281549) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036329 ± 0.000205695 (W 0.000298865) | 0.041219 ± 0.000432771 (W 0.000443095) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134536 ± 0.00125575 (W 0.00107561) | 0.123332 ± 0.00112658 (W 0.000644921) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.160835 ± 0.000945 (W 0.000321478) | 0.132411 ± 0.000234005 (W 0.00065287) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.58155 ± 0.00510729 (W 0.00228372) | 0.867937 ± 0.00111307 (W 0.00758683) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.689086 ± 0.00475563 (W 0.00213338) | 0.846778 ± 0.00291082 (W 0.00990263) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00687 ± 2.88675e-05 (W 1.54337e-05) | 0.00551 ± 5.68624e-05 (W 2.68738e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008549 ± 2.13776e-05 (W 4.85417e-05) | 0.006639 ± 6.97878e-05 (W 6.0682e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.85429 ± 0.0076429 (W 0.00646639) | 6.50896 ± 0.00947402 (W 0.011775) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.43516 ± 0.016487 (W 0.00634147) | 6.08442 ± 0.0357971 (W 0.0157331) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.025849 ± 0.000660076 (W 3.30787e-05) | 0.022839 ± 0.000210317 (W 3.68402e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030049 ± 0.00020618 (W 5.8585e-05) | 0.025659 ± 0.000474627 (W 0.000204138) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.063286 ± 0.000562851 (W 0.000116941) | 0.057609 ± 0.000561384 (W 0.000952507) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071277 ± 0.000270039 (W 0.000129982) | 0.060476 ± 0.000117649 (W 0.000131339) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046528 ± 0.000214533 (W 0.000688753) | 0.107757 ± 0.00104198 (W 0.000941042) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062828 ± 0.000297423 (W 0.000599141) | 0.073878 ± 0.00024752 (W 0.000806037) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.150446 ± 0.000853556 (W 0.000573753) | 0.711027 ± 0.0116731 (W 0.00913058) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.209453 ± 0.000352796 (W 0.00125141) | 0.361488 ± 0.000990667 (W 0.00612752) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00492 ± 2.51661e-05 (W 3.27109e-05) | 0.005599 ± 0.00012766 (W 3.25146e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00658 ± 2.64575e-05 (W 2.66889e-05) | 0.00551 ± 2.02567e-05 (W 0.000164968) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.518114 ± 0.00267047 (W 0.00189464) | 3.92545 ± 0.0764481 (W 0.070871) | - | 🔵 colmat 7.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.767126 ± 0.00109442 (W 0.00252915) | 1.88848 ± 0.163147 (W 0.0637837) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.01298 ± 5.50757e-05 (W 6.99664e-05) | 0.02417 ± 0.000301597 (W 8.40851e-05) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018359 ± 5.7735e-06 (W 0.000144555) | 0.01788 ± 0.000140962 (W 0.000226009) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029 ± 0.000444741 (W 0.000447906) | 0.056248 ± 0.000235842 (W 0.000316024) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037739 ± 0.000199853 (W 0.000195216) | 0.039539 ± 0.000473737 (W 0.00046057) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074497 ± 0.000165581 (W 0.000553224) | 0.094207 ± 0.00039128 (W 0.000550772) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.082518 ± 0.000231294 (W 0.000396799) | 0.105107 ± 0.000162891 (W 0.000403286) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.267512 ± 0.00159871 (W 0.00146762) | 0.428357 ± 0.00277587 (W 0.0176942) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.460585 ± 0.00286207 (W 0.00127639) | 0.487425 ± 0.00402247 (W 0.0135688) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.006259 ± 8.19776e-05 (W 0.000102846) | 0.00539 ± 2e-05 (W 2.53417e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00729 ± 5.85947e-05 (W 9.89758e-05) | 0.00637 ± 2.5632e-05 (W 7.27063e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.01343 ± 0.00069147 (W 0.000975848) | 1.81078 ± 0.0171634 (W 0.0431885) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.81111 ± 0.00999379 (W 0.00260857) | 1.91731 ± 0.0411539 (W 0.0497122) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.021779 ± 0.000215523 (W 0.000193608) | 0.022119 ± 0.0001245 (W 0.000120894) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.024228 ± 7.06706e-05 (W 0.000176489) | 0.025249 ± 0.000398719 (W 0.000151806) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.045019 ± 0.000306888 (W 0.00052237) | 0.051509 ± 0.00017091 (W 0.000413994) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.049048 ± 0.000104882 (W 0.000350634) | 0.062329 ± 0.000260078 (W 0.0014125) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.212954 ± 0.00387314 (W 0.00111386) | 0.232613 ± 0.00033226 (W 0.00115328) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.239183 ± 0.000557835 (W 0.00125113) | 0.235693 ± 0.000753058 (W 0.00129131) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.755217 ± 0.0121522 (W 0.00129179) | 2.06615 ± 0.00622685 (W 0.0131389) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.923751 ± 0.00397675 (W 0.00227564) | 2.05737 ± 0.00996223 (W 0.00349166) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00831 ± 2.47049e-05 (W 1.79499e-05) | 0.00705 ± 6.87047e-05 (W 5.36395e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00943 ± 5.7735e-07 (W 4.09671e-05) | 0.00811 ± 2.13776e-05 (W 5.42697e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.7129 ± 0.00515682 (W 0.00484351) | 10.4443 ± 0.0905414 (W 0.0156787) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.45218 ± 0.00536064 (W 0.00639201) | 10.2811 ± 0.110334 (W 0.0144568) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037659 ± 6.05558e-05 (W 0.000845411) | 0.034789 ± 9.07377e-05 (W 4.65833e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040279 ± 0.0001861 (W 5.59035e-05) | 0.036939 ± 6.35085e-05 (W 7.53658e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.119256 ± 0.00135115 (W 0.000402555) | 0.100577 ± 0.000242693 (W 0.000104785) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.129326 ± 0.00111234 (W 0.000653812) | 0.107477 ± 0.000255016 (W 0.00147508) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.076558 ± 8.13654e-05 (W 0.000320801) | 0.094567 ± 0.000145029 (W 0.000652208) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.082898 ± 0.000763483 (W 0.000364537) | 0.102877 ± 0.000243379 (W 0.000277254) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.250982 ± 0.0010053 (W 0.00133272) | 0.387218 ± 0.016329 (W 0.0143879) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.286581 ± 0.000235139 (W 0.00105637) | 0.425867 ± 0.0141655 (W 0.0180562) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00714 ± 1.21244e-05 (W 7.44728e-05) | 0.00601 ± 3.60555e-05 (W 3.12282e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00812 ± 2.08167e-05 (W 8.29892e-05) | 0.00701 ± 2.91605e-05 (W 4.86025e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.920392 ± 0.00280654 (W 0.00289863) | 1.56167 ± 0.0313679 (W 0.0550816) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.76574 ± 0.0106576 (W 0.00417453) | 1.73254 ± 0.022166 (W 0.0489218) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.023099 ± 7.95005e-05 (W 0.000158966) | 0.023159 ± 0.000150766 (W 0.000170966) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025659 ± 7.0713e-05 (W 0.000115274) | 0.026019 ± 0.000141905 (W 0.000178878) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045349 ± 0.00010208 (W 0.000224965) | 0.051058 ± 0.000130001 (W 0.000246175) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057028 ± 0.00159352 (W 0.00146827) | 0.062208 ± 0.000124231 (W 0.00151232) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.101696 ± 0.000220402 (W 0.0012402) | 0.196174 ± 0.00132508 (W 0.00134405) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099347 ± 0.000190088 (W 0.000410062) | 0.119266 ± 0.000379908 (W 0.000472693) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.305301 ± 0.00198668 (W 0.0018384) | 1.52605 ± 0.0158101 (W 0.0248174) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.528483 ± 0.00148121 (W 0.0012816) | 0.568713 ± 0.016637 (W 0.014876) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00722 ± 6.65833e-05 (W 5.795e-05) | 0.00676 ± 3.4641e-05 (W 2.70037e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00862 ± 5.02693e-05 (W 0.000101159) | 0.00644 ± 4.72582e-05 (W 7.31929e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.13325 ± 0.00149672 (W 0.00266679) | 8.44444 ± 0.0341097 (W 0.102646) | - | 🔵 colmat 7.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.1274 ± 0.00750229 (W 0.0055547) | 3.90596 ± 0.00523601 (W 0.0265667) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.028749 ± 0.000170978 (W 0.000423828) | 0.030528 ± 0.000262863 (W 0.000143004) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028899 ± 8.44808e-05 (W 0.000217647) | 0.02579 ± 0.000155019 (W 0.000145014) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062098 ± 0.000400375 (W 0.000801205) | 0.073747 ± 0.00031749 (W 0.000668122) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.059348 ± 0.000308275 (W 0.000245418) | 0.063908 ± 0.000211975 (W 0.00160142) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.201384 ± 0.00113565 (W 0.00191352) | 0.233362 ± 0.000703939 (W 0.00189071) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.256722 ± 0.00154901 (W 0.00165993) | 0.251592 ± 0.000604759 (W 0.00149381) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.785445 ± 0.00444247 (W 0.00274026) | 2.24431 ± 0.0085246 (W 0.00773929) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.997119 ± 0.000738986 (W 0.0021428) | 2.16588 ± 0.00853565 (W 0.0043801) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.008259 ± 2.08167e-05 (W 3.86432e-05) | 0.00707 ± 6.1101e-05 (W 4.1919e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01077 ± 0.000100167 (W 6.77584e-05) | 0.00834 ± 7.0946e-05 (W 7.16401e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.74398 ± 0.00189143 (W 0.00564123) | 12.1273 ± 0.0758601 (W 0.031236) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.76511 ± 0.0142163 (W 0.010894) | 12.3097 ± 0.0600349 (W 0.0156585) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037189 ± 0.000153948 (W 4.9972e-05) | 0.034689 ± 4.6188e-05 (W 0.000698715) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045069 ± 0.000140358 (W 0.000132062) | 0.037629 ± 6.65833e-05 (W 9.85901e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.115066 ± 0.000201743 (W 0.00084003) | 0.100747 ± 0.000137961 (W 7.21263e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.138536 ± 0.0016541 (W 0.00161228) | 0.108467 ± 0.000379474 (W 0.00150513) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.085817 ± 0.000526261 (W 0.000663874) | 0.157825 ± 0.000445309 (W 0.00061589) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.099877 ± 0.000518489 (W 0.000268235) | 0.118426 ± 0.000548298 (W 0.000478477) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.287141 ± 0.000780342 (W 0.00096113) | 1.15048 ± 0.00794105 (W 0.020315) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.355299 ± 0.000547753 (W 0.00147049) | 0.515833 ± 0.00328516 (W 0.0163544) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00788 ± 6.7159e-05 (W 0.000165467) | 0.00736 ± 2.64575e-05 (W 3.34694e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009539 ± 4.2194e-05 (W 0.00010996) | 0.007309 ± 8.69502e-05 (W 0.000120334) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.0249 ± 0.00153279 (W 0.00277835) | 6.93402 ± 0.385103 (W 0.0525322) | - | 🔵 colmat 6.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.38218 ± 0.00525393 (W 0.00455309) | 3.71489 ± 0.024111 (W 0.0366849) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.027739 ± 0.000321326 (W 0.000511109) | 0.031699 ± 0.000155242 (W 0.000175442) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030679 ± 9.64365e-05 (W 0.000112916) | 0.027049 ± 0.000225411 (W 0.000134265) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.055038 ± 0.000173877 (W 0.000599138) | 0.072538 ± 0.000393188 (W 0.0002027) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067868 ± 0.000225019 (W 0.00164607) | 0.063278 ± 0.000498247 (W 0.000419905) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridsq-8t-r2-j10281 --job-id 10281 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T024108Z-p378.1-516-before-gridsq-8t-r2-j10281/`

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
  - 8T: min 2000000 kHz, mean 2928540.932 kHz, median 2968041.0 kHz; max 43.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2388 sample(s))  **WARNING: run0-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (221 sample(s) across 3 cell(s); recorded; run kept).**
</details>

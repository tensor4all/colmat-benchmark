# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T03:44:08.619786Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.02%, worst 814.43% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 36 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.46%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.110817 ± 0.000439659 (W 0.000626733) | 0.212973 ± 0.00122634 (W 0.00181795) | 0.105327 ± 0.00126271 (W 0.00127678) | 🔵 colmat 1.92× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129086 ± 0.00054111 (W 0.000395828) | 0.232332 ± 0.000353394 (W 0.00193366) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.885073 ± 0.00142085 (W 0.00313677) | 1.70741 ± 0.0309641 (W 0.0606817) | 4.62537 ± 0.00839548 (W 0.00329717) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 5.23× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.16113 ± 0.00380516 (W 0.00448311) | 1.84155 ± 0.0151569 (W 0.0302387) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.49383 ± 0.00569617 (W 0.00299316) | 3.486 ± 0.0866276 (W 0.0154796) | 1.90427 ± 0.0177802 (W 0.00367288) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.78967 ± 0.0107242 (W 0.00384844) | 3.6539 ± 0.00785748 (W 0.00708679) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.038898 ± 0.000170471 (W 0.000296888) | 0.069898 ± 0.000329495 (W 0.00371545) | 0.256152 ± 0.00210231 (W 0.00176671) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 6.59× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.055978 ± 0.000620027 (W 0.00014083) | 0.089308 ± 0.000681826 (W 0.00127747) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.270712 ± 0.00154455 (W 0.00132236) | 0.524884 ± 0.00116165 (W 0.00138123) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.291461 ± 0.000891123 (W 0.00203223) | 0.487135 ± 0.00102948 (W 0.00143117) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.11967 ± 0.0357618 (W 0.00543464) | 18.2751 ± 0.100988 (W 0.0328812) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.81031 ± 0.0438735 (W 0.00890293) | 17.2311 ± 0.0884069 (W 0.0226932) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.33254 ± 0.0145616 (W 0.0098551) | 6.93301 ± 0.0421633 (W 0.0142595) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.20114 ± 0.0303385 (W 0.0105924) | 6.78991 ± 0.0304116 (W 0.00796135) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31061 ± 0.000720625 (W 0.00168181) | 0.723028 ± 0.00311482 (W 0.00360854) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31249 ± 0.000179723 (W 0.00144072) | 0.682599 ± 0.00121643 (W 0.00188567) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.156815 ± 0.000432088 (W 0.00129888) | 0.62165 ± 0.0111532 (W 0.00709932) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.181574 ± 0.00117023 (W 0.00109545) | 0.285021 ± 0.00282196 (W 0.00233213) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.03184 ± 0.0324671 (W 0.00485005) | 19.3254 ± 5.30794 (W 0.212283) | - | 🔵 colmat 18.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.18971 ± 0.161287 (W 0.0416579) | 8.40366 ± 1.1758 (W 0.0636805) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.86335 ± 0.00755477 (W 0.00404896) | 22.0179 ± 0.150839 (W 0.0501182) | - | 🔵 colmat 11.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.90677 ± 0.0216783 (W 0.0157949) | 7.71893 ± 0.0400595 (W 0.0359701) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.062468 ± 0.000450814 (W 0.000942035) | 0.63677 ± 0.00279866 (W 0.0093508) | - | 🔵 colmat 10.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.117437 ± 0.0013829 (W 0.00118708) | 0.247483 ± 0.0149476 (W 0.00794511) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.30872 ± 0.00148819 (W 0.000975356) | 0.793935 ± 0.00422985 (W 0.00301985) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.341259 ± 0.00087327 (W 0.00170031) | 0.543513 ± 0.00115855 (W 0.00274041) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.84449 ± 0.00781149 (W 0.0119179) | 11.0119 ± 2.47392 (W 0.0332783) | - | 🔵 colmat 2.27× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.88122 ± 0.0656165 (W 0.0552147) | 28.6379 ± 57.1607 (W 0.711979) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.68512 ± 0.00836641 (W 0.0123286) | 27.3423 ± 0.0347903 (W 0.0299917) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.47673 ± 0.108801 (W 0.0228767) | 10.8236 ± 0.0603034 (W 0.0156477) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.239153 ± 0.000881892 (W 0.00134522) | 0.510994 ± 0.00182927 (W 0.00283961) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.365779 ± 0.00382608 (W 0.00126427) | 0.825535 ± 0.00163224 (W 0.00253235) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.278742 ± 0.000818271 (W 0.00101786) | 0.345079 ± 0.00244656 (W 0.00208043) | 0.256412 ± 0.00179862 (W 0.00139491) | 🔵 colmat 1.24× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.32044 ± 0.000606218 (W 0.00118487) | 0.380568 ± 0.00163686 (W 0.00497786) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.45964 ± 0.00966678 (W 0.00802647) | 4.41081 ± 0.0308626 (W 0.241507) | 10.6243 ± 0.0389053 (W 0.0186442) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 4.32× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 3.00845 ± 0.00533805 (W 0.00634602) | 4.707 ± 0.0342649 (W 0.209588) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.78024 ± 0.142274 (W 0.00819786) | 6.78909 ± 0.242461 (W 0.0248658) | 6.01713 ± 0.00921704 (W 0.0166006) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.36176 ± 0.108677 (W 0.00557865) | 6.97946 ± 0.0183236 (W 0.0166755) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.086937 ± 6.05007e-05 (W 0.000455059) | 0.126176 ± 0.00405184 (W 0.00771779) | 0.339089 ± 0.00231595 (W 0.00129253) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.90× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.120266 ± 0.000673523 (W 0.000224849) | 0.158175 ± 0.00141369 (W 0.00959594) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.421037 ± 0.00239107 (W 0.00175612) | 1.10583 ± 0.00669235 (W 0.00228952) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.467245 ± 0.00313108 (W 0.00224441) | 1.11167 ± 0.00972779 (W 0.0021189) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 11.033 ± 0.545373 (W 0.0213869) | 32.1543 ± 0.113567 (W 0.0517949) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 11.2718 ± 0.43356 (W 0.0168322) | 30.8353 ± 0.0470133 (W 0.0766089) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.0703 ± 0.0216102 (W 0.010969) | 13.0627 ± 2.09548 (W 0.0205583) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3861 ± 0.0291863 (W 0.0195676) | 13.3679 ± 0.606127 (W 0.0331626) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.354528 ± 0.00883339 (W 0.00175135) | 1.48483 ± 0.114405 (W 0.00462337) | - | 🔵 colmat 4.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.381488 ± 0.00513438 (W 0.00188392) | 1.45754 ± 0.09739 (W 0.00805291) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32848 ± 0.00142806 (W 0.000753576) | 0.874603 ± 0.00933329 (W 0.010355) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.377779 ± 0.00372475 (W 0.00108882) | 0.441706 ± 0.00564005 (W 0.00229476) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.67603 ± 0.264131 (W 0.00626027) | 22.365 ± 9.13947 (W 3.47005) | - | 🔵 colmat 8.36× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.75177 ± 0.0280718 (W 0.0498111) | 11.1314 ± 51.9479 (W 0.276695) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.02477 ± 0.0145339 (W 0.0172411) | 40.2434 ± 0.0636089 (W 1.66482) | - | 🔵 colmat 6.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 9.24217 ± 0.0560459 (W 0.0814952) | 16.3758 ± 2.49433 (W 0.029591) | - | 🔵 colmat 1.77× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.115666 ± 0.00347538 (W 0.000977522) | 0.679039 ± 0.0078285 (W 0.00876529) | - | 🔵 colmat 5.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.182984 ± 0.00362577 (W 0.00061738) | 0.269102 ± 0.00154776 (W 0.00241539) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.481025 ± 0.00513255 (W 0.00243732) | 1.83701 ± 0.00985942 (W 0.0145384) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.525073 ± 0.00526353 (W 0.00231386) | 1.18655 ± 0.0156786 (W 0.00216038) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.0243 ± 0.0209883 (W 0.015232) | 12.8743 ± 0.0502605 (W 0.0186003) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.5406 ± 0.504218 (W 0.0980927) | 52.4125 ± 75.4544 (W 1.41954) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 12.0907 ± 0.0590169 (W 0.0307914) | 46.6993 ± 0.385028 (W 0.318264) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.1341 ± 0.0762907 (W 0.0313756) | 26.2541 ± 4.21237 (W 0.0992629) | - | 🔵 colmat 1.86× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.357789 ± 0.0019829 (W 0.00138157) | 1.0713 ± 0.00285244 (W 0.00137492) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.441774 ± 0.0021885 (W 0.00208795) | 1.66754 ± 0.0625929 (W 0.00799829) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086987 ± 0.000864916 (W 0.00113957) | 0.156895 ± 0.000405582 (W 0.00157046) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095497 ± 0.000266896 (W 0.000435408) | 0.165505 ± 0.00111529 (W 0.000635394) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.585061 ± 0.00167189 (W 0.00161261) | 1.0992 ± 0.00708456 (W 0.036935) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.692218 ± 0.00823564 (W 0.00328854) | 1.25817 ± 0.0175124 (W 0.0454268) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.1285 ± 0.000736224 (W 0.00297809) | 2.36388 ± 0.00880402 (W 0.0092152) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28831 ± 0.00263761 (W 0.00349492) | 2.5242 ± 0.00366947 (W 0.0142827) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034789 ± 0.000150111 (W 0.000325183) | 0.063078 ± 0.000472899 (W 0.00280226) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043779 ± 0.000372424 (W 0.000414817) | 0.071608 ± 0.000400712 (W 0.00290329) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.225323 ± 0.00894832 (W 0.00183285) | 0.31845 ± 0.000143643 (W 0.00146211) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.218993 ± 0.00942236 (W 0.00159431) | 0.30237 ± 0.000571215 (W 0.00132034) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1` | 3.09934 ± 0.0535935 (W 0.00702531) | 10.1237 ± 0.0220407 (W 0.017753) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.94712 ± 0.0419302 (W 0.00572063) | 9.82542 ± 0.0318755 (W 0.0398396) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.42604 ± 0.00693506 (W 0.0712184) | 4.69687 ± 0.00434065 (W 0.00550686) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.40356 ± 0.0153297 (W 0.0803587) | 4.6506 ± 0.0920428 (W 0.00589935) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.30547 ± 0.00164065 (W 0.0014254) | 0.550343 ± 0.000691503 (W 0.00424303) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30216 ± 0.00118731 (W 0.000990344) | 0.541483 ± 0.00799603 (W 0.00523603) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.127516 ± 0.000744849 (W 0.00083006) | 0.547732 ± 0.00151379 (W 0.00841401) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160305 ± 1.1547e-05 (W 0.00108829) | 0.201203 ± 0.00466054 (W 0.00417784) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.651719 ± 0.00671172 (W 0.00551227) | 12.8758 ± 0.420828 (W 2.05131) | - | 🔵 colmat 19.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.93554 ± 0.00998518 (W 0.0422541) | 6.27058 ± 0.228048 (W 0.0361431) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.47576 ± 0.000998385 (W 0.0120142) | 15.909 ± 0.0995738 (W 0.0292972) | - | 🔵 colmat 10.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.60093 ± 0.0234618 (W 0.0458607) | 4.72856 ± 0.023448 (W 0.0298504) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.044219 ± 0.000476404 (W 0.000477651) | 0.62933 ± 0.00086756 (W 0.00526283) | - | 🔵 colmat 14.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110807 ± 0.000456122 (W 0.000772929) | 0.210712 ± 0.001035 (W 0.00534078) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.256652 ± 0.00139228 (W 0.00251776) | 0.600892 ± 0.00199881 (W 0.00313127) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.282921 ± 0.00136177 (W 0.00149762) | 0.340449 ± 0.00487972 (W 0.00305638) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 2.96028 ± 0.00948542 (W 0.0083589) | 4.6959 ± 0.00650372 (W 0.0107419) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.14954 ± 0.0221108 (W 0.260698) | 14.9608 ± 0.111124 (W 0.0599057) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.76048 ± 0.0250343 (W 0.0543667) | 16.7695 ± 0.1111 (W 0.0325524) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.67932 ± 0.0153382 (W 0.0796255) | 6.95708 ± 0.209626 (W 0.0380338) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.181514 ± 0.000156526 (W 0.000681583) | 0.3032 ± 0.000640104 (W 0.00181966) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.368658 ± 0.00121069 (W 0.00115598) | 0.694188 ± 0.00213871 (W 0.00562117) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.221323 ± 0.00105676 (W 0.00154537) | 0.244073 ± 0.000238517 (W 0.0010684) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.240113 ± 0.00145661 (W 0.00134494) | 0.261852 ± 0.00115725 (W 0.00155826) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.45157 ± 0.00290554 (W 0.00178566) | 2.00618 ± 0.0109136 (W 0.0752845) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.7269 ± 0.00501129 (W 0.0031382) | 2.32295 ± 0.0339018 (W 0.0573867) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.4837 ± 0.0113107 (W 0.0102701) | 4.0452 ± 0.00726611 (W 0.00598795) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.78119 ± 0.00556125 (W 0.00694435) | 4.43732 ± 0.0866682 (W 0.00865053) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.060748 ± 0.00010504 (W 0.000335664) | 0.096337 ± 0.00902276 (W 0.00762789) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.078187 ± 0.000491508 (W 0.000220359) | 0.116146 ± 0.00136833 (W 0.00778904) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.340329 ± 0.00118568 (W 0.00198306) | 0.607401 ± 0.00229635 (W 0.00421858) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.363319 ± 0.000373229 (W 0.00174214) | 0.612641 ± 0.00116978 (W 0.00174231) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.72463 ± 0.03902 (W 0.0256148) | 18.9127 ± 0.0474202 (W 0.135651) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.57636 ± 0.0537332 (W 0.00891869) | 18.3179 ± 0.0314694 (W 0.0357499) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.71502 ± 0.00979263 (W 0.00815071) | 7.82425 ± 0.00527704 (W 0.00962978) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.86868 ± 0.0259346 (W 0.0111166) | 7.9009 ± 0.0164969 (W 0.0187354) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32526 ± 0.0631788 (W 0.00103888) | 0.804504 ± 0.000775423 (W 0.00143058) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.33055 ± 0.00166825 (W 0.00166142) | 0.796564 ± 0.0033926 (W 0.00198793) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.268701 ± 0.00215045 (W 0.00114276) | 0.63505 ± 0.0020092 (W 0.00361966) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31248 ± 0.00121371 (W 0.00071648) | 0.3203 ± 0.00111132 (W 0.00175789) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.58229 ± 0.0437671 (W 0.00499612) | 21.7681 ± 13.2444 (W 0.885418) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.27428 ± 0.043227 (W 0.0438522) | 11.0717 ± 7.69132 (W 0.0844552) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 3.99974 ± 0.00464415 (W 0.00514706) | 21.1025 ± 0.0229612 (W 0.0564222) | - | 🔵 colmat 5.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.38533 ± 0.0339068 (W 0.0102787) | 8.40963 ± 0.135874 (W 0.0170526) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.088037 ± 0.00169576 (W 0.00142866) | 0.692098 ± 0.00755347 (W 0.10372) | - | 🔵 colmat 7.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.155875 ± 0.000417652 (W 0.000372295) | 0.251652 ± 0.00441799 (W 0.00356125) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.395378 ± 0.00306586 (W 0.0022322) | 0.877053 ± 0.00270931 (W 0.00747455) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.445476 ± 0.00234085 (W 0.00232422) | 0.669879 ± 0.0064241 (W 0.00208944) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.31971 ± 0.0335846 (W 0.00686825) | 7.65817 ± 0.0215128 (W 0.0132622) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.21068 ± 0.105842 (W 0.0258864) | 25.1837 ± 1.5393 (W 2.33829) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 7.20341 ± 0.0187923 (W 0.0179681) | 27.8198 ± 0.150315 (W 0.0835137) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.42875 ± 0.0933709 (W 0.0438216) | 11.9012 ± 0.0126628 (W 0.0186128) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.254012 ± 0.000777775 (W 0.00143909) | 0.572682 ± 0.00118035 (W 0.00207021) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.404717 ± 0.00176621 (W 0.00151057) | 0.94799 ± 9.02053e-05 (W 0.00220069) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridrect-8t-r3-j10282 --job-id 10282 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T033816Z-p378.1-516-after-gridrect-8t-r3-j10282/`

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
  - 8T: min 2000000 kHz, mean 2932748.145 kHz, median 2970851.0 kHz; max 50 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1174 sample(s))  **WARNING: run0-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (91 sample(s) across 3 cell(s); recorded; run kept).**
</details>

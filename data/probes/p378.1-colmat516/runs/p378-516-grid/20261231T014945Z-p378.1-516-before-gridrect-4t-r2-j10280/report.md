# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T01:55:41.930370Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.08%, worst 162.53% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 47 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.44%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111137 ± 0.000406457 (W 0.000509234) | 0.212923 ± 0.000567433 (W 0.001439) | 0.109297 ± 0.00146131 (W 0.000923808) | 🔵 colmat 1.92× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128976 ± 0.000305014 (W 0.000571209) | 0.228933 ± 0.001125 (W 0.000975074) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.53789 ± 0.00288124 (W 0.00612746) | 2.87466 ± 0.231666 (W 0.337004) | 5.63942 ± 0.00189417 (W 0.00421496) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.75911 ± 0.00465798 (W 0.00506726) | 2.85182 ± 0.124881 (W 0.193048) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.02739 ± 0.03602 (W 0.00334411) | 3.65511 ± 0.00373222 (W 0.0101756) | 2.78117 ± 0.0355549 (W 0.00200051) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.19651 ± 0.0107287 (W 0.00875896) | 3.90921 ± 0.00158718 (W 0.00926843) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.058718 ± 0.00049521 (W 0.000264118) | 0.100897 ± 0.0172759 (W 0.0135206) | 0.272972 ± 0.00199472 (W 0.00119788) | 🔵 colmat 1.72× faster than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 4.65× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.072218 ± 0.00057709 (W 0.000361024) | 0.111107 ± 0.00674395 (W 0.0108851) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.275111 ± 0.000621396 (W 0.0013717) | 0.527472 ± 0.00564113 (W 0.00625898) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.286571 ± 0.00127648 (W 0.0021328) | 0.485775 ± 0.0014715 (W 0.00536189) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.60926 ± 0.0113075 (W 0.0215298) | 22.638 ± 0.0483625 (W 0.0458131) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.36605 ± 0.0302741 (W 0.00795803) | 20.763 ± 0.103006 (W 0.116454) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.77672 ± 0.0451187 (W 0.0362943) | 10.3721 ± 0.00993703 (W 0.0369045) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.24713 ± 0.0174704 (W 0.00883293) | 9.80668 ± 0.0479601 (W 0.0441614) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32295 ± 0.00207528 (W 0.00123331) | 0.721068 ± 0.000417023 (W 0.00267611) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.321149 ± 0.000811733 (W 0.000963172) | 0.682929 ± 0.00407585 (W 0.00151992) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.172405 ± 0.00189683 (W 0.00105937) | 0.594971 ± 0.00918917 (W 0.00399434) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.183715 ± 0.000645446 (W 0.00119609) | 0.282421 ± 0.00277615 (W 0.00213893) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.70861 ± 0.0921545 (W 0.00469614) | 36.2635 ± 7.55467 (W 6.61374) | - | 🔵 colmat 21.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.90277 ± 0.0293767 (W 0.0568486) | 8.98612 ± 0.451043 (W 0.383663) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.74575 ± 0.0239099 (W 0.00397872) | 22.2085 ± 0.164783 (W 0.0443179) | - | 🔵 colmat 8.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.41966 ± 0.0533821 (W 0.0335549) | 8.02826 ± 0.0359292 (W 0.0215188) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.076497 ± 0.000752443 (W 0.00196095) | 1.08708 ± 0.245504 (W 0.253987) | - | 🔵 colmat 14.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.131736 ± 3.78594e-05 (W 0.00026565) | 0.253352 ± 0.0151194 (W 0.0109362) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.34392 ± 0.00144724 (W 0.0023855) | 0.791003 ± 0.0018897 (W 0.0040795) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.34719 ± 0.000825581 (W 0.00166528) | 0.541823 ± 0.000528098 (W 0.00936231) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 8.33368 ± 0.0307506 (W 0.00916452) | 10.5172 ± 0.0351322 (W 0.00877587) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5572 ± 0.213694 (W 0.03917) | 31.1571 ± 27.9097 (W 0.0841108) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 9.50854 ± 0.0183888 (W 0.0171016) | 31.8684 ± 0.0831225 (W 0.0614004) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.63205 ± 0.0491808 (W 0.0392315) | 16.1901 ± 2.91328 (W 0.0573047) | - | 🔵 colmat 1.68× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.239702 ± 0.00197959 (W 0.00178883) | 0.507944 ± 0.0016773 (W 0.00211824) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.380187 ± 0.00389672 (W 0.00333931) | 0.823812 ± 0.00227028 (W 0.00333857) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.276471 ± 0.00252852 (W 0.00236448) | 0.365918 ± 0.00108986 (W 0.00271256) | 0.299181 ± 0.00304517 (W 0.00094153) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.316871 ± 0.00155676 (W 0.00137948) | 0.400547 ± 0.002319 (W 0.00255137) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.5077 ± 0.0172281 (W 0.0159938) | 7.77598 ± 0.479464 (W 0.776952) | 13.41 ± 0.00979053 (W 0.0121027) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.0407 ± 0.0211179 (W 0.0127609) | 7.95052 ± 0.434467 (W 0.789369) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.26602 ± 0.0202399 (W 0.0132805) | 7.93055 ± 0.0597454 (W 0.0194542) | 9.57554 ± 0.0744887 (W 0.00599186) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 6.83393 ± 0.0253909 (W 0.0154279) | 8.45512 ± 0.015484 (W 0.0111835) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.136636 ± 0.0001795 (W 0.000215036) | 0.185414 ± 0.0231266 (W 0.0277802) | 0.394198 ± 0.00167648 (W 0.00112723) | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.94 of the difference) | 🔵 colmat 2.89× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.165395 ± 0.000326037 (W 0.000555762) | 0.218343 ± 0.0221596 (W 0.0283172) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.489805 ± 0.00558375 (W 0.00250598) | 1.11874 ± 0.00207973 (W 0.00182303) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.524672 ± 0.000957142 (W 0.0016619) | 1.11959 ± 0.00196769 (W 0.00220251) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 21.1618 ± 0.173227 (W 0.0251687) | 41.8678 ± 0.4374 (W 0.0454804) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 19.9484 ± 0.135197 (W 0.0208197) | 39.2911 ± 0.197213 (W 0.154794) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.1007 ± 0.0489073 (W 0.0503077) | 21.1196 ± 0.0411692 (W 0.0468025) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.8814 ± 0.0212932 (W 0.026249) | 20.8067 ± 0.177071 (W 0.0437515) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.441307 ± 0.00874375 (W 0.00180616) | 1.53141 ± 0.0213078 (W 0.00596931) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.452336 ± 0.00425573 (W 0.000984962) | 1.48366 ± 0.0183713 (W 0.00826121) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.344658 ± 0.000429849 (W 0.00139512) | 0.864893 ± 0.0114059 (W 0.00714891) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.380647 ± 0.000187981 (W 0.0024608) | 0.465836 ± 0.00173931 (W 0.00187271) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.68946 ± 0.0675894 (W 0.0193059) | 40.3124 ± 11.257 (W 8.40941) | - | 🔵 colmat 8.60× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.08108 ± 0.0396039 (W 0.0426979) | 13.7366 ± 0.722044 (W 0.119905) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 8.8059 ± 0.10791 (W 0.0432598) | 41.1503 ± 0.0524474 (W 0.140901) | - | 🔵 colmat 4.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.0498 ± 0.257942 (W 0.150871) | 17.3773 ± 0.0522743 (W 0.0264998) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.164094 ± 0.00038723 (W 0.00108965) | 0.784804 ± 0.249012 (W 0.231113) | - | 🔵 colmat 4.78× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.241582 ± 0.000249981 (W 0.00129957) | 0.301019 ± 0.0151153 (W 0.0340491) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.564701 ± 9.942e-05 (W 0.00121189) | 1.73612 ± 0.0460818 (W 0.0176042) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.603131 ± 0.00390638 (W 0.00318705) | 1.19843 ± 0.00859215 (W 0.00121695) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 18.0531 ± 0.00595281 (W 0.0229636) | 21.0178 ± 0.493894 (W 0.0521452) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 22.9661 ± 0.261399 (W 0.036387) | 76.6532 ± 20.7647 (W 0.160699) | - | 🔵 colmat 3.34× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 21.0108 ± 0.167441 (W 0.0276228) | 56.5051 ± 0.232594 (W 0.052088) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.6324 ± 0.0948847 (W 0.0384686) | 34.0712 ± 0.0666614 (W 0.0491908) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.417437 ± 0.0017184 (W 0.00222779) | 1.0617 ± 0.00329028 (W 0.00192396) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.531913 ± 0.00356061 (W 0.00300449) | 1.64104 ± 0.802713 (W 0.00889519) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085828 ± 7.22519e-05 (W 0.000725203) | 0.156595 ± 0.000592537 (W 0.000876244) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095147 ± 0.000897459 (W 0.000784678) | 0.163755 ± 0.00115678 (W 0.00136665) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.02913 ± 0.00318914 (W 0.00293466) | 1.62497 ± 0.00835432 (W 0.0932242) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.14444 ± 0.00141737 (W 0.00455864) | 1.77583 ± 0.0890243 (W 0.126111) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.38594 ± 0.0364129 (W 0.00587472) | 2.52824 ± 0.00438559 (W 0.00936693) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.54674 ± 0.00469 (W 0.00548115) | 2.66725 ± 0.0083711 (W 0.0124978) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050538 ± 0.000431104 (W 0.000430027) | 0.077888 ± 0.00472124 (W 0.0106192) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057389 ± 0.000293854 (W 0.000172398) | 0.083508 ± 0.000940989 (W 0.0126776) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.208524 ± 0.00178364 (W 0.00320823) | 0.31704 ± 0.000559169 (W 0.00114616) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.214103 ± 0.000997327 (W 0.00157433) | 0.299421 ± 0.000716792 (W 0.00164045) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.41668 ± 0.078966 (W 0.00747774) | 12.4859 ± 0.158126 (W 0.0454637) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.01466 ± 0.0108795 (W 0.00557384) | 11.7131 ± 0.0649077 (W 0.0184494) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.94246 ± 0.135824 (W 0.0271406) | 6.22725 ± 0.0851213 (W 0.00567065) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.68709 ± 0.122707 (W 0.0230536) | 6.03671 ± 0.527277 (W 0.00942092) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.303771 ± 0.00332682 (W 0.0011876) | 0.543874 ± 0.00784271 (W 0.00596107) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.300521 ± 0.00554717 (W 0.0015075) | 0.534634 ± 0.00181641 (W 0.00537055) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.141276 ± 0.00204743 (W 0.00182007) | 0.521374 ± 0.00169434 (W 0.0061269) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160535 ± 0.000802143 (W 0.000573385) | 0.196864 ± 0.00249233 (W 0.00560237) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.96294 ± 0.0017808 (W 0.00296978) | 22.5267 ± 0.0261243 (W 4.0718) | - | 🔵 colmat 23.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.37576 ± 0.0632614 (W 0.0260335) | 7.10648 ± 0.0504064 (W 0.110152) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.14247 ± 0.00777451 (W 0.0240706) | 15.7988 ± 0.106117 (W 0.0215191) | - | 🔵 colmat 7.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.81996 ± 0.0084792 (W 0.0354377) | 4.87527 ± 0.0166052 (W 0.0108456) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.051418 ± 0.000126808 (W 0.00066204) | 1.0918 ± 0.269442 (W 0.251979) | - | 🔵 colmat 21.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.125756 ± 0.000385011 (W 0.000437219) | 0.225353 ± 0.00193934 (W 0.00572788) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.267032 ± 0.00108811 (W 0.00274319) | 0.594622 ± 0.00304058 (W 0.0025814) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.282331 ± 0.00114631 (W 0.00168753) | 0.33889 ± 0.00310918 (W 0.00554577) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.51346 ± 0.0710269 (W 0.00901492) | 6.21983 ± 0.209244 (W 0.0176944) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.43033 ± 0.138587 (W 0.285274) | 22.1597 ± 3.68132 (W 1.80654) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.71257 ± 0.0307713 (W 0.024882) | 19.1868 ± 0.068058 (W 0.0372136) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.02409 ± 0.0391652 (W 0.0362477) | 8.35235 ± 0.468364 (W 0.0236701) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.177805 ± 0.00185902 (W 0.000846742) | 0.302711 ± 0.000669236 (W 0.00127898) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.373558 ± 0.000470029 (W 0.0015774) | 0.686949 ± 0.00984433 (W 0.00645997) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.227062 ± 0.000830072 (W 0.00169576) | 0.253712 ± 0.000185257 (W 0.00181506) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.244463 ± 0.000642418 (W 0.00124484) | 0.271242 ± 0.000239646 (W 0.00134208) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.65933 ± 0.00312103 (W 0.0113189) | 3.39859 ± 0.144945 (W 0.227591) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.88208 ± 0.00196074 (W 0.0089385) | 3.60389 ± 0.102242 (W 0.325043) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 4.12015 ± 0.0657293 (W 0.00486945) | 4.72757 ± 0.0539735 (W 0.00494058) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.35816 ± 0.00593973 (W 0.00822105) | 4.92432 ± 0.0111244 (W 0.00745776) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.095277 ± 9.29157e-05 (W 0.000297708) | 0.139025 ± 0.0163991 (W 0.0240295) | - | 🔵 colmat 1.46× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109787 ± 0.00113112 (W 0.000279972) | 0.134086 ± 0.0011658 (W 0.0196813) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32475 ± 0.000412957 (W 0.00152418) | 0.604401 ± 0.000710479 (W 0.00120535) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.346809 ± 0.000621155 (W 0.00256195) | 0.608571 ± 0.000953356 (W 0.00214173) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.9164 ± 0.122931 (W 0.0117286) | 23.718 ± 0.0216878 (W 0.0266203) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 9.98136 ± 0.042552 (W 0.0173589) | 22.615 ± 0.0653871 (W 0.0361711) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.2957 ± 2.92222 (W 0.0122377) | 12.5865 ± 3.01853 (W 0.0175432) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.2562 ± 3.11264 (W 0.017714) | 12.0178 ± 2.17536 (W 0.038515) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.333689 ± 0.0114746 (W 0.00152076) | 0.806455 ± 0.114331 (W 0.00360054) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.340329 ± 0.00281641 (W 0.00226644) | 0.800175 ± 0.00503393 (W 0.00257593) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.291291 ± 0.00174462 (W 0.00139068) | 0.613311 ± 0.0037309 (W 0.00292057) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31153 ± 0.000999888 (W 0.000872903) | 0.32636 ± 0.00185785 (W 0.00175293) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.72663 ± 0.034643 (W 0.00514679) | 38.0734 ± 19.0391 (W 0.796463) | - | 🔵 colmat 13.96× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.54415 ± 0.0622601 (W 0.113126) | 9.71661 ± 0.306307 (W 0.499145) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.02082 ± 0.0132833 (W 0.00929421) | 21.7814 ± 0.152855 (W 0.0434194) | - | 🔵 colmat 4.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.18113 ± 0.0153632 (W 0.0375422) | 9.03804 ± 0.00893754 (W 0.0184853) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.116397 ± 0.000620065 (W 0.00149672) | 0.742247 ± 0.274775 (W 0.263698) | - | 🔵 colmat 6.38× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.181224 ± 0.00205267 (W 0.000880323) | 0.291641 ± 0.0190889 (W 0.0118607) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.398938 ± 0.00355077 (W 0.00255032) | 0.879123 ± 0.00226937 (W 0.00223994) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.419827 ± 0.00207548 (W 0.00294986) | 0.66494 ± 0.00326861 (W 0.0029487) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.22132 ± 0.0714166 (W 0.0148841) | 11.6031 ± 4.12664 (W 0.0325771) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.6778 ± 1.75185 (W 0.109352) | 36.2822 ± 3.11938 (W 1.37919) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.1232 ± 0.0243433 (W 0.0240633) | 33.0248 ± 9.00415 (W 0.0299356) | - | 🔵 colmat 2.97× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.9926 ± 0.0268543 (W 0.0184224) | 17.7769 ± 4.98136 (W 0.046673) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.260241 ± 0.0101502 (W 0.00172223) | 0.569593 ± 0.000663566 (W 0.00241974) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.407417 ± 0.00195918 (W 0.00185405) | 0.952671 ± 0.0102134 (W 0.00176844) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `88b0cb4b5113b998a7ff22fe98bfb0a15584790388db971692d3c73061d654d3`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridrect-4t-r2-j10280 --job-id 10280 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T014945Z-p378.1-516-before-gridrect-4t-r2-j10280/`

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
  - 4T: min 2000000 kHz, mean 2932624.442 kHz, median 2969565.5 kHz; max 44.25 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1190 sample(s))  **WARNING: run0-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (84 sample(s) across 3 cell(s); recorded; run kept).**
</details>
